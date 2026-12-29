// API du site privé de l'arbre (Cloudflare Pages Functions + D1).
// Tout le site est derrière Cloudflare Access : la personne connectée est donnée par l'en-tête
// Cf-Access-Authenticated-User-Email, posé par Access (impossible à forger de l'extérieur
// tant que le domaine n'est joignable qu'à travers Access).
//
//   GET    /api/moi              -> { email }
//   GET    /api/c/:nom           -> { docs: [{ id, data }] }
//   PUT    /api/c/:nom/:id       -> remplace le document (corps JSON)
//   PATCH  /api/c/:nom/:id       -> fusionne les champs
//   DELETE /api/c/:nom/:id
//   GET    /api/qui              -> { email: id de fiche } (pour afficher le nom de l'auteur d'un avis)
//
// Qui est qui (e-mail d'un proche -> sa fiche dans l'arbre) : table D1 « proches », remplie par Claude
// quand la personne ajoute un proche (voir site/LISEZ-MOI.md). Les adresses ne sont jamais écrites dans la page
// ni dans le code.
//
// Pièces jointes (photos, audios, PDF des souvenirs et des réponses aux démarches), gardées dans D1
// par morceaux de 1 Mo (table pieces) ; la fiche de la pièce est un document de la collection « pieces ».
//   PUT    /api/piece/:id/:n     -> dépose le morceau n (corps binaire, 1 Mo au plus)
//   PUT    /api/piece/:id        -> termine le dépôt : { nom, type, taille, morceaux }
//   GET    /api/piece/:id        -> le fichier (accepte Range, nécessaire à Safari pour l'audio)
//   DELETE /api/piece/:id

// « brouillons-par » : brouillons privés (lus par leur seul auteur) ; « transcriptions » : textes des voix,
// écrits par Claude avec wrangler (lecture seule ici).
const COLLECTIONS = new Set(["avis", "avis-par", "reponses", "reponses-par", "recits-par", "demarches-par", "photos-par", "pieces", "brouillons-par", "transcriptions", "impressions-par", "reglages-par"]);
const PRIVEES = new Set(["brouillons-par", "reglages-par", "pieces"]); // « pieces » : fiches des fichiers, y compris ceux d'un brouillon
const MORCEAU = 1000000; // octets par morceau (une valeur D1 est limitée à 2 Mo)
const PIECE_MAX = 25 * MORCEAU; // 25 Mo par fichier
// Types servis tels quels ; tout le reste part en téléchargement (jamais de HTML ni de script exécuté sur le site).
const TYPES_OK = /^(image\/(jpeg|png|webp|gif)|audio\/[\w.+-]+|video\/(mp4|webm|quicktime)|application\/pdf)$/;

