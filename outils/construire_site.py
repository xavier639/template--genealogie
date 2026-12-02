#!/usr/bin/env python3
"""Prépare le dossier publié du site privé : site/public/index.html + les images citées.

Lancé par Cloudflare Pages à chaque push (répertoire racine site,
commande « python3 ../outils/construire_site.py », sortie « public »).
Les images restent une seule fois dans git (actes/) : la copie
dans site/public/ est faite au moment du build et n'est pas versionnée
(site/public/ est dans .gitignore). Seules les images citées par arbre.html
sont copiées : les images retirées de la page ne sont pas mises en ligne.

Lancé à la main depuis le dossier de l'arbre : « python3 outils/construire_site.py ».
"""
import sys as _sys
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import re
import shutil
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "site" / "public"
IMAGE = re.compile(r"""actes/[^"'\\)<>\s]+?\.(?:jpe?g|png|webp|gif|pdf)""", re.I)


def main():
    page = (RACINE / "arbre.html").read_text(encoding="utf-8")
    if SORTIE.exists():
        shutil.rmtree(SORTIE)
    (SORTIE / "actes").mkdir(parents=True)

    # Les noms sur disque peuvent être en NFD (macOS) : on indexe en NFC.
    sur_disque = {
        unicodedata.normalize("NFC", p.relative_to(RACINE).as_posix()): p
        for p in (RACINE / "actes").rglob("*") if p.is_file()
    }
    cites = {unicodedata.normalize("NFC", unquote(m)) for m in IMAGE.findall(page)}
    manquants = []
    for chemin in sorted(cites):
        src = sur_disque.get(chemin)
        if src is None:
            manquants.append(chemin)
            continue
        dest = SORTIE / chemin
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        # Vignette légère de la fiche (outils/miniatures.py) ; absente, la page charge l'image entière.
        mini = RACINE / "miniatures" / (src.relative_to(RACINE).as_posix() + ".jpg")
        if mini.is_file():
            dmini = SORTIE / "mini" / (chemin + ".jpg")
            dmini.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(mini, dmini)
    (SORTIE / "index.html").write_text(page.replace("/*__MINI__*/false", "/*__MINI__*/true"), encoding="utf-8")

    # En-têtes : pas d'indexation, pas de cache pour la page et l'API.
    (SORTIE / "_headers").write_text(
        "/*\n  X-Robots-Tag: noindex, nofollow\n  Referrer-Policy: same-origin\n"
        "/\n  Cache-Control: no-cache\n/index.html\n  Cache-Control: no-cache\n",
        encoding="utf-8",
    )
    print(f"site/public : index.html + {len(cites) - len(manquants)} images")
    if manquants:
        print(f"{len(manquants)} images citées introuvables :", *manquants[:10], sep="\n  ")
    return 0


if __name__ == "__main__":
    sys.exit(main())
