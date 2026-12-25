#!/usr/bin/env python3
"""Découpe le journal en archives mensuelles, sans réécrire les entrées.

`journal.md` ne garde que le mois en cours. Chaque mois passé va dans
`journal/AAAA-MM.md`, après le marqueur `<!-- archive-debut -->`.
Le texte des entrées est copié tel quel. Relancer le script est sans effet
tant qu'un mois entier n'est pas sorti du fichier courant.

Usage : python3 outils/archiver_journal.py          (écrit)
        python3 outils/archiver_journal.py --voir   (montre le classement, n'écrit pas)
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import datetime
import hashlib
import re
import sys
import unicodedata
from pathlib import Path

from ecrire import ecrire
from journal_lire import MARQUEUR

RACINE = Path(__file__).resolve().parent.parent
JOURNAL = RACINE / "journal.md"
DOSSIER = RACINE / "journal"
MOIS = {
    "janvier": 1, "fevrier": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6,
    "juillet": 7, "aout": 8, "septembre": 9, "octobre": 10, "novembre": 11, "decembre": 12,
}


def norm(s):
    s = unicodedata.normalize("NFD", s or "")
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower()


def mois_de(titre):
    t = norm(titre)
    candidats = []
    for m in re.finditer(r"(20\d{2})-(\d{2})-\d{2}", t):
        candidats.append((m.start(), f"{m.group(1)}-{m.group(2)}"))
    for m in re.finditer(r"\b(\d{1,2})/(\d{1,2})/(20\d{2})\b", t):
        candidats.append((m.start(), f"{m.group(3)}-{int(m.group(2)):02d}"))
    for m in re.finditer(r"\b\d{1,2}(?:er)?\s+([a-z]+)\s+(20\d{2})\b", t):
        n = MOIS.get(m.group(1))
        if n:
            candidats.append((m.start(), f"{m.group(2)}-{n:02d}"))
    for m in re.finditer(r"\b([a-z]+)\s+(20\d{2})\b", t):
        n = MOIS.get(m.group(1))
        if n:
            candidats.append((m.start(), f"{m.group(2)}-{n:02d}"))
    if not candidats:
        return None
    candidats.sort()
    return candidats[0][1]


def decouper(texte):
    parts = re.split(r"(?=^## )", texte, flags=re.M)
    return parts[0], parts[1:]


def classer(sections, courant):
    garder, archives, precedent = [], {}, None
    for sec in sections:
        titre = sec.splitlines()[0] if sec.strip() else ""
        mois = mois_de(titre) or precedent
        if mois:
            precedent = mois
        if mois and mois != courant:
            archives.setdefault(mois, []).append(sec)
        else:
            garder.append(sec)
    return garder, archives


def entete(mois, auj):
    return (
        f"# Journal {mois}\n\n"
        f"Archive mensuelle créée le {auj:%d/%m/%Y}. "
        "Les entrées qui suivent le marqueur sont copiées sans aucune modification.\n"
        "On n'ajoute rien ici : les entrées nouvelles vont à la fin de `journal.md`.\n\n"
        f"{MARQUEUR}"
    )


def ecrire_integrite(hashes):
    lignes = [
        "# Sommes des archives du journal. Une différence signifie qu'une entrée ancienne a été modifiée.",
        "# On ajoute au mois en cours, on ne réécrit pas ces fichiers.",
    ]
    for mois in sorted(hashes):
        lignes.append(f"{mois} {hashes[mois]}")
    (DOSSIER / "INTEGRITE.sha256").write_text("\n".join(lignes) + "\n", encoding="utf-8")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    voir = "--voir" in argv
    texte = JOURNAL.read_text(encoding="utf-8")
    preambule, sections = decouper(texte)
    if not sections:
        print("Aucune entrée (titre ## ) dans journal.md.")
        return 0
    courant = datetime.date.today().strftime("%Y-%m")
    garder, archives = classer(sections, courant)
    print(f"Mois en cours {courant} : {len(garder)} entrée(s) restent dans journal.md")
    for mois in sorted(archives):
        print(f"  {mois} : {len(archives[mois])} entrée(s)")
    sans = sum(1 for s in sections if mois_de(s.splitlines()[0]) is None)
    if sans:
        print(f"  {sans} titre(s) sans date propre : rattachés au mois de l'entrée précédente")
    if voir or not archives:
        return 0
    DOSSIER.mkdir(exist_ok=True)
    auj = datetime.date.today()
    hashes = {}
    if (DOSSIER / "INTEGRITE.sha256").is_file():
        for l in (DOSSIER / "INTEGRITE.sha256").read_text(encoding="utf-8").splitlines():
            if l and not l.startswith("#"):
                mois, hx = l.split()
                hashes[mois] = hx
    # Une archive changée depuis sa dernière somme n'est jamais revalidée en silence.
    touchees = []
    for mois, attendu in hashes.items():
        chemin = DOSSIER / f"{mois}.md"
        texte_a = chemin.read_text(encoding="utf-8") if chemin.is_file() else ""
        if MARQUEUR not in texte_a or hashlib.sha256(texte_a.split(MARQUEUR, 1)[1].encode()).hexdigest() != attendu:
            touchees.append(mois)
    touchees += [m for m in archives if m not in hashes and (DOSSIER / f"{m}.md").is_file()]
    if touchees:
        print("Archive(s) modifiée(s), absente(s) ou sans somme : " + ", ".join(sorted(touchees))
              + ". Rien n'est écrit. Comparer avec git (git log -p journal/), rétablir, puis relancer.")
        return 1
    for mois, secs in archives.items():
        chemin = DOSSIER / f"{mois}.md"
        corps = "".join(secs)
        if chemin.is_file() and MARQUEUR in chemin.read_text(encoding="utf-8"):
            ancien = chemin.read_text(encoding="utf-8").split(MARQUEUR, 1)[1]
            if corps in ancien or ancien == corps:
                hashes[mois] = hashlib.sha256(ancien.encode()).hexdigest()
                continue
            corps = ancien + corps
        ecrire(chemin, entete(mois, auj) + corps)
        hashes[mois] = hashlib.sha256(corps.encode()).hexdigest()
    note = (
        "\n## Comment ce journal est rangé\n\n"
        "Le mois en cours est dans ce fichier. Les mois précédents sont dans `journal/AAAA-MM.md`.\n"
        "Chaque archive reprend les entrées **telles qu'elles étaient**, après le marqueur "
        "`<!-- archive-debut -->`. On ne réécrit pas une entrée passée : on ajoute ici.\n"
        "`outils/controle_reports.py` lit ce fichier et les archives. "
        "`python3 outils/archiver_journal.py` range le mois écoulé quand le mois change.\n"
        "Pour reprendre une séance sans tout relire : `ETAT.md`, puis ce fichier.\n\n"
    )
    if "## Comment ce journal est rangé" not in texte:
        preambule = preambule.rstrip() + "\n" + note
    ecrire_integrite(hashes)
    ecrire(JOURNAL, preambule + "".join(garder))
    print("Journal rangé. Sommes dans journal/INTEGRITE.sha256.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
