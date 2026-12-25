#!/usr/bin/env python3
"""Extrait une fiche, une lignée ou une branche depuis arbre.json, sans charger
le fichier entier dans la conversation.

Usage :
  python3 outils/extraire.py fiche ID
  python3 outils/extraire.py lignee ID [--generations N]
  python3 outils/extraire.py branche NOM
  python3 outils/extraire.py sosa N

Sortie : JSON compact sur la sortie standard (identité, dates, fiabilité,
certitude, liens, titres des sources). `--complet` ajoute les notes, la grille
et le texte des sources. Les transcriptions restent de côté sauf `--complet`.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
import argparse
import json
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent


def charger():
    return json.loads((RACINE / "arbre.json").read_text(encoding="utf-8"))


def index(data):
    personnes = data["personnes"] if isinstance(data["personnes"], list) else list(data["personnes"].values())
    return {p["id"]: p for p in personnes}, {s["id"]: s for s in data.get("sources", [])}


def resume_personne(p, sources, complet=False):
    bloc = {
        "id": p.get("id"),
        "prenoms": p.get("prenoms"),
        "nom": p.get("nom"),
        "sexe": p.get("sexe"),
        "branche": p.get("branche"),
        "fiabilite": p.get("fiabilite"),
        "certitude": p.get("certitude"),
        "naissance": p.get("naissance"),
        "deces": p.get("deces"),
        "pere": p.get("pere"),
        "mere": p.get("mere"),
        "conjoints": p.get("conjoints"),
        "vivant": p.get("vivant"),
        "sources": [],
    }
    for sid in p.get("sources") or []:
        s = sources.get(sid) or {}
        entree = {"id": sid, "titre": s.get("titre"), "fichiers": s.get("fichiers") or []}
        if complet:
            entree["detail"] = s.get("detail")
            entree["transcription"] = s.get("transcription")
        bloc["sources"].append(entree)
    if complet:
        bloc["pourquoi"] = p.get("pourquoi")
        bloc["notes"] = p.get("notes")
        bloc["grille"] = p.get("grille")
        bloc["anecdotes"] = p.get("anecdotes")
    else:
        g = p.get("grille") if isinstance(p.get("grille"), dict) else None
        if g:
            bloc["grille_niveau"] = g.get("niveau")
    return bloc


def ancetres(p, by_id, generations):
    vus = []
    file = [(p, 0)]
    deja = set()
    while file:
        cur, gen = file.pop(0)
        if cur["id"] in deja:
            continue
        deja.add(cur["id"])
        vus.append((cur, gen))
        if gen >= generations:
            continue
        for role in ("pere", "mere"):
            pid = cur.get(role)
            if pid and pid in by_id:
                file.append((by_id[pid], gen + 1))
    return vus


def personne_sosa(n, data, by_id):
    depart = data.get("depart") or data.get("racine")
    if depart not in by_id:
        return None, None
    chaine = []
    x = n
    while x > 1:
        chaine.append(x)
        x //= 2
    chaine.reverse()
    cur = by_id[depart]
    for s in chaine:
        role = "pere" if s % 2 == 0 else "mere"
        pid = cur.get(role)
        if not pid or pid not in by_id:
            return None, depart
        cur = by_id[pid]
    return cur, depart


def main(argv=None):
    ap = argparse.ArgumentParser(description="Extraire une partie d'arbre.json")
    ap.add_argument("commande", choices=("fiche", "lignee", "branche", "sosa"))
    ap.add_argument("cible")
    ap.add_argument("--generations", type=int, default=4)
    ap.add_argument("--complet", action="store_true")
    args = ap.parse_args(argv)
    data = charger()
    by_id, sources = index(data)
    if args.commande == "fiche":
        p = by_id.get(args.cible)
        if not p:
            print(f"Fiche introuvable : {args.cible}", file=sys.stderr)
            return 1
        bloc = resume_personne(p, sources, args.complet)
    elif args.commande == "lignee":
        p = by_id.get(args.cible)
        if not p:
            print(f"Fiche introuvable : {args.cible}", file=sys.stderr)
            return 1
        bloc = {
            "de": args.cible,
            "generations": args.generations,
            "personnes": [resume_personne(q, sources, args.complet) | {"generation": g}
                          for q, g in ancetres(p, by_id, args.generations)],
        }
    elif args.commande == "branche":
        lot = [p for p in by_id.values() if p.get("branche") == args.cible]
        if not lot:
            print(f"Aucune fiche de branche « {args.cible} ». "
                  "Valeurs : paternelle, maternelle, conjoint, alliance.", file=sys.stderr)
            return 1
        bloc = {
            "branche": args.cible,
            "nombre": len(lot),
            "personnes": [resume_personne(p, sources, args.complet) for p in sorted(lot, key=lambda x: x["id"])],
        }
    else:
        try:
            n = int(args.cible)
        except ValueError:
            print("Le sosa est un nombre.", file=sys.stderr)
            return 1
        p, depart = personne_sosa(n, data, by_id)
        if not p:
            print(f"Sosa {n} introuvable à partir de {depart}.", file=sys.stderr)
            return 1
        bloc = {"sosa": n, "depart": depart, "personne": resume_personne(p, sources, args.complet)}
    json.dump(bloc, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
