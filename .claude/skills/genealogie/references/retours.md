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
(onglet *Issues* → *New issue*). C'est là que le créateur les lit chaque mois.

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
   `gh issue create --repo <dépôt> --title "<étape> : <résumé>" --label retour-onboarding --body-file <fichier temporaire>`
   (pour une amélioration : `--label amelioration-methode` ou `amelioration-fonction`).
2. Sinon, navigateur piloté : ouvrir `https://github.com/<dépôt>/issues/new/choose`,
   choisir « Retour : blocage ou phrase pas claire », remplir, envoyer (la personne
   doit être connectée à GitHub ; sinon elle crée un compte gratuit elle-même).
3. Sinon : dire à la personne que les retours l'attendent dans
   `retours-template.md`, et qu'elle peut les copier dans une issue elle-même.

Après l'envoi : passer l'entrée à « Envoyé : <lien de l'issue> ». Ne pas renvoyer
deux fois le même point ; plusieurs petits points d'une même séance vont dans une
seule issue.

## 4. Proposer une amélioration au template

Chaque famille rencontre des cas particuliers : une leçon générique, une meilleure
façon d'afficher quelque chose, un outil qui manquait. Quand la personne ou toi
améliorez la méthode ou la page dans cette copie, proposer de la partager.

**Ce qui se partage** : une leçon de `lecons.md` qui vaut pour d'autres familles
(un service d'archives, une méthode, un piège de lecture) ; une correction du
guide ; une amélioration de `outils/` (page de l'arbre, scripts) ou du code du
site. **Ce qui ne se partage jamais** : `arbre.json`, `famille.json`, `moi.json`,
le journal, les actes, les courriers, tout nom ou lieu de la famille. Dans une
proposition, remplacer chaque exemple réel par un exemple inventé.

**L'accord** : même règle qu'au §3 : chaque proposition est montrée et acceptée
par la personne avant l'envoi. **Sécurité** : `securite.md` s'applique à
chaque proposition.

**Une amélioration = une proposition.** Chaque amélioration part dans **sa
propre** issue ou **sa propre** demande de fusion, jamais plusieurs ensemble :
le créateur doit pouvoir accepter l'une et refuser l'autre. Une demande de fusion
ne touche que les fichiers de cette amélioration.

**Comment** :
- Leçon ou correction de texte : une issue « Amélioration de la méthode » avec le
  texte proposé et l'endroit où il irait (fichier et section).
- Amélioration de la page ou d'un outil :
  - si la personne est à l'aise, une **demande de fusion** : `gh repo fork <dépôt>
    --clone=false`, cloner le fork dans un dossier temporaire hors de l'arbre,
    créer une branche, y reporter seulement le changement générique, `git push`,
    `gh pr create --repo <dépôt>` (titre et texte en français : ce que ça change,
    pourquoi, comment l'essayer) ;
  - sinon, une issue « Amélioration visuelle ou du site » qui décrit le changement
    et joint le morceau de code modifié (sans données).
- Noter dans `retours-template.md` ce qui a été proposé, avec le lien.

Le créateur relit chaque proposition ; si elle est retenue, elle arrive chez tout
le monde avec la mise à jour tous les 30 jours (`mise-a-jour.md`).
