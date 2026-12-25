#!/usr/bin/env python3
"""moities.py <dossier> <première vue> <dernière vue>

Coupe chaque double page vNNN.jpg en deux demi-pages contrastées et lisibles
(<dossier>/moities/vNNN_G.jpg et vNNN_D.jpg, 1600 px au plus), avec 60 px de
recouvrement au pli pour ne pas perdre les fins de ligne. Sert à faire lire le corps
des actes par des agents quand la marge ne porte pas le nom.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import os
import sys
from PIL import Image, ImageOps

if len(sys.argv) < 4:
    sys.exit(__doc__)
d, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
os.makedirs(f'{d}/moities', exist_ok=True)
n_faites = 0
for n in range(a, b + 1):
    f = f'{d}/v{n:03d}.jpg'
    if not os.path.exists(f):
        continue
    im = ImageOps.autocontrast(Image.open(f).convert('L'), cutoff=1)
    w, h = im.size
    m = w // 2
    for cote, box in (('G', (0, 0, m + 60, h)), ('D', (m - 60, 0, w, h))):
        c = im.crop(box)
        c.thumbnail((1600, 1600))
        c.save(f'{d}/moities/v{n:03d}_{cote}.jpg', quality=78)
        n_faites += 1
print(n_faites, 'demi-pages')
