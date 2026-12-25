#!/usr/bin/env python3
"""Trie les pistes de arbre.json pour savoir par lesquelles commencer.

Usage : python3 outils/trier_pistes.py [--role pere,mere] [--max 25]

Cinq groupes, d'après la grille de chaque piste :
  1. Prêtes : la grille est à 5 sur 5 et la certitude à 95 % ou plus. Une piste
     père ou mère peut être promue par la règle des deux actes (outils/promouvoir.py)
     après avoir relu les deux actes.
  2. Un seul point manque : souvent le second acte qui confirme le lien. C'est le
     meilleur rendement : une lecture et la piste devient une personne.
  3. À creuser : plusieurs points manquent (identité incertaine, aucun acte lu...).
  4. En conflit : une contradiction est notée. À trancher avant tout le reste.
  5. Sans grille : la piste n'a pas encore été notée ; la noter (voir SKILL.md, grille).
Dans chaque groupe : pères et mères d'abord (ils font monter l'arbre), puis certitude décroissante.
Bibliothèque standard uniquement.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
import argparse
import json
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent.parent
CRITERES = ("direct", "concordance", "identite", "conflits", "coherence")
NOMS = {"direct": "acte direct", "concordance": "second acte", "identite": "identité", "conflits": "conflit", "coherence": "cohérence"}


def nom(p):
    return f"{(p.get('prenoms') or '').strip()} {(p.get('nom') or '').strip()}".strip() or "?"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--role", help="ne garder que ces rôles (pere, mere, fratrie...), séparés par des virgules")
    ap.add_argument("--max", type=int, default=25, help="nombre de pistes montrées par groupe (défaut 25)")
    a = ap.parse_args()
    d = json.loads((DOSSIER / "arbre.json").read_text(encoding="utf-8"))
    gens = {p["id"]: p for p in d["personnes"]}
    roles = set(a.role.split(",")) if a.role else None

    groupes = {1: [], 2: [], 3: [], 4: [], 5: []}
    for pr in d.get("propositions") or []:
        if roles and pr.get("role") not in roles:
            continue
        g = pr.get("grille")
        cert = pr.get("certitude") or 0
        if not g:
            groupes[5].append((pr.get("role") not in ("pere", "mere"), -cert, pr, "grille à remplir" + (f" — à faire : {pr['manque_note']}" if pr.get("manque_note") else "")))
            continue
        manque = [c for c in CRITERES if (g.get(c) or ["non"])[0] != "oui"]
        if "conflits" in manque:
            k = 4
        elif not manque and cert >= 95:
            k = 1
        elif len(manque) <= 1:
            k = 2
        else:
            k = 3
        pourquoi = "; ".join(f"{NOMS[c]} : {(g.get(c) or ['', ''])[1]}" for c in manque) or "grille complète"
        if pr.get("manque_note"):
            pourquoi += f" — à faire : {pr['manque_note']}"
        groupes[k].append((pr.get("role") not in ("pere", "mere"), -cert, pr, pourquoi))

    titres = {1: "Prêtes à promouvoir (relire les deux actes, puis outils/promouvoir.py)",
              2: "Un seul point manque : le meilleur rendement",
              3: "À creuser : plusieurs points manquent",
              4: "En conflit : à trancher d'abord",
              5: "Sans grille : à noter"}
    print("# Tri des pistes\n")
    print(" · ".join(f"{titres[k].split(' :')[0].split(' (')[0]} : {len(v)}" for k, v in groupes.items()) + "\n")
    for k in (4, 1, 2, 3, 5):
        v = sorted(groupes[k], key=lambda x: (x[0], x[1]))
        print(f"## {titres[k]} ({len(v)})\n")
        for _, _, pr, pq in v[: a.max]:
            pour = gens.get(pr.get("pour"), {})
            print(f"- {nom(pr.get('personne') or {})} [{pr['id']}], {pr.get('lien') or pr.get('role')} de {nom(pour)} · {pr.get('certitude')} % · {pq}")
        if len(v) > a.max:
            print(f"- … et {len(v) - a.max} autres (--max pour tout voir)")
        print()


if __name__ == "__main__":
    main()
