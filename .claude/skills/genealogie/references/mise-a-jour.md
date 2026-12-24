# La mise à jour tous les 30 jours (« mets à jour la méthode »)

Le template d'origine s'améliore avec le temps : méthode (le skill), guide, page de
l'arbre, site. La copie de la personne ne change pas toute seule. Tous les 30
jours, Claude fait le point et apporte les nouveautés, **sans jamais toucher à
l'arbre**, en deux parts :
- **la méthode** (skill, guide) : elle se met à jour d'elle-même, sans rien changer
  à ce que la personne voit ; on lui dit seulement ce qui change ;
- **les fonctions de la page et du site** : on les **propose**, et rien ne change
  sans son accord ; si une nouveauté ne lui plaît pas, on revient en arrière.

Prérequis : GitHub est installé et connecté (`installation.md` §5). Sinon, le dire
simplement et s'arrêter.

## 1. Quand

- **Tous les 30 jours, tout seul** : au début d'une séance (« reprends mon arbre »
  ou toute autre demande), lire `famille.json` → `mise_a_jour.derniere` (date).
  S'il n'y en a pas, ou si elle date de 30 jours ou plus, faire la mise à jour
  **avant** le reste de la séance, en le disant en une phrase : « Ça fait 30 jours :
  c'est le moment de la mise à jour du template, j'en ai pour quelques minutes. »
  Sans séance, rien ne se passe : la mise à jour se fait à la séance suivante.
- **Quand la personne le demande** : « mets à jour la méthode ».
- Si la séance est urgente (la personne a une question précise), proposer de la
  faire en fin de séance plutôt qu'au début.

## 2. Ce qui se remplace, ce qui ne se touche jamais

| Part | Fichiers | Règle |
|---|---|---|
| **Méthode** | `.claude/skills/genealogie/` sauf `references/lecons.md` ; `guide/` ; `bonnes-pratiques.md` ; `LISEZ-MOI.md` ; `LICENCE.md` ; `NOUVEAUTES.md` | mise à jour sans demander, puis résumé à la personne |
| **Fonctions** | `outils/` (scripts, `modele.html`, fonds de carte) ; code du site (`site/functions/`, `site/schema.sql`, `site/LISEZ-MOI.md`) ; `.gitignore` (en fusionnant, jamais en retirant une exclusion) | proposées, appliquées seulement avec l'accord |
| **À la personne, jamais touché** | `references/lecons.md`, `arbre.json`, `arbre.html` (reconstruite), `famille.json` (sauf les champs de cette procédure), `moi.json`, `CLAUDE.md`, `journal.md`, `journal/`, `ETAT.md`, `lieux.md`, `demandes-actes.md`, `retours-template.md`, `actes/`, `documents/`, `import/`, `recherches/`, `travail/`, `partage/`, `site/wrangler.toml` rempli, la base du site, les accès, les fichiers propres à l'arbre dans `outils/` (`suivi.json`, `lieux_geo.json`, `communes_insee.json`, `lieux_renommes.json`) | jamais |

