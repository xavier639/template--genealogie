#!/usr/bin/env python3
"""Réduit les images d'actes avant de les enregistrer, pour que le dossier (et GitHub) ne grossisse pas trop vite.

Usage : python3 outils/reduire.py <image ou dossier> [...]
        python3 outils/reduire.py actes          -> passe tout le dossier actes/

Une image plus large que 2200 pixels est ramenée à 2200 (assez pour lire une écriture
ancienne en zoomant), enregistrée en JPEG de qualité 80. Une image déjà assez petite
n'est pas touchée. Un PDF n'est pas touché. L'original n'est gardé que s'il est
nécessaire à la lecture (dans ce cas, le ranger dans travail/, qui n'est pas enregistré).
Demande Pillow (python3 -m pip install --user pillow).
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import os
import sys
from pathlib import Path

LARGEUR = 2200
QUALITE = 80
TYPES = (".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff")


def reduire(f: Path):
    from PIL import Image
    avant = f.stat().st_size
    dest = f.with_suffix(".jpg")
    if dest != f and dest.exists() and not dest.samefile(f):
        print(f"{f} : laissée telle quelle, {dest.name} existe déjà (renommer l'une des deux)")
        return None
    tmp = dest.with_name(f".{dest.name}.tmp")
    with Image.open(f) as im:
        w, h = im.size
        if w <= LARGEUR and f.suffix.lower() in (".jpg", ".jpeg") and avant < 1.5e6:
            return None
        im = im.convert("L" if im.mode in ("L", "LA", "1", "P") else "RGB")
        if w > LARGEUR:
            im = im.resize((LARGEUR, round(h * LARGEUR / w)))
        im.save(tmp, "JPEG", quality=QUALITE, optimize=True)
    os.replace(tmp, dest)  # l'image d'origine reste entière si l'écriture est coupée
    if dest != f and f.exists() and not dest.samefile(f):
        f.unlink()
    return dest, avant, dest.stat().st_size


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    gain = 0
    for a in sys.argv[1:]:
        p = Path(a)
        fichiers = [x for x in p.rglob("*") if x.suffix.lower() in TYPES] if p.is_dir() else [p]
        for f in fichiers:
            r = reduire(f)
            if r:
                dest, avant, apres = r
                gain += avant - apres
                print(f"{dest} : {avant / 1e6:.1f} -> {apres / 1e6:.1f} Mo")
    print(f"gagné : {gain / 1e6:.1f} Mo. Si une image a changé d'extension (.png -> .jpg), corriger son chemin dans arbre.json.")


if __name__ == "__main__":
    main()