async function piece(request, env, email, route, methode) {
  const id = route[1];
  if (!id || id.length > 200) return json({ erreur: "id invalide" }, 400);
  const aMoi = id.includes("~") && id.slice(id.lastIndexOf("~") + 1).toLowerCase() === email;
  const fiche = async () => {
    const r = await env.DB.prepare("SELECT data FROM docs WHERE collection = 'pieces' AND id = ?").bind(id).first();
    return r ? JSON.parse(r.data) : null;
  };

  if (methode === "GET" && route.length === 2) {
    const f = await fiche();
    if (!f) return json({ erreur: "introuvable" }, 404);
    let debut = 0, fin = f.taille - 1, statut = 200;
    const m = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get("Range") || "");
    if (m && (m[1] || m[2])) {
      if (m[1]) { debut = +m[1]; if (m[2]) fin = Math.min(+m[2], fin); } else debut = Math.max(0, f.taille - +m[2]);
      if (debut > fin) return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${f.taille}` } });
      statut = 206;
    }
    const n1 = Math.floor(debut / MORCEAU), n2 = Math.floor(fin / MORCEAU);
    const { results } = await env.DB.prepare("SELECT n, data FROM pieces WHERE id = ? AND n BETWEEN ? AND ? ORDER BY n").bind(id, n1, n2).all();
    const blocs = results.map((r) => new Uint8Array(r.data)); // D1 rend un BLOB en tableau d'octets
    const tout = new Uint8Array(blocs.reduce((t, b) => t + b.length, 0));
    let pos = 0;
    for (const b of blocs) { tout.set(b, pos); pos += b.length; }
    const corps = tout.subarray(debut - n1 * MORCEAU, fin - n1 * MORCEAU + 1);
    const sur = TYPES_OK.test(f.type || "");
    const tetes = {
      "Content-Type": sur ? f.type : "application/octet-stream",
      "Content-Length": String(corps.length),
      "Content-Disposition": `${sur ? "inline" : "attachment"}; filename*=UTF-8''${encodeURIComponent(f.nom || "piece")}`,
      "Accept-Ranges": "bytes",
      "X-Content-Type-Options": "nosniff",
      "Cache-Control": "private, max-age=86400",
    };
    if (statut === 206) tetes["Content-Range"] = `bytes ${debut}-${fin}/${f.taille}`;
    return new Response(corps, { status: statut, headers: tetes });
  }

  if (!aMoi) return json({ erreur: "cette pièce n'est pas la tienne" }, 403);
  // L'identifiant sert de nom de fichier au rapatriement : lettres, chiffres, tiret et souligné seulement.
  if (methode === "PUT" && !/^[\w-]{1,100}$/.test(id.slice(0, id.lastIndexOf("~")))) return json({ erreur: "id invalide" }, 400);

  if (methode === "PUT" && route.length === 3) {
    const n = Number(route[2]);
    if (!Number.isInteger(n) || n < 0 || n >= PIECE_MAX / MORCEAU) return json({ erreur: "morceau invalide" }, 400);
    const data = await request.arrayBuffer();
    if (!data.byteLength || data.byteLength > MORCEAU) return json({ erreur: "morceau trop gros" }, 413);
    await env.DB.prepare("INSERT INTO pieces (id, n, data) VALUES (?, ?, ?) ON CONFLICT(id, n) DO UPDATE SET data = excluded.data").bind(id, n, data).run();
    return new Response(null, { status: 204 });
  }

  if (methode === "PUT" && route.length === 2) {
    const d = await lireCorps(request);
    const r = await env.DB.prepare("SELECT COUNT(*) AS nb, SUM(LENGTH(data)) AS taille FROM pieces WHERE id = ?").bind(id).first();
    if (!r.nb || r.nb !== d.morceaux || r.taille !== d.taille) return json({ erreur: "dépôt incomplet" }, 400);
    const data = { nom: String(d.nom || "piece").slice(0, 200), type: String(d.type || "").slice(0, 100), taille: r.taille, morceaux: r.nb, par: email, maj: new Date().toISOString() };
    await env.DB.prepare(
      "INSERT INTO docs (collection, id, data, maj) VALUES ('pieces', ?, ?, ?) ON CONFLICT(collection, id) DO UPDATE SET data = excluded.data, maj = excluded.maj"
    ).bind(id, JSON.stringify(data), data.maj).run();
    return json(data);
  }

  if (methode === "DELETE" && route.length === 2) {
    await env.DB.batch([
      env.DB.prepare("DELETE FROM pieces WHERE id = ?").bind(id),
      env.DB.prepare("DELETE FROM docs WHERE collection = 'pieces' AND id = ?").bind(id),
    ]);
    return new Response(null, { status: 204 });
  }
  return json({ erreur: "méthode" }, 405);
}
const TAILLE_MAX = 64 * 1024; // un témoignage peut être long

// Qui est qui : e-mail autorisé -> fiche de l'arbre, lu dans la table « proches » (côté serveur seulement).
async function ficheDe(env, email) {
  const r = await env.DB.prepare("SELECT fiche FROM proches WHERE email = ?").bind(email).first();
  return r ? r.fiche : null;
}

const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
  });

// Si ACCESS_EQUIPE (nom de l'équipe Zero Trust) et ACCESS_AUD sont définis, on vérifie en plus la signature
// du jeton Access (Cf-Access-Jwt-Assertion) : protège même si l'adresse *.pages.dev était joignable sans Access.
const b64url = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/").padEnd(Math.ceil(s.length / 4) * 4, "=")), (c) => c.charCodeAt(0));
let clesCache = null;
async function emailDuJeton(jeton, env) {
  const [h, p, sig] = (jeton || "").split(".");
  if (!sig) return null;
  const tete = JSON.parse(new TextDecoder().decode(b64url(h)));
  const corps = JSON.parse(new TextDecoder().decode(b64url(p)));
  if (!clesCache || clesCache.expire < Date.now()) {
    const r = await fetch(`https://${env.ACCESS_EQUIPE}.cloudflareaccess.com/cdn-cgi/access/certs`);
    clesCache = { keys: (await r.json()).keys || [], expire: Date.now() + 3600e3 };
  }
  const jwk = clesCache.keys.find((k) => k.kid === tete.kid);
  if (!jwk || tete.alg !== "RS256") return null;
  const cle = await crypto.subtle.importKey("jwk", jwk, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
  const ok = await crypto.subtle.verify("RSASSA-PKCS1-v1_5", cle, b64url(sig), new TextEncoder().encode(`${h}.${p}`));
  const aud = Array.isArray(corps.aud) ? corps.aud : [corps.aud];
  if (!ok || !aud.includes(env.ACCESS_AUD) || (corps.exp && corps.exp * 1000 < Date.now())) return null;
  return corps.email ? String(corps.email).toLowerCase() : null;
}

async function emailDe(request, env) {
  if (env.ACCESS_EQUIPE && env.ACCESS_AUD) {
    try { return await emailDuJeton(request.headers.get("Cf-Access-Jwt-Assertion"), env); } catch { return null; }
  }
  const e = (request.headers.get("Cf-Access-Authenticated-User-Email") || "").trim().toLowerCase();
  return e.includes("@") ? e : null;
}

async function lireCorps(request, max = TAILLE_MAX) {
  const texte = await request.text();
  if (texte.length > max) throw json({ erreur: "corps trop long" }, 413);
  let obj;
  try { obj = JSON.parse(texte); } catch { throw json({ erreur: "JSON invalide" }, 400); }
  if (!obj || typeof obj !== "object" || Array.isArray(obj)) throw json({ erreur: "objet attendu" }, 400);
  return obj;
}

// Dans avis-par et reponses-par, chacun n'écrit que ses propres documents : id « <cible>~<email> », champ par = email.
function verifierProprio(nom, id, data, email) {
  if (!nom.endsWith("-par")) return null;
  const suffixe = id.slice(id.lastIndexOf("~") + 1).toLowerCase();
  if (!id.includes("~") || suffixe !== email) return json({ erreur: "ce document n'est pas le tien" }, 403);
  if (data && data.par !== undefined && String(data.par).toLowerCase() !== email) return json({ erreur: "champ par incorrect" }, 403);
  return null;
}

// Un document mal formé ferait échouer l'affichage chez tous les proches.
const TEXTES = ["maj", "cree", "date", "date_envoi", "commentaire", "texte", "verdict", "etat", "nom", "reponse", "auteur", "auteur_libre", "question", "cible", "demarche", "sujet", "source"];
function malForme(d) {
  const champ = TEXTES.find((k) => d[k] != null && typeof d[k] !== "string");
  if (champ) return champ;
  const liste = ["fichiers", "personnes", "connus"].find((k) => d[k] != null && !(Array.isArray(d[k]) && d[k].every((x) => typeof x === "string")));
  if (liste) return liste;
  if (d.pieces == null) return null;
  const bonne = (x) => x && typeof x === "object" && typeof x.id === "string" && ["nom", "type", "description"].every((k) => x[k] == null || typeof x[k] === "string");
  return Array.isArray(d.pieces) && d.pieces.every(bonne) ? null : "pieces";
}

export async function onRequest({ request, env }) {
  const email = await emailDe(request, env);
  if (!email) return json({ erreur: "non connecté" }, 401);

  // Segments après /api/, décodés une seule fois (les id contiennent « ~ » et « @ »).
  let route;
  try {
    route = new URL(request.url).pathname.replace(/^\/api\/?/, "").split("/").filter(Boolean).map(decodeURIComponent);
  } catch { return json({ erreur: "chemin invalide" }, 400); }
  const methode = request.method;

  if (route.length === 1 && route[0] === "moi" && methode === "GET") return json({ email, personne: await ficheDe(env, email) });
  // Nom de l'auteur des avis, souvenirs et démarches : seulement pour les adresses qui en ont signé
  // (elles figurent déjà dans les identifiants de ces documents) ; les autres ne sortent jamais du serveur.
  if (route.length === 1 && route[0] === "qui" && methode === "GET") {
    const { results } = await env.DB.prepare(
      "SELECT email AS e, fiche AS f FROM proches WHERE email IN (SELECT DISTINCT lower(substr(id, instr(id, '~') + 1)) FROM docs " +
        "WHERE collection IN ('avis-par', 'recits-par', 'demarches-par', 'reponses-par', 'photos-par') AND instr(id, '~') > 0)"
    ).all();
    const r = {};
    for (const { e, f } of results) r[e] = f;
    return json(r);
  }

  if (route[0] === "piece" && (route.length === 2 || route.length === 3)) {
    try { return await piece(request, env, email, route, methode); } catch (r) { if (r instanceof Response) return r; throw r; }
  }

  if (route[0] !== "c" || !COLLECTIONS.has(route[1] || "")) return json({ erreur: "introuvable" }, 404);
  const nom = route[1];

  if (route.length === 2) {
    if (methode !== "GET") return json({ erreur: "méthode" }, 405);
    const { results } = await env.DB.prepare("SELECT id, data FROM docs WHERE collection = ?").bind(nom).all();
    const miens = (r) => !PRIVEES.has(nom) || r.id.slice(r.id.lastIndexOf("~") + 1).toLowerCase() === email;
    return json({ docs: results.filter(miens).map((r) => ({ id: r.id, data: JSON.parse(r.data) })) });
  }

  if (route.length !== 3) return json({ erreur: "introuvable" }, 404);
  const id = route[2];
  if (!id || id.length > 300) return json({ erreur: "id invalide" }, 400);

  // Les collections « avis » et « reponses » sont l'ancien format (un avis partagé) : lecture seule.
  if (!nom.endsWith("-par")) return json({ erreur: "lecture seule" }, 403); // « pieces » s'écrit par /api/piece

  try {
    if (methode === "DELETE") {
      const refus = verifierProprio(nom, id, null, email);
      if (refus) return refus;
      await env.DB.prepare("DELETE FROM docs WHERE collection = ? AND id = ?").bind(nom, id).run();
      return new Response(null, { status: 204 });
    }

    if (methode === "PUT" || methode === "PATCH") {
      // « impressions-par » : le bordereau d'un tirage liste chaque fiche imprimée, il dépasse vite 64 Ko.
      let data = await lireCorps(request, nom === "impressions-par" ? 600 * 1024 : TAILLE_MAX);
      if (methode === "PATCH") {
        const ancien = await env.DB.prepare("SELECT data FROM docs WHERE collection = ? AND id = ?").bind(nom, id).first();
        data = { ...(ancien ? JSON.parse(ancien.data) : {}), ...data };
      }
      if (nom === "avis-par" && !["", "valide", "invalide"].includes(data.verdict ?? "")) return json({ erreur: "verdict inconnu" }, 400);
      const defaut = malForme(data);
      if (defaut) return json({ erreur: "champ mal formé : " + defaut }, 400);
      data.par = email; // signé par la personne connectée, quoi que dise le corps
      const refus = verifierProprio(nom, id, data, email);
      if (refus) return refus;
      await env.DB.prepare(
        "INSERT INTO docs (collection, id, data, maj) VALUES (?, ?, ?, ?) " +
          "ON CONFLICT(collection, id) DO UPDATE SET data = excluded.data, maj = excluded.maj"
      ).bind(nom, id, JSON.stringify(data), new Date().toISOString()).run();
      return new Response(null, { status: 204 });
    }
  } catch (r) {
    if (r instanceof Response) return r;
    throw r;
  }

  return json({ erreur: "méthode" }, 405);
}
