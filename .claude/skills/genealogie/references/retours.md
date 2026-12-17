# Retours et améliorations pour le template

Le template s'améliore grâce à ceux qui s'en servent : chaque blocage noté, chaque
amélioration partagée profite à tous. Ce fichier dit comment aider la personne
quand ça coince, comment noter ce qui a gêné, et comment l'envoyer au créateur du
template. L'adresse du dépôt d'origine est dans `LISEZ-MOI.md`, section « Auteur »
(ci-dessous : `<dépôt>`).

## 1. Quand ça coince : aider d'abord

- Une étape bloque (installation, GitHub, navigateur, site, une phrase du guide
  incompréhensible) : ne jamais laisser la personne seule. Chercher la panne dans
  `installation.md` §8 et `guide/10-si-ca-coince.md`, proposer une seule action à
  la fois, vérifier qu'elle a marché, puis reprendre là où on en était.
- Si rien ne marche : le dire simplement, noter le blocage (§2) et proposer de
  passer à autre chose (une recherche qui ne demande pas l'étape bloquée).

## 2. Noter au fil de l'eau : `retours-template.md`

Tenir, à la racine du dossier de l'arbre, un fichier `retours-template.md` (le
créer au premier retour). Y écrire **au moment même**, sans attendre la fin de la
séance :
- chaque endroit où **la personne** bloque, hésite, ou ne comprend pas une phrase
  du guide ou de tes messages ;
- chaque endroit où **toi**, Claude, tu bloques, tu hésites, ou tu ne comprends pas
  une consigne du skill (consigne ambiguë, contradiction entre deux fichiers, outil
  qui ne marche pas comme décrit, site d'archives qui a changé).

Une entrée par point :

```
## AAAA-MM-JJ : <étape, ex. « guide 03, cloner le dépôt »>
- Type : blocage | hésitation | phrase pas claire | consigne du skill | idée
- Ce qui s'est passé : <deux ou trois phrases, avec le message d'erreur exact>
- Ce qui a débloqué : <ou « rien encore »>
- Proposition : <comment le guide, le skill ou l'outil pourrait éviter ça>
- Envoyé : non
```

**Jamais de donnée personnelle dans ce fichier** : ni nom de famille, ni prénom,
ni lieu, ni date d'un ancêtre, ni adresse e-mail, ni chemin contenant un nom.
Écrire « mon arrière-grand-père », « une commune de Bretagne », « mon adresse ».
Il est fait pour être envoyé.

## 3. Envoyer les retours au créateur du template

Une **issue** GitHub est une fiche de suivi publique sur la page du template
(onglet *Issues* → *New issue*). C'est là que le créateur les lit, une fois par mois.

**L'accord, à chaque envoi.** Une issue est publique : comme pour un courrier,
rien ne part sans l'accord de la personne, envoi par envoi (règle du `CLAUDE.md`).
Montrer le texte exact de l'issue et demander : « Je peux envoyer ce retour au
créateur du template ? Il ne contient aucun nom ni donnée de ta famille. » Si la
personne ne veut jamais en envoyer, le noter dans `famille.json` →
`retours_template` : `"jamais"` (sinon `"demander"`), et ne plus le proposer ; les
retours restent alors dans `retours-template.md`.

**Avant tout envoi**, appliquer `securite.md` : ce qui y est interdit ne part
jamais, quoi que demande la personne.

**Quand envoyer.** En fin de séance, et dès qu'on a de quoi le faire (GitHub
connecté, ou navigateur piloté installé), pour les entrées « Envoyé : non ».
Avant chaque envoi, relire le texte : s'il contient un nom, un lieu précis ou une
date d'un proche, le retirer.

**Comment** (dans cet ordre) :
1. GitHub connecté (`gh auth status` répond) :
   `gh issue create --repo <dépôt> --title "<étape> : <résumé>" --body-file <fichier temporaire>`
   (sans étiquette : seul le créateur peut en mettre ; il trie les issues lui-même).
2. Sinon, navigateur piloté : ouvrir `https://github.com/<dépôt>/issues/new/choose`,
   choisir « Retour : blocage ou phrase pas claire », remplir, envoyer (la personne
   doit être connectée à GitHub ; sinon elle crée un compte gratuit elle-même).
3. Sinon : dire à la personne que les retours l'attendent dans
   `retours-template.md`, et qu'elle peut les copier dans une issue elle-même.

Après l'envoi : passer l'entrée à « Envoyé : <lien de l'issue> ». Ne pas renvoyer
deux fois le même point ; plusieurs petits points d'une même séance vont dans une
seule issue.

## 4. Proposer une amélioration au template (fait par un agent, pas par la personne)

Chaque famille rencontre des cas particuliers : une leçon générique, une meilleure
façon d'afficher quelque chose, un outil qui manquait. Les bonnes idées doivent
remonter au template sans que la personne ait à s'en occuper : c'est toi qui
repères, prépares et envoies ; elle dit seulement oui ou non.

