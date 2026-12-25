#!/usr/bin/env python3
"""Registre des demandes d'actes (mairies, archives, diocèses…).

Chaque démarche d'arbre.json porte un champ `etat` (liste ci-dessous) et
`etat_verifie_le` (JJ/MM/AAAA ou AAAA-MM-JJ : dernière vérification dans la boîte
et le journal). Les deux écritures sont acceptées pour `envoye_le` aussi : sinon une
démarche datée AAAA-MM-JJ ne serait jamais signalée à relancer.

Ne jamais annoncer l'état d'une demande sans lancer ce script : il lit l'état
structuré, pas un résumé. Il n'envoie rien.

Usage : python3 outils/demarches.py            (demandes ouvertes)
        python3 outils/demarches.py --toutes   (y compris closes)
        python3 outils/demarches.py --relances (relances et brouillons à préparer)
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import datetime
import json
import sys
import pathlib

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
RACINE = pathlib.Path(__file__).resolve().parent.parent


def jour(s):
    """Date JJ/MM/AAAA ou AAAA-MM-JJ. Un texte libre (« après les vacances ») donne None."""
    if not isinstance(s, str):
        return None
    s = s.strip()
    for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
        try:
            return datetime.datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None


def charger(chemin=None):
    return json.loads((chemin or (RACINE / "arbre.json")).read_text(encoding="utf-8"))


def age_envoi(demarche, auj):
    envoi = jour(demarche.get("envoye_le"))
    if not envoi:
        return None, None
    return envoi, (auj - envoi).days


def a_relancer(demarche, auj):
    if demarche.get("etat") != "envoye":
        return False
    if demarche.get("relance_pas_avant"):
        pas_avant = jour(demarche["relance_pas_avant"])
        if pas_avant is None or auj < pas_avant:  # un texte libre suspend la relance
            return False
    _, age = age_envoi(demarche, auj)
    return age is not None and age >= RELANCE_JOURS


def formater(demarches, auj, toutes=False):
    lignes = []
    erreurs = [d["id"] for d in demarches if d.get("etat") not in ETATS]
    for e in (ETATS if toutes else OUVERTS):
        lot = [d for d in demarches if d.get("etat") == e]
        if not lot:
            continue
        lignes.append(f"\n## {ETATS[e]} ({len(lot)})")
        for d in lot:
            envoi, age = age_envoi(d, auj)
            age_txt = f", envoyé il y a {age} j" if age is not None else ""
            relance = " ⚠ à relancer" if a_relancer(d, auj) else ""
            if d.get("relance_pas_avant"):
                relance = f" (relance : pas avant {d['relance_pas_avant']})"
            lignes.append(f"- {d['titre']}{age_txt}{relance} — vérifié le {d.get('etat_verifie_le', '?')}")
            if d.get("prochaine_action"):
                lignes.append(f"    → {d['prochaine_action']}")
    return lignes, erreurs


def preparer_relances(demarches, auj):
    """Liste à relire avant un envoi. Ce script n'envoie jamais rien."""
    lignes = [
        "Liste préparée pour toi. Rien n'est envoyé.",
        "Relis chaque texte, puis donne ton accord avant que quiconque l'envoie.",
        "",
    ]
    relances = [d for d in demarches if a_relancer(d, auj)]
    brouillons = [d for d in demarches if d.get("etat") == "brouillon"]
    a_faire = [d for d in demarches if d.get("etat") == "a_faire"]
    lignes.append(f"## Relances à préparer ({len(relances)}, {RELANCE_JOURS} jours ou plus, pas envoyées)")
    if not relances:
        lignes.append("- Aucune.")
    for d in relances:
        _, age = age_envoi(d, auj)
        lignes.append(f"- {d['titre']} — envoyé le {d.get('envoye_le')} (il y a {age} j)")
        if d.get("prochaine_action"):
            lignes.append(f"    → {d['prochaine_action']}")
    lignes.append("")
    lignes.append(f"## Brouillons en attente d'accord ({len(brouillons)})")
    if not brouillons:
        lignes.append("- Aucun.")
    for d in brouillons:
        lignes.append(f"- {d['titre']} — vérifié le {d.get('etat_verifie_le', '?')}")
        if d.get("prochaine_action"):
            lignes.append(f"    → {d['prochaine_action']}")
    lignes.append("")
    lignes.append(f"## Encore à faire ({len(a_faire)})")
    if not a_faire:
        lignes.append("- Rien.")
    for d in a_faire:
        lignes.append(f"- {d['titre']}")
        if d.get("prochaine_action"):
            lignes.append(f"    → {d['prochaine_action']}")
    return lignes


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    data = charger()
    demarches = data.get("demarches") or []
    auj = datetime.date.today()
    if "--relances" in argv:
        print("\n".join(preparer_relances(demarches, auj)))
        return 0
    texte, erreurs = formater(demarches, auj, toutes="--toutes" in argv)
    print("\n".join(texte).strip())
    if erreurs:
        print("\nDémarches sans `etat` valide :", ", ".join(erreurs))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
