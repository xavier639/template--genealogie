#!/usr/bin/env python3
"""Contrôle : chaque info « d'après <site>, acte non lu/non trouvé » du journal
est-elle reportée dans arbre.json ?  Usage : python3 outils/controle_reports.py 09/12/2026 [10/12/2026 ...]
Heuristique : pour chaque ligne du journal qui contient la date de séance et « non lu » ou
« non trouvé », chaque date JJ/MM/AAAA citée après « D'après » doit figurer dans arbre.json
(sous la même forme). Les manques sont listés ; 0 manque = contrôle OK."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
arbre = json.dumps(json.load(open(R / 'arbre.json')), ensure_ascii=False)
lignes = open(R / 'journal.md').read().splitlines()
D = re.compile(r'\b\d{1,2}/\d{1,2}/\d{4}\b')
manques = 0
for jour in sys.argv[1:] or ['']:
    for n, l in enumerate(lignes, 1):
        if jour not in l or not re.search(r'non (lu|trouvé)', l):
            continue
        i = l.find("D'après")
        if i < 0:
            continue
        for d in D.findall(l[i:]):
            if d != jour and d not in arbre:
                manques += 1
                print(f"ligne {n} : {d} absent d'arbre.json — {l[:90]}")
print('OK : tout est reporté' if not manques else f'{manques} date(s) à reporter')
