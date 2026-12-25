#!/usr/bin/env python3
"""Rapproche l'arbre du fichier Insee des personnes décédées (1970 à aujourd'hui).

Usage : python3 outils/rapprocher_insee.py [chemin/deces.parquet]

Le fichier vient de data.gouv.fr (« Agrégation des fichiers des personnes
décédées », format Parquet, environ 650 Mo). S'il manque, outils/insee_installer.py
le télécharge (hors du dossier de l'arbre et hors de tout Drive) et installe duckdb.

Ne modifie jamais arbre.json. Écrit import/insee-rapport.md :
pour chaque personne ou piste qui a pu mourir après 1970 (et n'est pas
marquée vivante), les fiches Insee du même nom, du même premier prénom et
née à un an près, classées par ressemblance. Une ligne Insee n'est qu'un
index : elle donne le numéro d'acte et la commune de décès, l'acte reste à lire
ou à commander avant d'en faire une preuve.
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

DOSSIER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from insee_installer import chemin_parquet  # noqa: E402


def norm(s):
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().lower()
    return " ".join("".join(c if c.isalpha() else " " for c in s).split())


def annee(ev):
    t = (ev or {}).get("date") or ""
    return int(t[:4]) if t[:4].isdigit() else None


def candidats(d):
    """Personnes et pistes à chercher : nées après 1870 (ou décès connu après 1970), non vivantes."""
    out = []
    for p in d["personnes"]:
        out.append((p["id"], p, False))
    for x in d.get("propositions", []):
        out.append((x["id"], x.get("personne") or {}, True))
    garde = []
    for i, p, piste in out:
        if p.get("vivant") or not p.get("nom") or not p.get("prenoms"):
            continue
        n, m = annee(p.get("naissance")), annee(p.get("deces"))
        if m is not None and m < 1970:
            continue
        if n is None and m is None:
            continue
        if n is not None and n < 1870:
            continue
        noms = {norm(p["nom"]), norm(p.get("nomNaissance") or "")} - {""}
        garde.append({"id": i, "piste": piste, "noms": sorted(noms), "prenom": norm(p["prenoms"]).split(" ")[0],
                      "sexe": p.get("sexe") or "", "an": n, "date_n": (p.get("naissance") or {}).get("date") or "",
                      "lieu_n": norm((p.get("naissance") or {}).get("lieu") or ""),
                      "date_m": (p.get("deces") or {}).get("date") or "", "nom_aff": f"{p.get('prenoms')} {p.get('nom')}"})
    return garde


def iso(t):
    t = str(t or "")
    if len(t) != 8 or not t.isdigit():
        return t
    a, m, j = t[:4], t[4:6], t[6:]
    return a if m == "00" else f"{a}-{m}" if j == "00" else f"{a}-{m}-{j}"


def main():
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else chemin_parquet()
    import duckdb
    d = json.loads((DOSSIER / "arbre.json").read_text(encoding="utf-8"))
    cherche = candidats(d)
    con = duckdb.connect()
    con.execute("CREATE TABLE q(id VARCHAR, nom VARCHAR, prenom VARCHAR, an INTEGER)")
    con.executemany("INSERT INTO q VALUES (?, ?, ?, ?)",
                    [(c["id"], n, c["prenom"], c["an"]) for c in cherche for n in c["noms"]])
    # Normalisation identique à norm() : sans accents, minuscules, lettres seules.
    lignes = con.execute(f"""
        WITH f AS (
          SELECT *, trim(regexp_replace(lower(strip_accents(nom)), '[^a-z]+', ' ', 'g')) AS n_nom,
                    lower(strip_accents(prenoms)) AS n_pre,
                    TRY_CAST(substr(CAST(date_naissance AS VARCHAR), 1, 4) AS INTEGER) AS an_n
          FROM read_parquet('{src.as_posix()}')
          WHERE trim(regexp_replace(lower(strip_accents(nom)), '[^a-z]+', ' ', 'g')) IN (SELECT nom FROM q)
        )
        SELECT q.id, f.nom, f.prenoms, f.sexe, f.date_naissance, f.commune_naissance, f.code_insee_naissance,
               f.pays_naissance, f.date_deces, f.code_insee_deces, f.numero_acte_deces
        FROM q JOIN f ON f.n_nom = q.nom
         AND regexp_matches(f.n_pre, '(^|[^a-z])' || q.prenom || '($|[^a-z])')
         AND (q.an IS NULL OR f.an_n IS NULL OR f.an_n = 0 OR abs(f.an_n - q.an) <= 1)
    """).fetchall()
    par = {}
    for l in lignes:
        par.setdefault(l[0], []).append(l)
    infos = {c["id"]: c for c in cherche}

    def note(c, l):
        s = 0
        dn = iso(l[4])
        if c["date_n"] and dn == c["date_n"]:
            s += 3
        elif c["an"] and dn[:4] == str(c["an"]):
            s += 1
        if c["lieu_n"] and l[5] and norm(l[5]) and norm(l[5]) in c["lieu_n"]:
            s += 2
        if c["sexe"] and l[3] and c["sexe"] == l[3]:
            s += 1
        if c["date_m"] and iso(l[8]) == c["date_m"]:
            s += 3
        return s

    out = ["# Rapprochement avec le fichier Insee des décès", "",
           f"{len(cherche)} personnes et pistes cherchées ; {len(par)} avec au moins une fiche Insee. "
           "Note de ressemblance : date de naissance identique +3 (année seule +1), commune de naissance +2, "
           "sexe +1, date de décès déjà connue identique +3. Une fiche Insee n'est pas un acte.", ""]
    for i in sorted(par, key=lambda k: -max(note(infos[k], l) for l in par[k])):
        c = infos[i]
        out.append(f"## {c['nom_aff']} ({'piste' if c['piste'] else 'personne'} `{i}`) — né(e) {c['date_n'] or '?'}, "
                   f"{c['lieu_n'] or 'lieu ?'}{', décès connu ' + c['date_m'] if c['date_m'] else ''}")
        for l in sorted(par[i], key=lambda l: -note(c, l))[:8]:
            out.append(f"- **{note(c, l)}** · {l[2]} {l[1]} ({l[3]}), né(e) le {iso(l[4])} à {l[5] or '?'} "
                       f"({l[6] or l[7] or '?'}) ; décédé(e) le {iso(l[8])}, commune {l[9]}, acte n° {l[10]}")
        out.append("")
    sortie = DOSSIER / "import" / "insee-rapport.md"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"{len(cherche)} cherchées, {len(par)} avec des candidats, {len(lignes)} fiches Insee. Rapport : {sortie}")


if __name__ == "__main__":
    main()
