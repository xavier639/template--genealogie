#!/usr/bin/env python3
"""marges.py <dossier> <première vue> <dernière vue> [largeur de marge, défaut 0.13]

Registres paroissiaux dont la marge gauche de chaque page porte le type d'acte et le nom
(« Baptesme / Anselme Kerbrat ») : découpe la marge de la page de gauche et celle de la page
de droite de chaque vue (vNNN.jpg, double page), puis les range 12 par planche, numérotées
« 123G », « 123D ». Sortie : <dossier>/marges/m<première vue>.jpg. Sert à repérer un nom
dans des centaines de vues avant de lire l'acte entier sur l'image.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

if len(sys.argv) < 4:
    sys.exit(__doc__)
d, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
frac = float(sys.argv[4]) if len(sys.argv) > 4 else 0.13
os.makedirs(f'{d}/marges', exist_ok=True)
H = 1500
bandes = []
for n in range(a, b + 1):
    f = f'{d}/v{n:03d}.jpg'
    if not os.path.exists(f):
        continue
    im = ImageOps.autocontrast(Image.open(f).convert('L'), cutoff=1)
    w, h = im.size
    m = w // 2
    for cote, x0 in (('G', int(w * 0.05)), ('D', m + int(w * 0.01))):
        c = im.crop((x0, 0, x0 + int(w * frac), h))
        c = c.resize((int(c.size[0] * H / h), H))
        bandes.append((f'{n}{cote}', c))
for k in range(0, len(bandes), 12):
    lot = bandes[k:k + 12]
    W = sum(c.size[0] + 6 for _, c in lot)
    out = Image.new('L', (W, H + 40), 255)
    dr = ImageDraw.Draw(out)
    x = 0
    for nom, c in lot:
        out.paste(c, (x, 40))
        dr.text((x + 4, 4), nom, fill=0, font=ImageFont.load_default(size=30))
        x += c.size[0] + 6
    out.save(f'{d}/marges/m{lot[0][0]}.jpg', quality=72)
print(len(bandes), 'marges')
