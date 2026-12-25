#!/usr/bin/env python3
"""Récupère les pièces jointes déposées sur le site (photos, audios, PDF) depuis la base D1.

  python3 outils/pieces.py              -> liste les pièces (id, nom, taille, auteur)
  python3 outils/pieces.py <id> [...]   -> les écrit dans recherches/pieces/

Les pièces sont jointes aux commentaires des fiches (collection avis-par, champ pieces),
aux souvenirs (recits-par) aux réponses des démarches (demarches-par)
et aux photos déposées dans l'onglet « Photos » (photos-par). Demande wrangler connecté
(npx wrangler login, fait par la personne) et le nom de la base indiqué dans site/wrangler.toml.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
NPX = shutil.which("npx") or "npx"  # sous Windows : npx.cmd, introuvable sans ce détour

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "recherches" / "pieces"


def base():
    """Nom de la base D1, lu dans site/wrangler.toml (database_name)."""
    import re
    m = re.search(r'database_name\s*=\s*"([^"]+)"', (RACINE / "site" / "wrangler.toml").read_text(encoding="utf-8"))
    return m.group(1) if m else "genealogie"


def nom_sur(texte):
    """Nom de fichier sans danger : le texte vient du site, il ne doit pas pouvoir désigner un autre dossier."""
    return re.sub(r"[^\w.-]+", "_", str(texte)).lstrip(".")[:150] or "piece"


def sql(requete):
    r = subprocess.run([NPX, "wrangler", "d1", "execute", base(), "--remote", "--json", "--command", requete],
                       cwd=RACINE / "site", capture_output=True, text=True, encoding="utf-8", errors="replace", check=True)
    return json.loads(r.stdout)[0]["results"]


def main():
    if len(sys.argv) < 2:
        # À quoi chaque pièce est rattachée : fiche d'une personne (avis-par), souvenir, démarche.
        ou = {}
        for l in sql("select collection, id, data from docs where collection in ('avis-par','recits-par','demarches-par','photos-par') and data like '%\"pieces\"%'"):
            d = json.loads(l["data"])
            cible = d.get("cible") or d.get("demarche") or l["id"].split("~")[0]
            for pc in d.get("pieces") or []:
                ou[pc["id"]] = {"avis-par": "fiche ", "recits-par": "souvenir ", "demarches-par": "démarche ", "photos-par": "photos "}[l["collection"]] + cible
        for l in sql("select id, data from docs where collection = 'pieces' order by maj"):
            d = json.loads(l["data"])
            print(f"{l['id']}\t{d['nom']}\t{d['taille']} octets\t{d['par']}\t{d['maj'][:10]}\t{ou.get(l['id'], 'non rattachée')}")
        return
    SORTIE.mkdir(parents=True, exist_ok=True)
    for pid in sys.argv[1:]:
        q = pid.replace("'", "''")
        fiche = json.loads(sql(f"select data from docs where collection = 'pieces' and id = '{q}'")[0]["data"])
        # Un morceau par requête : la réponse JSON de wrangler reste petite (1 Mo en hexadécimal).
        dest = SORTIE / nom_sur(pid.split("~")[0] + "_" + fiche["nom"])
        with dest.open("wb") as f:
            for n in range(fiche["morceaux"]):
                f.write(bytes.fromhex(sql(f"select hex(data) as h from pieces where id = '{q}' and n = {n}")[0]["h"]))
        print(dest, dest.stat().st_size, "octets")


if __name__ == "__main__":
    main()
