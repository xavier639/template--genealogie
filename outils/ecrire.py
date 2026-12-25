"""Écriture sûre : le fichier d'origine reste intact tant que le nouveau n'est pas complet."""
import os
from pathlib import Path


def ecrire(chemin, texte):
    chemin = Path(chemin)
    tmp = chemin.with_name(f".{chemin.name}.{os.getpid()}.tmp")
    try:
        with tmp.open("w", encoding="utf-8") as f:
            f.write(texte)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, chemin)
    finally:
        tmp.unlink(missing_ok=True)
