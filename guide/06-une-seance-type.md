# 6. Une séance type

> **Tu n'es pas seul.** Une case ou un pourcentage t'intrigue ? Demande à Claude :
> « pourquoi es-tu sûr à 70 % pour cette personne ? ». Il te montre ses preuves.

## Ouvrir la séance

Ouvre le terminal, va dans ton dossier, lance Claude, et dis :

> reprends mon arbre

Claude relit son journal, les avis laissés par ta famille, et te propose en une
phrase la prochaine recherche. Par exemple (exemple inventé) : « Je propose de
chercher le mariage de tes grands-parents Vasseur à Valmont, vers 1920. » Tu dis
oui, ou tu proposes autre chose.

## Pendant la recherche

Claude ouvre sa fenêtre Chromium, cherche dans les registres et te dit ce qu'il
fait. Quand il trouve un acte, il le lit sur l'image, te le transcrit, puis met
l'arbre à jour. Tu peux le regarder faire, ou vaquer à autre chose et revenir.
Laisse l'ordinateur allumé et le terminal ouvert pendant qu'il travaille.

Si le site demande une vérification ou une connexion, il s'arrête et te le dit :
tu le fais dans la fenêtre, puis tu écris « c'est fait ».

Quand il hésite (deux personnes du même nom dans le village, une date qui ne colle
pas), il ne choisit pas à ta place : il te pose une question.

## Quel modèle de Claude, et ses « assistants »

Claude existe en plusieurs modèles, plus ou moins puissants, et il en sort
régulièrement de nouveaux. Claude choisit pour toi selon le travail, avec un but :
bien lire tes actes sans user trop vite ton abonnement.

- **Pour votre conversation** : un modèle fort inclus dans ton abonnement, qui lit
  bien les vieilles écritures (aujourd'hui **Opus**, choisi d'office).
