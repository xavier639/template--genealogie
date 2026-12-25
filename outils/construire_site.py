#!/usr/bin/env python3
"""Prépare le dossier publié du site privé : site/public/ (page, données, images citées).

Lancé par Cloudflare Pages à chaque push (répertoire racine site,
commande « python3 ../outils/construire_site.py », sortie « public »).
Les images restent une seule fois dans git (actes/) : la copie
dans site/public/ est faite au moment du build et n'est pas versionnée
(site/public/ est dans .gitignore). Seules les images citées par arbre.html
sont copiées : les images retirées de la page ne sont pas mises en ligne.

Le site sert arbre.json à part (compressable, cachable) ; la page le charge
par fetch('./arbre.json'). arbre.html local garde les données en ligne, pour
rester lisible en file://.

Le site s'installe comme une application et s'ouvre sans connexion : l'arbre déjà
vu reste alors sur l'appareil du proche. Pour l'interdire, mettre
"hors_connexion": "non" dans famille.json : ce qui était gardé est effacé à la
visite suivante.

Lancé à la main depuis le dossier de l'arbre : « python3 outils/construire_site.py ».
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import hashlib
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "site" / "public"
IMAGE = re.compile(r"""actes/[^"'\\)<>\s]+?\.(?:jpe?g|png|webp|gif|pdf)""", re.I)
DONNEES = re.compile(
    r'(<script id="donnees" type="application/json">)(.*?)(</script>)',
    re.S,
)
TAILLE_MINI = (720, 1040)

MANIFESTE = {
    "name": "Notre arbre de famille",  # remplacé par le titre de famille.json
    "short_name": "Arbre famille",
    "description": "Arbre généalogique privé de la famille.",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "background_color": "#f4f6fb",
    "theme_color": "#3d4f8a",
    "lang": "fr",
    "icons": [
        {
            "src": "./icone.svg",
            "sizes": "any",
            "type": "image/svg+xml",
            "purpose": "any",
        }
    ],
}

ICONE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">
<rect width="48" height="48" rx="10" fill="#f4f6fb"/>
<ellipse cx="24" cy="24" rx="20" ry="7.2" transform="rotate(58 24 24)" fill="none" stroke="#5b6478" stroke-width="2.6"/>
<ellipse cx="24" cy="24" rx="20" ry="7.2" transform="rotate(-58 24 24)" fill="none" stroke="#5b6478" stroke-width="2.6"/>
<circle cx="24" cy="24" r="6.4" fill="#f5bf4f"/>
<circle cx="13.40" cy="7.04" r="4.6" fill="#2f7ff0"/>
<circle cx="34.60" cy="7.04" r="4.6" fill="#2fc244"/>
<circle cx="34.60" cy="40.96" r="4.6" fill="#f6c445"/>
<circle cx="13.40" cy="40.96" r="4.6" fill="#ef1f86"/>
</svg>
"""

SW_JS = r"""/* Service worker du site privé : navigation et arbre.json en network-first, assets immuables en cache-first. */
var CACHE = "arbre-famille-__CACHE__";
var PRECACHE = ["./", "./index.html", "./arbre.json", "./manifest.webmanifest", "./icone.svg"];

