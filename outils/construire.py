#!/usr/bin/env python3
"""Construit arbre.html à partir de arbre.json et famille.json.

Usage : python3 outils/construire.py

Vérifie d'abord que les données se tiennent (identifiants uniques, parents,
conjoints, sources et fichiers qui existent), puis insère les données dans le
modèle de page. Marche aussi avec un arbre vide (la page affiche alors un accueil).
À la fin, indique la taille du dossier et prévient bien avant les limites de
GitHub et de Cloudflare. Bibliothèque standard uniquement (Pillow pour les vignettes).
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

VERSION_ARBRE = "2026.12-k7q2"  # version du format de l'arbre

ICI = Path(__file__).resolve().parent
DOSSIER = ICI.parent
FIABILITES = {"prouve", "probable", "famille", "hypothese", "tradition"}
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")


def verifier(d):
    erreurs = []
    ids = [p["id"] for p in d["personnes"]]
    personnes = set(ids)
    if len(ids) != len(personnes):
        doublons = sorted({i for i in ids if ids.count(i) > 1})
        erreurs.append(f"identifiants en double : {doublons}")
    # « conjoints » doit être une liste de {"id": ...} ; un texte libre bloque toute la page
    # Pour une piste, écrire le conjoint en texte dans « union ».
    for x in d["personnes"] + [pr["personne"] for pr in d.get("propositions", [])]:
        c = x.get("conjoints")
        if c is not None and (not isinstance(c, list) or any(not isinstance(e, dict) or "id" not in e for e in c)):
            erreurs.append(f"conjoints mal formés pour {x.get('prenoms')} {x.get('nom')} : utiliser une liste de {{'id': ...}} ou le champ « union »")
    sources = {s["id"] for s in d["sources"]}
    traditions = {t["id"] for t in d.get("traditions", [])}
    if personnes and d.get("racine") not in personnes:
        erreurs.append(f"personne de départ (« racine ») inconnue : {d.get('racine')} ; mettre l'identifiant de la personne qui fait l'arbre")
    for p in d["personnes"]:
        qui = p["id"]
        c = p.get("certitude")
        if not isinstance(c, int) or not 0 <= c <= 100:
            erreurs.append(f"{qui} : certitude manquante ou hors de 0-100")
        if not p.get("pourquoi"):
            erreurs.append(f"{qui} : la raison de la certitude (pourquoi) manque")
        for ev in ("naissance", "deces"):
            dt = (p.get(ev) or {}).get("date")
            if dt and not DATE.match(dt):
                erreurs.append(f"{qui} : date de {ev} « {dt} » à écrire AAAA, AAAA-MM ou AAAA-MM-JJ (mettre approx: true pour « vers »)")
        if p.get("fiabilite") not in FIABILITES:
            erreurs.append(f"{qui} : fiabilité « {p.get('fiabilite')} » inconnue")
        for role in ("pere", "mere"):
            if p.get(role) and p[role] not in personnes:
                erreurs.append(f"{qui} : {role} « {p[role]} » absent de la liste")
        for c in p.get("conjoints", []):
            if c["id"] not in personnes:
                erreurs.append(f"{qui} : conjoint « {c['id']} » absent de la liste")
        for s in p.get("sources", []):
            if s not in sources:
                erreurs.append(f"{qui} : source « {s} » absente de la liste")
        an = p.get("anecdotes")
        if an is not None and (not isinstance(an, list) or not all(isinstance(a, str) and a.strip() for a in an)):
            erreurs.append(f"{qui} : « anecdotes » doit être une liste de phrases")
        # Biographie : des paragraphes, chacun appuyé sur au moins une source de la liste.
        bio = p.get("biographie")
        if bio is not None:
            pars = bio.get("paragraphes") if isinstance(bio, dict) else None
            if not pars or not isinstance(pars, list):
                erreurs.append(f"{qui} : « biographie » doit avoir une liste « paragraphes »")
            else:
                if not DATE.match(str(bio.get("redigee", ""))):
                    erreurs.append(f"{qui} : biographie sans date de rédaction (« redigee » AAAA-MM-JJ)")
                for i, pa in enumerate(pars, 1):
                    if not (isinstance(pa, dict) and isinstance(pa.get("texte"), str) and pa["texte"].strip()):
                        erreurs.append(f"{qui} : biographie, paragraphe {i} sans texte")
                        continue
                    if not pa.get("sources"):
                        erreurs.append(f"{qui} : biographie, paragraphe {i} sans source (règle : rien sans source)")
                    for s in pa.get("sources", []):
                        if s not in sources:
                            erreurs.append(f"{qui} : biographie, paragraphe {i} : source « {s} » absente de la liste")
        if p.get("tradition") and p["tradition"] not in traditions:
            erreurs.append(f"{qui} : récit « {p['tradition']} » absent de la liste")
    for s in d["sources"]:
        for f in s.get("fichiers", []):
            if not (DOSSIER / f).is_file():
                erreurs.append(f"source {s['id']} : fichier manquant {f}")
    # Une piste peut porter sur une personne ou sur une autre piste (ses parents, ou ses frères et sœurs).
    pistes = {x.get("id") for x in d.get("propositions", [])}
    ids_pistes = [x.get("id") for x in d.get("propositions", [])]
    if len(ids_pistes) != len(pistes):
        erreurs.append(f"pistes en double : {sorted({i for i in ids_pistes if ids_pistes.count(i) > 1})}")
    for x in d.get("propositions", []):
        if x.get("pour") in pistes:
            if x.get("role") not in ("pere", "mere", "parent", "fratrie", "conjoint"):
                erreurs.append(f"piste {x.get('id')} : sur une piste, seuls père, mère, frère, sœur et conjoint sont possibles")
            vus, y = set(), x
            while y and y.get("pour") in pistes and y["id"] not in vus:
                vus.add(y["id"]); y = next(z for z in d["propositions"] if z["id"] == y["pour"])
            if y and y.get("pour") not in personnes:
                erreurs.append(f"piste {x.get('id')} : chaîne de pistes sans personne au pied")
        for ev in ("naissance", "deces"):
            dt = ((x.get("personne") or {}).get(ev) or {}).get("date")
            if dt and not DATE.match(dt):
                erreurs.append(f"piste {x.get('id')} : date de {ev} « {dt} » à écrire AAAA, AAAA-MM ou AAAA-MM-JJ (mettre approx: true pour « vers »)")
        if x.get("pour") not in personnes and x.get("pour") not in pistes:
            erreurs.append(f"piste {x.get('id')} : personne « {x.get('pour')} » absente de la liste")
        if not isinstance(x.get("certitude"), int) or not x.get("pourquoi"):
            erreurs.append(f"piste {x.get('id')} : certitude ou raison manquante")
        if x.get("id") in personnes:
            erreurs.append(f"piste {x.get('id')} : même identifiant qu'une personne")
    for q in d.get("questions", []):
        for i in q.get("personnes", []):
            if i not in personnes and i not in pistes:
                erreurs.append(f"question {q['id']} : personne « {i} » absente de la liste")
    # Une personne ne peut pas être son propre ancêtre (pistes comprises) : la page calculerait sans fin.
    parents = {p["id"]: [x for x in (p.get("pere"), p.get("mere")) if x] for p in d["personnes"]}
    for x in d.get("propositions", []):
        parents.setdefault(x["id"], [])
        if x.get("role") in ("pere", "mere", "parent"):
            parents.setdefault(x.get("pour"), []).append(x["id"])
        elif x.get("role") == "fratrie":
            parents[x["id"]].append(x.get("pour"))   # mêmes parents que la personne accompagnée
    vus = {}
    for depart in parents:
        pile = [(depart, iter(parents[depart]))] if depart not in vus else []
        vus.setdefault(depart, 1)
        while pile:
            i, suite = pile[-1]
            q = next(suite, None)
            if q is None:
                vus[i] = 2
                pile.pop()
            elif vus.get(q) == 1:
                erreurs.append(f"boucle de parenté : {q} est son propre ancêtre (par {i})")
            elif q not in vus:
                vus[q] = 1
                pile.append((q, iter(parents.get(q, []))))
    return erreurs


def _date(ev):
    """(date exacte ou None, année ou None, approximative ?) d'un événement {date, approx}."""
    t = (ev or {}).get("date") or ""
    if not DATE.match(t):
        return None, None, True
    approx = bool((ev or {}).get("approx"))
    exacte = None
    if len(t) == 10 and not approx:
        try:
            exacte = datetime.date.fromisoformat(t)
        except ValueError:
            pass
    return exacte, int(t[:4]), approx or len(t) < 10


