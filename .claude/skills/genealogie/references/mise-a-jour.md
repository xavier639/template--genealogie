# La mise à jour mensuelle (« mets à jour la méthode »)

Le template d'origine s'améliore avec le temps : méthode (le skill), guide, page de
l'arbre, site. La copie de la personne ne change pas toute seule. Une fois par
mois, Claude fait le point et apporte les nouveautés, **sans jamais toucher à
l'arbre**, en deux parts :
- **la méthode** (skill, guide) : elle se met à jour d'elle-même, sans rien changer
  à ce que la personne voit ; on lui dit seulement ce qui change ;
- **les fonctions de la page et du site** : on les **propose**, et rien ne change
  sans son accord ; si une nouveauté ne lui plaît pas, on revient en arrière.

Prérequis : GitHub est installé et connecté (`installation.md` §5). Sinon, le dire
simplement et s'arrêter.

## 1. Quand

- **Chaque mois, tout seul** : au début d'une séance (« reprends mon arbre » ou
  toute autre demande), lire `famille.json` → `mise_a_jour.derniere` (date). S'il
  n'y en a pas, ou si elle date de plus de 30 jours, faire la mise à jour **avant**
  le reste de la séance, en le disant en une phrase : « C'est le moment de la
  mise à jour mensuelle du template, j'en ai pour quelques minutes. »
- **Quand la personne le demande** : « mets à jour la méthode ».
- Si la séance est urgente (la personne a une question précise), proposer de la
  faire en fin de séance plutôt qu'au début.

## 2. Ce qui se remplace, ce qui ne se touche jamais

| Part | Fichiers | Règle |
|---|---|---|
| **Méthode** | `.claude/skills/genealogie/` sauf `references/lecons.md` ; `guide/` ; `bonnes-pratiques.md` ; `LISEZ-MOI.md` ; `LICENCE.md` ; `NOUVEAUTES.md` ; `.github/` | mise à jour sans demander, puis résumé à la personne |
| **Fonctions** | `outils/` (scripts, `modele.html`, fonds de carte) ; code du site (`site/functions/`, `site/schema.sql`, `site/LISEZ-MOI.md`) ; `.gitignore` (en fusionnant, jamais en retirant une exclusion) | proposées, appliquées seulement avec l'accord |
| **À la personne, jamais touché** | `references/lecons.md`, `arbre.json`, `arbre.html` (reconstruite), `famille.json` (sauf les champs de cette procédure), `moi.json`, `CLAUDE.md`, `journal.md`, `lieux.md`, `demandes-actes.md`, `retours-template.md`, `actes/`, `documents/`, `import/`, `recherches/`, `travail/`, `partage/`, `site/wrangler.toml` rempli, la base du site, les accès, les caches (`outils/suivi.json`, `outils/lieux_geo.json`, `outils/communes_insee.json`) | jamais |

Jamais `SYNCHRO.md` (propre au template d'origine).

## 3. Procédure

1. **Point de départ propre** : tout est enregistré (commit et push) ; sinon,
   enregistrer d'abord.
2. **Point de retour** : `git tag avant-maj-AAAA-MM-JJ` puis `git push --tags`.
   C'est ce repère qui permet de revenir en arrière (§4).
3. **Récupérer le template** dans un dossier temporaire hors du dossier de l'arbre
   (par exemple `~/genealogie-donnees/modele-a-jour/`) :
   `gh repo clone <propriétaire>/<dépôt> ~/genealogie-donnees/modele-a-jour`
   (l'adresse est dans `LISEZ-MOI.md`, section « Auteur »).
4. **Lire `NOUVEAUTES.md`** du template : les entrées postérieures à
   `mise_a_jour.derniere`. Chaque entrée est marquée **[méthode]** ou
   **[fonction]**. Comparer aussi fichier par fichier (`diff -rq`) pour ne rien
   rater.
5. **Méthode** : copier les fichiers de la part « Méthode » qui ont changé. Si un
   fichier de cette part a été modifié par la personne elle-même (il diffère à la
   fois de l'ancienne et de la nouvelle version du template), ne pas l'écraser : le
   montrer et demander. Relire aussi la page officielle des modèles de Claude et
   mettre à jour, si besoin, les noms « aujourd'hui » des trois rôles
   (`conversation.md` §1). Le skill a changé : Claude Code le recharge sans
   redémarrer ; si la nouvelle méthode ne semble pas prise en compte,
   `/reload-skills`.
6. **Fonctions** : pour chaque nouveauté [fonction], expliquer en langage simple ce
   qu'elle change pour la personne et sa famille (ce qu'on verra sur la page ou le
   site). Puis demander, nouveauté par nouveauté : « Je l'installe ? (tu pourras
   revenir en arrière quand tu veux) ». Ne jamais reproposer une nouveauté listée
   dans `famille.json` → `mise_a_jour.refusees`, sauf si sa description dans
   `NOUVEAUTES.md` a changé.
   - **Oui** : copier les fichiers concernés ; si `famille.json` ou `arbre.json`
     doivent gagner un champ, l'ajouter sans rien effacer ; si le schéma de la base
     du site change, l'appliquer (lire les changements d'abord, jamais de
     suppression de données) ; reconstruire (`python3 outils/construire.py`) et
     vérifier que la page s'ouvre.
   - **Non** : ajouter son titre à `mise_a_jour.refusees`.
   - **Plus tard** : ne rien faire ; elle sera reproposée le mois suivant.
   Plusieurs nouveautés touchent souvent le même fichier (`outils/modele.html`) :
   on les prend alors ensemble ou pas du tout ; le dire à la personne.
