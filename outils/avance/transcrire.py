#!/usr/bin/env python3
"""Transcrit les voix déposées sur le site (fiches, souvenirs, démarches) avec Whisper, sur l'ordinateur.

Option avancée, facultative (hors du parcours de base). Installation, faite par Claude à la demande :
un environnement Python à part avec le module faster-whisper (environ 2 Go avec le modèle), par exemple
  python3 -m venv ~/genealogie-donnees/whisper && ~/genealogie-donnees/whisper/bin/pip install faster-whisper
(Windows : %USERPROFILE%\\genealogie-donnees\\whisper\\Scripts\\pip install faster-whisper).

  <python de l'environnement> outils/avance/transcrire.py            -> transcrit les audios qui n'ont pas encore de texte
  <python de l'environnement> outils/avance/transcrire.py --tout     -> refait toutes les transcriptions
  <python de l'environnement> outils/avance/transcrire.py fichier.m4a -> transcrit un fichier local (essai), sans rien écrire

L'audio reste tel quel sur le site. Le texte est écrit :
- dans la base D1, collection « transcriptions » (id = id de la pièce), affiché sous le lecteur audio ;
- dans recherches/transcriptions/<pièce>.txt, avec la fiche ou le souvenir concerné.
Rien n'est envoyé à un service extérieur : le modèle (faster-whisper, large-v3-turbo) tourne en local.
Demande wrangler connecté (npx wrangler login).
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pieces import RACINE, base, sql  # noqa: E402
NPX = shutil.which("npx") or "npx"  # sous Windows : npx.cmd, introuvable sans ce détour

SORTIE = RACINE / "recherches" / "transcriptions"
AUDIO = (".webm", ".m4a", ".mp3", ".wav", ".ogg", ".aac", ".mp4")
MODELE = "large-v3-turbo"
_modele = None


def transcrire_fichier(chemin):
    global _modele
    if _modele is None:
        from faster_whisper import WhisperModel
        _modele = WhisperModel(MODELE, device="cpu", compute_type="int8")
    segments, info = _modele.transcribe(str(chemin), language="fr", vad_filter=True)
    return " ".join(s.text.strip() for s in segments).strip(), round(info.duration)


def rattachements():
    """id de pièce -> « fiche <id> » / « souvenir <id> » / « démarche <id> »."""
    ou = {}
    for l in sql("select collection, id, data from docs where collection in ('avis-par','recits-par','demarches-par') and data like '%\"pieces\"%'"):
        d = json.loads(l["data"])
        cible = d.get("cible") or d.get("demarche") or l["id"].split("~")[0]
        nom = {"avis-par": "fiche", "recits-par": "souvenir", "demarches-par": "démarche"}[l["collection"]]
        for pc in d.get("pieces") or []:
            ou[pc["id"]] = f"{nom} {cible}"
    return ou


def ecrire_d1(pid, doc):
    q = lambda s: s.replace("'", "''")
    requete = (f"INSERT INTO docs (collection, id, data, maj) VALUES ('transcriptions', '{q(pid)}', '{q(json.dumps(doc, ensure_ascii=False))}', '{doc['maj']}') "
               "ON CONFLICT(collection, id) DO UPDATE SET data = excluded.data, maj = excluded.maj;")
    with tempfile.NamedTemporaryFile("w", suffix=".sql", delete=False, encoding="utf-8") as f:
        f.write(requete)
    subprocess.run([NPX, "wrangler", "d1", "execute", base(), "--remote", "--file", f.name, "--yes"],
                   cwd=RACINE / "site", capture_output=True, text=True, encoding="utf-8", errors="replace", check=True)
    Path(f.name).unlink()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args:  # essai sur un fichier local
        for a in args:
            texte, duree = transcrire_fichier(a)
            print(f"{a} ({duree} s) :\n{texte}\n")
        return
    deja = set() if "--tout" in sys.argv else {l["id"] for l in sql("select id from docs where collection = 'transcriptions'")}
    ou = rattachements()
    audios = []
    for l in sql("select id, data from docs where collection = 'pieces' order by maj"):
        d = json.loads(l["data"])
        # Seulement les voix envoyées (rattachées à un avis, un souvenir ou une démarche) : un brouillon reste privé.
        if (d.get("type", "").startswith("audio/") or d["nom"].lower().endswith(AUDIO)) and l["id"] not in deja and l["id"] in ou:
            audios.append((l["id"], d))
    if not audios:
        print("Aucune voix à transcrire.")
        return
    SORTIE.mkdir(parents=True, exist_ok=True)
    for pid, d in audios:
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / d["nom"].replace("/", "_")
            q = pid.replace("'", "''")
            with dest.open("wb") as f:
                for n in range(d["morceaux"]):
                    f.write(bytes.fromhex(sql(f"select hex(data) as h from pieces where id = '{q}' and n = {n}")[0]["h"]))
            texte, duree = transcrire_fichier(dest)
        doc = {"texte": texte, "duree_s": duree, "modele": f"faster-whisper {MODELE}", "langue": "fr",
               "piece": d["nom"], "rattache": ou.get(pid, "non rattachée"), "maj": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        ecrire_d1(pid, doc)
        court = pid.split("~")[0]
        auteur = d.get("par", "").split("@")[0]  # pas d'adresse complète dans le dépôt
        (SORTIE / f"{court}.txt").write_text(
            f"Pièce : {d['nom']} ({duree} s), déposée le {d.get('maj', '')[:10]} par {auteur}\nRattachée à : {doc['rattache']}\n"
            f"Transcription automatique ({doc['modele']}), à relire :\n\n{texte}\n", encoding="utf-8")
        print(f"✓ {d['nom']} -> {doc['rattache']} : {texte[:80]}…")


if __name__ == "__main__":
    main()
