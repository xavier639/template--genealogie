#!/usr/bin/env python3
"""planches.py <dossier> <première vue> <dernière vue> : assemble les copies réduites r###.jpg deux par deux,
l'une sous l'autre (q<n>.jpg), pour parcourir plus vite les marges d'un registre."""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import sys
from PIL import Image

if len(sys.argv) < 4:
    sys.exit(__doc__)
d, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
ns = list(range(a, b + 1))
for k in range(0, len(ns), 2):
    g = ns[k:k + 2]
    ims = [Image.open(f"{d}/r{n:03d}.jpg") for n in g]
    out = Image.new("L", (1900, sum(i.size[1] for i in ims)), 0)
    y = 0
    for i in ims:
        out.paste(i, (0, y))
        y += i.size[1]
    out.save(f"{d}/q{g[0]}.jpg", quality=70)
    print(f"{d}/q{g[0]}.jpg")
