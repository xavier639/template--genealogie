#!/usr/bin/env python3
"""Rapatrie ce que la famille a déposé sur le site et dit ce qui est nouveau.

Usage : python3 outils/rapatrier.py

Lit la base D1 du site (nom dans site/wrangler.toml) par wrangler : il faut que la
personne ait fait une fois `npx wrangler login`. Écrit tous les documents, sauf les
brouillons (jamais lus) et le contenu des pièces, dans travail/site/docs.json
(dossier jamais envoyé sur GitHub : il contient les adresses des proches), puis
affiche ce qui est nouveau ou modifié depuis le dernier rapatriement, par
collection et par auteur. Les pièces jointes se récupèrent avec outils/pieces.py.
À lancer au début de chaque séance (SKILL.md, déroulé, étape 2).
Bibliothèque standard uniquement.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
import argparse
import json
import re
import shutil
import subprocess
from collections import Counter
from pathlib import Path

NPX = shutil.which("npx") or "npx"  # sous Windows : npx.cmd
RACINE = Path(__file__).resolve().parent.parent
SITE = RACINE / "site"
SORTIE = RACINE / "travail" / "site" / "docs.json"


def base():
    m = re.search(r'database_name\s*=\s*"([^"]+)"', (SITE / "wrangler.toml").read_text(encoding="utf-8"))
    return m.group(1) if m else "genealogie"


def requete(sql):
    r = subprocess.run([NPX, "--yes", "wrangler", "d1", "execute", base(), "--remote", "--json", "--command", sql],
                       cwd=SITE, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        msg = (r.stderr or r.stdout).strip()
        if "login" in msg.lower() or "authenticat" in msg.lower():
            raise SystemExit("wrangler n'est pas connecté : la personne lance une fois `npx wrangler login` (dans le dossier site).")
        raise SystemExit("Échec de wrangler :\n" + msg[-1500:])
    sortie = json.loads(r.stdout)
    return sortie[0]["results"] if isinstance(sortie, list) else sortie["results"]


def main():
    argparse.ArgumentParser(description=__doc__.split("\n")[0]).parse_args()
    avant = json.loads(SORTIE.read_text(encoding="utf-8")) if SORTIE.exists() else []
    vus = {(d["collection"], d["id"], d["maj"]) for d in avant}
    docs = requete("SELECT collection, id, data, maj FROM docs WHERE collection NOT LIKE 'brouillons%' AND collection <> 'reglages-par' ORDER BY maj")
    for d in docs:
        d["data"] = json.loads(d["data"])
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    SORTIE.write_text(json.dumps(docs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    nouveaux = [d for d in docs if (d["collection"], d["id"], d["maj"]) not in vus]
    print(f"{len(docs)} documents sur le site, {len(nouveaux)} nouveaux ou modifiés depuis le dernier rapatriement.")
    par = Counter((d["collection"], d["id"].split("~")[-1] if "~" in d["id"] else "?") for d in nouveaux)
    for (col, qui), n in sorted(par.items()):
        print(f"- {col} : {n} par {qui}")


if __name__ == "__main__":
    main()
