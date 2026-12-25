"""Ce qu'il manque à chaque piste pour passer la règle de validation automatique.

Règle de validation (détail dans le skill genealogie) : au moins deux actes
originaux, lus par Claude sur l'image, qui énoncent chacun le lien ; noms sans doute ; homonymes
écartés ; aucun conflit ; grille 5/5 ; certitude ≥ 95 % ; personne d'ancrage déjà dans l'arbre.

`manques(d)` renvoie {id de piste: [phrases]}. Le calcul est mécanique ; une note écrite à la main
dans la piste (`manque_note`) passe en tête quand le jugement humain dit autre chose (par exemple
« un seul des deux actes énonce le lien »).
"""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
if __name__ == "__main__" and {"-h", "--help"} & set(_sys.argv[1:]):
    print(__doc__.strip()); _sys.exit(0)

PAS_DES_ACTES = ("myheritage", "insee", "table décennale", "tables décennales", "recensement", "geneanet",
                 "notoriété", "selon ", "témoignage", "souvenir", "livret", "matricule", "tradition", "mémoire des hommes")
# Une source peut aussi se déclarer elle-même « pas un acte » : "type": "temoignage", "index" ou "arbre-en-ligne".
PAS_UN_ACTE = ("temoignage", "index", "arbre-en-ligne")


def _acte_lu(s):
    """Un acte original lu sur l'image : une image enregistrée, ou la mention « sur l'image »."""
    if not s or s.get("type") in PAS_UN_ACTE:
        return False
    titre = s.get("titre", "").lower()
    texte = titre + " " + s.get("detail", "").lower()
    if any(k in titre for k in PAS_DES_ACTES) or "non revérifié" in texte or "non vérifié" in texte:
        return False
    return bool(s.get("fichiers")) or "sur l'image" in texte


def _nom(p):
    return " ".join(x for x in ((p or {}).get("prenoms"), (p or {}).get("nom")) if x) or "cette personne"


def _de(nom):
    return ("d'" if nom[:1].lower() in "aeiouyéèêâîôûh" else "de ") + nom


def _actes_du_lien(x, sujet, ancre):
    r, f = x.get("role"), (sujet.get("sexe") == "F")
    if r in ("pere", "mere", "parent"):
        qui = "mère" if r == "mere" or (r == "parent" and f) else "père"
        return f"un acte qui nomme {_nom(sujet)} comme {qui} {_de(_nom(ancre))} (naissance ou baptême, mariage ou décès {_de(_nom(ancre))})"
    if r == "fratrie":
        return (f"un acte qui nomme les parents de {_nom(sujet)} (sa naissance, son mariage ou son décès), "
                f"ou qui {'la' if f else 'le'} dit {'sœur' if f else 'frère'} {_de(_nom(ancre))}")
    if r == "conjoint":
        return f"l'acte de mariage, ou un acte qui {'la' if f else 'le'} dit {'épouse' if f else 'époux'} {_de(_nom(ancre))}"
    return f"un acte qui énonce le lien avec {_nom(ancre)}"


def manques(d):
    P = {p["id"]: p for p in d.get("personnes", [])}
    X = {x["id"]: x for x in d.get("propositions", [])}
    S = {s["id"]: s for s in d.get("sources", [])}
    out = {}
    for x in d.get("propositions", []):
        sujet, g, m = x.get("personne") or {}, x.get("grille") or {}, []
        ancre = P.get(x.get("pour")) or (X.get(x.get("pour")) or {}).get("personne") or {}
        if x.get("manque_note"):
            m.append(x["manque_note"])
        # Ancrage : la piste est posée sur une autre piste ; on remonte jusqu'à la piste de base.
        if x.get("pour") in X:
            b, n = X[x["pour"]], 0
            while b.get("pour") in X and n < 40:
                b, n = X[b["pour"]], n + 1
            m.append(f"D'abord valider {_nom(b.get('personne'))} ({b.get('lien', b.get('role', '')).lower()} de "
                     f"{_nom(P.get(b.get('pour')))}) : toute cette branche en dépend.")
        lus = sum(_acte_lu(S.get(s)) for s in x.get("sources", []))
        val = lambda k: (g.get(k) or ["?", ""])[0]
        raison = lambda k: ((g.get(k) or ["", ""]) + [""])[1]
        if x.get("manque_note"):
            pass  # le jugement écrit à la main remplace le diagnostic mécanique du lien
        elif val("direct") != "oui":
            m.append(f"Un acte original qui énonce le lien : {_actes_du_lien(x, sujet, ancre)}."
                     + (f" Aujourd'hui : {raison('direct')}." if raison("direct") else ""))
        elif lus >= 2 and val("concordance") not in ("oui", "sans objet"):
            m.append(f"{lus} actes sont lus : vérifier que deux d'entre eux énoncent bien le lien, puis mettre la grille à jour.")
        elif lus < 2 or val("concordance") not in ("oui", "sans objet"):
            m.append(f"Un 2e acte, lu sur l'image : {_actes_du_lien(x, sujet, ancre)}"
                     f" ({lus} acte{'s' if lus > 1 else ''} lu{'s' if lus > 1 else ''} pour l'instant).")
        if val("identite") not in ("oui", "sans objet"):
            m.append("Identité à confirmer" + (f" : {raison('identite')}" if raison("identite") else "") + ".")
        elif "[?]" in (sujet.get("prenoms", "") + sujet.get("nom", "")):
            m.append("Nom lu avec doute : le relire sur un autre acte.")
        if val("conflits") not in ("oui", "sans objet"):
            m.append("Contradiction à lever" + (f" : {raison('conflits')}" if raison("conflits") else "") + ".")
        if val("coherence") not in ("oui", "sans objet"):
            m.append("Dates à rendre cohérentes" + (f" : {raison('coherence')}" if raison("coherence") else "") + ".")
        if x.get("certitude", 0) < 95 and len(m) == (1 if x.get("manque_note") else 0):
            m.append(f"Certitude de {x.get('certitude', 0)} % : à renforcer par un acte.")
        out[x["id"]] = m or ["Rien ne manque : elle passera à la prochaine repasse de la règle."]
    return out