def controler_dates(d):
    """Repère les dates qui ne se tiennent pas (avertissements, pas d'erreur bloquante).

    Renvoie {id: [messages]} pour les personnes et les pistes. Une date approximative
    ou incomplète n'est comparée qu'à l'année, avec une marge d'un an.
    """
    alertes = {}
    fiches = {p["id"]: p for p in d["personnes"]}
    pistes = {x["id"]: x for x in d.get("propositions", [])}

    def corps(i):
        return fiches.get(i) or (pistes.get(i) or {}).get("personne") or {}

    def noter(i, m):
        alertes.setdefault(i, []).append(m)

    def ecart(a, b):
        """Écart en années de a à b : (valeur, sûr ?) ; None si une date manque."""
        (ea, ya, xa), (eb, yb, xb) = a, b
        if ya is None or yb is None:
            return None, False
        if ea and eb:
            return (eb - ea).days / 365.25, True
        return yb - ya, False

    def seuil(v, sur, limite, plus_grand=True):
        marge = 0 if sur else 1
        return v > limite + marge if plus_grand else v < limite - marge

    # 1. La vie de chacun : décès avant naissance, âge au décès.
    for i in list(fiches) + list(pistes):
        c = corps(i)
        n, m = _date(c.get("naissance")), _date(c.get("deces"))
        v, sur = ecart(n, m)
        if v is None:
            continue
        if seuil(v, sur, 0, plus_grand=False):
            noter(i, "mort avant d'être né")
        elif seuil(v, sur, 105):
            noter(i, f"mort à {int(v)} ans : à vérifier")

    # 2. Parents et enfants (personnes et pistes de parents).
    liens = []  # (parent, enfant, rôle)
    for p in d["personnes"]:
        for r in ("pere", "mere"):
            if p.get(r):
                liens.append((p[r], p["id"], r))
    for x in d.get("propositions", []):
        if x.get("role") in ("pere", "mere"):
            liens.append((x["id"], x["pour"], x["role"]))
    for par, enf, role in liens:
        cp, ce = corps(par), corps(enf)
        ne, nparent, mparent = _date(ce.get("naissance")), _date(cp.get("naissance")), _date(cp.get("deces"))
        age, sur = ecart(nparent, ne)
        qui = "père" if role == "pere" else "mère"
        if age is not None:
            if seuil(age, sur, 14, plus_grand=False):
                noter(par, f"{qui} à {max(int(age), 0)} ans d'un enfant ({enf}) : à vérifier")
            elif role == "mere" and seuil(age, sur, 50):
                noter(par, f"mère à {int(age)} ans : à vérifier")
            elif role == "pere" and seuil(age, sur, 75):
                noter(par, f"père à {int(age)} ans : à vérifier")
        apres, sur = ecart(mparent, ne)
        if apres is not None:
            # Un père peut mourir avant la naissance (neuf mois), une mère non.
            limite = 0.85 if role == "pere" else 0
            if seuil(apres, sur, limite):
                noter(par, f"mort{'e' if role == 'mere' else ''} avant la naissance d'un enfant ({enf})")

    # 3. Mariages : âge des époux, mariage après un décès.
    for p in d["personnes"]:
        for c in p.get("conjoints", []):
            m = _date({"date": c.get("date")})
            if m[1] is None:
                continue
            age, sur = ecart(_date(p.get("naissance")), m)
            if age is not None and seuil(age, sur, 14, plus_grand=False):
                noter(p["id"], f"marié{'e' if p.get('sexe') == 'F' else ''} à {max(int(age), 0)} ans")
            apres, sur = ecart(_date(p.get("deces")), m)
            if apres is not None and seuil(apres, sur, 0):
                noter(p["id"], "marié après sa mort")
    return alertes


