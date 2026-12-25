#!/usr/bin/env python3
"""iiif.py <adresse du manifest IIIF> <dossier> <vues...> : télécharge des vues d'un registre publié en IIIF
et en fait une copie réduite contrastée r###.jpg. Vues : « 12 » ou « 40-45 », numérotées à partir de 1.
Voir outils/archives/LISEZ-MOI.md pour les règles (sites qui le permettent, quelques vues, pause)."""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json, os, sys, time, urllib.request
from PIL import Image, ImageOps

def charger(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "arbre-genealogique"})  # nom honnete, jamais celui d un navigateur
    with urllib.request.urlopen(req, timeout=120) as r, open(dest, "wb") as f:
        f.write(r.read())

def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    manifest, d = sys.argv[1], sys.argv[2]
    os.makedirs(d, exist_ok=True)
    mf = os.path.join(d, "manifest.json")
    if not os.path.exists(mf):
        charger(manifest, mf)
    m = json.load(open(mf, encoding="utf-8"))
    urls = []
    for c in m.get("items") or m["sequences"][0]["canvases"]:  # IIIF 3 ou 2
        if "items" in c:
            b = c["items"][0]["items"][0]["body"]
            svc = b.get("service", [{}])
            svc = svc[0] if isinstance(svc, list) else svc
            urls.append(svc.get("id") or svc.get("@id") or b["id"].split("/full/")[0])
        else:
            urls.append(c["images"][0]["resource"]["service"]["@id"])
    print("vues :", len(urls))
    for a in sys.argv[3:]:
        x, _, y = a.partition("-")
        for n in range(int(x), int(y or x) + 1):
            f = os.path.join(d, f"v{n:03d}.jpg")
            if not os.path.exists(f) or os.path.getsize(f) < 20000:
                charger(urls[n - 1] + "/full/max/0/default.jpg", f)
                time.sleep(1)
            try:
                im = ImageOps.autocontrast(Image.open(f).convert("L"), cutoff=1)
                w, h = im.size
                im.resize((1900, int(1900 * h / w))).save(os.path.join(d, f"r{n:03d}.jpg"), quality=72)
                print(n, w, h)
            except Exception as e:
                print(n, "ERREUR", e)

if __name__ == "__main__":
    main()