self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(PRECACHE); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});
self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET") return;
  var url = new URL(req.url);
  if (url.origin !== location.origin) return;
  if (url.pathname.indexOf("/api/") === 0) return;
  var json = url.pathname.endsWith("/arbre.json") || url.pathname.endsWith("arbre.json");
  var page = req.mode === "navigate"
    || url.pathname === "/"
    || url.pathname.endsWith("/")
    || url.pathname.endsWith("/index.html")
    || url.pathname.endsWith("index.html");
  if (json || page) {
    var repli = json ? "./arbre.json" : "./index.html";
    e.respondWith(fetch(req).then(function (rep) {
      // Session expirée : Cloudflare renvoie vers la page de connexion ; ne jamais la garder à la place de l'arbre.
      if (rep.ok && rep.type === "basic" && !rep.redirected) {
        var copie = rep.clone();
        caches.open(CACHE).then(function (c) { c.put(req, copie); });
      }
      return rep;
    }).catch(function () { return caches.match(req).then(function (hit) { return hit || caches.match(repli); }); }));
    return;
  }
  var statique = url.pathname.indexOf("/mini/") !== -1
    || url.pathname.indexOf("/actes/") !== -1
    || url.pathname.endsWith("/icone.svg")
    || url.pathname.endsWith("icone.svg")
    || url.pathname.endsWith("/manifest.webmanifest")
    || url.pathname.endsWith("manifest.webmanifest");
  if (!statique) {
    e.respondWith(fetch(req));
    return;
  }
  e.respondWith(caches.match(req).then(function (hit) {
    if (hit) return hit;
    return fetch(req).then(function (rep) {
      if (rep && rep.ok && rep.type === "basic") {
        var copie = rep.clone();
        caches.open(CACHE).then(function (c) { c.put(req, copie); });
      }
      return rep;
    });
  }));
});
"""


# Réglage « hors_connexion : non » : efface ce que l'appareil gardait, puis se retire.
SW_ARRET = """self.addEventListener("install", function () { self.skipWaiting(); });
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.registration.unregister(); }));
});
"""


def reglages():
    try:
        return json.loads((RACINE / "famille.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def sw_js(html):
    """Nom de cache tiré du contenu de index.html : un déploiement change /sw.js."""
    court = hashlib.sha256(html.encode("utf-8")).hexdigest()[:8]
    return SW_JS.replace("__CACHE__", court)


def _pillow():
    try:
        from PIL import Image  # noqa: F401
        return True
    except ImportError:
        return False


def ecrire_webp(src, dest):
    """Écrit une miniature WebP. Renvoie True si le fichier est en place."""
    from PIL import Image
    dest.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        im = im.convert("L" if im.mode in ("L", "LA", "1", "P") else "RGB")
        im.thumbnail(TAILLE_MINI)
        im.save(dest, "WEBP", quality=62, method=4)
    return dest.is_file()


def extraire_donnees(page):
    m = DONNEES.search(page)
    if not m:
        sys.exit("arbre.html n'a plus le bloc de données #donnees")
    brut = m.group(2).strip()
    if not brut.startswith("{"):
        sys.exit("arbre.html n'a pas de données en ligne : lancer d'abord python3 outils/construire.py")
    # construire.py échappe </ en <\/ pour le HTML ; le fichier .json reprend le JSON réel.
    texte = brut.replace("<\\/", "</")
    json.loads(texte)  # refuse un JSON cassé avant d'écrire le site
    return texte, m


def page_site(page, match):
    """Page publiée : données hors ligne, miniatures, manifeste PWA."""
    vide = match.group(1) + match.group(3)
    html = page[: match.start()] + vide + page[match.end() :]
    html = html.replace("/*__MINI__*/false", "/*__MINI__*/true")
    if 'rel="manifest"' not in html:
        html = html.replace(
            '<meta name="viewport"',
            '<link rel="manifest" href="./manifest.webmanifest" crossorigin="use-credentials">\n'
            '<meta name="theme-color" content="#3d4f8a">\n'
            '<meta name="viewport"',
            1,
        )
    return html


def main():
    page = (RACINE / "arbre.html").read_text(encoding="utf-8")
    famille = reglages()
    donnees, match = extraire_donnees(page)
    if SORTIE.exists():
        shutil.rmtree(SORTIE)
    (SORTIE / "actes").mkdir(parents=True)

    (SORTIE / "arbre.json").write_text(donnees, encoding="utf-8")

    sur_disque = {
        unicodedata.normalize("NFC", p.relative_to(RACINE).as_posix()): p
        for p in (RACINE / "actes").rglob("*") if p.is_file()
    }
    cites = {unicodedata.normalize("NFC", unquote(m)) for m in IMAGE.findall(page)}
    manquants = []
    webp_ok = _pillow()
    n_webp = 0
    for chemin in sorted(cites):
        src = sur_disque.get(chemin)
        if src is None:
            manquants.append(chemin)
            continue
        dest = SORTIE / chemin
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        mini = RACINE / "miniatures" / (src.relative_to(RACINE).as_posix() + ".jpg")
        if mini.is_file():
            dmini = SORTIE / "mini" / (chemin + ".jpg")
            dmini.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(mini, dmini)
        if webp_ok and src.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".gif"}:
            try:
                if ecrire_webp(src, SORTIE / "mini" / (chemin + ".webp")):
                    n_webp += 1
            except Exception as exc:  # image illisible : la page retombe sur le JPEG ou l'original
                print(f"miniature WebP impossible ({chemin}) : {exc}")

    html = page_site(page, match)
    if n_webp:
        html = html.replace("/*__MINI_WEBP__*/false", "/*__MINI_WEBP__*/true")
    (SORTIE / "index.html").write_text(html, encoding="utf-8")

    manifeste = dict(MANIFESTE, name=famille.get("titre") or MANIFESTE["name"])
    (SORTIE / "manifest.webmanifest").write_text(
        json.dumps(manifeste, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (SORTIE / "sw.js").write_text(
        SW_ARRET if famille.get("hors_connexion") == "non" else sw_js(html), encoding="utf-8")
    (SORTIE / "icone.svg").write_text(ICONE_SVG, encoding="utf-8")

    (SORTIE / "_headers").write_text(
        "/*\n  X-Robots-Tag: noindex, nofollow\n  Referrer-Policy: same-origin\n"
        "/\n  Cache-Control: no-cache\n"
        "/index.html\n  Cache-Control: no-cache\n"
        "/sw.js\n  Cache-Control: no-cache\n"
        "/arbre.json\n  Cache-Control: no-cache\n"  # toujours revérifié, sinon on verrait l'arbre d'avant
        "  Content-Type: application/json; charset=utf-8\n"
        "/mini/*\n  Cache-Control: public, max-age=604800\n"
        "/actes/*\n  Cache-Control: public, max-age=604800\n"
        "/manifest.webmanifest\n  Cache-Control: public, max-age=3600\n"
        "/icone.svg\n  Cache-Control: public, max-age=604800\n",
        encoding="utf-8",
    )
    extra = f", {n_webp} miniatures WebP" if n_webp else (
        ", miniatures WebP non générées (Pillow absent)" if not webp_ok else ""
    )
    print(f"site/public : index.html + arbre.json + {len(cites) - len(manquants)} images{extra}")
    if manquants:
        print(f"{len(manquants)} images citées introuvables :", *manquants[:10], sep="\n  ")
    return 0


if __name__ == "__main__":
    sys.exit(main())
