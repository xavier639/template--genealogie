# État de l'arbre

Généré le 24/12/2026 par `outils/etat.py` (lancé par `construire.py`).
Fichier court pour reprendre une séance. Le détail du mois en cours est dans `journal.md` ;
les mois précédents sont dans `journal/AAAA-MM.md` (on ne les réécrit pas).
La méthode complète est dans `.claude/skills/genealogie/SKILL.md` et `CLAUDE.md`.

## Derniers travaux

- (aucune entrée dans le journal du mois en cours)

## Décisions en attente et branches en pause

Texte complet, tenu à la main, dans `A-TRANCHER.md`.

- (Rien pour l'instant. Ajouter ici, à la main, toute décision qui ne rentre dans aucune liste ci-dessous.)

## Démarches ouvertes

- Aucune.

## Contrôles des preuves (à relire, pas à corriger d'office)

- Rien à signaler.

Liste détaillée : `python3 outils/controles.py`.

## Pour aller vite

- Une fiche, une lignée ou un numéro Sosa sans ouvrir tout `arbre.json` : `python3 outils/extraire.py fiche ID` (ou `lignee`, `branche`, `sosa`).
- Lieux écrits de plusieurs façons : `python3 outils/auditer_lieux.py`.
- Histoires à raconter : `python3 outils/histoires_potentiel.py`.
