#!/usr/bin/env python3
"""Fabrique les vignettes légères des images d'actes : miniatures/actes/<nom>.jpg.

Les fiches du site affichent la vignette (quelques dizaines de ko) ; l'image
entière (1 Mo environ) n'est chargée que dans la visionneuse. Lancé par
construire.py à chaque construction : seules les vignettes absentes ou plus
anciennes que leur image sont refaites, celles dont l'image a disparu sont retirées.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOURCE, SORTIE = RACINE / "actes", RACINE / "miniatures" / "actes"
TAILLE = (720, 1040)  # largeur d'une fiche sur écran dense ; hauteur bornée pour les actes assemblés


def generer():
    from PIL import Image
    faits, voulus = 0, set()
    for src in SOURCE.rglob("*"):
        if src.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp", ".gif"):
            continue
        dest = SORTIE / (src.relative_to(SOURCE).as_posix() + ".jpg")
        voulus.add(dest)
        if dest.exists() and dest.stat().st_mtime >= src.stat().st_mtime:
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(src) as im:
            im = im.convert("L" if im.mode in ("L", "LA", "1", "P") else "RGB")
            im.thumbnail(TAILLE)
            im.save(dest, "JPEG", quality=68, optimize=True)
        faits += 1
    retires = [p for p in SORTIE.rglob("*.jpg") if p not in voulus] if SORTIE.exists() else []
    for p in retires:
        p.unlink()
    return faits, len(retires)


if __name__ == "__main__":
    f, r = generer()
    print(f"miniatures : {f} faites, {r} retirées")
    sys.exit(0)