- **Pour un acte qui résiste vraiment** : Claude peut te proposer, pour ce seul
  passage, le modèle le plus puissant du moment (aujourd'hui **Fable**). Il te dit
  avant si cela coûte en plus ou use plus vite ta limite. Tu décides.
- **Pour les gros travaux**, comme parcourir un registre entier pour repérer un
  nom : Claude lance des **assistants**, d'autres Claude sur un modèle moins cher
  qui lit bien les images (aujourd'hui **Sonnet**). Il te le dit quand il le fait.
  Chaque trouvaille d'un assistant est relue par Claude sur l'image avant d'entrer
  dans l'arbre. Pour des tâches simples sur du texte (trier une liste), il peut
  prendre un modèle encore moins cher (aujourd'hui **Haiku**), et relit le résultat.

Les noms entre parenthèses changeront. Quand tu dis « mets à jour la méthode »,
Claude vérifie quels modèles conviennent le mieux au moment où tu le fais.

- Pour voir quel modèle est actif (et ton compte) : tape `/status` puis Entrée.
- Pour en changer : tape `/model`, choisis dans la liste. Ce choix reste pour les
  séances suivantes. En cas de doute, demande à Claude lequel choisir.

### La limite de l'abonnement

Ton abonnement a une limite d'usage, par tranche de 5 heures et par semaine. Plus
le modèle est puissant, plus vite il l'use. Tape `/usage` pour voir où tu en es.

Quand la limite est atteinte, tu peux attendre la tranche suivante. Si le message
parle d'une limite propre à un modèle, tu peux aussi passer un moment sur un modèle
plus économe avec `/model`, pour des tâches simples. **Jamais pour lire un acte et le
saisir dans l'arbre** : reviens d'abord au modèle conseillé par Claude.

## Le fichier public des décès

Une fois, Claude télécharge le fichier public des décès en France depuis 1970,
publié par l'Insee sur data.gouv.fr. Il pèse environ 650 Mo, il est gratuit, et
Claude te prévient avant de le télécharger. Il le range dans `genealogie-donnees`,
hors de ton dossier d'arbre.

Pour toute personne morte depuis 1970, Claude y trouve en quelques secondes la date
et le lieu de naissance et de décès. Une ligne de ce fichier est un indice, pas une
preuve : elle ne donne jamais les parents, et l'acte reste à lire ou à demander.
Tous les trois mois, Claude te propose de le mettre à jour.

## Donner ton avis

Pour toi, **le plus simple est de dire tes avis directement à Claude** pendant la
séance : « la fiche de Firmin est juste », « il y a une erreur sur la date de
mariage de mes grands-parents », « non, ce n'est pas notre famille ». Il les note
dans l'arbre tout de suite.

Sur la page, chaque case et chaque fiche a aussi deux boutons :

- **✓** : c'est juste ;
- **✗** : c'est faux. Ajoute un mot pour dire pourquoi.

Où vont ces clics ?

- **Sur la page ouverte sur ton ordinateur** (sans site), tes ✓ / ✗ restent dans
  ton navigateur, sur cet appareil. Claude ne les voit pas forcément : redis-lui ce
  qui compte.
- **Sur le site de la famille** (étape 7), ils sont enregistrés pour toute la
  famille, et Claude les relit au début de chaque séance.

La rubrique **À valider** rassemble les personnes qui attendent un avis. La
rubrique **Questions à répondre** rassemble ce que Claude ne peut pas trancher seul ;
tu peux y répondre, ou répondre directement dans la conversation.

## Comprendre la page

Sous l'arbre, le bouton **Légende** rappelle tout ce qui suit.

### Le pourcentage

C'est la **certitude** de Claude, de 0 à 100 %, avec une jauge sous la case. Sur
chaque fiche, Claude explique sa raison.

| Certitude | Ce que ça veut dire | Couleur |
|---|---|---|
| 95 à 100 % | acte lu et vérifié | vert |
| 85 à 94 % | acte ou registre, avec un point à confirmer | vert |
| 70 à 84 % | probable | bleu |
| 50 à 69 % | hypothèse sérieuse | orangé |
| moins de 50 % | fragile, ou récit pas encore vérifié | rouge |

### Le contour des cases

| Contour | Ce que ça veut dire |
|---|---|
| trait plein, foncé | **Prouvé par un acte** |
| trait plein, clair | **Connu de la famille** : ce que tu as raconté, pas encore d'acte |
| tirets orangés | **Hypothèse** |
| pointillés, texte en italique | **Récit familial** : une histoire transmise, une légende |
| tirets bleus, fond pâle | **Piste à valider** : Claude pense avoir trouvé cette personne, sans preuve suffisante |

Une piste validée prend un contour vert ; une piste contestée, un contour rouge.

### Les étiquettes des fiches

En haut de chaque fiche, de petites étiquettes résument son état : **Prouvé**,
**Probable**, **Connu de la famille**, **Hypothèse**, **Récit familial**, ou
**Piste à valider**. L'étiquette **Validé par la règle** veut dire que Claude a
lui-même confirmé la personne parce que tout était réuni : au moins deux actes
originaux qui énoncent le lien, lus par lui sur l'image, sans contradiction. Tu peux
toujours la contester.

D'autres signes : une bulle sur la case signale une anecdote à lire dans la fiche ;
« n° 8 » est le numéro d'ancêtre (le numéro Sosa, voir le lexique du
[sommaire](00-sommaire.md)), à partir de la personne en tête de l'arbre.

### La règle d'or

Personne n'entre dans l'arbre sans une source, et chaque source s'ouvre depuis la
fiche, dans la partie **Sources et actes**. Claude n'invente jamais un nom, une
date ni un lieu : un mot mal lu est marqué `[?]`, un passage illisible
`[illisible]`.

> **Quand la conversation devient trop longue**
>
> Claude a une mémoire de travail pour chaque conversation. Une séance de
> généalogie la remplit vite : chaque image d'acte, chaque page de registre y prend
> de la place. Quand elle est pleine, Claude devient lent, oublie le début et peut
> se tromper.
>
> Claude surveille cela et te prévient à un bon moment (un acte lu et saisi, une
> branche terminée). Tu peux aussi regarder toi-même : tape `/context`, une grille
> colorée montre le remplissage. **Si la grille est presque pleine, tape
> `/compact`.**
>
> Deux remèdes :
>
> - **Faire résumer la conversation** : tape `/compact`. Claude garde l'essentiel
>   et libère de la place. Tu peux préciser ce qu'il doit garder, par exemple
>   `/compact garde l'acte en cours`.
> - **Terminer et en ouvrir une nouvelle** : tape `/exit`, relance `claude` dans ton
>   dossier et dis « reprends mon arbre ».
>
> Rien n'est perdu : avant, Claude note dans le journal ce qui a été fait et par où
> reprendre, reconstruit la page et enregistre. Le plus simple reste une
> conversation par séance, ou par branche de la famille.

## Finir la séance

Claude note dans le journal ce qui a été fait, ce qui a échoué et par où reprendre,
reconstruit la page et enregistre. Il te le dit en une phrase : « C'est enregistré
et sauvegardé. »

Pour quitter : `/exit`.

## Tu sais que c'est bon quand…

- Claude t'a proposé une recherche et l'a menée ;
- tu lui as donné ton avis sur au moins une personne ;
- tu sais lire le pourcentage et le contour d'une case ;
- à la fin, Claude a dit que c'était enregistré.

Étape suivante : [7. Mettre l'arbre en ligne](07-mettre-en-ligne.md).
