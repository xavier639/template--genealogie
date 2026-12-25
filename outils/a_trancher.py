"""Rassemble dans A-TRANCHER.md tout ce qui attend une décision.

Parties refaites à chaque lancement (depuis les fichiers de travail) :
  - les correspondances MyHeritage classées DOUTE ;
  - les questions ouvertes d'arbre.json, par destinataire ;
  - les pistes notées dans recherches/a-verifier-ils-ont-plus.md.
La partie « Décisions en attente » est écrite à la main : elle est
gardée telle quelle d'un lancement à l'autre (entre les deux balises).
Lancé par construire.py ; peut aussi être lancé seul.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
import json
import re
from datetime import date
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent.parent
SORTIE = DOSSIER / "A-TRANCHER.md"
MH = DOSSIER / "recherches" / "myheritage-a-confirmer.md"
AV = DOSSIER / "recherches" / "a-verifier-ils-ont-plus.md"
DEBUT, FIN = "<!-- debut-manuel -->", "<!-- fin-manuel -->"

MANUEL_DEFAUT = """\
- (Rien pour l'instant. Ajouter ici, à la main, toute décision qui ne rentre dans aucune liste ci-dessous.)
"""


def partie_manuelle():
    if SORTIE.exists():
        t = SORTIE.read_text(encoding="utf-8")
        if DEBUT in t and FIN in t:
            return t.split(DEBUT, 1)[1].split(FIN, 1)[0].strip("\n") + "\n"
    return MANUEL_DEFAUT


def doutes_myheritage():
    if not MH.exists():
        return []
    lignes, titre = [], ""
    for l in MH.read_text(encoding="utf-8").splitlines():
        if l.startswith("## "):
            titre = l[3:].split(" — ")[0].strip()
        elif l.startswith("|") and "| DOUTE" in l and ": FAIT" not in titre:
            cases = [c.strip() for c in l.strip("|").split("|")]
            # Tableau par personne : n° | source | résumé | reco | raison ;
            # tableau de série : personne | source | résumé | reco | raison.
            qui = titre if cases[0][:1].isdigit() else cases[0]
            lignes.append(f"- **{qui}** : {cases[2]} → {cases[3]}. {cases[4] if len(cases) > 4 else ''}".rstrip())
    return lignes


def questions_ouvertes():
    d = json.loads((DOSSIER / "arbre.json").read_text(encoding="utf-8"))
    par_qui = {}
    for q in d.get("questions", []):
        if q.get("statut") == "ouverte":
            qui = (q.get("a_qui") or "?").strip()
            texte = re.sub(r"\s+", " ", q.get("question", ""))
            if len(texte) > 220:
                texte = texte[:217].rsplit(" ", 1)[0] + "…"
            par_qui.setdefault(qui, []).append(f"- {texte} (`{q['id']}`)")
    return par_qui


def pistes():
    if not AV.exists():
        return []
    return [l.strip() for l in AV.read_text(encoding="utf-8").splitlines()
            if l.startswith("- [ ]") and "piste" in l.lower()]


def main():
    doutes, qs, ps = doutes_myheritage(), questions_ouvertes(), pistes()
    nq = sum(len(v) for v in qs.values())
    out = [
        "# À trancher",
        "",
        f"Mis à jour le {date.today().strftime('%d/%m/%Y')} par `outils/a_trancher.py` (lancé par `construire.py`).",
        f"En bref : {len(doutes)} doutes MyHeritage, {nq} questions ouvertes, {len(ps)} pistes notées.",
        "",
        "## 1. Décisions en attente (écrites à la main, gardées d'une fois sur l'autre)",
        "",
        DEBUT,
        partie_manuelle().rstrip("\n"),
        FIN,
        "",
        "## 2. MyHeritage : correspondances classées DOUTE (à vous de trancher)",
        "",
        "Détail et liens : `recherches/myheritage-a-confirmer.md`.",
        "",
        *(doutes or ["- Aucune."]),
        "",
        "## 3. Questions ouvertes de l'arbre, par destinataire",
        "",
        "Elles sont aussi sur le site (onglet des questions). Source : `arbre.json`, clé `questions`.",
        "",
    ]
    for qui in sorted(qs, key=lambda k: (-len(qs[k]), k)):
        out += [f"### {qui} ({len(qs[qui])})", "", *qs[qui], ""]
    out += [
        "## 4. Pistes notées (un seul acte, fratrie, rencontres en passant)",
        "",
        "Elles ne vont dans l'arbre qu'après deux actes lus. Source : `recherches/a-verifier-ils-ont-plus.md`.",
        "",
        *(ps or ["- Aucune."]),
        "",
    ]
    SORTIE.write_text("\n".join(out), encoding="utf-8")
    return len(doutes), nq, len(ps)


if __name__ == "__main__":
    print("A-TRANCHER.md : %d doutes, %d questions, %d pistes" % main())
