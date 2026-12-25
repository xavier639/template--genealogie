#!/usr/bin/env python3
"""Contrôle des reports journal → arbre.json, fiche par fiche.
Usage : python3 outils/controle_reports.py JJ/MM/AAAA [JJ/MM/AAAA ...]

Pour chaque ligne du journal de la séance qui porte « d'après <site> … non lu / non trouvé » :
1. retrouve la personne (nom en gras en tête de ligne, ex. « **Marie Dupont (4000123) — … » ou
   « - **Marie Dupont (4000123)** : ») et SA fiche dans arbre.json (personnes et pistes) ;
2. vérifie que chaque date JJ/MM/AAAA et chaque nom propre cités après « D'après » figurent
   sur cette fiche ou sur ses pistes directes (parents, conjoints, fratrie, enfants) ;
3. signale les fiches introuvables ou ambiguës (plusieurs homonymes) : à trancher à la main.
0 problème = « OK »."""
import sys as _sys
for _f in (_sys.stdout, _sys.stderr):
    if hasattr(_f, "reconfigure"):
        _f.reconfigure(encoding="utf-8")  # console Windows : accents, → et ✓
import json, re, sys, unicodedata
from pathlib import Path
R = Path(__file__).resolve().parent.parent
A = json.load(open(R / 'arbre.json', encoding='utf-8'))
sys.path.insert(0, str(R / 'outils'))
from journal_lire import morceaux
# journal.md (mois en cours) et journal/AAAA-MM.md (mois rangés)
LIGNES = [(nom, n, l) for nom, ls in morceaux(R) for n, l in enumerate(ls, 1)]

def norm(s):
    s = unicodedata.normalize('NFD', s or '')
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()

fiches = [(p['id'], p.get('prenoms'), p.get('nom'), p) for p in A['personnes']]
fiches += [(q['id'], q['personne'].get('prenoms'), q['personne'].get('nom'), q) for q in A['propositions']]
lies = {}
for q in A['propositions']:
    lies.setdefault(q['pour'], []).append(q)
for p in A['personnes']:
    for k in ('pere', 'mere'):
        if p.get(k):
            lies.setdefault(p[k], []).append(p)

def texte(i, obj):
    t = json.dumps(obj, ensure_ascii=False)
    t += ' '.join(json.dumps(x, ensure_ascii=False) for x in lies.get(i, []))
    return norm(t)

TETE = re.compile(r'^\s*-?\s*\*\*([^*(]+?)\s*(?:\((?:MyHeritage\s*)?\d+[^)]*\))?\s*(?:—[^*]*)?\*\*')
DATE = re.compile(r'\b\d{1,2}/\d{1,2}/\d{4}\b')
MOTS_VIDES = {"D'après", 'MyHeritage', 'Filae', 'Geneanet', 'FamilySearch', 'Ancestry', 'Piste', 'AD', 'Nous',
              'Sarthe', 'Eure', 'Oise', 'Calvados', 'Orne', 'Nièvre', 'Cantal', 'Paris', 'Belgique', 'France'}
mauvais = [j for j in sys.argv[1:] if not re.fullmatch(r'\d{1,2}/\d{1,2}/\d{4}', j)]
if mauvais or not sys.argv[1:]:
    sys.exit(f"Date attendue au format JJ/MM/AAAA : {' '.join(mauvais) or 'aucune donnée'}")
probs = vues = 0
def section(jour):
    dedans = False
    for nom, n, l in LIGNES:
        if l.startswith('#'):
            dedans = jour in l
        if (dedans or jour in l) and re.search(r'non (lu|trouvé)', l):
            yield f'{nom}:{n}', l

for jour in sys.argv[1:]:
    for n, l in section(jour):
        m = TETE.match(l); i = l.find("D'après")
        if not m or i < 0:
            continue
        vues += 1
        nom = norm(m.group(1)).replace(',', '').strip()
        nom = re.sub(r'\s*\(.*$', '', nom)
        cands = [(fid, obj) for fid, pr, no, obj in fiches
                 if norm(f'{pr} {no}').startswith(nom) or nom.startswith(norm(f'{pr} {no}'))
                 or norm(f'{pr} {no}').split(' (')[0] == nom]
        if not cands:
            mots = nom.split()
            cands = [(fid, obj) for fid, pr, no, obj in fiches
                     if mots and norm(pr).startswith(mots[0]) and len(mots) > 1 and norm(no)[:5] == mots[-1][:5]]
        if len(cands) > 1:
            pere = 'pere' in nom.split()
            c2 = [c for c in cands if c[0].endswith('-pere') == pere]
            cands = c2 or cands
        if len(cands) != 1:
            probs += 1
            print(f"{n} : « {m.group(1).strip()} » → {len(cands)} fiche(s) : {[c[0] for c in cands][:5]} (à vérifier à la main)")
            continue
        fid, obj = cands[0]
        t = texte(fid, obj)
        info = l[i:].split('**Prochaine')[0]
        def iso(d):
            j, m_, a = d.split('/'); return f'{a}-{int(m_):02d}-{int(j):02d}'
        manque = [d for d in DATE.findall(info) if d != jour and norm(d) not in t and iso(d) not in t]
        noms = re.findall(r"\b[A-ZÉÈÀÂÎÔÛ][a-zéèêëàâîïôûüç'-]{2,}(?:\s(?:de|du|Le|La)\s[A-ZÉ][a-zé'-]+)?", info)
        manque += [x for x in noms if x not in MOTS_VIDES and norm(x) not in t and norm(x) not in norm(info[:0])]
        manque = [x for x in manque if norm(x) not in ('acte', 'actes')]
        if manque:
            probs += 1
            print(f"{n} : fiche {fid} — absent : {', '.join(dict.fromkeys(manque))}")
if not vues:
    print('OK : aucun report à contrôler ce jour-là')
else:
    print('OK : dates et noms reportés sur les bonnes fiches' if not probs else f'{probs} problème(s) à traiter')
