#!/usr/bin/env python3
"""Construit partage/arbre_hors_ligne.html : la page de l'arbre en UN seul fichier,
images d'actes incluses (réduites), lisible sans connexion, à envoyer à un proche.

Usage : python3 outils/hors_ligne.py   (depuis le dossier de l'arbre ; demande Pillow)
Attention : le fichier contient tout l'arbre (vivants compris s'ils y sont) ; ne l'envoyer
qu'à des proches choisis par la personne.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import base64
import io
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOURCE = RACINE / "arbre.html"
SORTIE = RACINE / "partage" / "arbre_hors_ligne.html"
LARGEUR = 1400   # lisible en zoomant, poids raisonnable
QUALITE = 45


def data_uri(chemin: Path) -> str:
    from PIL import Image
    with Image.open(chemin) as im:
        im = im.convert("L" if im.mode in ("L", "LA", "1", "P") else "RGB")
        im.thumbnail((LARGEUR, LARGEUR * 4))
        tampon = io.BytesIO()
        im.save(tampon, "JPEG", quality=QUALITE, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(tampon.getvalue()).decode()


def main() -> None:
    html = SOURCE.read_text(encoding="utf-8")
    refs = sorted(set(re.findall(r'"(actes/[^"]+\.(?:jpe?g|png|webp|gif))"', html, re.I)))
    manquants = []
    for ref in refs:
        f = RACINE / ref
        if not f.is_file():
            manquants.append(ref)
            continue
        html = html.replace(f'"{ref}"', f'"{data_uri(f)}"')
    SORTIE.parent.mkdir(exist_ok=True)
    SORTIE.write_text(html, encoding="utf-8")
    print(f"{len(refs) - len(manquants)} images incluses, {SORTIE.stat().st_size / 1e6:.1f} Mo -> {SORTIE}")
    if manquants:
        print("Introuvables :", *manquants, sep="\n  ", file=sys.stderr)


if __name__ == "__main__":
    main()