Jamais `SYNCHRO.md` ni `.github/` (propres au template d'origine : formulaires
d'issue et responsables du dépôt public, sans usage dans une copie privée).

N'appliquer que la branche principale du dépôt d'origine, jamais une issue ou une
demande de fusion ouverte.

**Les retouches de la personne restent intactes.** Sa copie est à elle : tout ce
qu'elle (ou toi pour elle) a changé dans un fichier de la méthode ou des fonctions
est gardé à chaque mise à jour. Une mise à jour n'**ajoute** que ce que le template
a changé ; elle n'efface jamais une retouche. Pour chaque fichier qui a changé dans
le template, comparer trois versions :
- **base** : le fichier tel que le template l'avait installé **la dernière fois
  qu'il a été appliqué**. La trouver dans cet ordre :
  1. si le fichier de sa copie est identique à une version du template, c'est
     elle (elle n'y a pas touché) : comparer `git hash-object <fichier>` aux
     versions de `git -C ~/genealogie-donnees/modele-a-jour log --format=%H --
     <fichier>` (`git -C … rev-parse <commit>:<fichier>`), de la plus récente à
     la plus ancienne ;
  2. sinon `mise_a_jour.bases[<fichier>]` ;
  3. sinon `mise_a_jour.commit_template` ;
  4. sinon pas de base (voir plus bas).
  Le contenu : `git -C ~/genealogie-donnees/modele-a-jour show <commit>:<fichier>`.
  Une nouveauté refusée ne change pas la base de ses fichiers : ils restent à
  l'ancienne version, qui reste leur base ;
- **sienne** : le fichier aujourd'hui dans sa copie ;
- **nouvelle** : le fichier dans le template à jour.

Puis :
- sienne = base (elle n'y a pas touché) : prendre la nouvelle ;
- sienne ≠ base : fusionner avec `git merge-file <sienne> <base> <nouvelle>`
  (fichiers de travail copiés dans le dossier temporaire, résultat recopié
  ensuite). Sans conflit : prendre le résultat, qui garde ses retouches **et**
  apporte la nouveauté ; le dire en une ligne. Avec conflit (la même ligne changée
  des deux côtés) : **garder sa version telle quelle**, montrer les deux
  changements en langage simple et demander ; sans réponse claire, on garde la
  sienne et on note au journal ce qui n'a pas été pris ;
- fichier supprimé par elle : ne pas le recréer sans le lui demander ;
- aucune base trouvée (ni version identique, ni `bases`, ni `commit_template`) :
  tout fichier qui diffère de la nouvelle version est traité comme une retouche
  possible : le montrer et demander avant de le remplacer.

Ses retouches qui valent pour d'autres familles peuvent devenir des propositions
au template (`retours.md` §4), mais restent dans sa copie quoi qu'il arrive.

## 3. Procédure

1. **Point de départ propre** : tout est enregistré (commit et push) ; sinon,
   enregistrer d'abord.
2. **Point de retour** : `git tag avant-maj-AAAA-MM-JJ-HHMM` (date et heure, pour
   qu'il soit unique) puis `git push --tags`.
   C'est ce repère qui permet de revenir en arrière (§4).
3. **Récupérer le template** dans un dossier temporaire hors du dossier de l'arbre
   (par exemple `~/genealogie-donnees/modele-a-jour/`) :
   `gh repo clone <propriétaire>/<dépôt> ~/genealogie-donnees/modele-a-jour`
   (l'adresse est dans `LISEZ-MOI.md`, section « Auteur »).
4. **Lire `NOUVEAUTES.md`** du template : les entrées postérieures à
   `mise_a_jour.derniere`. Chaque entrée est marquée **[méthode]** ou
   **[fonction]**. Comparer aussi fichier par fichier (`diff -rq`) pour ne rien
   rater.
5. **Méthode** : appliquer les fichiers de la part « Méthode » qui ont changé, par
   la comparaison à trois ci-dessus (§2) : ses retouches restent. Relire aussi la
   page officielle des modèles de Claude et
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
   - **Oui** : appliquer les fichiers concernés par la comparaison à trois (§2) :
     ses retouches de la page ou des outils restent ; si `famille.json` ou `arbre.json`
     doivent gagner un champ, l'ajouter sans rien effacer ; si le schéma de la base
     du site change, l'appliquer (lire les changements d'abord, jamais de
     suppression de données) ; reconstruire (`python3 outils/construire.py`) et
     vérifier que la page s'ouvre.
   - **Non** : ajouter son titre à `mise_a_jour.refusees`.
   - **Plus tard** : ne rien faire ; elle sera reproposée le mois suivant.
   Plusieurs nouveautés touchent souvent le même fichier (`outils/modele.html`) :
   on les prend alors ensemble ou pas du tout ; le dire à la personne.
7. **Enregistrer** : `mise_a_jour.derniere` = date du jour, `mise_a_jour.tag` = le
   repère du §3.2, `mise_a_jour.commit_template` = `git -C
   ~/genealogie-donnees/modele-a-jour rev-parse HEAD`, et pour **chaque fichier
   de la méthode ou des fonctions** `mise_a_jour.bases[<fichier>]` = le commit
   du template d'où vient sa version **telle qu'elle est maintenant** : ce même
   commit pour un fichier réellement appliqué ; pour un fichier refusé, remis à
   plus tard ou gardé tel quel (conflit), la base trouvée au §2, inchangée.
   `mise_a_jour.installees` += les titres acceptés ; un commit
   « Mise à jour du template (date) » qui ne contient **que** la mise à jour
   (c'est lui qu'on défait au §4), push. Le site se reconstruit seul.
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
2. Défaire **seulement ce que la mise à jour a apporté**, pas les retouches que la
   personne a faites avant ou après : retrouver le commit « Mise à jour du
   template (<date>) » (`git log --oneline --grep "Mise à jour du template"`), puis
   défaire ce commit **seulement sur les fichiers de la part « Fonctions »**, sans
   toucher l'arbre, ses champs ni ses caches :
   `git show <commit> -- outils/ site/functions/ site/schema.sql .gitignore ':(exclude)outils/suivi.json' ':(exclude)outils/lieux_geo.json' ':(exclude)outils/communes_insee.json' ':(exclude)outils/lieux_renommes.json' | git apply -R --3way`
   (seuls les quatre caches de l'arbre sont exclus : un fichier JSON du template
   dans `outils/`, comme un réglage de la page, se défait avec le reste)
   Si git signale un conflit (la personne a retouché depuis les mêmes lignes que
   la nouveauté), garder sa version de ces lignes et le lui dire. Vérifier avec
   `git status` que **seuls** des fichiers de la part « Fonctions » ont changé ;
   sinon, `git restore --staged --worktree <fichier>` sur les autres, et
   recommencer la vérification. Les champs ajoutés à `arbre.json` ou
   `famille.json` par la mise à jour restent : ils ne gênent pas l'ancienne
   version.
   Pour retirer une seule nouveauté parmi plusieurs installées le même jour :
   défaire seulement ses fichiers (`git diff <commit>~1 <commit> -- <fichiers>`
   montre ce qu'elle a changé) ; si elle partage un fichier avec une autre, le dire
   et demander.
3. Reconstruire, vérifier que la page s'ouvre, commit « Retour aux fonctions
   d'avant la mise à jour du <date> », push.
4. Ajouter les nouveautés retirées à `mise_a_jour.refusees` pour qu'elles ne
   reviennent pas le mois suivant. Remettre aussi, pour chaque fichier défait,
   `mise_a_jour.bases[<fichier>]` à sa valeur d'avant la mise à jour (lue dans
   `git show <commit>~1:famille.json` ; absente, retirer l'entrée) : sinon la
   mise à jour suivante prendrait la nouvelle version pour base et croirait que
   la personne a retouché le fichier. Si la personne veut la nouveauté **sans** le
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
  "tag": "avant-maj-AAAA-MM-JJ-HHMM",
  "commit_template": "identifiant du commit du template de la dernière mise à jour",
  "bases": {"outils/modele.html": "commit du template d'où vient ce fichier"},
  "installees": ["titre d'une nouveauté de NOUVEAUTES.md"],
  "refusees": []
},
"retours_template": "demander"
```

En cas de doute sur un fichier (la personne l'a modifié elle-même, ou il mélange
méthode et données), ne pas l'écraser : le montrer et demander.
