# « Mets à jour la méthode »

Le template d'origine s'améliore avec le temps (méthode, outils, site). La copie de
la personne ne change pas toute seule : cette procédure y apporte les nouveautés
sans toucher à son arbre.

Prérequis : la personne a accès au template (invitation ou achat) et GitHub
est installé et connecté (`installation.md` §5). Sinon, le dire simplement et
s'arrêter.

## Ce qui se remplace, ce qui ne se touche jamais

| Se remplace (vient du template) | Ne se touche jamais (appartient à la personne) |
|---|---|
| `.claude/skills/genealogie/` sauf `references/lecons.md` | `references/lecons.md` |
| `outils/` (scripts, `modele.html`, fonds de carte) | `arbre.json`, `arbre.html` (reconstruite ensuite) |
| `site/` : code (`functions/`, `schema.sql`, `LISEZ-MOI.md`) | `site/wrangler.toml` rempli, la base D1, Access |
| `bonnes-pratiques.md`, `guide/`, `LISEZ-MOI.md`, `LICENCE.md` (jamais `SYNCHRO.md`, propre au template) | `famille.json`, `moi.json`, `CLAUDE.md` |
| `.gitignore` (en fusionnant, jamais en retirant une exclusion) | `journal.md`, `lieux.md`, `demandes-actes.md` |
| | `actes/`, `documents/`, `import/`, `recherches/`, `travail/`, `partage/` |
| | caches propres à l'arbre : `outils/suivi.json`, `outils/lieux_geo.json`, `outils/communes_insee.json` |

## Procédure

1. **Point de départ propre** : tout est enregistré (commit et push) ; sinon,
   enregistrer d'abord.
2. **Récupérer la dernière version du template** dans un dossier temporaire hors du
   dossier de l'arbre (par exemple `~/genealogie-donnees/modele-a-jour/`), avec
   l'outil GitHub. L'adresse du template est dans `LISEZ-MOI.md`, section
   « Auteur » (« Dépôt d'origine du template ») :
   `gh repo clone <propriétaire>/<dépôt> ~/genealogie-donnees/modele-a-jour`.
3. **Comparer** fichier par fichier, seulement pour la colonne « se remplace ».
   Lire la date et les nouveautés annoncées dans `LISEZ-MOI.md` du template.
   Relire aussi la page officielle des modèles de Claude et mettre à jour, si
   besoin, les noms « aujourd'hui » des trois rôles (`conversation.md` §1).
4. **Montrer le changement** à la personne, en langage simple : ce qui est nouveau,
   ce qui change dans sa façon de travailler, les fichiers touchés. Si le schéma de
   la base du site change, le dire : il faudra l'appliquer à la base.
5. **Demander l'accord** avant d'écrire quoi que ce soit.
6. Avec l'accord : copier les fichiers retenus ; si `famille.json` ou `arbre.json`
   doivent gagner un nouveau champ, l'ajouter sans rien effacer ni réécrire ;
   reconstruire (`python3 outils/construire.py`) et vérifier que la page s'ouvre ;
   le cas échéant, appliquer le nouveau schéma à la base du site (lecture des
   changements d'abord, aucune suppression de données).
7. **Enregistrer** : un commit « Mise à jour de la méthode (date du template) »,
   push. Le site se reconstruit seul.
8. Noter au journal la mise à jour et ce qu'elle a apporté. Supprimer le dossier
   temporaire.
9. Le skill a changé : Claude Code le recharge sans redémarrer. Si la nouvelle
   méthode ne semble pas prise en compte, taper `/reload-skills`.

En cas de doute sur un fichier (la personne l'a modifié elle-même, ou il mélange
méthode et données), ne pas l'écraser : le montrer et demander.
