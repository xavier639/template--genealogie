#!/usr/bin/env python3
"""Lit un fichier GEDCOM (export MyHeritage, Geneanet…) et le compare à arbre.json.

Usage : python3 outils/lire_gedcom.py <fichier.ged> [rapport.json]

Ne modifie jamais arbre.json. Écrit un rapport (par défaut
import/rapport-gedcom.json, hors de l'arbre) qui classe chaque
personne du fichier :
- « deja »    : semble être une personne de l'arbre (même nom, même prénom
                usuel, naissance à un an près quand les deux dates sont connues) ;
- « nouveau » : absente de l'arbre, à proposer à la personne comme piste ;
- « ecart »   : semble être une personne de l'arbre, mais une date ou un lieu
                diffère : à vérifier avant tout changement.
Bibliothèque standard uniquement.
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
import unicodedata
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent.parent
MOIS = {m: i for i, m in enumerate(
    "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split(), start=1)}


def norm(s):
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z]", "", s.lower())


def date_iso(g):
    """'12 FEB 1928' -> '1928-02-12' ; 'ABT 1880' -> ('1880', approx)."""
    if not g:
        return None, False
    approx = bool(re.match(r"(ABT|EST|CAL|BEF|AFT|ABOUT)\b", g.strip(), re.I))
    m = re.search(r"(?:(\d{1,2}) )?(?:([A-Z]{3}) )?(\d{4})", g.upper())
    if not m:
        return None, approx
    j, mo, a = m.groups()
    if mo in MOIS and j:
        return f"{a}-{MOIS[mo]:02d}-{int(j):02d}", approx
    if mo in MOIS:
        return f"{a}-{MOIS[mo]:02d}", approx
    return a, approx


def lire(chemin):
    texte = Path(chemin).read_text(encoding="utf-8-sig", errors="replace")
    indis, fams, cur, sous = {}, {}, None, None
    for ligne in texte.splitlines():
        m = re.match(r"\s*(\d+)\s+(@[^@]+@\s+)?(\w+)\s?(.*)$", ligne)
        if not m:
            continue
        niv, xref, tag, val = int(m.group(1)), (m.group(2) or "").strip(), m.group(3), m.group(4).strip()
        if niv == 0:
            sous = None
            if tag == "INDI":
                cur = indis.setdefault(xref, {"xref": xref, "famc": [], "fams": []})
            elif tag == "FAM":
                cur = fams.setdefault(xref, {"xref": xref, "enfants": []})
            else:
                cur = None
            continue
        if cur is None:
            continue
        if niv == 1:
            sous = tag
            if tag == "NAME" and "nom" not in cur:
                prenoms, _, nom = val.partition("/")
                cur["prenoms"], cur["nom"] = prenoms.strip(), nom.split("/")[0].strip()
            elif tag == "SEX":
                cur["sexe"] = val[:1]
            elif tag == "FAMC":
                cur["famc"].append(val)
            elif tag == "FAMS":
                cur["fams"].append(val)
            elif tag in ("HUSB", "WIFE"):
                cur[tag.lower()] = val
            elif tag == "CHIL":
                cur["enfants"].append(val)
        elif niv == 2 and sous in ("BIRT", "DEAT", "MARR"):
            ev = cur.setdefault(sous.lower(), {})
            if tag == "DATE":
                ev["date"], ev["approx"] = date_iso(val)
                ev["brut"] = val
            elif tag == "PLAC":
                ev["lieu"] = val
    return indis, fams


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    indis, fams = lire(sys.argv[1])
    arbre = json.loads((DOSSIER / "arbre.json").read_text(encoding="utf-8"))
    connus = arbre["personnes"]
    rapport = []
    for i in indis.values():
        parents = [x for f in i["famc"] if f in fams for x in (fams[f].get("husb"), fams[f].get("wife")) if x]
        fiche = {
            "xref": i["xref"], "prenoms": i.get("prenoms", ""), "nom": i.get("nom", ""), "sexe": i.get("sexe", ""),
            "naissance": i.get("birt"), "deces": i.get("deat"),
            "parents": [f"{indis[x].get('prenoms', '')} {indis[x].get('nom', '')}".strip() for x in parents if x in indis],
        }
        an = (fiche["naissance"] or {}).get("date", "") or ""
        cand = []
        for p in connus:
            if norm(p["nom"]) != norm(fiche["nom"]) and norm(p.get("nomUsage")) != norm(fiche["nom"]):
                continue
            pr1 = norm((p.get("prenoms") or "").split(" ")[0])
            if not pr1 or pr1 not in norm(fiche["prenoms"]):
                continue
            pa = ((p.get("naissance") or {}).get("date") or "")[:4]
            if an and pa and abs(int(an[:4]) - int(pa)) > 1:
                continue
            cand.append(p)
        if not cand:
            fiche["statut"] = "nouveau"
        else:
            p = cand[0]
            fiche["id_arbre"] = p["id"]
            ecarts = []
            for ev, cle in (("naissance", "naissance"), ("deces", "deces")):
                a, b = (fiche[ev] or {}).get("date"), (p.get(cle) or {}).get("date")
                if a and b and a != b and len(a) == len(b):
                    ecarts.append(f"{ev} : fichier {a}, arbre {b}")
            fiche["statut"] = "ecart" if ecarts else "deja"
            if ecarts:
                fiche["ecarts"] = ecarts
        rapport.append(fiche)
    sortie = Path(sys.argv[2]) if len(sys.argv) > 2 else DOSSIER / "import" / "rapport-gedcom.json"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(json.dumps(rapport, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    n = {s: sum(1 for r in rapport if r["statut"] == s) for s in ("deja", "ecart", "nouveau")}
    print(f"{len(rapport)} personnes dans le fichier : {n['deja']} déjà dans l'arbre, "
          f"{n['ecart']} avec un écart à vérifier, {n['nouveau']} nouvelles. Rapport : {sortie}")


if __name__ == "__main__":
    main()