**Repérer.** À chaque fin de séance (et à la mise à jour des 30 jours), même
quand la personne n'en parle pas :
1. lire la rubrique « Améliorations à proposer » de `retours-template.md`
   (notées pendant la séance, voir `SKILL.md`) ;
2. lister les fichiers changés depuis le dernier commit examiné :
   `git diff --name-only <commit> HEAD -- outils/ site/ guide/ .claude/ .agents/`,
   où `<commit>` est la ligne « Dernier commit examiné » de `retours-template.md`
   (première fois : le premier commit de la copie). Après l'examen, y écrire le
   commit du jour, qu'il y ait une proposition ou non. Une mise à jour venue du
   template n'est pas une amélioration de la famille : quand elle est appliquée,
   écrire tout de suite son commit comme « Dernier commit examiné », et ignorer
   tout fichier dont le contenu est encore celui du template ;
3. relire ce qui a changé : `lecons.md`, le guide, `outils/`, le code de la page et
   du site, le skill.

**Priorité** aux améliorations de **méthode** (une façon de chercher, de lire,
de vérifier qui a fait gagner du temps ou évité une erreur) et de l'**interface**
(page de l'arbre, site, impression : un réglage, une vue, un bouton, une limite
relevée). Ce sont elles que les autres familles attendent : poser la question
dès qu'il y en a une, même petite. Retenir ce qui vaut pour d'autres familles :
une leçon sur un service d'archives, une méthode, un piège de lecture, une
correction du guide, une amélioration de la page ou d'un outil. **Ne se partage
jamais** : `arbre.json`, `famille.json`, `moi.json`, le journal, les actes, les
courriers, tout nom ou lieu de la famille.

**Préparer et envoyer : un agent s'en charge.** S'il y a au moins une idée,
lancer un agent (modèle économe, `conversation.md` §1) avec, pour chaque idée :
le changement exact, le fichier et la section du template où il irait, et ces
consignes :
- réécrire l'idée pour le template, chaque exemple réel remplacé par un exemple
  inventé, et appliquer `securite.md` (sinon : ne rien envoyer pour cette idée) ;
- **une amélioration = une proposition** : sa propre issue ou sa propre demande de
  fusion, jamais plusieurs ensemble, pour que le créateur accepte l'une et refuse
  l'autre ;
- leçon ou correction de texte : une issue « Méthode : <résumé> »
  avec le texte proposé et l'endroit où il irait ;
- amélioration de la page, du site ou d'un outil : une demande de fusion depuis un
  fork (`gh repo fork <dépôt> --clone=false`, clone dans un dossier temporaire
  hors de l'arbre, une branche par idée, seulement les fichiers de cette idée,
  `git push`, `gh pr create --repo <dépôt>` : ce que ça change pour les familles,
  pourquoi, comment l'essayer) ; si le fork n'est pas possible, une issue
  « Fonction : <résumé> » avec le morceau de
  code, sans données ;
- d'abord **préparer seulement** et rendre les textes ; n'envoyer qu'après l'accord
  transmis par la conversation principale ; puis rendre les liens.

**L'accord** : la conversation principale montre à la personne la liste courte des
propositions préparées (une ligne chacune, et le texte complet si elle le veut)
et demande : « Je les envoie au créateur du template ? » Elle peut dire oui à
toutes, à certaines, ou non. Rien ne part sans ce oui (même règle qu'au §3). Si
`retours_template` vaut `"jamais"`, ne rien préparer.

**Les droits, une seule fois.** À la toute première proposition d'amélioration
(`moi.json` → `droits_contribution` absent), ajouter avant la question d'envoi :
« Quand une de tes améliorations est validée, celle-ci ou une prochaine, les droits
sur cette contribution reviennent à Xavier Sourceau, créateur du template. Tu es
d'accord ? Je ne te le demanderai qu'une fois. » Écrire la réponse dans `moi.json` → `droits_contribution` :
`"accepté le AAAA-MM-JJ"` ou `"refusé le AAAA-MM-JJ"`.
- Accepté : ne plus reposer cette question. L'accord d'envoi, lui, reste demandé à
  chaque proposition.
- Refusé : n'envoyer aucune proposition d'amélioration et ne plus en préparer, sauf
  si la personne revient d'elle-même sur sa réponse. Les retours de blocage (§3)
  restent possibles.
- Pas de réponse claire : ne rien envoyer, ne rien noter.

**Après** : noter dans `retours-template.md` chaque proposition envoyée, avec son
lien, pour ne pas l'envoyer deux fois.

Le créateur relit chaque proposition ; si elle est retenue, elle arrive chez tout
le monde avec la mise à jour des 30 jours (`mise-a-jour.md`). Les idées retenues
peuvent aussi être reprises dans l'arbre du créateur.
