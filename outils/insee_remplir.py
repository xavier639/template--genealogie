#!/usr/bin/env python3
"""Remplit l'arbre avec le fichier Insee des décès (1970 à aujourd'hui), sans limite de génération.

Usage : python3 outils/insee_remplir.py [--ecrire]
Sans --ecrire : rapport seulement (import/insee-remplissage.md).
1. Personnes et pistes non vivantes, nées après 1875 : fiche Insee identique (nom, 1er prénom, date de
   naissance exacte, ou année + commune) -> complète naissance (lieu) et décès (date, commune, n° d'acte)
   s'ils manquent. Une seule fiche compatible exigée.
2. Fratries : pour chaque personne de l'arbre née après 1880 dans une commune connue, les Insee de même
   nom nés dans la même commune, entre le mariage des parents (ou 20 ans avant) et 25 ans après,
   absents de l'arbre, hors grandes villes, à plus de 9 mois de tout frère ou sœur connu -> pistes « fratrie » (60 %, 65 % si le nom est rare en France).
Une ligne Insee est un index, pas une preuve : les actes restent à lire.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json, os, sys, unicodedata, urllib.request
from pathlib import Path
from ecrire import ecrire
sys.path.insert(0, str(Path(__file__).resolve().parent))
from insee_installer import chemin_parquet  # noqa: E402
PQ = chemin_parquet()
import duckdb  # noqa: E402
D = Path(__file__).resolve().parent.parent
CACHE = D / "outils" / "communes_insee.json"
ECRIRE = "--ecrire" in sys.argv

def norm(s):
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().upper()
    return " ".join("".join(c if c.isalnum() else " " for c in s).split())
def an(e):
    t = (e or {}).get("date") or ""; return int(t[:4]) if t[:4].isdigit() else None
def lieu_cle(l):
    l = norm((l or "").split("(")[0].split(",")[0])
    return l.replace("SAINT ", "SAINT-").split(" ")[0] if l else ""
cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}
def commune(code):
    if not code: return ""
    if code not in cache:
        try:
            r = json.load(urllib.request.urlopen(f"https://geo.api.gouv.fr/communes/{code}?fields=nom,codeDepartement", timeout=20))
            cache[code] = f"{r['nom']} ({r['codeDepartement']})"
        except Exception:
            cache[code] = f"commune Insee {code}"
    return cache[code]
def ddate(s): return f"{s[:4]}-{s[4:6]}-{s[6:8]}" if s and len(s) == 8 and s[4:6] != "00" else (s[:4] if s else "")

d = json.loads((D / "arbre.json").read_text(encoding="utf-8"))
c = duckdb.connect(); c.execute(f"create view I as select * from '{PQ.as_posix()}'")
gens = [(p["id"], p, None) for p in d["personnes"]] + [(q["id"], q.get("personne") or {}, q) for q in d["propositions"]]
rap = ["# Remplissage par le fichier Insee", ""]
maj, nouv = [], []
# 1. Compléter
for i, p, q in gens:
    if p.get("vivant") or not p.get("nom") or not p.get("prenoms"): continue
    na = an(p.get("naissance")); m = an(p.get("deces"))
    if (na and na < 1875) or (m and m < 1970) or (not na and not m): continue
    nom, pr = norm(p["nom"]), norm(p["prenoms"]).split(" ")[0]
    dn = (p.get("naissance") or {}).get("date") or ""
    if len(dn) == 10 and not (p.get("naissance") or {}).get("approx"):
        rows = c.execute("select * from I where nom=? and split_part(prenoms,',',1)=? and date_naissance=?", [nom, pr, dn.replace("-", "")]).fetchall()
    elif na:
        lc = lieu_cle((p.get("naissance") or {}).get("lieu"))
        if not lc: continue
        rows = c.execute("select * from I where nom=? and split_part(prenoms,',',1)=? and substr(date_naissance,1,4) between ? and ? and commune_naissance like ?",
                         [nom, pr, str(na - 1), str(na + 1), lc + "%"]).fetchall()
    else: continue
    if len(rows) != 1: continue
    r = rows[0]  # nom, prenoms, sexe, date_naissance, code_n, commune_n, pays, date_deces, code_d, acte, fichier, opposition
    chg = []
    if not (p.get("deces") or {}).get("date"):
        e = dict(p.get("deces") or {}); e["date"] = ddate(r[7]); e["lieu"] = e.get("lieu") or commune(r[8]); e["note"] = (e.get("note", "") + f" ; selon le fichier Insee des décès, acte n° {r[9]} (acte non lu)").strip(" ;"); chg.append(("deces", e))
    elif not (p.get("deces") or {}).get("lieu"):
        e = dict(p["deces"]); e["lieu"] = commune(r[8]); e["note"] = (e.get("note", "") + f" ; lieu selon le fichier Insee, acte n° {r[9]}").strip(" ;"); chg.append(("deces", e))
    nais = dict(p.get("naissance") or {})  # lieu puis date : la même copie, sinon le second efface le premier
    if not nais.get("lieu") and r[5]:
        e = nais; e["lieu"] = r[5].title(); e["note"] = (e.get("note", "") + " ; lieu selon le fichier Insee").strip(" ;"); chg.append(("naissance", e))
    if len(dn) != 10 and r[3]:
        e = nais; e["date"] = ddate(r[3]); e.pop("approx", None)
        e["note"] = (e.get("note", "") + " ; date selon le fichier Insee").strip(" ;"); chg.append(("naissance", e))
    if chg: maj.append((i, p, q, chg, r))
rap.append(f"## Fiches complétées : {len(maj)}")
for i, p, q, chg, r in maj:
    rap.append(f"- {p.get('prenoms')} {p.get('nom')} ({'piste' if q else 'fiche'}) : " + " ; ".join(f"{k} {v.get('date','')} {v.get('lieu','')}" for k, v in chg))
# 2. Fratries
P = {p["id"]: p for p in d["personnes"]}
connus = set()
for i, p, q in gens:
    connus.add((norm(p.get("nom")), norm(p.get("prenoms") or "").split(" ")[0], (p.get("naissance") or {}).get("date", "")[:4]))
rare = {}
def est_rare(nom):
    if nom not in rare: rare[nom] = c.execute("select count(*) from I where nom=?", [nom]).fetchone()[0]
    return rare[nom]
vus = set()
taille = {}
def grande_ville(lc):
    if lc not in taille: taille[lc] = c.execute("select count(*) from I where commune_naissance like ?", [lc + "%"]).fetchone()[0]
    return taille[lc] > 15000
nes = {}
for i, p, q in gens:
    dn = (p.get("naissance") or {}).get("date") or ""
    if len(dn) == 10: nes.setdefault(norm(p.get("nom")), []).append(dn.replace("-", ""))
from datetime import date as _d
def jours(a, b):
    try: return abs((_d(int(a[:4]), int(a[4:6]), int(a[6:8])) - _d(int(b[:4]), int(b[4:6]), int(b[6:8]))).days)
    except Exception: return 9999
for p in d["personnes"]:
    na = an(p.get("naissance")); lc = lieu_cle((p.get("naissance") or {}).get("lieu"))
    if not na or na < 1880 or not lc or not (p.get("pere") or p.get("mere")): continue
    nom = norm(p.get("nom") if p.get("sexe") != "F" or not p.get("nomNaissance") else p["nomNaissance"])
    if est_rare(nom) > 1500 or grande_ville(lc): continue
    pere = P.get(p.get("pere")) or {}
    mar = None
    for cj in (pere.get("conjoints") or []):
        if isinstance(cj, dict) and cj.get("id") == p.get("mere") and (cj.get("date") or "")[:4].isdigit(): mar = int(cj["date"][:4])
    a0, a1 = (mar, mar + 22) if mar else (na - 15, na + 15)
    rows = c.execute("select * from I where nom=? and commune_naissance like ? and cast(substr(date_naissance,1,4) as int) between ? and ?",
                     [nom, lc + "%", a0, a1]).fetchall()
    for r in rows:
        k = (r[0], r[1].split(",")[0], r[3][:4])
        if k in connus or (r[0], r[1], r[3]) in vus: continue
        if any(jours(r[3], x) < 280 for x in nes.get(r[0], [])): continue
        vus.add((r[0], r[1], r[3]))
        nouv.append((p, r, 65 if est_rare(nom) < 300 else 60, mar))
rap += ["", f"## Frères et sœurs possibles : {len(nouv)}"]
for p, r, cert, mar in nouv:
    rap.append(f"- de {p['prenoms']} {p['nom']} ({(p.get('naissance') or {}).get('date')}) : {r[1].replace(',', ' ').title()} {r[0].title()}, né(e) {ddate(r[3])} à {r[5].title()}, † {ddate(r[7])} à {commune(r[8])} — {cert} %")
(D / "import").mkdir(exist_ok=True)
(D / "import" / "insee-remplissage.md").write_text("\n".join(rap) + "\n", encoding="utf-8")
CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
print(f"{len(maj)} fiches complétées, {len(nouv)} frères et sœurs possibles (rapport : import/insee-remplissage.md)")
if ECRIRE:
    d["sources"].append({"id": "s-insee-auto", "titre": "Fichier Insee des personnes décédées (rapprochement automatique)", "detail": "Index des décès depuis 1970 (data.gouv.fr), copie locale ; rapprochement par nom, prénom et date ou lieu de naissance (outils/insee_remplir.py). Index seulement : les actes restent à lire.", "url": "https://www.data.gouv.fr/fr/datasets/fichier-des-personnes-decedees/", "fichiers": []}) if not any(s["id"] == "s-insee-auto" for s in d["sources"]) else None
    for i, p, q, chg, r in maj:
        for k, v in chg: p[k] = v
        tgt = q if q else p
        tgt.setdefault("sources", [])
        if "s-insee-auto" not in tgt["sources"]: tgt["sources"].append("s-insee-auto")
    for n, (p, r, cert, mar) in enumerate(nouv):
        pr = r[1].replace(",", " ").title()
        d["propositions"].append({"id": f"p-insee-{norm(r[0]).lower()}-{r[3]}", "pour": p["id"], "role": "fratrie", "lien": "frère" if r[2] == "M" else "sœur",
            "personne": {"prenoms": pr, "nom": r[0].title(), "sexe": r[2], "naissance": {"date": ddate(r[3]), "lieu": r[5].title()},
                         "deces": {"date": ddate(r[7]), "lieu": commune(r[8]), "note": f"selon le fichier Insee des décès, acte n° {r[9]}"}},
            "certitude": cert, "pourquoi": f"Fichier Insee : même nom, même commune de naissance que {p['prenoms']} {p['nom']} ({(p.get('naissance') or {}).get('date')}), né(e) {('après le mariage des parents (' + str(mar) + ')') if mar else 'à moins de 25 ans d’écart'}. Index seulement : l'acte de naissance prouvera (ou non) les parents.",
            "sources": ["s-insee-auto"]})
    ecrire(D / "arbre.json", json.dumps(d, ensure_ascii=False, indent=1))
    print("arbre.json mis à jour")
