#!/usr/bin/env python3
"""Repère les histoires à raconter chez les ancêtres directs.

Deux listes, écrites dans recherches/histoires-a-raconter.md :

1. Déjà su, pas encore raconté : un mot « à histoire » (accident, guerre,
   métier rare, départ, enfant naturel…) se trouve dans les sources ou les
   notes d'un ancêtre, mais pas dans ses anecdotes (ce que montre l'onglet
   Histoires).
2. À chercher : les ancêtres pour qui une source « à histoires » a de bonnes
   chances de répondre (matricule pour les hommes nés 1867-1921, recensement
   1836-1946, annuaires et listes de Paris, successions), sans en avoir encore.

Rien n'est écrit dans arbre.json : c'est une liste de travail, à relire.
Usage : python3 outils/histoires_potentiel.py [--base ID]
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
import argparse
import json
import re
import unicodedata
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent

# Mot repéré (sans accents, minuscules) -> thème montré dans la liste.
THEMES = {
    "Accident, mort violente": r"foudr|noy[ea]|accident|incendi|ecras|tue par|assassin|suicid|mort subit|trouve mort|chute",
    "Guerre, armée": r"mort pour la france|soldat|militaire|regiment|blesse|prisonnier|captiv|deport|resistan|campagne de|grenadier|mobilise|reforme|matricule",
    "Épidémie, misère": r"cholera|epidemi|variole|typhus|grippe espagnole|hospice|asile|mendian|indigent|enfant trouve|abandonn|mis en nourrice",
    "Naissance hors mariage": r"enfant naturel|fils naturel|fille naturelle|pere inconnu|reconnu par (son|sa|ses|le|la)|legitime par (le|leur|ce|present)",
    "Départ, migration": r"amerique|algerie|argentine|canada|emigr|parti pour|chez ses maitres|en garni|monte a paris",
    "Métier à raconter": r"cafetier|cabaretier|aubergiste|marchand de vin|limonadier|meunier|garde[- ]chasse|garde champetre|gendarme|douanier|instituteur|institutrice|maitre d.ecole|sage[- ]femme|forgeron|marechal[- ]ferrant|tisserand|sabotier|charron|berger|cocher|cheminot|chemins de fer|mineur|tailleur de pierre|nourrice|domestique|chauffeur|marin|pecheur",
    "Justice, argent": r"tribunal correctionnel|condamn|proces|faillite|saisie|testament|inventaire apres deces|succession de",
    "Famille hors norme": r"jumea|remari|trois fois|divorc|centenaire|secondes? noces|troisiemes noces|quatriemes noces",
}
SOURCE_HISTOIRE = r"recensement|matricule|succession|notari|contrat de mariage|inventaire|journal|gallica|retronews|annuaire|liste electorale|bottin"


def plat(t):
    t = unicodedata.normalize("NFD", str(t or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", t)


def annee(e):
    m = re.match(r"(\d{4})", (e or {}).get("date", "") if isinstance(e, dict) else "")
    return int(m.group(1)) if m else None


def lieu(e):
    return (e or {}).get("lieu", "") if isinstance(e, dict) else ""


def sosa(personnes, base):
    """Numéros Sosa des ancêtres de base (fiches seulement)."""
    so, file = {base: 1}, [base]
    while file:
        i = file.pop()
        p = personnes.get(i)
        if not p:
            continue
        for cle, k in (("pere", 0), ("mere", 1)):
            j = p.get(cle)
            if j and j in personnes and j not in so:
                so[j] = so[i] * 2 + k
                file.append(j)
    return so


def extrait(texte, motif, large=90):
    """Le passage du texte d'origine autour du premier mot trouvé."""
    t = re.sub(r"\s+", " ", str(texte))
    m = re.search(motif, plat(t))
    if not m:
        return ""
    a, b = max(0, m.start() - large), min(len(t), m.end() + large)
    return ("…" if a else "") + t[a:b].strip() + ("…" if b < len(t) else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=None)
    args = ap.parse_args()
    d = json.loads((RACINE / "arbre.json").read_text(encoding="utf-8"))
    P = {p["id"]: p for p in d["personnes"]}
    S = {s["id"]: s for s in d["sources"]}
    famille = RACINE / "famille.json"
    depart = json.loads(famille.read_text(encoding="utf-8")).get("depart") if famille.is_file() else None
    base = args.base or next((i for i in (depart, d.get("depart"), d.get("racine")) if i in P), None)
    if base not in P:
        print("L'arbre n'a pas encore de personne de départ : rien à chercher.")
        return
    so = sosa(P, base)
    # Une source partagée par beaucoup de fiches (livret, notoriété, papier de famille) ne dit rien de précis sur chacune.
    partage = {}
    for p in d["personnes"]:
        for sid in p.get("sources", []):
            partage[sid] = partage.get(sid, 0) + 1

    deja, chercher = [], []
    for i, n in sorted(so.items(), key=lambda x: x[1]):
        if n < 4 or P[i].get("vivant"):  # les proches : leur histoire se raconte en famille.
            continue
        p = P[i]
        nom = f"{p.get('prenoms', '')} {p.get('nom', '')}".strip()
        anec = plat(" ".join(a if isinstance(a, str) else json.dumps(a, ensure_ascii=False) for a in p.get("anecdotes", [])))
        textes = [("note", p.get("notes", "")), ("profession", p.get("profession", ""))]
        for sid in p.get("sources", []):
            if partage.get(sid, 0) > 3:
                continue
            s = S.get(sid) or {}
            textes.append((sid, " ".join(str(s.get(k, "")) for k in ("titre", "detail", "transcription"))))
        trouve = {}
        for theme, motif in THEMES.items():
            for ou, t in textes:
                if re.search(motif, plat(t)):
                    mots = [m.group(0) for m in re.finditer(motif, plat(t))]
                    if any(m and m in anec for m in mots):
                        break  # déjà raconté
                    trouve[theme] = (ou, extrait(t, motif))
                    break
        if len(trouve) >= 1:
            deja.append((n, i, nom, trouve, bool(p.get("anecdotes"))))

        # Potentiel des sources à histoires
        nai, dec = annee(p.get("naissance")), annee(p.get("deces"))
        srcs = plat(" ".join(" ".join(str((S.get(x) or {}).get(k, "")) for k in ("titre", "detail")) for x in p.get("sources", [])))
        idees = []
        if p.get("sexe") == "M" and nai and 1867 <= nai <= 1921 and "matricule" not in srcs:
            idees.append(f"registre matricule (classe {nai + 20})")
        vie = [a for a in (nai, dec) if a]
        if vie and max(vie) >= 1836 and min(vie) <= 1946 and "recensement" not in srcs:
            idees.append("recensements (foyer, domestiques, voisins)")
        lieux = plat(" ".join([lieu(p.get("naissance")), lieu(p.get("deces")), lieu(p.get("mariage")), p.get("notes", "")]))
        if re.search(r"paris|seine|boulogne|montreuil|vincennes|saint-denis|levallois|clichy|ivry|kremlin", lieux) and not re.search(r"annuaire|electorale|bottin", srcs):
            idees.append("annuaires et listes électorales de Paris")
        if dec and dec >= 1800 and not re.search(r"succession|notari|inventaire|testament", srcs):
            idees.append("table des successions (bureau du dernier domicile)")
        if idees:
            poids = len(idees) + (2 if any("matricule" in x for x in idees) else 0) + (1 if "Paris" in " ".join(idees) else 0)
            chercher.append((poids, n, i, nom, nai, dec, idees))

    chercher.sort(key=lambda x: (-x[0], x[1]))
    deja.sort(key=lambda x: (-len(x[3]), x[0]))
    L = ["# Histoires à raconter (liste de travail)", "",
         f"Produit par `outils/histoires_potentiel.py` à partir d'`arbre.json` (ancêtres de `{base}`, Sosa 4 et plus).",
         "Rien n'est écrit dans l'arbre. Un mot repéré n'est pas une preuve : relire la source avant d'écrire une anecdote.", "",
         "## 1. Déjà su, pas encore raconté", "",
         "Le mot est dans une source ou une note de la fiche, pas dans ses anecdotes (onglet Histoires).", ""]
    for n, i, nom, trouve, a_anec in deja:
        L.append(f"- **Sosa {n} · {nom}** (`{i}`){'' if a_anec else ' · aucune anecdote encore'}")
        for theme, (ou, ext) in trouve.items():
            L.append(f"  - {theme} ({ou}) : {ext}")
    L += ["", "## 2. À chercher dans les sources à histoires", "",
          "Classé par nombre de pistes ; le matricule compte double (portrait, domiciles, guerre). Méthode : `.claude/skills/genealogie/references/sources-histoires.md`.", ""]
    for poids, n, i, nom, nai, dec, idees in chercher:
        L.append(f"- **Sosa {n} · {nom}** ({nai or '?'}-{dec or '?'}) : " + " ; ".join(idees))
    out = RACINE / "recherches" / "histoires-a-raconter.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"{len(deja)} ancêtres avec des faits non racontés, {len(chercher)} avec des sources à ouvrir -> {out.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
