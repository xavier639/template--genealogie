#!/usr/bin/env python3
"""Cherche les endroits où deux côtés de la famille ont pu se croiser.

Usage : python3 outils/croisements.py [--cotes id1,id2,...] [--max 40]

Deux sortes d'indices, tirés de arbre.json (personnes et pistes) :
  1. Nommé dans un acte de l'autre côté : une personne d'un côté apparaît
     (prénom + nom) dans la transcription d'un acte qui ne concerne que des
     personnes d'un autre côté (témoin, parrain, déclarant, voisin...).
  2. Même commune, même époque : des personnes de deux côtés différents
     naissent, se marient, vivent ou meurent dans la même commune à moins de
     30 ans d'écart.

Les côtés : `--cotes`, sinon `familles` de famille.json, sinon les quatre
grands-parents de la personne de départ (`depart`, sinon `racine`).
Les croisements déjà écrits dans `croisements` sont écartés.

Ce ne sont que des pistes : chacune se vérifie sur les actes avant d'être
écrite dans `croisements` (statut prouvé, coïncidence ou piste).
Bibliothèque standard uniquement.
"""
import argparse
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent.parent
ECART = 30          # années au plus entre deux événements pour parler de « même époque »
GRANDE_VILLE = 12   # au-delà de ce nombre de personnes de l'arbre, la commune est sans doute une ville : indice faible
# Les dix plus grandes villes de France : y naître la même décennie ne dit presque rien.
# Ajoute ici les grandes villes de ta famille (en minuscules, sans accent ni tiret).
VILLES = {"paris", "marseille", "lyon", "toulouse", "nice", "nantes", "montpellier", "strasbourg", "bordeaux", "lille"}


def norm(s):
    s = unicodedata.normalize("NFD", s or "")
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower()


def annee(x):
    m = re.search(r"\b(1[0-9]{3}|20[0-9]{2})\b", x or "")
    return int(m.group(1)) if m else None


def commune(lieu):
    """« Saint-Aubin (27), paroisse Notre-Dame » → « saint aubin » ; « Lyon 3e » → « lyon »."""
    if not lieu:
        return None
    l = re.sub(r"\[[^\]]*\]", "", lieu)
    l = re.split(r"[(,;]", l)[0]
    l = re.sub(r"\b\d+(e|er|eme)?\b", "", norm(l))
    l = re.sub(r"[^a-z]+", " ", l).strip()
    return l or None


UNITES = {"un": 1, "une": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8, "neuf": 9,
          "dix": 10, "onze": 11, "douze": 12, "treize": 13, "quatorze": 14, "quinze": 15, "seize": 16,
          "vingt": 20, "vingts": 20, "trente": 30, "quarante": 40, "cinquante": 50, "soixante": 60}


def age_ecrit(texte):
    """« , âgé de trente-neuf ans » → 39 ; « agee de 64 ans » → 64 ; sinon None. Texte déjà normalisé."""
    m = re.match(r"\W{0,4}(?:\w+\W+){0,3}?agee? de ([a-z0-9 -]+?) ans", texte)
    if not m:
        return None
    x = m.group(1).strip()
    if x.isdigit():
        return int(x)
    mots = [w for w in re.split(r"[ -]+", x) if w and w != "et"]
    if not mots or any(w not in UNITES for w in mots):
        return None
    total, i = 0, 0
    while i < len(mots):
        w = mots[i]
        if w == "quatre" and i + 1 < len(mots) and mots[i + 1].startswith("vingt"):
            total += 80; i += 2; continue
        total += UNITES[w]; i += 1
    return total


def charger():
    d = json.loads((DOSSIER / "arbre.json").read_text(encoding="utf-8"))
    fam = DOSSIER / "famille.json"
    f = json.loads(fam.read_text(encoding="utf-8")) if fam.exists() else {}
    return d, f


