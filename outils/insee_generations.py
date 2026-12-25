#!/usr/bin/env python3
"""Passe les ancêtres proches au fichier Insee des décès : la personne, puis ses frères et sœurs possibles.

Usage : python3 outils/insee_generations.py [--sosa-max=64]

Part de la personne de départ (« racine » de arbre.json), remonte les ancêtres par numéro
Sosa (1 = la personne, 2 = son père, 3 = sa mère…) jusqu'à --sosa-max (64 par défaut :
six générations) et affiche, pour chacun né après 1860, les fiches Insee du même nom,
même prénom, né à un an près (SOI) et les naissances du même nom dans la même commune
à 18 ans près (FRAT?). Ne modifie rien. Une ligne Insee est un index, pas une preuve.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from insee_installer import chemin_parquet  # noqa: E402

DOSSIER = Path(__file__).resolve().parent.parent


def norm(s):
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().upper()
    return " ".join("".join(c if c.isalpha() or c.isdigit() else " " for c in s).split())


def an(e):
    t = (e or {}).get("date") or ""
    return int(t[:4]) if t[:4].isdigit() else None


def main():
    sosa_max = next((int(a.split("=", 1)[1]) for a in sys.argv if a.startswith("--sosa-max=")), 64)
    d = json.loads((DOSSIER / "arbre.json").read_text(encoding="utf-8"))
    P = {p["id"]: p for p in d.get("personnes", [])}
    if d.get("racine") not in P:
        sys.exit("Pas encore de personne de départ dans l'arbre.")
    pq = chemin_parquet()
    import duckdb
    so, file = {}, [(d["racine"], 1)]
    while file:
        i, n = file.pop(0)
        p = P.get(i)
        if not p or i in so:
            continue
        so[i] = n
        if p.get("pere"):
            file.append((p["pere"], 2 * n))
        if p.get("mere"):
            file.append((p["mere"], 2 * n + 1))
    c = duckdb.connect()
    c.execute(f"create view D as select * from '{pq.as_posix()}'")
    for i, n in sorted(so.items(), key=lambda x: x[1]):
        if n >= sosa_max:
            continue
        p = P[i]
        na = an(p.get("naissance"))
        if na and na < 1860:
            continue
        nom = norm(p.get("nom"))
        pr = norm(p.get("prenoms")).split(" ")[0] if p.get("prenoms") else ""
        lieu = norm((p.get("naissance") or {}).get("lieu") or "").split(" ")[0]
        print(f"\n### {n} {p.get('prenoms')} {p.get('nom')} | naissance {p.get('naissance')} | décès {p.get('deces')} | vivant={p.get('vivant')}")
        if not p.get("vivant") and pr:
            q = ("select nom, prenoms, sexe, date_naissance, commune_naissance, date_deces, code_insee_deces, numero_acte_deces "
                 "from D where nom = ? and split_part(prenoms, ',', 1) = ?")
            args = [nom, pr]
            if na:
                q += " and cast(substr(date_naissance,1,4) as int) between ? and ?"
                args += [na - 1, na + 1]
            for r in c.execute(q + " limit 8", args).fetchall():
                print("   SOI", r)
        if na and na >= 1875 and lieu:
            q = """select nom, prenoms, sexe, date_naissance, commune_naissance, date_deces, code_insee_deces from D
                   where nom = ? and commune_naissance like ? and cast(substr(date_naissance,1,4) as int) between ? and ?
                   and not (split_part(prenoms, ',', 1) = ? and cast(substr(date_naissance,1,4) as int) between ? and ?)
                   order by date_naissance limit 15"""
            for r in c.execute(q, [nom, lieu + "%", na - 18, na + 18, pr, na - 1, na + 1]).fetchall():
                print("   FRAT?", r)


if __name__ == "__main__":
    main()
