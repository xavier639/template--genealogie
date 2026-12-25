#!/usr/bin/env python3
"""Contrôles des outils, sur des copies d'essai : l'arbre de la personne n'est jamais touché.

Usage : python3 outils/tests_outils.py     (« Outils : OK », ou la liste des échecs, code 1)
Les essais d'images demandent Pillow ; sans lui, ils sont sautés et c'est dit.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "outils"))
echecs = []


def verifier(nom, vrai):
    print(("ok     " if vrai else "ECHEC  ") + nom)
    if not vrai:
        echecs.append(nom)


def lancer(dossier, *cmd, **env):
    return subprocess.run([sys.executable, *cmd], cwd=dossier, capture_output=True, env={**os.environ, **env})


def essai_ecriture(tmp):
    import ecrire
    f = tmp / "x.json"
    f.write_text("avant", encoding="utf-8")
    vrai = ecrire.os.replace

    def coupure(*_):
        raise OSError("coupure")
    ecrire.os.replace = coupure
    try:
        ecrire.ecrire(f, "après")
    except OSError:
        pass
    finally:
        ecrire.os.replace = vrai
    verifier("écriture coupée : le fichier d'avant reste entier",
             f.read_text(encoding="utf-8") == "avant" and [x.name for x in tmp.iterdir()] == ["x.json"])


def essai_boucle():
    import construire
    p = lambda i, pere=None: {"id": i, "prenoms": "Essai", "nom": "Essai", "pere": pere, "sources": []}
    dit = lambda *l: any("boucle" in e for e in construire.verifier({"racine": "a", "personnes": list(l), "sources": []}))
    verifier("boucle de parenté refusée", dit(p("a", "b"), p("b", "a")) and not dit(p("a", "b"), p("b")))


def essai_images(tmp):
    try:
        from PIL import Image
    except ImportError:
        print("sauté  images : Pillow n'est pas installé")
        return
    outil = str(RACINE / "outils" / "reduire.py")
    Image.new("RGB", (3000, 200), "red").save(tmp / "acte.png")
    Image.new("RGB", (300, 200), "blue").save(tmp / "acte.jpg")
    Image.new("RGB", (3000, 200), "green").save(tmp / "seul.png")
    avant = (tmp / "acte.jpg").read_bytes()
    lancer(tmp, outil, str(tmp))
    verifier("réduire : une image du même nom n'est jamais remplacée",
             (tmp / "acte.jpg").read_bytes() == avant and (tmp / "acte.png").exists())
    verifier("réduire : une image seule est bien réduite",
             not (tmp / "seul.png").exists() and Image.open(tmp / "seul.jpg").size[0] == 2200)
    verifier("réduire : aucun fichier provisoire laissé", not list(tmp.glob(".*")))


def essai_windows(tmp):
    """Console et fichiers en cp1252, comme un Python sous Windows : aucun outil ne doit buter sur un accent."""
    copie = tmp / "arbre"
    shutil.copytree(RACINE / "outils", copie / "outils", ignore=shutil.ignore_patterns("__pycache__", "cache"))
    (copie / "arbre.json").write_text(json.dumps({
        "titre": "Été → essai", "racine": "a", "sources": [], "propositions": [], "questions": [], "traditions": [], "demarches": [],
        "personnes": [{"id": "a", "prenoms": "Zoé", "nom": "Essai", "vivant": True, "sources": [],
                      "certitude": 50, "pourquoi": "essai → à vérifier", "fiabilite": "hypothese"}]}, ensure_ascii=False), encoding="utf-8")
    (copie / "famille.json").write_text('{"titre": "Été → essai"}', encoding="utf-8")
    (copie / "journal.md").write_text("# Journal\n\n### 01/01/2020 (essai) : début → fin\n", encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=copie, check=True)
    env = {"PYTHONUTF8": "0", "PYTHONCOERCECLOCALE": "0", "PYTHONIOENCODING": "cp1252", "LC_ALL": "en_US.ISO8859-1"}
    for cmd in (["construire.py"], ["controles.py"], ["controle_reports.py", "01/01/2020"], ["verifier_seance.py", "01/01/2020"],
                ["a_trancher.py"], ["demarches.py"], ["diagnostic.py"], ["archiver_journal.py", "--voir"], ["exporter_gedcom.py"]):
        r = lancer(copie, str(copie / "outils" / cmd[0]), *cmd[1:], **env)
        verifier(f"sous Windows : {cmd[0]}", b"Traceback" not in r.stderr and (r.returncode == 0 or cmd[0] != "construire.py"))
        if b"Traceback" in r.stderr or (r.returncode and cmd[0] == "construire.py"):
            print((r.stderr + r.stdout).decode("utf-8", "replace")[-600:])
        if cmd[0] == "verifier_seance.py":
            verifier("sans GitHub : pas de fausse alerte", "GitHub injoignable".encode() not in r.stdout)


def main():
    for essai in (essai_ecriture, essai_images, essai_windows):
        with tempfile.TemporaryDirectory() as d:
            essai(Path(d))
    essai_boucle()
    print("Outils : " + ("OK" if not echecs else f"{len(echecs)} échec(s)"))
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