def suivre(d):
    """Date d'ajout et de dernière modification de chaque fiche et piste.

    Tenu dans outils/suivi.json (arbre.json n'est pas modifié) : une fiche inconnue
    reçoit la date du jour, une fiche dont le contenu a changé aussi.
    """
    chemin = ICI / "suivi.json"
    suivi = json.loads(chemin.read_text(encoding="utf-8")) if chemin.is_file() else {}
    jour = datetime.date.today().isoformat()
    vus = set()
    for x in d["personnes"] + d.get("propositions", []):
        i = x.get("id")
        if not i:
            continue
        vus.add(i)
        h = hashlib.sha1(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]
        s = suivi.get(i)
        if s is None:
            suivi[i] = {"ajoute": jour, "maj": jour, "h": h}
        elif s["h"] != h:
            s.update(maj=jour, h=h)
    suivi = {i: s for i, s in suivi.items() if i in vus}
    chemin.write_text(json.dumps(suivi, ensure_ascii=False, indent=0, sort_keys=True) + "\n", encoding="utf-8")
    return {i: [s["ajoute"], s["maj"]] for i, s in suivi.items()}


# Limites, à revoir quand elles changent (voir le skill, références « site » et « installation »).
GITHUB_AVERTIR = 700e6        # GitHub conseille de garder un dépôt sous 1 Go (la limite stricte est plus loin)
GITHUB_FICHIER = 50e6         # au-delà, GitHub avertit ; à 100 Mo, il refuse le fichier
PAGES_FICHIERS = 20000        # Cloudflare Pages, offre gratuite : nombre de fichiers par site
PAGES_FICHIER = 25e6          # Cloudflare Pages : taille maximale d'un fichier
IGNORES = {".git", "travail", "partage", "public", "node_modules", ".wrangler", "__pycache__"}


