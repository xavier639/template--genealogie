#!/usr/bin/env python3
"""Prépare le message « ce qu'on a trouvé cette semaine », à envoyer à la famille.

Usage : python3 outils/resume_semaine.py [--jours 7] [--site https://<projet>.pages.dev]

Compare arbre.json à sa version d'il y a N jours (historique git) et écrit un
message court, prêt à coller dans WhatsApp ou un e-mail : nouvelles personnes,
pistes confirmées, actes lus, croisements, puis le lien vers la question du jour
(adresse du site : --site, ou `adresse_site` dans famille.json ; sans adresse, le
message part sans lien). Claude n'envoie rien : le message part de la personne.
Bibliothèque standard uniquement.
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
import argparse
import json
import subprocess
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent.parent
SITE = (json.loads((DOSSIER / "famille.json").read_text(encoding="utf-8")).get("adresse_site") or "") if (DOSSIER / "famille.json").exists() else ""


def version(jours):
    h = subprocess.run(["git", "log", f"--before={jours} days ago", "-1", "--format=%H", "--", "arbre.json"],
                       cwd=DOSSIER, capture_output=True, text=True, encoding="utf-8").stdout.strip()
    if not h:
        return None, None
    brut = subprocess.run(["git", "show", f"{h}:arbre.json"], cwd=DOSSIER, capture_output=True, text=True, encoding="utf-8").stdout
    date = subprocess.run(["git", "log", "-1", "--format=%ad", "--date=format:%d/%m", h], cwd=DOSSIER, capture_output=True, text=True, encoding="utf-8").stdout.strip()
    return json.loads(brut), date


def nom(p):
    return f"{(p.get('prenoms') or '').split(' ')[0]} {p.get('nom') or ''}".strip()


def annee(e):
    return str((e or {}).get("date") or "")[:4]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--jours", type=int, default=7)
    ap.add_argument("--site", default=SITE)
    a = ap.parse_args()
    d = json.loads((DOSSIER / "arbre.json").read_text(encoding="utf-8"))
    avant, depuis = version(a.jours)
    if avant is None:
        raise SystemExit(f"Pas de version de l'arbre vieille de {a.jours} jours dans l'historique.")

    ids_avant = {p["id"] for p in avant["personnes"]}
    pistes_avant = {p["id"] for p in avant.get("propositions") or []}
    nouveaux = [p for p in d["personnes"] if p["id"] not in ids_avant]
    confirmes = [p for p in nouveaux if p["id"] in pistes_avant]
    entres = [p for p in nouveaux if p["id"] not in pistes_avant]
    actes = len([s for s in d["sources"] if s.get("transcription")]) - len([s for s in avant["sources"] if s.get("transcription")])
    crois = [c for c in d.get("croisements") or [] if c["id"] not in {x["id"] for x in avant.get("croisements") or []}]
    nouvelles_pistes = len({p["id"] for p in d.get("propositions") or []} - pistes_avant - {p["id"] for p in nouveaux})

    def liste(l, n=4):
        t = [f"{nom(p)}" + (f" ({annee(p.get('naissance'))})" if annee(p.get("naissance")) else "") for p in l[:n]]
        return ", ".join(t) + (f" et {len(l) - n} autres" if len(l) > n else "")

    lignes = [f"Des nouvelles de l'arbre depuis le {depuis} :"]
    if entres:
        lignes.append(f"- {len(entres)} personne{'s' if len(entres) > 1 else ''} de plus dans l'arbre : {liste(entres)}.")
    if confirmes:
        lignes.append(f"- {len(confirmes)} piste{'s' if len(confirmes) > 1 else ''} confirmée{'s' if len(confirmes) > 1 else ''} par les actes : {liste(confirmes)}.")
    if actes > 0:
        lignes.append(f"- {actes} acte{'s' if actes > 1 else ''} lu{'s' if actes > 1 else ''} et recopié{'s' if actes > 1 else ''} dans les archives.")
    if nouvelles_pistes > 0:
        lignes.append(f"- {nouvelles_pistes} nouvelle{'s' if nouvelles_pistes > 1 else ''} piste{'s' if nouvelles_pistes > 1 else ''} à vérifier.")
    for c in crois:
        lignes.append(f"- Nouvelle histoire : {c.get('titre')}. {c.get('en_bref') or ''}".rstrip())
    if len(lignes) == 1:
        lignes.append("- Peu de nouveautés cette semaine : les recherches en cours n'ont pas encore abouti.")
    if a.site:
        site = a.site.rstrip("/")
        lignes += ["", "Tu peux nous aider en une minute : la question du jour est ici",
                   f"{site}/#q=jour", "", f"Et tout l'arbre : {site}"]
    print("\n".join(lignes))


if __name__ == "__main__":
    main()
