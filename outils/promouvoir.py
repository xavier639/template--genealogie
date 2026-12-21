"""promouvoir.py <piste> <regle> [direct] [concordance] : transforme une piste père, mère, frère, sœur ou enfant en personne prouvée (règle des deux actes).

Rôles : pere/mere (devient parent de « pour ») ; fratrie (reçoit le père et la mère de « pour », qui doivent être des fiches) ; enfant (« pour » devient son père ou sa mère selon son sexe).

À lancer depuis le dossier de l'arbre. Seulement quand la règle de validation est remplie (voir le skill).
"""
import sys as _sys
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json, os, sys, datetime
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = datetime.date.today()
pid, regle = sys.argv[1], sys.argv[2]
direct = sys.argv[3] if len(sys.argv) > 3 else "Acte original lu qui énonce le lien"
conc = sys.argv[4] if len(sys.argv) > 4 else "Second acte original lu qui énonce le lien"
a = json.load(open('arbre.json'))
L = a['personnes']; isd = isinstance(L, dict); P = {q['id']: q for q in (L.values() if isd else L)}
x = next(y for y in a['propositions'] if y['id'] == pid)
role = x['role']
if role not in ('pere', 'mere', 'fratrie', 'enfant'):
    sys.exit(f"Rôle non promouvable : {role}")
enfant = P[x['pour']]
if role == 'fratrie' and not (enfant.get('pere') in P and enfant.get('mere') in P):
    sys.exit(f"Refus : {enfant['id']} n'a pas ses deux parents en fiches ; un frère ou une sœur ne se rattache qu'à des parents prouvés.")
if role == 'enfant' and enfant.get('sexe') not in ('M', 'F'):
    sys.exit(f"Refus : sexe de {enfant['id']} inconnu.")
a['propositions'].remove(x)
p = dict(x['personne'])
p.update({"id": pid, "branche": enfant.get("branche"), "fiabilite": "prouve", "certitude": 100, "valide_claude": True,
          "pourquoi": x.get('pourquoi', ''),
          "validation_auto": {"date": D.isoformat(), "regle": regle},
          "sources": x.get('sources', []),
          "grille": {"direct": ["oui", direct], "concordance": ["oui", conc],
                     "identite": ["oui", "Noms lus sans doute"], "conflits": ["oui", "Aucune contradiction"],
                     "coherence": ["oui", "Dates compatibles"], "niveau": "prouve"}})
p['notes'] = (p.get('notes', '') + f" Validé(e) par la règle le {D:%d/%m/%Y} ; la personne peut l'annuler.").strip()
if isd: L[pid] = p
else: L.append(p)
if role == 'fratrie':
    p['pere'], p['mere'] = enfant['pere'], enfant['mere']
elif role == 'enfant':
    p['pere' if enfant['sexe'] == 'M' else 'mere'] = enfant['id']
else:
    enfant[role] = pid
# relier au conjoint s'il est déjà personne
autre = enfant.get('mere' if role == 'pere' else 'pere') if role in ('pere', 'mere') else None
if autre and (autre in P or autre == pid):
    o = P.get(autre)
    if o:
        p.setdefault('conjoints', [])
        if not any(c.get('id') == autre for c in p['conjoints']): p['conjoints'].append({"id": autre})
        o.setdefault('conjoints', [])
        if not any(c.get('id') == pid for c in (o['conjoints'] or [])): o['conjoints'] = (o['conjoints'] or []) + [{"id": pid}]
json.dump(a, open('arbre.json', 'w'), ensure_ascii=False, indent=1)
print('promu', pid, '->', enfant['id'])
