# La conversation : modèle, agents, mémoire

## 1. Quel modèle pour quel travail

Les modèles de Claude changent souvent : un nouveau sort, le meilleur d'hier devient
le modèle courant. La méthode raisonne donc par **rôles**, et les noms entre
parenthèses ne sont que ceux du moment. Le but : de bons modèles pour la lecture
des actes, sans épuiser l'abonnement de la personne ni la bloquer trop vite.

| Rôle | Pour quoi | Aujourd'hui |
|---|---|---|
| **Modèle de travail** | la conversation : déchiffrer, vérifier chaque acte sur l'image, trancher, tenir l'arbre | le meilleur équilibre entre qualité de lecture et consommation, inclus dans l'abonnement : Opus (modèle par défaut) |
| **Modèle de pointe** | un passage précis qui résiste (écriture très difficile, contradiction serrée), ponctuellement, puis retour au modèle de travail | le plus puissant du moment : Fable ; il peut être facturé en plus de l'abonnement ou avoir sa propre limite : ne le proposer qu'en le disant, avec l'accord de la personne |
| **Modèle économe** | les assistants qui dépouillent un registre entier pour repérer des noms (des centaines de vues : c'est ce travail qui use la limite) | un modèle moins cher qui lit bien les images : Sonnet |
| **Modèle léger** | les assistants sur du **texte seul**, dont le résultat se vérifie facilement : trier ou dédoublonner une liste, rapprocher des noms de communes de leur code Insee, comparer deux fichiers, remettre des notes en forme | le moins cher du moment : Haiku ; jamais pour une image, jamais pour décider qui est qui, jamais pour écrire dans l'arbre |
| **Sans modèle** | tâches mécaniques (lister des images, télécharger) | un script, pas d'assistant |

Les assistants sur du texte (extraire des dates de transcriptions, histoire des
lieux, anecdotes) sont très utiles, sans le risque des images ; le modèle économe
leur suffit.

**Le modèle léger, sans perte de qualité.** On ne lui confie que ce qu'on peut
vérifier d'un coup d'œil : le modèle de travail relit son résultat (en entier
s'il est court, sinon par sondage d'une dizaine de lignes) avant de s'en servir.
À la moindre erreur, ou si l'assistant hésite, signale un cas douteux ou doit
interpréter (une écriture, une parenté, un lieu ambigu), refaire la tâche avec le
modèle économe, et le noter dans `lecons.md` pour ne plus confier ce genre de
tâche au modèle léger. Dans le doute, prendre le modèle économe : l'écart de coût
est faible sur du texte.

**Quand les modèles changent.** À chaque « mets à jour la méthode », et quand la
personne signale un nouveau modèle, relire la page officielle des modèles de
Claude Code (code.claude.com/docs, « model configuration ») et la page des offres :
quel modèle est par défaut, lequel est le plus puissant, ce qui est facturé à part,
ce qui consomme le plus. Remettre à jour la colonne « Aujourd'hui » si besoin. Ne
jamais basculer la personne d'office sur un nouveau modèle plus puissant : le
critère est le rapport entre qualité de lecture et consommation, pas la puissance
seule.

À dire à la personne, à la première séance et quand elle approche de sa limite :
« Claude existe en plusieurs modèles. Pour notre conversation, j'utilise un modèle
fort, inclus dans ton abonnement, qui lit bien les vieilles écritures sans user
trop vite ta limite. Pour les gros dépouillements, je me fais aider par des
assistants moins chers, et je te le dis quand je le fais. Si un acte résiste
vraiment, je peux te proposer un modèle plus puissant pour ce seul passage, en te
disant ce que ça coûte. »
Choisir et vérifier le modèle : `/status` montre le modèle actif, `/model` en change
(le choix reste pour les séances suivantes). Si un message dit qu'une limite propre
à un modèle est atteinte, passer à un autre modèle avec `/model` permet de
continuer, pour des tâches simples ; jamais pour lire et saisir un acte.

## 2. Garde-fous des agents

- **Lots de 40 à 60 vues au plus** par agent ; moins (15 à 20 planches) si l'agent
  a déjà inventé des notes ou si les images sont denses.
- **Un seul agent à la fois qui lit des images** : la limite d'affichage d'images
  est partagée ; elle sature quand plusieurs agents lisent en même temps. Un seul
  agent à la fois dans le navigateur ; les autres travaillent par téléchargement
  direct.
- **Consigne obligatoire** dans chaque demande : « Si une image ne s'affiche pas,
  arrête-toi et dis-le ; n'écris jamais de note pour une vue que tu n'as pas
  vue. »
- **Notes au fil de la lecture** : l'agent tient un fichier dans `recherches/`, une
  ligne par vue lue ; son contexte perd les images anciennes.
- **Une seule cible**, la méthode de téléchargement exacte, des planches de marges
  déjà préparées, et la consigne de s'arrêter dès la trouvaille.
- **Toute trouvaille d'un agent est relue sur l'image** par la conversation
  principale avant d'entrer dans l'arbre. Un acte déjà connu qui revient avec des
  détails nouveaux invérifiables est un signal d'alerte.
- **Un agent interrompu se reprend** (en lui renvoyant un message) au lieu d'être
  relancé de zéro.
- Préférer lire soi-même les vues ciblées (tables, actes repérés).
- **Un agent qui « lit vite » et conclut « rien » n'a rien prouvé.** Les images
  quittent sa mémoire au bout de quelques appels : un agent à qui l'on donne des
  centaines de vues s'arrête souvent après une vingtaine sans le dire. Lui demander
  d'écrire ce qu'il lit après chaque zoom (une ou deux vues par appel, moitié gauche
  puis moitié droite), et de **lister les vues vraiment lues** ; ne compter comme
  « vu » que ce qui est dans cette liste. Au-delà de ~25 vues, découper en plusieurs
  agents successifs.
- Avec l'outil de captures d'écran, attendre au moins une seconde après chaque
  navigation : sinon l'image affichée peut être celle de la vue précédente. La
  capture ne marche que sur l'onglet actif de la fenêtre.

## 3. Surveiller le remplissage de la conversation

Une séance de généalogie remplit vite la mémoire de travail (images d'actes, pages
de registres). Au-delà, la conversation devient lente, oublie le début et se
trompe.

- Surveiller le remplissage : `/context` l'affiche sous forme de grille colorée ; `/usage` montre ce qui reste de l'abonnement sur la tranche de 5 heures et sur la semaine.
- À un point d'arrêt naturel (un acte lu et saisi, une branche bouclée), ou dès que
  la conversation devient longue, le dire à la personne et conseiller l'un des
  deux remèdes, en expliquant pourquoi ; ne pas attendre que ça se dégrade :
  - **résumer** la conversation avec `/compact` (on peut ajouter ce qu'il faut garder, par exemple `/compact garde l'acte en cours`) ;
  - **terminer et en ouvrir une nouvelle**, qui commence par « reprends mon arbre ».
- Message type : « On a beaucoup lu aujourd'hui et ma mémoire de travail se remplit.
  J'ai tout noté dans le journal. Je te conseille de [résumer / fermer et rouvrir]
  maintenant : rien ne sera perdu. »
- Recommandation par défaut : une conversation par séance ou par branche, plutôt
  qu'une conversation sans fin.

## 4. Avant de résumer, fermer ou redémarrer

Toujours, avant :

1. écrire dans `journal.md` ce qui a été fait, ce qui a échoué et le point de
   reprise (prochaine action précise, avec les liens et les cotes) ;
2. reconstruire la page (`python3 outils/construire.py`) ;
3. enregistrer (commit et push).

La nouvelle conversation relit le journal (déroulé de `SKILL.md`).

## 5. Moments où un redémarrage est nécessaire

Seul l'ajout d'un connecteur (navigateur, messagerie ou autre) demande de
relancer Claude Code. Les skills (dont « mets à jour la méthode ») et la plupart
des réglages sont pris en compte sans redémarrer ; au besoin, `/reload-skills`.
Regrouper les ajouts de connecteurs, puis un seul redémarrage avec le message de
`installation.md` §2.
