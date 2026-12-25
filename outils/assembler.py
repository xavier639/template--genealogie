"""Assemble en une seule image les pages d'un même acte (_p1/_p2, _debut/_suite…).

Usage : python3 outils/assembler.py          (aperçu)
        python3 outils/assembler.py --faire  (crée les images et met à jour arbre.json)
Les pages sont empilées de haut en bas, à la même largeur, séparées par une bande grise.
À lancer depuis le dossier de l'arbre.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json, os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from ecrire import ecrire

ORDRE = ["haut", "debut", "a-debut", "a", "1", "p1", "epoux", "suite", "p2", "2", "bas", "b", "b-fin", "fin", "temoins", "3", "p3"]
SUFFIXE = re.compile(r"^(.*?)[_-](p?\d|debut|suite|fin|haut|bas|a|b|a-debut|b-fin|temoins|epoux)$")

def cle(f):
    base, ext = os.path.splitext(f)
    m = SUFFIXE.match(base)
    return (m.group(1), ext.lower(), m.group(2)) if m else None

def groupes(d):
    for s in d["sources"]:
        par = {}
        for f in s.get("fichiers") or []:
            c = cle(f)
            if c: par.setdefault((c[0], c[1]), []).append((c[2], f))
        for (racine, ext), lst in par.items():
            if len(lst) > 1:
                lst.sort(key=lambda x: ORDRE.index(x[0]) if x[0] in ORDRE else 99)
                yield s, racine + ext, [f for _, f in lst]

def empiler(fichiers, sortie):
    ims = [Image.open(f).convert("L") for f in fichiers]
    w = min(2200, max(i.width for i in ims))
    ims = [i.resize((w, round(i.height * w / i.width))) if i.width != w else i for i in ims]
    bande = 24
    h = sum(i.height for i in ims) + bande * (len(ims) - 1)
    out = Image.new("L", (w, h), 200)
    y = 0
    for i in ims:
        out.paste(i, (0, y)); y += i.height + bande
    if sortie.endswith(".png"):
        out.save(sortie, optimize=True)
    else:
        out.save(sortie, quality=85, optimize=True)

if __name__ == "__main__":
    faire = "--faire" in sys.argv
    d = json.load(open("arbre.json", encoding="utf-8"))
    gs = list(groupes(d)); gain = 0
    # Jamais par-dessus une image déjà là, ni deux actes vers le même nom : on s'arrête avant d'écrire quoi que ce soit.
    cibles = [c for _, c, _ in gs]
    pris = sorted({c for c in cibles if os.path.exists(c) or cibles.count(c) > 1})
    if pris:
        print("Nom déjà pris, à renommer d'abord :", *pris, sep="\n- ")
        if faire:
            sys.exit(1)
    for s, cible, fs in gs:
        gain += len(fs) - 1
        print(s["id"], "→", cible, "←", [os.path.basename(f) for f in fs])
        if faire:
            empiler(fs, cible)
            i = s["fichiers"].index(fs[0])
            s["fichiers"] = [f for f in s["fichiers"] if f not in fs]
            s["fichiers"].insert(i, cible)
    print(len(gs), "actes,", gain, "fichiers en moins")
    if faire:
        ecrire("arbre.json", json.dumps(d, ensure_ascii=False, indent=1))
