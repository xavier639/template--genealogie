#!/usr/bin/env python3
"""Écrit ETAT.md, le résumé court pour reprendre une séance sans relire le journal.

Lancé par construire.py. On peut aussi le lancer seul :
  python3 outils/etat.py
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
from pathlib import Path

from controles import LIBELLES, collecter
from demarches import OUVERTS, ETATS, a_relancer, age_envoi, charger, preparer_relances
from journal_lire import morceaux

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "ETAT.md"


def _titres(lignes, limite=8):
    titres = [l.strip() for l in lignes if l.startswith(("## ", "### ")) and "Comment ce journal est rangé" not in l]
    return titres[-limite:]


def _manuel():
    chemin = RACINE / "A-TRANCHER.md"
    if not chemin.is_file():
        return ["(A-TRANCHER.md absent : lance python3 outils/construire.py)"]
    texte = chemin.read_text(encoding="utf-8")
    if "<!-- debut-manuel -->" not in texte:
        return ["(partie manuelle introuvable)"]
    bloc = texte.split("<!-- debut-manuel -->", 1)[1].split("<!-- fin-manuel -->", 1)[0].strip()
    lignes = []
    for l in bloc.splitlines():
        l = l.strip()
        if not l:
            continue
        if len(l) > 280:
            l = l[:277].rsplit(" ", 1)[0] + "…"
        lignes.append(l)
    return lignes or ["(rien)"]


def main():
    auj = datetime.date.today()
    data = charger()
    rapport = collecter(data, RACINE)
    dem = data.get("demarches") or []
    ouvertes = [d for d in dem if d.get("etat") in OUVERTS]
    journal = []
    for nom, lignes in morceaux(RACINE):
        if nom == "journal.md":
            journal = lignes
    out = [
        "# État de l'arbre",
        "",
        f"Généré le {auj:%d/%m/%Y} par `outils/etat.py` (lancé par `construire.py`).",
        "Fichier court pour reprendre une séance. Le détail du mois en cours est dans `journal.md` ;",
        "les mois précédents sont dans `journal/AAAA-MM.md` (on ne les réécrit pas).",
        "La méthode complète est dans `.claude/skills/genealogie/SKILL.md` et `CLAUDE.md`.",
        "",
        "## Derniers travaux",
        "",
    ]
    titres = _titres(journal)
    out.extend(f"- {t}" if t.startswith("-") else f"- {t.lstrip('#').strip()}" for t in titres)
    if not titres:
        out.append("- (aucune entrée dans le journal du mois en cours)")
    out += ["", "## Décisions en attente et branches en pause", "",
            "Texte complet, tenu à la main, dans `A-TRANCHER.md`.", ""]
    out.extend(f"- {l.lstrip('-').strip()}" if l.startswith("-") else f"- {l}" for l in _manuel())
    out += ["", "## Démarches ouvertes", ""]
    if not ouvertes:
        out.append("- Aucune.")
    for d in ouvertes:
        _, age = age_envoi(d, auj)
        age_txt = f", envoyé il y a {age} j" if age is not None else ""
        marque = " ; à relancer" if a_relancer(d, auj) else ""
        out.append(f"- {ETATS.get(d.get('etat'), d.get('etat'))}{age_txt}{marque} : {d.get('titre')}")
    out += ["", "## Contrôles des preuves (à relire, pas à corriger d'office)", ""]
    ecarts = [f"- {len(rapport[k])} {LIBELLES[k]}" for k in LIBELLES if rapport[k]]
    out.extend(ecarts or ["- Rien à signaler."])
    out += [
        "",
        "Liste détaillée : `python3 outils/controles.py`.",
        "",
        "## Pour aller vite",
        "",
        "- Une fiche, une lignée ou un numéro Sosa sans ouvrir tout `arbre.json` : "
        "`python3 outils/extraire.py fiche ID` (ou `lignee`, `branche`, `sosa`).",
        "- Lieux écrits de plusieurs façons : `python3 outils/auditer_lieux.py`.",
        "- Histoires à raconter : `python3 outils/histoires_potentiel.py`.",
        "",
    ]
    # garder un aperçu des relances sous la main, court
    prep = preparer_relances(dem, auj)
    if any(a_relancer(d, auj) for d in dem) or any(d.get("etat") == "brouillon" for d in dem):
        out += ["## Relances et brouillons", ""]
        out.extend(prep)
        out.append("")
    SORTIE.write_text("\n".join(out), encoding="utf-8")
    print(f"ETAT.md écrit ({SORTIE.name}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
