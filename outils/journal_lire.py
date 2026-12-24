#!/usr/bin/env python3
"""Lecture du journal découpé en mois.

`journal.md` contient le mois en cours. Les mois précédents sont dans
`journal/AAAA-MM.md`, après le marqueur `<!-- archive-debut -->`.
Rien ici ne réécrit le journal : les outils qui doivent le parcourir
importent `morceaux()`.
"""
from pathlib import Path

MARQUEUR = "<!-- archive-debut -->\n"


def racine_depuis(ici=None):
    return Path(ici or Path(__file__).resolve().parent.parent)


def fichiers(racine):
    """Archives AAAA-MM.md puis le journal du mois en cours."""
    dossier = Path(racine) / "journal"
    trouves = []
    if dossier.is_dir():
        trouves.extend(sorted(p for p in dossier.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9].md")))
    courant = Path(racine) / "journal.md"
    if courant.is_file():
        trouves.append(courant)
    return trouves


def _lignes_utiles(path):
    texte = path.read_text(encoding="utf-8")
    if path.name != "journal.md" and MARQUEUR in texte:
        texte = texte.split(MARQUEUR, 1)[1]
    return texte.splitlines()


def morceaux(racine):
    """[(chemin relatif, lignes)] dans l'ordre chronologique."""
    racine = Path(racine)
    return [(str(p.relative_to(racine)), _lignes_utiles(p)) for p in fichiers(racine)]


def lignes(racine):
    tout = []
    for _, ls in morceaux(racine):
        tout.extend(ls)
    return tout
