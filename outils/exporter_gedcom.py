#!/usr/bin/env python3
"""Exporte arbre.json en GEDCOM 5.5.1 (UTF-8), importable dans Geneanet, MyHeritage, Filae, etc.

Usage : python3 outils/exporter_gedcom.py [--sans-vivants] [--pistes] [--seuil=N] [sortie.ged]

- Sans option : seulement les personnes de l'arbre (fiches validées ou prouvées).
- Avec --pistes : ajoute aussi les pistes (parents, frères et sœurs proposés),
  chacune marquée « PISTE (certitude N %) » dans sa note, pour pouvoir les trier
  dans MyHeritage.
- --sans-vivants : retire les personnes vivantes (marquées « vivant », ou sans décès connu
  et nées il y a moins de 100 ans). À conseiller avant d'importer l'arbre sur un site.
- --seuil=N (avec --pistes) : ne garde que les pistes d'au moins N % de certitude
  (et dont la personne ou la piste rattachée est elle-même gardée).
Chaque personne porte en note : certitude, fiabilité, raison, anecdotes et sources
(titre, cote, lien). Bibliothèque standard uniquement ; ne modifie pas arbre.json.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json
import re
import sys
from datetime import date
from pathlib import Path

VERSION_ARBRE = "2026.12-k7q2"  # version du format de l'arbre

DOSSIER = Path(__file__).resolve().parent.parent
MOIS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()


def gdate(ev):
    """{'date': '1730-07-12', 'approx': True} -> 'ABT 12 JUL 1730'."""
    if not ev or not ev.get("date"):
        return None
    m = re.match(r"^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?$", ev["date"])
    if not m:
        return None
    a, mo, j = m.groups()
    s = a
    if mo:
        s = f"{MOIS[int(mo) - 1]} {a}"
    if j:
        s = f"{int(j)} {s}"
    return ("ABT " + s) if ev.get("approx") else s


def coupe(tag, texte, niveau):
    """Ligne GEDCOM avec CONC/CONT pour les textes longs ou multilignes."""
    out = []
    for i, ligne in enumerate(str(texte).split("\n")):
        morceaux = [ligne[k:k + 200] for k in range(0, len(ligne), 200)] or [""]
        for k, m in enumerate(morceaux):
            if i == 0 and k == 0:
                out.append(f"{niveau} {tag} {m}".rstrip())
            elif k == 0:
                out.append(f"{niveau + 1} CONT {m}".rstrip())
            else:
                out.append(f"{niveau + 1} CONC {m}")
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    avec_pistes = "--pistes" in sys.argv
    seuil = next((int(a.split("=", 1)[1]) for a in sys.argv if a.startswith("--seuil=")), 0)
    d = json.loads((DOSSIER / "arbre.json").read_text(encoding="utf-8"))
    fam = DOSSIER / "famille.json"
    titre = (json.loads(fam.read_text(encoding="utf-8")) if fam.is_file() else {}).get("titre") or d.get("titre") or "Arbre de famille"
    sans_vivants = "--sans-vivants" in sys.argv
    couples_gardes = set()
    sources = {s["id"]: s for s in d.get("sources", [])}

    fiches = {}  # id -> dict(personne, meta)
    for p in d["personnes"]:
        fiches[p["id"]] = {"p": p, "piste": None}
    if avec_pistes:
        for q in d["propositions"]:
            if q["role"] in ("pere", "mere", "fratrie", "enfant") and q.get("certitude", 0) >= seuil:
                p = dict(q["personne"])
                for k in ("certitude", "pourquoi", "sources", "grille"):
                    if k in q:
                        p.setdefault(k, q[k])
                fiches[q["id"]] = {"p": p, "piste": q}

    if sans_vivants:
        limite = date.today().year - 100
        def vivant(p):
            if p.get("vivant"):
                return True
            if (p.get("deces") or {}).get("date") or (p.get("deces") or {}).get("lieu"):
                return False
            n = ((p.get("naissance") or {}).get("date") or "")[:4]
            return not n.isdigit() or int(n) > limite
        retires = [i for i, f in fiches.items() if vivant(f["p"])]
        # Les parents d'un vivant retiré restent un couple dans l'export, même sans enfant visible.
        couples_gardes = {(fiches[i]["p"].get("pere"), fiches[i]["p"].get("mere")) for i in retires}
        for i in retires:
            del fiches[i]
        print(f"{len(retires)} personnes vivantes (ou présumées vivantes) retirées de l'export")

    # Une piste dont la personne rattachée n'est pas exportée resterait isolée : on la retire.
    change = True
    while change:
        change = False
        for i in [i for i, f in fiches.items() if f["piste"] and f["piste"]["pour"] not in fiches]:
            del fiches[i]
            change = True

    # Liens de parenté : pere/mere sur les personnes, et ceux portés par les pistes.
    parents = {i: [f["p"].get("pere"), f["p"].get("mere")] for i, f in fiches.items()}
    if avec_pistes:
        for q in d["propositions"]:
            if q["id"] not in fiches or q["pour"] not in fiches:
                continue
            if q["role"] in ("pere", "mere"):
                k = 0 if q["role"] == "pere" else 1
                if not parents[q["pour"]][k]:
                    parents[q["pour"]][k] = q["id"]
            elif q["role"] == "enfant":
                p = fiches[q["pour"]]["p"]
                k = 0 if p.get("sexe") == "M" else 1
                parents[q["id"]][k] = q["pour"]
    if avec_pistes:  # une fratrie reçoit les mêmes parents (une fois tous connus)
        for q in d["propositions"]:
            if q["role"] == "fratrie" and q["id"] in fiches and q["pour"] in fiches:
                parents[q["id"]] = list(parents.get(q["pour"], [None, None]))
    for i in parents:
        parents[i] = [x if x in fiches else None for x in parents[i]]

    # Familles : couples (parents d'enfants) + conjoints déclarés.
    familles = {}  # (mari, femme) -> {'enf': [], 'date':, 'lieu':}

    def fam(a, b):
        pa, pb = fiches.get(a, {}).get("p", {}), fiches.get(b, {}).get("p", {})
        mari, femme = (a, b)
        if pa.get("sexe") == "F" or pb.get("sexe") == "M":
            mari, femme = b, a
        return familles.setdefault((mari, femme), {"enf": [], "date": None, "lieu": None})

    for i, (pe, me) in parents.items():
        if pe or me:
            fam(pe, me)["enf"].append(i)
    for pe, me in couples_gardes:
        if pe in fiches and me in fiches:
            fam(pe, me)
    for i, f in fiches.items():
        for c in f["p"].get("conjoints") or []:
            if isinstance(c, dict) and c.get("id") in fiches:
                F = fam(i, c["id"])
                F["date"] = F["date"] or c.get("date")
                F["lieu"] = F["lieu"] or c.get("lieu")

    num = {i: f"@I{k}@" for k, i in enumerate(fiches, 1)}
    fnum = {key: f"@F{k}@" for k, key in enumerate(familles, 1)}
    L = ["0 HEAD", "1 SOUR ArbreFamille", f"2 VERS {VERSION_ARBRE}", f"2 NAME {titre}",
         "1 GEDC", "2 VERS 5.5.1", "2 FORM LINEAGE-LINKED", "1 CHAR UTF-8",
         f"1 DATE {date.today().day} {MOIS[date.today().month - 1]} {date.today().year}",
         "1 LANG French"]

    for i, f in fiches.items():
        p = f["p"]
        nom = re.sub(r"\s*\[[^\]]*\]", "", p.get("nom") or "").strip()
        prenoms = re.sub(r"\s*\[[^\]]*\]", "", p.get("prenoms") or "").strip()
        L.append(f"0 {num[i]} INDI")
        L.append(f"1 NAME {prenoms} /{nom}/")
        if prenoms:
            L.append(f"2 GIVN {prenoms}")
        if nom:
            L.append(f"2 SURN {nom}")
        if p.get("sexe") in ("M", "F"):
            L.append(f"1 SEX {p['sexe']}")
        for ev, tag in (("naissance", "BIRT"), ("deces", "DEAT")):
            e = p.get(ev) or {}
            dt = gdate(e)
            if dt or e.get("lieu") or e.get("note"):
                L.append(f"1 {tag}")
                if dt:
                    L.append(f"2 DATE {dt}")
                if e.get("lieu"):
                    L.append(f"2 PLAC {e['lieu']}")
                if e.get("note"):
                    L += coupe("NOTE", e["note"], 2)
                if ev == "deces" and e.get("cause"):
                    L.append(f"2 CAUS {e['cause']}")
        if p.get("profession"):
            L += coupe("OCCU", p["profession"], 1)
        note = []
        if f["piste"]:
            note.append(f"PISTE (certitude {f['piste'].get('certitude')} %), à valider : {f['piste'].get('lien', '')}")
        else:
            note.append(f"Certitude {p.get('certitude')} % ; fiabilité : {p.get('fiabilite')}")
        g = p.get("grille") or {}
        if g.get("niveau"):
            note.append(f"Grille de preuve : {g['niveau']}")
        if p.get("pourquoi"):
            note.append("Pourquoi : " + p["pourquoi"])
        for a in p.get("anecdotes") or []:
            note.append("Anecdote : " + a)
        if p.get("union"):
            note.append("Union : " + p["union"])
        if p.get("notes"):
            note.append("Notes : " + p["notes"])
        L += coupe("NOTE", "\n".join(note), 1)
        for s in p.get("sources") or []:
            S = sources.get(s)
            if S:
                txt = S.get("titre", s) + (" — " + S["detail"] if S.get("detail") else "") + (" — " + S["url"] if S.get("url") else "")
                L += coupe("SOUR", txt, 1)
        for key, F in familles.items():
            if i in F["enf"]:
                L.append(f"1 FAMC {fnum[key]}")
            if i in key:
                L.append(f"1 FAMS {fnum[key]}")

    for key, F in familles.items():
        L.append(f"0 {fnum[key]} FAM")
        if key[0]:
            L.append(f"1 HUSB {num[key[0]]}")
        if key[1]:
            L.append(f"1 WIFE {num[key[1]]}")
        if F["date"] or F["lieu"]:
            L.append("1 MARR")
            dt = gdate({"date": F["date"]}) if F["date"] else None
            if dt:
                L.append(f"2 DATE {dt}")
            if F["lieu"]:
                L.append(f"2 PLAC {F['lieu']}")
        for e in F["enf"]:
            L.append(f"1 CHIL {num[e]}")
    L.append("0 TRLR")

    sortie = Path(args[0]) if args else DOSSIER / "partage" / (
        ("arbre-avec-pistes" if avec_pistes else "arbre") + ("-sans-vivants" if sans_vivants else "") + ".ged")
    sortie.parent.mkdir(exist_ok=True)
    sortie.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"{sortie} : {len(fiches)} personnes, {len(familles)} familles")


if __name__ == "__main__":
    main()
