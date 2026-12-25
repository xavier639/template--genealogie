#!/usr/bin/env python3
"""Contrôles de cohérence des preuves. Avertissements seulement : rien n'est modifié.

Usage : python3 outils/controles.py    (liste complète, fiche par fiche)

construire.py en affiche le résumé (seulement ce qui n'est pas à zéro). Ces chiffres se
relisent sur les actes : on ne change pas une fiabilité ou une certitude pour les faire baisser.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import json
import re
from pathlib import Path

# Fourchette de certitude attendue pour chaque fiabilité (barème du skill, « Règles de vérité »).
ECHELLE = {
    "prouve": (95, 100),
    "probable": (70, 94),
    "hypothese": (20, 69),
    "tradition": (0, 39),
}
CRITERES = ("direct", "concordance", "identite", "conflits", "coherence")
ACTE = re.compile(r"actes/[^\s\"'<>\\]+?\.(?:jpe?g|png|pdf|webp|tiff?)", re.I)
EXT_IMAGE = {".jpg", ".jpeg", ".png", ".pdf", ".webp", ".tif", ".tiff"}


def normaliser_chemin(dossier, chemin):
    """Chemin relatif actes/... s'il pointe bien vers un fichier du dossier, sinon None."""
    if not isinstance(chemin, str):
        return None
    brut = chemin.strip().rstrip(").,;:»")
    if not brut.startswith("actes/") or ".." in Path(brut).parts:
        return None
    cible = (Path(dossier) / brut).resolve()
    try:
        cible.relative_to((Path(dossier) / "actes").resolve())
    except ValueError:
        return None
    if cible.is_file():
        return brut
    return None


def chemins_dans(obj):
    vus = []
    for m in ACTE.findall(json.dumps(obj, ensure_ascii=False)):
        m = m.rstrip(").,;:»")
        if m not in vus:
            vus.append(m)
    return vus


def cites_texte(source):
    sans = {k: v for k, v in source.items() if k != "fichiers"}
    return chemins_dans(sans)


def _images_source(source, dossier):
    trouves = []
    for f in list(source.get("fichiers") or []) + cites_texte(source):
        ok = normaliser_chemin(dossier, f)
        if ok and ok not in trouves:
            trouves.append(ok)
    return trouves


def collecter(d, dossier):
    dossier = Path(dossier)
    personnes = d["personnes"] if isinstance(d["personnes"], list) else list(d["personnes"].values())
    by_id = {p["id"]: p for p in personnes}
    ids = set(by_id) | {x.get("id") for x in d.get("propositions", [])}
    sources = {s["id"]: s for s in d.get("sources", [])}

    prouve_sans_image = []
    hors = []
    niveau = []
    criteres = []
    for p in personnes:
        fiab = p.get("fiabilite")
        if fiab == "prouve":
            images = []
            for sid in p.get("sources") or []:
                s = sources.get(sid)
                if not s:
                    continue
                for f in _images_source(s, dossier):
                    if f not in images:
                        images.append(f)
            if not images:
                prouve_sans_image.append(p["id"])
            g = p.get("grille") if isinstance(p.get("grille"), dict) else {}
            if g.get("niveau") not in ("prouve", "prouvé"):
                niveau.append((p["id"], g.get("niveau")))
            mauvais = {}
            for k in CRITERES:
                v = (g.get(k) or ["?"])[0]
                if v not in ("oui", "sans objet"):
                    mauvais[k] = v
            if mauvais:
                criteres.append((p["id"], mauvais))
        bande = ECHELLE.get(fiab)
        c = p.get("certitude")
        if bande and (not isinstance(c, int) or not bande[0] <= c <= bande[1]):
            hors.append((p["id"], fiab, c, bande))

    citees_hors = []
    tous_fichiers = set()
    tous_textes = set()
    for s in d.get("sources", []):
        for f in s.get("fichiers") or []:
            tous_fichiers.add(f)
        for c in cites_texte(s):
            tous_textes.add(c)
            if c not in (s.get("fichiers") or []) and normaliser_chemin(dossier, c):
                citees_hors.append((s["id"], c))

    sur_disque = set()
    actes = dossier / "actes"
    if actes.is_dir():
        for p in actes.rglob("*"):
            if p.is_file() and p.suffix.lower() in EXT_IMAGE:
                sur_disque.add(p.relative_to(dossier).as_posix())
    orphelines = sorted(sur_disque - tous_fichiers - tous_textes)
    introuvables = []
    for s in d.get("sources", []):
        for c in cites_texte(s):
            if c not in (s.get("fichiers") or []) and not normaliser_chemin(dossier, c):
                introuvables.append((s["id"], c))

    non_recip = []
    for p in personnes:
        for lien in p.get("conjoints") or []:
            if not isinstance(lien, dict) or "id" not in lien:
                continue
            autre = lien["id"]
            o = by_id.get(autre)
            if o is None:
                continue  # identifiant absent : erreur de structure, déjà bloquante
            if not any(isinstance(x, dict) and x.get("id") == p["id"] for x in (o.get("conjoints") or [])):
                non_recip.append((p["id"], autre))

    demarches = []
    for dem in d.get("demarches", []):
        for pid in dem.get("personnes") or []:
            if pid not in ids:
                demarches.append((dem.get("id"), pid))

    return {
        "prouve_sans_image": prouve_sans_image,
        "certitude_hors_echelle": hors,
        "grille_niveau": niveau,
        "grille_criteres": criteres,
        "images_citees_hors_fichiers": citees_hors,
        "images_orphelines": orphelines,
        "chemins_cites_introuvables": introuvables,
        "conjoints_non_reciproques": non_recip,
        "demarches_personnes_absentes": demarches,
    }


LIBELLES = {
    "prouve_sans_image": "fiche(s) « prouve » sans image dans actes/",
    "certitude_hors_echelle": "certitude(s) qui ne vont pas avec la fiabilité",
    "grille_niveau": "fiche(s) « prouve » dont le niveau de la grille dit autre chose",
    "grille_criteres": "fiche(s) « prouve » avec un critère de la grille à « non » ou absent",
    "images_citees_hors_fichiers": "image(s) citée(s) dans le texte d'une source, absente(s) de son champ « fichiers »",
    "images_orphelines": "image(s) dans actes/ qu'aucune source ne cite",
    "chemins_cites_introuvables": "image(s) citée(s) mais introuvable(s) dans actes/",
    "conjoints_non_reciproques": "lien(s) de conjoint noté(s) d'un seul côté",
    "demarches_personnes_absentes": "personne(s) citée(s) par une démarche et absente(s) de l'arbre",
}


def afficher(rapport, detail=False):
    """Une ligne par écart trouvé ; rien à dire si tout est à zéro."""
    trouves = [k for k in LIBELLES if rapport[k]]
    if not trouves:
        print("Contrôles des preuves : rien à signaler.")
        return
    print("Contrôles des preuves (à relire, rien n'est modifié ; détail : python3 outils/controles.py) :")
    for k in trouves:
        print(f"- {len(rapport[k])} {LIBELLES[k]}")
        if detail:
            for v in rapport[k]:
                print("    " + (v if isinstance(v, str) else " · ".join(str(x) for x in v)))


if __name__ == "__main__":
    R = Path(__file__).resolve().parent.parent
    afficher(collecter(json.loads((R / "arbre.json").read_text(encoding="utf-8")), R), detail=True)
