// Contrôles du site : API (faux comptes, base en mémoire) et zone d'avis de la page.
// Usage : node outils/tests_site.mjs
import { readFileSync, mkdtempSync, writeFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const RACINE = join(dirname(fileURLToPath(import.meta.url)), "..");
let echecs = 0;
const verifier = (nom, vrai) => { console.log((vrai ? "ok  " : "ECHEC  ") + nom); if (!vrai) echecs++; };

// ---------- API ----------
const tmp = mkdtempSync(join(tmpdir(), "api-"));
writeFileSync(join(tmp, "api.mjs"), readFileSync(join(RACINE, "site/functions/api/[[route]].js")));
const { onRequest } = await import(pathToFileURL(join(tmp, "api.mjs")).href);
rmSync(tmp, { recursive: true });
const ecrits = [];
const requete = (sql, args = []) => ({
  bind: (...b) => requete(sql, b),
  first: async () => null,
  all: async () => ({ results: [] }),
  run: async () => { ecrits.push(args); },
});
const DB = { prepare: (sql) => requete(sql), batch: async () => {} };
async function appel(email, methode, chemin, corps, env = { DB }) {
  const headers = email ? { "Cf-Access-Authenticated-User-Email": email } : {};
  return (await onRequest({ request: new Request("https://exemple.test" + chemin, { method: methode, body: corps, headers }), env })).status;
}
const A = "a@exemple.test", B = "b@exemple.test", e = encodeURIComponent;
verifier("sans compte : refusé", await appel("", "GET", "/api/moi") === 401);
verifier("en-tête seul refusé quand la signature est exigée", await appel(A, "GET", "/api/moi", undefined, { DB, ACCESS_EQUIPE: "x", ACCESS_AUD: "y" }) === 401);
verifier("écrire l'avis d'un autre : refusé", await appel(B, "PUT", "/api/c/avis-par/" + e("f~" + A), "{}") === 403);
for (const v of ["valide", "invalide", ""]) verifier(`verdict « ${v} » accepté`, await appel(A, "PUT", "/api/c/avis-par/" + e("f~" + A), JSON.stringify({ verdict: v })) === 204);
const deuxChoix = { prepare: () => ({ bind: () => ({ all: async () => ({ results: [A, B].map((m) => ({ id: "accueil~" + m, data: "{}" })) }) }) }) };
const lus = await (await onRequest({ request: new Request("https://exemple.test/api/c/reglages-par", { headers: { "Cf-Access-Authenticated-User-Email": A } }), env: { DB: deuxChoix } })).json();
verifier("vue d'arrivée : chacun ne lit que la sienne", lus.docs.length === 1 && lus.docs[0].id === "accueil~" + A);
verifier("vue d'arrivée d'un autre : refusée", await appel(B, "PUT", "/api/c/reglages-par/" + e("accueil~" + A), "{}") === 403);
verifier("verdict inconnu refusé", await appel(A, "PUT", "/api/c/avis-par/" + e("f~" + A), JSON.stringify({ verdict: "autre" })) === 400);
verifier("pièce : identifiant normal accepté", await appel(A, "PUT", "/api/piece/" + e("mabc123~" + A) + "/0", "x") === 204);
const avant = ecrits.length;
for (const id of ["a/b", "a.b", ""]) verifier(`pièce : identifiant « ${id} » refusé`, await appel(A, "PUT", "/api/piece/" + e(id + "~" + A) + "/0", "x") === 400);
verifier("pièce refusée : rien d'écrit", ecrits.length === avant);

// ---------- Page : on exécute les vraies lignes de modele.html ----------
const page = readFileSync(join(RACINE, "outils/modele.html"), "utf8");
const fonction = (nom) => {
  const d = page.indexOf(`  function ${nom}(`), une = page.indexOf("\n", d), f = page.slice(d, une).trimEnd().endsWith("}") ? une : page.indexOf("\n  }", d) + 4;
  if (d < 0) throw new Error("fonction absente : " + nom);
  return page.slice(d, f);
};
const ligne = page.split("\n").find((l) => l.includes("PIECES[cle] = copiePieces(a.pieces)"));
const pieces = new Function("PIECES", "AENV", "DEPOTS", "a", "cle", fonction("copiePieces") + ligne + "return PIECES[cle].map(function (x) { return x.id; }).join();");
const P = {};
pieces(P, {}, 0, {}, "k");
verifier("photos déjà envoyées reprises quand l'avis arrive", pieces(P, {}, 0, { pieces: [{ id: "p1" }] }, "k") === "p1");
P.k.push({ id: "p2" });
verifier("photo ajoutée gardée pendant la saisie", pieces(P, { k: 1 }, 0, { pieces: [{ id: "p1" }] }, "k") === "p1,p2");
verifier("photo gardée pendant un dépôt", pieces(P, {}, 1, { pieces: [{ id: "p1" }] }, "k") === "p1,p2");
const inactif = new Function("DB", "PEUT", "AV_LU", "enCours", fonction("inactif") + "return inactif('x');");
verifier("envoi bloqué avant l'arrivée des avis", inactif({}, true, false, new Set()) !== "" && inactif({}, true, true, new Set()) === "");
verifier("avis pris en compte dès leur arrivée", /AV_PAR = m;/.test(page) && !/AV_PAR = m;(?! AV_LU = true; recalculer\(\);)/.test(page));
const puce = new Function("avisDe", "esc", "nomDe", fonction("puceVerdict") + "return puceVerdict('x');");
verifier("verdict inconnu jamais recopié dans la page", !puce(() => [{ verdict: "autre", uid: "u" }], (s) => s, () => "N").includes("autre"));

console.log(echecs ? `${echecs} échec(s)` : "Site : OK");
process.exit(echecs ? 1 : 0);
