#!/usr/bin/env python3
"""Liste les variantes de lieux sans rien réécrire dans arbre.json.

Même commune écrite de plusieurs façons (Saint-Aubin (35) / Saint Aubin,
Ille-et-Vilaine) : à valider avant toute normalisation. La table
`outils/lieux_renommes.json` sert au placement sur la carte (`geocoder.py`),
pas à corriger les fiches.

Usage : python3 outils/auditer_lieux.py
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
TABLE = Path(__file__).resolve().parent / "lieux_renommes.json"


def norm(s):
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.lower().replace("'", "'").replace("’", "'")
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def racine_lieu(lieu):
    t = re.sub(r"\[[^\]]*\]|«[^»]*»", "", lieu or "")
    t = t.split(",")[0]
    t = re.sub(r"\([^)]*\)", " ", t)
    t = re.sub(r"\?", "", t)
    return re.sub(r"\s+", " ", t).strip(" .;")


def lieux(data):
    out = []
    corps = list(data["personnes"]) + [x.get("personne") or {} for x in data.get("propositions", [])]
    for x in corps:
        for ev in ("naissance", "deces"):
            lieu = (x.get(ev) or {}).get("lieu")
            if lieu:
                out.append(lieu)
        for c in x.get("conjoints") or []:
            if isinstance(c, dict) and c.get("lieu"):
                out.append(c["lieu"])
    return out


def main():
    data = json.loads((RACINE / "arbre.json").read_text(encoding="utf-8"))
    table = json.loads(TABLE.read_text(encoding="utf-8")) if TABLE.is_file() else {}
    renommes = table.get("renommes", {})
    groupes = defaultdict(list)
    for lieu in lieux(data):
        base = racine_lieu(lieu)
        if not base:
            continue
        groupes[norm(base)].append(lieu)
    variantes = []
    for cle, formes in groupes.items():
        distinctes = sorted(set(formes))
        if len(distinctes) < 2:
            continue
        variantes.append((len(distinctes), len(formes), cle, distinctes))
    variantes.sort(key=lambda x: (-x[0], -x[1], x[2]))
    print(f"{len(variantes)} lieu(x) écrit(s) de plusieurs façons. Rien n'est modifié dans arbre.json.")
    print("À valider avant d'uniformiser. La table de la carte est outils/lieux_renommes.json.")
    for _, n, cle, formes in variantes:
        print(f"\n- {cle} ({n} occurrences, {len(formes)} écritures)")
        for f in formes:
            print(f"    {f}")
    print("\n## Écritures dont la table de la carte connaît déjà un nom actuel")
    vus = 0
    for cle, formes in sorted(groupes.items()):
        if cle not in renommes:
            continue
        canon = renommes[cle]
        ecarts = sorted({f for f in formes if norm(racine_lieu(f)) != norm(canon)})
        if not ecarts:
            continue
        vus += 1
        print(f"- {cle} -> {canon}")
        for f in ecarts[:6]:
            print(f"    {f}")
    if not vus:
        print("- Aucun écart de ce type.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
