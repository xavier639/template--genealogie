#!/usr/bin/env python3
"""Registre des demandes d'actes (mairies, archives, diocèses…).

Chaque démarche d'arbre.json porte un champ `etat` (liste ci-dessous) et
`etat_verifie_le` (JJ/MM/AAAA : dernière vérification dans la boîte et le journal).
Ne jamais annoncer l'état d'une demande sans lancer ce script : il lit l'état
structuré, pas un résumé.

Usage : python3 outils/demarches.py            (demandes ouvertes)
        python3 outils/demarches.py --toutes   (y compris closes)
"""
import json, sys, datetime, pathlib

ETATS = {
    "a_faire": "À faire",
    "brouillon": "Brouillon prêt, accord de l'utilisateur attendu",
    "envoye": "Envoyé, réponse attendue",
    "attente_courrier": "Réponse reçue, acte attendu par la poste",
    "attente_xavier": "Action de l'utilisateur attendue",
    "close": "Close",
    "sans_objet": "Sans objet",
}
OUVERTS = ["attente_xavier", "brouillon", "a_faire", "attente_courrier", "envoye"]
RELANCE_JOURS = 30  # un mois au moins avant toute relance, surtout pour une première demande

def jour(s):
    try: return datetime.datetime.strptime(s, "%d/%m/%Y").date()
    except (TypeError, ValueError): return None

A = json.load(open(pathlib.Path(__file__).resolve().parent.parent / "arbre.json"))
toutes = "--toutes" in sys.argv
auj = datetime.date.today()
erreurs = [d["id"] for d in A["demarches"] if d.get("etat") not in ETATS]
for e in (ETATS if toutes else OUVERTS):
    lot = [d for d in A["demarches"] if d.get("etat") == e]
    if not lot: continue
    print(f"\n## {ETATS[e]} ({len(lot)})")
    for d in lot:
        envoi = jour(d.get("envoye_le"))
        age = f", envoyé il y a {(auj - envoi).days} j" if envoi else ""
        relance = " ⚠ à relancer" if e == "envoye" and envoi and (auj - envoi).days >= RELANCE_JOURS and not d.get("relance_pas_avant") else ""
        if d.get("relance_pas_avant"): relance = f" (relance : pas avant {d['relance_pas_avant']})"
        print(f"- {d['titre']}{age}{relance} — vérifié le {d.get('etat_verifie_le', '?')}")
        if d.get("prochaine_action"): print(f"    → {d['prochaine_action']}")
if erreurs:
    print("\n❌ Démarches sans `etat` valide :", ", ".join(erreurs)); sys.exit(1)