def surveiller_taille():
    """Taille du dossier enregistré dans git et nombre d'images ; avertit bien avant les limites."""
    total, gros, images = 0, [], 0
    for f in DOSSIER.rglob("*"):
        if not f.is_file() or IGNORES.intersection(f.relative_to(DOSSIER).parts):
            continue
        t = f.stat().st_size
        total += t
        if t > GITHUB_FICHIER:
            gros.append((f.relative_to(DOSSIER).as_posix(), t))
        if f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp", ".gif", ".pdf") and "actes" in f.parts:
            images += 1
    print(f"taille du dossier : {total / 1e6:.0f} Mo, {images} images d'actes")
    if total > GITHUB_AVERTIR:
        print(f"ATTENTION : le dossier approche la taille conseillée par GitHub (1 Go). "
              "Réduire les images (python3 outils/reduire.py actes) et sortir les images de travail dans travail/.")
    for chemin, t in gros:
        print(f"ATTENTION : {chemin} pèse {t / 1e6:.0f} Mo (GitHub refuse au-delà de 100 Mo, Cloudflare au-delà de 25 Mo) : le réduire.")
    if images * 3 > PAGES_FICHIERS * 0.75:  # chaque image publiée part avec ses deux vignettes
        print("ATTENTION : le site approche la limite de fichiers de Cloudflare Pages (20 000) : en parler à la personne.")


def lire_famille():
    """Réglages propres à la famille (famille.json) : titre, branches, familles des démarches, adresses."""
    f = DOSSIER / "famille.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.is_file() else {}


