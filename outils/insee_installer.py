#!/usr/bin/env python3
"""Installe le fichier Insee des personnes décédées (de 1970 à aujourd'hui) sur l'ordinateur.

Usage : python3 outils/insee_installer.py           -> télécharge s'il manque, sinon dit son âge
        python3 outils/insee_installer.py --maj     -> retélécharge (nouvelle version)
        python3 outils/insee_installer.py --etat    -> dit seulement s'il est là et son âge

Données publiques et gratuites (data.gouv.fr), environ 650 Mo, au format Parquet.
Rangé HORS du dossier de l'arbre et hors de tout Drive synchronisé :
  Mac / Linux : ~/genealogie-donnees/insee/deces.parquet
  Windows     : %USERPROFILE%\\genealogie-donnees\\insee\\deces.parquet
(variable d'environnement GENEALOGIE_DONNEES pour un autre dossier, par exemple sur un disque externe).

Un téléchargement coupé reprend où il s'était arrêté. Installe le module duckdb s'il manque.
Les autres outils Insee appellent chemin_parquet(), qui lance l'installation au lieu d'échouer.
Une ligne Insee est un index, pas une preuve : elle ne donne jamais les parents ; l'acte reste à lire.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import datetime
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

# Adresse vérifiée le 2 décembre 2026 (agrégation des fichiers Insee publiée sur data.gouv.fr).
URL = "https://data-pipeline-open.s3.sbg.io.cloud.ovh.net/deces/deces.parquet"
PAGE = "https://www.data.gouv.fr/fr/datasets/fichier-des-personnes-decedees/"
DONNEES = Path(os.environ.get("GENEALOGIE_DONNEES") or Path.home() / "genealogie-donnees")
PARQUET = DONNEES / "insee" / "deces.parquet"
PLACE_MINI = 1.5e9  # le fichier et une marge
AGE_MAX = 92  # jours : au-delà, proposer une mise à jour


def age_jours():
    if not PARQUET.is_file():
        return None
    return (datetime.date.today() - datetime.date.fromtimestamp(PARQUET.stat().st_mtime)).days


def installer_duckdb():
    try:
        import duckdb  # noqa: F401
        return True
    except ImportError:
        pass
    print("Installation du module duckdb (lecture du fichier)…")
    r = subprocess.run([sys.executable, "-m", "pip", "install", "--user", "duckdb"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(r.stderr[-800:])
        return False
    return True


def telecharger():
    PARQUET.parent.mkdir(parents=True, exist_ok=True)
    libre = shutil.disk_usage(PARQUET.parent).free
    if libre < PLACE_MINI:
        sys.exit(f"Pas assez de place : {libre / 1e9:.1f} Go libres, il en faut 1,5. "
                 "Libérer de la place, ou utiliser la recherche en ligne deces.matchid.io en attendant.")
    partiel = PARQUET.with_suffix(".parquet.partiel")
    deja = partiel.stat().st_size if partiel.is_file() else 0
    req = urllib.request.Request(URL, headers={"User-Agent": "arbre-genealogique"})
    if deja:
        req.add_header("Range", f"bytes={deja}-")
        print(f"Reprise du téléchargement à {deja / 1e6:.0f} Mo…")
    with urllib.request.urlopen(req, timeout=120) as r:
        if deja and r.status != 206:  # le serveur ne sait pas reprendre : on recommence
            deja = 0
        total = deja + int(r.headers.get("Content-Length") or 0)
        mode = "ab" if deja else "wb"
        with partiel.open(mode) as f:
            lu, palier = deja, 0
            while True:
                bloc = r.read(1 << 20)
                if not bloc:
                    break
                f.write(bloc)
                lu += len(bloc)
                if total and lu * 10 // total > palier:
                    palier = lu * 10 // total
                    print(f"  {lu / 1e6:.0f} / {total / 1e6:.0f} Mo")
    partiel.replace(PARQUET)


def verifier():
    import duckdb
    n = duckdb.connect().execute(f"select count(*) from read_parquet('{PARQUET.as_posix()}')").fetchone()[0]
    return n


def chemin_parquet(installer=True):
    """Chemin du fichier ; l'installe s'il manque (appelé par les autres outils Insee)."""
    if not PARQUET.is_file() and installer:
        main([])
    if not PARQUET.is_file():
        sys.exit("Fichier Insee absent. En attendant : recherche en ligne sans compte sur https://deces.matchid.io")
    if not installer_duckdb():
        sys.exit("Le module duckdb n'a pas pu être installé : voir le message ci-dessus.")
    return PARQUET


def main(args):
    if "--etat" in args:
        a = age_jours()
        print("Fichier Insee absent." if a is None else f"Fichier Insee présent ({PARQUET}), téléchargé il y a {a} jours.")
        return
    if PARQUET.is_file() and "--maj" not in args:
        a = age_jours()
        print(f"Fichier Insee déjà là ({PARQUET}), téléchargé il y a {a} jours."
              + (" Il a plus de trois mois : proposer de le mettre à jour (--maj)." if a > AGE_MAX else ""))
    else:
        print(f"Téléchargement du fichier Insee des décès (environ 650 Mo) depuis data.gouv.fr vers {PARQUET}…")
        try:
            telecharger()
        except Exception as e:
            sys.exit(f"Téléchargement interrompu ({e}). Relancer la même commande : il reprendra où il s'est arrêté.")
    if not installer_duckdb():
        sys.exit("Le module duckdb n'a pas pu être installé.")
    print(f"Fichier lisible : {verifier():,} décès.".replace(",", " "))
    print(f"Source : {PAGE}")


if __name__ == "__main__":
    main(sys.argv[1:])
