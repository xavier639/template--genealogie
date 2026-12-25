#!/usr/bin/env python3
"""Place les lieux de l'arbre sur la carte : python3 outils/geocoder.py

Pour chaque lieu écrit dans arbre.json (naissance, décès, mariage), cherche la
commune dans le référentiel officiel (https://geo.api.gouv.fr, gratuit, sans clé ;
on n'envoie que des noms de communes) et garde le résultat dans
outils/lieux_geo.json : {texte du lieu: [latitude, longitude, "Commune (dép.)"]}
ou null si introuvable. Ce fichier se corrige à la main (anciennes communes
fusionnées, lieux à l'étranger) ; une entrée déjà présente n'est jamais refaite.
Les communes renommées ou fusionnées se notent dans outils/lieux_renommes.json
({"ancien nom sans accents": "Nom actuel"}). construire.py lit lieux_geo.json pour la vue « Carte ».
Faire tourner après chaque ajout de lieux, sans le dire à la personne (rien n'est envoyé qu'un nom de commune).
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
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

ICI = Path(__file__).resolve().parent
CACHE = ICI / "lieux_geo.json"

# Anciens départements → départements actuels possibles.
ANCIENS = {"seine-et-oise": ["78", "91", "95", "92", "93", "94"], "seine": ["75", "92", "93", "94"],
           "meurthe": ["54", "57"], "seine-inferieure": ["76"], "basses-pyrenees": ["64"],
           "loire-inferieure": ["44"], "charente-inferieure": ["17"], "basses-alpes": ["04"],
           "cotes-du-nord": ["22"], "seine-et-marne": ["77"]}
# Communes anciennes ou fusionnées : nom actuel à chercher (rempli au fil des recherches).
_RENOMS = ICI / "lieux_renommes.json"
RENOMS = json.loads(_RENOMS.read_text(encoding="utf-8")) if _RENOMS.is_file() else {}


def norm(s):
    return unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().lower().strip()


def commune_et_indice(lieu):
    t = re.sub(r"\[[^\]]*\]|«[^»]*»", "", lieu).strip()
    t = re.sub(r"\((-[^)]*)\)", r"\1", t)  # Valmont(-sur-Orge) -> Valmont-sur-Orge (exemple inventé)
    indice = ""
    m = re.search(r"\(([^)]*)\)", t)
    if m:
        indice = m.group(1)
        t = t.replace(m.group(0), " ")
    t = re.split(r",| ou |;", t)[0]
    t = re.sub(r"\(.*$|\?", "", t).strip(" .")
    t = re.sub(r"\s+", " ", t)
    if re.match(r"^Paris\b", t):
        return "Paris", "75"
    return t, indice


def chercher(nom, indice):
    q = urllib.parse.urlencode({"nom": RENOMS.get(norm(nom), nom), "fields": "nom,code,centre,departement",
                                "boost": "population", "limit": 10})
    with urllib.request.urlopen(f"https://geo.api.gouv.fr/communes?{q}", timeout=30) as r:
        res = json.load(r)
    if not res:
        return None
    deps = []
    n = norm(indice)
    if re.fullmatch(r"\d{2}", indice.strip()):
        deps = [indice.strip()]
    tete = re.split(r"[,;]", n)[0].strip()
    if tete in ANCIENS:
        deps = ANCIENS[tete]
    exact = [c for c in res if norm(c["nom"]) == norm(RENOMS.get(norm(nom), nom))] or res
    choix = [c for c in exact if (not deps and (not n or norm(c["departement"]["nom"]) in n or n in norm(c["departement"]["nom"])))
             or c["departement"]["code"] in deps]
    c = (choix or (exact if not indice else []) or [None])[0]
    if not c or not c.get("centre"):
        return None
    lon, lat = c["centre"]["coordinates"]
    return [round(lat, 4), round(lon, 4), f"{c['nom']} ({c['departement']['code']})"]


def lieux(d):
    out = set()
    corps = d["personnes"] + [x.get("personne") or {} for x in d.get("propositions", [])]
    for x in corps:
        for ev in ("naissance", "deces"):
            if (x.get(ev) or {}).get("lieu"):
                out.add(x[ev]["lieu"])
        for c in x.get("conjoints") or []:
            if isinstance(c, dict) and c.get("lieu"):
                out.add(c["lieu"])
    return sorted(out)


def main():
    d = json.loads((ICI.parent / "arbre.json").read_text(encoding="utf-8"))
    cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.is_file() else {}
    nouveaux, rates = 0, []
    for l in lieux(d):
        if l in cache:
            continue
        nom, indice = commune_et_indice(l)
        try:
            cache[l] = chercher(nom, indice) if nom else None
        except Exception as e:  # réseau : on réessaiera la prochaine fois
            print(f"erreur pour {l} : {e}", file=sys.stderr)
            continue
        nouveaux += 1
        if cache[l] is None:
            rates.append(l)
        time.sleep(0.05)
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"{nouveaux} lieux cherchés, {len(rates)} introuvables (à corriger à la main dans {CACHE.name}) :")
    for l in rates:
        print(" -", l)


if __name__ == "__main__":
    main()
