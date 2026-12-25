#!/usr/bin/env python3
"""Carte des registres déjà lus, et prochaine commune à lire.

Chaque registre lu (trouvé ou non) est noté dans recherches/explorees.json.
Avant d'ouvrir un registre, on vérifie qu'il n'a pas déjà été lu ; quand une
recherche bloque, l'outil propose les communes voisines pas encore lues, de la
plus proche à la plus lointaine.

Usage :
  python3 outils/explorees.py ajouter --commune Saint-Aubin --dep 35 --actes M --de 1724 --a 1728 \
      --cherche "mariage Jean Martin × Marie Durand" --resultat négatif [--cote ...] [--note ...]
  python3 outils/explorees.py voir [--cherche Durand] [--commune Saint-Aubin]
  python3 outils/explorees.py deja --commune Saint-Aubin --de 1724 --a 1728 [--actes M]
  python3 outils/explorees.py autour --commune Saint-Aubin --dep 35 [--rayon 15] [--cherche Durand]

--actes : B (baptême), M (mariage), S (sépulture), N, D... ; --source : BMS (registres
paroissiaux, par défaut), NMD (état civil), relevés, autre. Une recherche qui ne porte
pas sur une commune (base en ligne, fichier Insee) se note avec --commune "(base en ligne)".

`autour` lit les coordonnées des communes sur geo.api.gouv.fr (gratuit, sans clé),
gardées ensuite dans outils/cache/communes.json. Les communes fusionnées depuis
n'y figurent plus sous leur ancien nom : les chercher sous le nom actuel.
Bibliothèque standard uniquement.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
import argparse
import datetime
import json
import math
import re
import unicodedata
import urllib.request
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent.parent
FICHIER = DOSSIER / "recherches" / "explorees.json"
CACHE = Path(__file__).resolve().parent / "cache" / "communes.json"
RESULTATS = ("négatif", "trouvé", "partiel", "illisible", "lacune")


def norm(s):
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def charger():
    return json.loads(FICHIER.read_text(encoding="utf-8")) if FICHIER.exists() else []


def enregistrer(l):
    FICHIER.parent.mkdir(parents=True, exist_ok=True)
    FICHIER.write_text(json.dumps(l, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def ligne(e):
    ans = f"{e.get('de') or '?'}-{e.get('a') or '?'}"
    dep = f" ({e['dep']})" if e.get("dep") else ""
    return f"- {e['commune']}{dep} · {e.get('actes') or '?'} {ans} · {e.get('resultat')} · {e.get('cherche') or ''}" + (f" · {e['cote']}" if e.get("cote") else "")


def recouvre(e, de, a):
    """La plage lue [e.de, e.a] recouvre-t-elle au moins une partie de [de, a] ?"""
    x, y = e.get("de"), e.get("a") or e.get("de")
    if x is None or de is None:
        return True
    return x <= (a or de) and (y or x) >= de


def communes():
    if CACHE.exists():
        return json.loads(CACHE.read_text(encoding="utf-8"))
    url = "https://geo.api.gouv.fr/communes?fields=nom,code,centre,codeDepartement&format=json"
    req = urllib.request.Request(url, headers={"User-Agent": "outil-genealogie/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        brut = json.load(r)
    l = [{"nom": c["nom"], "dep": c.get("codeDepartement"), "lon": c["centre"]["coordinates"][0], "lat": c["centre"]["coordinates"][1]}
         for c in brut if c.get("centre")]
    CACHE.parent.mkdir(exist_ok=True)
    CACHE.write_text(json.dumps(l, ensure_ascii=False), encoding="utf-8")
    return l


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a["lat"], a["lon"], b["lat"], b["lon"]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("ajouter")
    a.add_argument("--commune", required=True); a.add_argument("--dep")
    a.add_argument("--source", default="BMS"); a.add_argument("--actes")
    a.add_argument("--de", type=int); a.add_argument("--a", type=int)
    a.add_argument("--cherche", required=True); a.add_argument("--resultat", required=True, choices=RESULTATS)
    a.add_argument("--cote"); a.add_argument("--note")
    v = sp.add_parser("voir"); v.add_argument("--cherche"); v.add_argument("--commune")
    d = sp.add_parser("deja"); d.add_argument("--commune", required=True)
    d.add_argument("--de", type=int); d.add_argument("--a", type=int); d.add_argument("--actes")
    t = sp.add_parser("autour"); t.add_argument("--commune", required=True); t.add_argument("--dep")
    t.add_argument("--rayon", type=float, default=15); t.add_argument("--cherche")
    x = ap.parse_args()
    l = charger()

    if x.cmd == "ajouter":
        e = {k: getattr(x, k) for k in ("commune", "dep", "source", "actes", "de", "a", "cherche", "resultat", "cote", "note")}
        e["date"] = datetime.date.today().isoformat()
        l.append(e); enregistrer(l)
        print("Noté :", ligne(e))
    elif x.cmd == "voir":
        for e in l:
            if x.cherche and norm(x.cherche) not in norm(e.get("cherche")):
                continue
            if x.commune and norm(x.commune) != norm(e["commune"]):
                continue
            print(ligne(e))
    elif x.cmd == "deja":
        trouves = [e for e in l if norm(e["commune"]) == norm(x.commune) and recouvre(e, x.de, x.a)
                   and (not x.actes or not e.get("actes") or set(x.actes) & set(e["actes"]))]
        print("\n".join(ligne(e) for e in trouves) if trouves else "Jamais lu : à faire.")
    elif x.cmd == "autour":
        cs = communes()
        ici = [c for c in cs if norm(c["nom"]) == norm(x.commune) and (not x.dep or c["dep"] == x.dep)]
        if not ici:
            raise SystemExit(f"Commune introuvable : {x.commune} (nom actuel ? ajouter --dep)")
        if len(ici) > 1:
            raise SystemExit("Plusieurs communes de ce nom : préciser --dep (" + ", ".join(c["dep"] for c in ici) + ")")
        o = ici[0]
        lues = {norm(e["commune"]) for e in l if not x.cherche or norm(x.cherche) in norm(e.get("cherche"))}
        proches = sorted((km(o, c), c) for c in cs if km(o, c) <= x.rayon)
        print(f"Autour de {o['nom']} ({o['dep']}), {x.rayon:g} km" + (f", pour « {x.cherche} »" if x.cherche else "") + " :")
        for dist, c in proches:
            print(f"- {dist:5.1f} km  {c['nom']} ({c['dep']})" + ("  · déjà lu" if norm(c["nom"]) in lues else ""))


if __name__ == "__main__":
    main()