def cotes_par_defaut(d, f, choix):
    P = {p["id"]: p for p in d["personnes"]}
    if choix:
        return [(i, nom_de(P.get(i, {"id": i}))) for i in choix.split(",")]
    fams = [x for x in f.get("familles") or [] if x.get("depart") in P]
    if fams:
        return [(x["depart"], x.get("nom") or nom_de(P[x["depart"]])) for x in fams]
    dep = f.get("depart") or d.get("depart") or d.get("racine")
    gp = []
    for par in ("pere", "mere"):
        p = P.get((P.get(dep) or {}).get(par))
        for par2 in ("pere", "mere"):
            if p and P.get(p.get(par2)):
                gp.append(p[par2])
    return [(i, "Côté " + P[i].get("nom", "")) for i in gp]


def nom_de(p):
    return ((p.get("prenoms") or "").split(" ")[0] + " " + (p.get("nom") or "")).strip() or p.get("id", "?")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--cotes", help="identifiants des personnes de tête de chaque côté, séparés par des virgules")
    ap.add_argument("--max", type=int, default=40, help="nombre d'indices montrés par sorte (défaut 40)")
    a = ap.parse_args()
    d, f = charger()

    # Personnes et pistes, dans un même dictionnaire
    gens = {p["id"]: p for p in d["personnes"]}
    pour = {}
    for pr in d.get("propositions") or []:
        if pr.get("personne") and pr.get("id"):
            gens[pr["id"]] = dict(pr["personne"], id=pr["id"], sources=pr.get("sources") or [])
            pour[pr["id"]] = pr.get("pour")

    cotes = cotes_par_defaut(d, f, a.cotes)
    if len(cotes) < 2:
        raise SystemExit("Il faut au moins deux côtés : indique --cotes, ou `familles` dans famille.json.")

    # Côté de chaque personne : celui dont elle est l'ancêtre (ou la personne de tête), puis par ses enfants,
    # puis par ses conjoints ; une piste prend le côté de la personne à qui elle se rattache.
    cote = {}
    for k, (tete, _) in enumerate(cotes):
        pile = [tete]
        while pile:
            i = pile.pop()
            if i in cote or i not in gens:
                continue
            cote[i] = k
            pile += [gens[i].get("pere"), gens[i].get("mere")]
    def conj(p):
        return [c.get("id") for grp in (p.get("conjoints") or []) for c in (grp if isinstance(grp, list) else [grp]) if isinstance(c, dict)]

    enfants = defaultdict(list)
    for p in d["personnes"]:
        for par in ("pere", "mere"):
            if p.get(par):
                enfants[p[par]].append(p["id"])
    for _ in range(6):
        for i, p in gens.items():
            if i in cote:
                continue
            for j in [p.get("pere"), p.get("mere"), pour.get(i)] + enfants.get(i, []) + conj(p):
                if j in cote:
                    cote[i] = cote[j]
                    break

    deja = [set(c.get("personnes") or []) for c in d.get("croisements") or []]
    sources_deja = {x for c in d.get("croisements") or [] for x in c.get("sources") or []}

    # La jonction : qui descend de deux côtés (l'enfant du couple qui unit les familles, ses descendants)
    # et ses conjoints. Leur présence dans un même acte ou un même lieu n'est pas un croisement.
    def ascendants(i, vus=None):
        vus = set() if vus is None else vus
        p = gens.get(i)
        if p and i not in vus:
            vus.add(i)
            for par in ("pere", "mere"):
                if p.get(par):
                    ascendants(p[par], vus)
        return vus
    tetes = {t: k for k, (t, _) in enumerate(cotes)}
    jonction = {i for i in gens if len({tetes[x] for x in ascendants(i) if x in tetes}) >= 2}
    jonction |= {c for i in list(jonction) for c in conj(gens[i])}
    for i in jonction:
        cote.pop(i, None)

    def proches(x, y):
        px, py = gens.get(x, {}), gens.get(y, {})
        if y in conj(px) or x in conj(py) or y in (px.get("pere"), px.get("mere")) or x in (py.get("pere"), py.get("mere")):
            return True
        return bool({px.get("pere"), px.get("mere")} & {py.get("pere"), py.get("mere")} - {None})

    def deja_vu(x, y):
        return proches(x, y) or any(x in s and y in s for s in deja)

    def vie(p):
        n, m = annee((p.get("naissance") or {}).get("date")), annee((p.get("deces") or {}).get("date"))
        return (n, m)

    # ---------- 1. Nommé dans un acte de l'autre côté ----------
    proprio = defaultdict(set)
    for i, p in gens.items():
        for s in p.get("sources") or []:
            proprio[s].add(i)
    motifs = {}
    for i, p in gens.items():
        prenom, nom = (p.get("prenoms") or "").split(" ")[0], p.get("nom") or ""
        if i in cote and len(prenom) > 1 and len(nom) > 2:
            motifs[i] = re.compile(r"\b" + re.escape(norm(prenom)) + r"(?:[ -]\w+){0,3} " + re.escape(norm(nom)) + r"s?\b")
    actes = []
    for s in d["sources"]:
        t = s.get("transcription")
        if not t or not proprio.get(s["id"]) or s["id"] in sources_deja:
            continue
        cs = {cote[i] for i in proprio[s["id"]] if i in cote}
        if not cs:
            continue
        tn, an = "".join((norm(c) or " ")[0] for c in t), annee(s.get("titre")) or annee(s["id"])
        if not an or an >= 1945:
            continue   # documents récents ou sans date (livrets, listes) : la famille est déjà unie
        for i, m in motifs.items():
            if cote[i] in cs or i in proprio[s["id"]]:
                continue
            r = m.search(tn)
            if not r:
                continue
            suite = t[r.end():r.end() + 3]
            if re.match(r" [A-ZÉÈ][a-zéèêëîïôû]", suite):
                continue   # le nom continue (« Jean Pierre Martin » pour un Jean Pierre) : autre personne
            n, mo = vie(gens[i])
            if not n:   # naissance inconnue : l'époque se lit sur la naissance des enfants
                ne = [vie(gens[e])[0] for e in enfants.get(i, []) if e in gens and vie(gens[e])[0]]
                if ne and an and not min(ne) - 60 <= an <= max(ne) + 60:
                    continue
            if an and ((n and an < n) or (mo and an > mo + 1) or (n and an > n + 105)):
                continue   # homonyme : pas encore né, déjà mort ou trop vieux
            age = age_ecrit(tn[r.end():r.end() + 90])
            if an and n and age is not None and abs(an - n - age) > 3:
                continue   # l'âge écrit dans l'acte ne colle pas
            if an and n and age is None and not 12 <= an - n <= 95:
                continue
            if any(deja_vu(i, j) for j in proprio[s["id"]]):
                continue
            extrait = t[max(0, r.start() - 90): r.end() + 90].replace("\n", " ")
            actes.append((an or 9999, i, s, extrait))

    # ---------- 0. Un même acte rattaché à deux côtés ----------
    communs = []
    for s in d["sources"]:
        par = defaultdict(set)
        for i in proprio.get(s["id"], ()):
            if i in cote:
                par[cote[i]].add(i)
        an0 = annee(s.get("titre")) or annee(s["id"])
        if len(par) < 2 or s["id"] in sources_deja or not an0 or an0 >= 1945:
            continue
        ks = sorted(par)
        paires = [(x, y) for a_ in range(len(ks)) for b_ in range(a_ + 1, len(ks)) for x in par[ks[a_]] for y in par[ks[b_]] if not deja_vu(x, y)]
        if paires:
            communs.append((annee(s.get("titre")) or annee(s["id"]) or 9999, s, paires[0], len(paires)))

    # ---------- 2. Même commune, même époque ----------
    evts = defaultdict(list)   # commune → [(année, id, quoi, lieu)]
    for i, p in gens.items():
        if i not in cote:
            continue
        for quoi in ("naissance", "bapteme", "deces"):
            e = p.get(quoi)
            for x in (e if isinstance(e, list) else [e]):
                if isinstance(x, dict) and commune(x.get("lieu")):
                    evts[commune(x["lieu"])].append((annee(x.get("date")), i, quoi, x["lieu"]))
        for grp in p.get("conjoints") or []:
            for c in (grp if isinstance(grp, list) else [grp]):
                if isinstance(c, dict) and commune(c.get("lieu")):
                    evts[commune(c["lieu"])].append((annee(c.get("date")), i, "mariage", c["lieu"]))
        for r in p.get("residence") or []:
            if isinstance(r, str) and commune(r):
                evts[commune(r)].append((annee(r), i, "domicile", r))
    lieux = []
    for c, l in evts.items():
        par_cote = defaultdict(list)
        for e in l:
            par_cote[cote[e[1]]].append(e)
        if len(par_cote) < 2:
            continue
        meilleur = None
        ks = sorted(par_cote)
        for x in range(len(ks)):
            for y in range(x + 1, len(ks)):
                for e1 in par_cote[ks[x]]:
                    for e2 in par_cote[ks[y]]:
                        if e1[0] is None or e2[0] is None or deja_vu(e1[1], e2[1]):
                            continue
                        g = abs(e1[0] - e2[0])
                        if g <= ECART and (meilleur is None or g < meilleur[0]):
                            meilleur = (g, e1, e2)
        if meilleur:
            nb = len({e[1] for e in l})
            recent = min(meilleur[1][0], meilleur[2][0]) >= 1945
            lieux.append((nb > GRANDE_VILLE or recent or c in VILLES, meilleur[0], c, meilleur, nb))
    lieux.sort(key=lambda x: (x[0], x[1]))

    # ---------- Rapport ----------
    def qui(i):
        p = gens[i]
        n, m = vie(p)
        return f"{nom_de(p)} ({n or '?'}–{m or ''}, {cotes[cote[i]][1]}{', piste' if i in pour else ''}) [{i}]"

    print("# Croisements possibles entre les côtés de la famille\n")
    print("Côtés : " + " · ".join(f"{n} [{t}]" for t, n in cotes))
    print(f"Déjà écrits dans `croisements` (écartés) : {len(deja)}\n")
    print(f"## 0. Un même acte rattaché à deux côtés ({len(communs)})\n")
    print("Le plus sûr : l'acte nomme déjà des personnes des deux côtés (actes d'avant 1945). Dire qui fait quoi dans l'acte.\n")
    for an, s, (x, y), n in sorted(communs, key=lambda c: c[0])[: a.max]:
        print(f"- « {s.get('titre')} » [{s['id']}] : {qui(x)} et {qui(y)}" + (f" (+{n - 1} autres paires)" if n > 1 else ""))
    print(f"\n## 1. Nommé dans un acte de l'autre côté ({len(actes)})\n")
    print("Indice fort si c'est bien la même personne (âge, métier, domicile) : à vérifier sur l'image de l'acte.\n")
    for an, i, s, ex in sorted(actes, key=lambda x: x[0])[: a.max]:
        print(f"- {qui(i)} dans « {s.get('titre')} » [{s['id']}] : …{ex}…")
    print(f"\n## 2. Même commune, même époque ({len(lieux)})\n")
    print(f"Écart de {ECART} ans au plus. Les grandes villes (plus de {GRANDE_VILLE} personnes de l'arbre) et les événements après 1945 sont en fin de liste : indice faible.\n")
    for ville, g, c, (g, e1, e2), nb in lieux[: a.max]:
        print(f"- {e1[3]}{' (indice faible)' if ville else ''} : {qui(e1[1])}, {e1[2]} {e1[0]} ; {qui(e2[1])}, {e2[2]} {e2[0]} (écart {g} ans, {nb} personnes de l'arbre dans cette commune)")


if __name__ == "__main__":
    main()
