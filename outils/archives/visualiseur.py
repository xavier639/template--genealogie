#!/usr/bin/env python3
"""visualiseur.py <domaine> <ark> <dossier> <vues...> [--uuid=<uuid d'un média>]

Pour les services d'archives dont la visionneuse répond à https://<domaine>/visualizer/api?arkName=<ark>&uuid=<uuid>.
L'API ne rend qu'une fenêtre d'une quinzaine de médias autour d'un uuid : on avance de fenêtre en fenêtre
pour dresser la liste complète (liste.json), puis on télécharge /images/<uuid>.jpg et on fait une copie
réduite contrastée r###.jpg. Sans --uuid, le premier uuid est cherché dans la page https://<domaine>/ark:/<…>/<ark>
(donner alors l'ark complet, par exemple « 12345/abcde12345 »).
Vues : « 12 » ou « 40-45 », numérotées à partir de 1. Règles : outils/archives/LISEZ-MOI.md."""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json, os, re, sys, time, urllib.request
from PIL import Image, ImageOps

def lire(url):
    req = urllib.request.Request(url, headers={"User-Agent": "arbre-genealogique"})  # nom honnete, jamais celui d un navigateur
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read()

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 4:
        sys.exit(__doc__)
    dom, ark, d = args[0], args[1], args[2]
    nom_ark = ark.split("/")[-1]
    uuid = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--uuid=")), None)
    os.makedirs(d, exist_ok=True)
    lf = os.path.join(d, "liste.json")
    api = lambda u: json.loads(lire(f"https://{dom}/visualizer/api?arkName={nom_ark}&uuid={u}"))
    if os.path.exists(lf):
        L = json.load(open(lf))
    else:
        if not uuid:
            page = lire(f"https://{dom}/ark:/{ark}").decode("utf-8", "replace")
            uuid = re.search(nom_ark + r"/([0-9a-f-]{36})", page).group(1)
        m = api(uuid)
        L = [None] * m["counts"]["media"]
        def pose(m):
            me = m["media"]
            for k, x in (me.items() if isinstance(me, dict) else enumerate(me)):
                # l'API peut renvoyer des images d'un registre voisin : ne garder que celles de cet ark
                if ((x.get("record") or {}).get("arkId") or {}).get("arkName", nom_ark) != nom_ark:
                    continue
                if 0 <= int(k) < len(L):
                    L[int(k)] = x["uuid"]
        pose(m)
        while None in L:  # la fenêtre couvre la position demandée ± 7 : on avance par le dernier connu
            i = L.index(None)
            j = max(k for k in range(i) if L[k]) if i > 0 and any(L[:i]) else min(k for k, x in enumerate(L) if x)
            avant = sum(1 for x in L if x)
            time.sleep(0.5)
            pose(api(L[j]))
            if sum(1 for x in L if x) == avant:
                break
        json.dump(L, open(lf, "w"))
    print("vues :", len(L), "connues :", sum(1 for x in L if x))
    for a in args[3:]:
        x, _, y = a.partition("-")
        for n in range(int(x), int(y or x) + 1):
            f = os.path.join(d, f"v{n:03d}.jpg")
            if not os.path.exists(f) or os.path.getsize(f) < 20000:
                time.sleep(1)
                open(f, "wb").write(lire(f"https://{dom}/images/{L[n - 1]}.jpg"))
            try:
                im = ImageOps.autocontrast(Image.open(f).convert("L"), cutoff=1)
                w, h = im.size
                im.resize((1900, int(1900 * h / w))).save(os.path.join(d, f"r{n:03d}.jpg"), quality=72)
                print(n, w, h)
            except Exception as e:
                print(n, "ERREUR", e)

if __name__ == "__main__":
    main()