7. **Enregistrer** : `mise_a_jour.derniere` = date du jour, `mise_a_jour.tag` = le
   repère du §3.2, `mise_a_jour.installees` += les titres acceptés ; un commit
   « Mise à jour mensuelle du template (date) », push. Le site se reconstruit seul.
8. **Dire à la personne**, en cinq lignes au plus : ce qui change dans la méthode,
   les fonctions installées ou refusées, et comment revenir en arrière (« dis-moi
   "reviens à l'ancienne version du site" »). Noter au journal. Supprimer le
   dossier temporaire.
9. **Retours en attente** : s'il reste des entrées « Envoyé : non » dans
   `retours-template.md`, les envoyer selon `retours.md` §3.

S'il n'y a rien de nouveau : mettre seulement la date à jour et le dire en une
ligne.

## 4. Revenir en arrière (« reviens à l'ancienne version du site »)

Seule la part **Fonctions** se défait : la méthode suit toujours le template, et
l'arbre n'est jamais touché par un retour arrière.

1. Demander ce qui ne va pas, et quelle nouveauté est en cause ; lister les repères
   `git tag -l "avant-maj-*"` avec les nouveautés installées depuis chacun (journal).
2. Revenir à l'état d'avant une mise à jour :
   `git checkout avant-maj-AAAA-MM-JJ -- outils/ site/functions/ site/schema.sql`
   puis remettre les caches de l'arbre tels quels :
   `git checkout HEAD -- outils/suivi.json outils/lieux_geo.json outils/communes_insee.json`
   (ignorer ceux qui n'existent pas). Vérifier avec `git status` que **seuls** des
   fichiers de la part « Fonctions » ont changé.
3. Reconstruire, vérifier que la page s'ouvre, commit « Retour aux fonctions
   d'avant la mise à jour du <date> », push.
4. Ajouter les nouveautés retirées à `mise_a_jour.refusees` pour qu'elles ne
   reviennent pas le mois suivant. Si la personne veut la nouveauté **sans** le
   défaut qui la gêne, le noter dans `retours-template.md` (`retours.md` §2) : c'est
   un retour utile pour le créateur.
5. Base du site : un changement de schéma ne se défait pas (les colonnes ajoutées
   restent, sans gêner l'ancienne version). Le dire si c'est le cas.
6. Pour reprendre plus tard une nouveauté refusée : la retirer de
   `mise_a_jour.refusees` ; elle sera proposée à la mise à jour suivante.

## 5. Format dans `famille.json`

```json
"mise_a_jour": {
  "derniere": "AAAA-MM-JJ",
  "tag": "avant-maj-AAAA-MM-JJ",
  "installees": ["titre d'une nouveauté de NOUVEAUTES.md"],
  "refusees": []
},
"retours_template": "demander"
```

En cas de doute sur un fichier (la personne l'a modifié elle-même, ou il mélange
méthode et données), ne pas l'écraser : le montrer et demander.