def main():
    d = json.loads((DOSSIER / "arbre.json").read_text(encoding="utf-8"))
    for cle, vide in (("personnes", []), ("sources", []), ("propositions", []), ("questions", []), ("traditions", [])):
        d.setdefault(cle, vide)
    d["famille"] = lire_famille()
    if d["famille"].get("titre"):
        d["titre"] = d["famille"]["titre"]
    erreurs = verifier(d)
    if erreurs:
        print("Données incohérentes :", *erreurs, sep="\n- ")
        sys.exit(1)
    alertes = controler_dates(d)
    if alertes:
        print(f"Dates à vérifier ({len(alertes)} fiches) :",
              *[f"{i} : {' ; '.join(m)}" for i, m in sorted(alertes.items())], sep="\n- ")
    d["alertes"] = alertes
    # Cohérence des preuves (images, grille, conjoints…) : des avertissements, jamais un blocage.
    if d["personnes"]:
        from controles import afficher, collecter
        afficher(collecter(d, DOSSIER))
    # Réglage « vivants : exclus » (famille.json) : les vivants n'ont que prénom, nom et lien, sans date ni lieu.
    if d["famille"].get("vivants") == "exclus":
        trop = [x["id"] for x in d["personnes"] if x.get("vivant")
                and any((x.get(k) or {}).get(c) for k in ("naissance", "mariage") for c in ("date", "lieu"))]
        if trop:
            print(f"Réglage « vivants exclus » : {len(trop)} personnes vivantes ont une date ou un lieu à retirer :",
                  *trop, sep="\n- ")
    d["suivi"] = suivre(d)
    # Ce qu'il manque à chaque piste pour passer la règle de validation automatique (diagnostic.py).
    from diagnostic import manques
    d["manques"] = manques(d)
    # « Le jour de sa naissance » : événements de l'année (epoque.json) ; journaux et contemporains célèbres
    # propres à la famille (epoque_famille.json, facultatif). Seules les dates de l'arbre partent dans la page.
    ep = {"journaux": {}, "celebres": {}, "evenements": {}}
    for nom in ("epoque.json", "epoque_famille.json"):
        if (ICI / nom).is_file():
            for cle, v in json.loads((ICI / nom).read_text(encoding="utf-8")).items():
                if cle in ep:
                    ep[cle].update(v)
    dates = {str((x.get("naissance") or {}).get("date") or "") for x in d["personnes"] + [q.get("personne") or {} for q in d.get("propositions") or []]}
    ans = {x[:4] for x in dates}
    d["epoque"] = {"journaux": {k: v for k, v in ep["journaux"].items() if k in dates},
                   "celebres": {k: v for k, v in ep["celebres"].items() if k in dates},
                   "evenements": {k: v for k, v in ep["evenements"].items() if k in ans}}
    # Carte : fond des départements, pays d'Europe de l'Ouest (fond_europe.py) et coordonnées des lieux (geocoder.py).
    for cle, nom in (("carte", "fond_france.json"), ("europe", "fond_europe.json"), ("geo", "lieux_geo.json")):
        if (ICI / nom).is_file():
            d[cle] = json.loads((ICI / nom).read_text(encoding="utf-8"))
    lieux_sans = [l for x in d["personnes"] for l in ((x.get("naissance") or {}).get("lieu"), (x.get("deces") or {}).get("lieu"))
                  if l and l not in d.get("geo", {})]
    if lieux_sans:
        print(f"{len(lieux_sans)} lieux pas encore sur la carte : lancer outils/geocoder.py")
    # La date affichée sur la page est celle de la construction (arbre.json n'est pas modifié).
    d["maj"] = datetime.date.today().isoformat()
    donnees = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    modele = (ICI / "modele.html").read_text(encoding="utf-8")
    if "/*__DONNEES__*/" not in modele:
        sys.exit("Le modèle ne contient plus l'emplacement /*__DONNEES__*/")
    modele = modele.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="generator" content="ArbreFamille ' + VERSION_ARBRE + '">', 1)
    from ecrire import ecrire
    ecrire(DOSSIER / "arbre.html", modele.replace("/*__DONNEES__*/", donnees))
    # Vignettes légères des images (affichées dans les fiches du site).
    try:
        from miniatures import generer
        faits, retires = generer()
        if faits or retires:
            print(f"miniatures : {faits} faites, {retires} retirées (dossier miniatures/, à committer)")
    except ImportError:
        print("Pillow absent : vignettes non refaites (pip install pillow)")
    # Liste unique de ce qui attend une décision (A-TRANCHER.md, à committer).
    from a_trancher import main as a_trancher
    a_trancher()
    # Résumé court pour reprendre une séance (ETAT.md, à committer).
    from etat import main as etat
    etat()
    ouvertes = sum(1 for q in d.get("questions", []) if q.get("statut") == "ouverte")
    if not d["personnes"]:
        print("arbre.html construit : l'arbre est vide pour l'instant.")
    else:
        print(f"arbre.html construit : {len(d['personnes'])} personnes, "
              f"{len(d['sources'])} sources, {ouvertes} questions à trancher.")
    surveiller_taille()


if __name__ == "__main__":
    main()
