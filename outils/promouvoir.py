#!/usr/bin/env python3
"""promouvoir.py <piste> <regle> [direct] [concordance]

Transforme une piste en personne « prouve » (règle des deux actes).

Rôles acceptés :
- pere / mere : la personne promue devient le père ou la mère de `pour` ;
- fratrie : elle reçoit le père et la mère de `pour` (les deux doivent être
  des fiches existantes : les deux actes lus doivent nommer ces parents) ;
- enfant : `pour` devient son père ou sa mère selon le sexe de `pour`.
Le rôle conjoint reste refusé (lien d'union, pas de filiation).

La promotion est refusée si les sources de la piste
n'apportent pas au moins deux sources distinctes, chacune portant au moins
une image réellement présente dans `actes/`. Deux pages d'un même acte
(`_p1`, `_p2`) ne comptent que pour une source. Le texte libre des paramètres
ne compte pas comme preuve : il ne fait que remplir la phrase de la grille.

Champ ajouté, sans rien retirer aux fiches déjà promues :
- sur la personne : `provenance` = {type, date, regle, actes: [{source, fichier}]}
- sur chaque source qui a fourni une image : `provenance` = {type: "image-acte", fichiers}
  (clé facultative ; les sources anciennes n'en ont pas, la page l'ignore)

Un fait (naissance, décès, union) peut porter plus tard le même objet
`provenance` {source, fichier}. On ne le remplit pas ici : choisir quel acte
prouve quel fait reste une relecture, pas un calcul.

À lancer seulement quand la règle de validation est remplie (voir le skill).
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import datetime
import json
import sys
from pathlib import Path

from ecrire import ecrire
from controles import cites_texte, normaliser_chemin

RACINE = Path(__file__).resolve().parent.parent


class Refus(SystemExit):
    def __init__(self, message):
        super().__init__(message)


def actes_probants(piste, sources, dossier):
    """[(id de source, chemin actes/...)] : images présentes sur le disque.

    Une source peut apporter plusieurs pages du même acte. Le compte qui
    autorise la promotion est le nombre de sources distinctes, pas le nombre
    de fichiers.
    """
    vus = []
    deja = set()
    for sid in piste.get("sources") or []:
        s = sources.get(sid)
        if not s:
            continue
        chemins = []
        for f in list(s.get("fichiers") or []) + cites_texte(s):
            ok = normaliser_chemin(dossier, f)
            if ok and ok not in chemins:
                chemins.append(ok)
        for f in chemins:
            cle = (sid, f)
            if cle not in deja:
                deja.add(cle)
                vus.append(cle)
    return vus


def poser_provenance_sources(sources, preuves):
    par = {}
    for sid, fichier in preuves:
        par.setdefault(sid, [])
        if fichier not in par[sid]:
            par[sid].append(fichier)
    for sid, fichiers in par.items():
        s = sources[sid]
        bloc = s.get("provenance")
        if not isinstance(bloc, dict):
            s["provenance"] = {"type": "image-acte", "fichiers": list(fichiers)}
            continue
        deja = list(bloc.get("fichiers") or [])
        for f in fichiers:
            if f not in deja:
                deja.append(f)
        bloc["fichiers"] = deja
        bloc.setdefault("type", "image-acte")


def promouvoir(arbre, pid, regle, direct, conc, dossier, aujourd_hui=None):
    aujourd_hui = aujourd_hui or datetime.date.today()
    personnes = arbre["personnes"]
    isd = isinstance(personnes, dict)
    P = {q["id"]: q for q in (personnes.values() if isd else personnes)}
    x = next((y for y in arbre["propositions"] if y["id"] == pid), None)
    if x is None:
        raise Refus(f"Piste introuvable : {pid}")
    role = x.get("role")
    if role not in ("pere", "mere", "fratrie", "enfant"):
        raise Refus(f"On ne promeut ainsi qu'un père, une mère, un frère, une sœur ou un enfant (rôle : {role}).")
    voisin = P.get(x.get("pour"))
    if voisin is None:
        raise Refus(f"Personne de référence introuvable : {x.get('pour')}")
    if role == "fratrie" and not (voisin.get("pere") in P and voisin.get("mere") in P):
        raise Refus(
            f"Refus de promouvoir {pid} : {voisin['id']} n'a pas ses deux parents en fiches. "
            "Un frère ou une sœur ne se rattache qu'à des parents déjà prouvés.")
    if role == "enfant" and voisin.get("sexe") not in ("M", "F"):
        raise Refus(f"Refus de promouvoir {pid} : sexe de {voisin['id']} inconnu, impossible de savoir s'il est père ou mère.")
    sources = {s["id"]: s for s in arbre["sources"]}
    preuves = actes_probants(x, sources, dossier)
    sources_avec_image = {sid for sid, _ in preuves}
    if len(sources_avec_image) < 2 or len({f for _, f in preuves}) < 2:
        liste = ", ".join(f"{sid} ({f})" for sid, f in preuves) or "aucune"
        raise Refus(
            f"Refus de promouvoir {pid} en « prouve ».\n"
            "Il faut au moins deux sources distinctes portant chacune au moins une image "
            "présente dans actes/ (champ fichiers, ou chemin actes/... déjà écrit dans la source). "
            "Deux pages d'un même acte ne comptent que pour une source.\n"
            f"Sources avec image : {len(sources_avec_image)}. Images trouvées : {liste}.\n"
            "La même image citée par deux sources ne compte qu'une fois.\n"
            "Un texte libre en paramètre ne remplace pas ces fichiers."
        )
    enfant = P[x["pour"]]
    if pid in P:
        raise Refus(f"Refus de promouvoir {pid} : une fiche porte déjà cet identifiant.")
    if role in ("pere", "mere") and enfant.get(role) and enfant[role] != pid:
        raise Refus(f"Refus de promouvoir {pid} : {enfant['id']} a déjà un parent à cette place ({enfant[role]}). À trancher d'abord.")
    conflits = (x.get("grille") or {}).get("conflits") or []
    if conflits and conflits[0] == "non":
        raise Refus(f"Refus de promouvoir {pid} : la piste porte un conflit non levé ({' '.join(conflits[1:])}). "
                    "Le résoudre sur un acte, puis mettre à jour sa grille.")
    arbre["propositions"].remove(x)
    p = dict(x["personne"])
    p.update({
        "id": pid,
        "branche": enfant.get("branche"),
        "fiabilite": "prouve",
        "certitude": 100,
        "valide_claude": True,
        "pourquoi": x.get("pourquoi", ""),
        "validation_auto": {"date": aujourd_hui.isoformat(), "regle": regle},
        "sources": x.get("sources", []),
        "grille": {
            "direct": ["oui", direct],
            "concordance": ["oui", conc],
            "identite": ["oui", "Noms lus sans doute"],
            "conflits": ["oui", "Aucune contradiction"],
            "coherence": ["oui", "Dates compatibles"],
            "niveau": "prouve",
        },
        "provenance": {
            "type": "promotion",
            "date": aujourd_hui.isoformat(),
            "regle": regle,
            "actes": [{"source": sid, "fichier": f} for sid, f in preuves],
        },
    })
    p["notes"] = (p.get("notes", "") + f" Validé(e) par la règle le {aujourd_hui:%d/%m/%Y} ; la personne peut l'annuler.").strip()
    poser_provenance_sources(sources, preuves)
    if isd:
        personnes[pid] = p
    else:
        personnes.append(p)
    if role == "fratrie":
        p["pere"], p["mere"] = enfant["pere"], enfant["mere"]
        return p
    if role == "enfant":
        p["pere" if enfant["sexe"] == "M" else "mere"] = enfant["id"]
        return p
    enfant[role] = pid
    autre = enfant.get("mere" if role == "pere" else "pere")
    if autre in P or autre == pid:
        o = P.get(autre)
        if o:
            p.setdefault("conjoints", [])
            if not any(c.get("id") == autre for c in p["conjoints"]):
                p["conjoints"].append({"id": autre})
            o.setdefault("conjoints", [])
            if not any(c.get("id") == pid for c in (o["conjoints"] or [])):
                o["conjoints"] = (o["conjoints"] or []) + [{"id": pid}]
    return p


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) < 2:
        print(__doc__)
        return 2
    pid, regle = argv[0], argv[1]
    direct = argv[2] if len(argv) > 2 else "Acte original lu qui énonce le lien"
    conc = argv[3] if len(argv) > 3 else "Second acte original lu qui énonce le lien"
    chemin = RACINE / "arbre.json"
    arbre = json.loads(chemin.read_text(encoding="utf-8"))
    try:
        promouvoir(arbre, pid, regle, direct, conc, RACINE)
    except Refus as e:
        print(e)
        return 1
    ecrire(chemin, json.dumps(arbre, ensure_ascii=False, indent=1))
    print("promu", pid)
    return 0


if __name__ == "__main__":
    sys.exit(main())
