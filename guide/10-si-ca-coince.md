# 10. Si ça coince

> **Tu n'es pas seul.** Pour chaque panne, il y a une phrase à dire à Claude. Si
> Claude Code ne démarre pas du tout, dis-la dans la discussion sur claude.ai, avec
> une capture d'écran.

Règle générale : décris à Claude ce que tu vois, avec tes mots, et colle le message
d'erreur s'il y en a un. Il vaut mieux un message copié qu'un résumé.

> **Quand Claude te demande de redémarrer**
>
> Claude ne voit les nouveaux outils qu'au début d'une conversation, comme un
> téléphone qui redémarre après une mise à jour. Trois gestes :
>
> 1. Tape `/exit` puis Entrée. (Évite de fermer la fenêtre du terminal à la place :
>    `/exit` termine proprement.)
> 2. Si tu es encore dans ton dossier, tape `claude --continue` : vous reprenez la
>    même conversation. Si tu as fermé le terminal, rouvre-le, va dans ton dossier
>    comme d'habitude, puis tape `claude --continue`.
> 3. Dis-lui : « reprends l'installation ».
>
> **Rien n'est perdu** : avant de te le demander, Claude a noté dans son journal où
> vous en étiez.

> **Aide le template à s'améliorer**
>
> Chaque fois que tu bloques, hésites ou ne comprends pas une phrase de ce guide,
> Claude le note dans `retours-template.md` (sans aucun nom de ta famille). Avec
> ton accord, il l'envoie au créateur du template : c'est une « issue » sur la page
> GitHub du template (onglet *Issues* → *New issue*). Tu peux aussi le faire
> toi-même. Le créateur lit ces retours chaque mois et corrige le guide pour tout
> le monde. Phrase à dire : « envoie mes retours ».

Les demandes de permission de Claude Code (« Do you trust the files in this
folder? », Yes / No) sont expliquées dans l'encadré « Quand Claude Code te demande
la permission » de l'[étape 2](02-installer-claude.md).

## Installer et lancer Claude

**Le terminal répond « command not found » ou « n'est pas reconnu » quand je tape
`claude`.**
La fenêtre date d'avant l'installation : ferme-la et ouvres-en une nouvelle. Si ça
continue, tape `claude doctor`. Dans la discussion claude.ai : « Je suis sur Mac
(ou PC), j'ai installé Claude Code mais le terminal ne trouve pas la commande
claude. Voici le message : … »

**Windows affiche « Windows a protégé votre ordinateur ».**
C'est le filtre de sécurité de Windows. Si le fichier vient d'être téléchargé
depuis claude.ai, clique sur **Informations complémentaires**, puis **Exécuter quand
même**. Pour tout autre fichier, ne le fais pas. Dans le doute, dans la discussion
claude.ai : « Windows m'affiche cet écran en installant Claude, voici la capture :
est-ce normal ? »

**Windows m'avertit quand je colle une ligne dans le terminal.**
Le terminal prévient quand on colle du texte copié ou plusieurs lignes. Pour une
ligne de ce guide, choisis « Coller quand même ».

**Le Microsoft Store s'ouvre tout seul.**
Sous Windows, une commande Python peut ouvrir le Store quand Python n'est pas
installé. Ferme-le. À dire à Claude : « Le Microsoft Store s'est ouvert : installe
Python toi-même, s'il te plaît. »

**J'ai répondu « No » par erreur à une demande de permission.**
Rien de grave. À dire : « J'ai dit non par erreur, recommence. »

**Le terminal répond `cd: no such file or directory`, ou je ne retrouve plus mon
dossier.**
Le chemin tapé ne correspond à aucun dossier. Recommence avec la méthode du
glisser-déposer (Mac) ou de la barre d'adresse (Windows), étape 3, partie F. Si tu
ne sais plus où est le dossier, lance Claude dans ton dossier personnel (ouvre le
terminal et tape simplement `claude`) et dis : « Trouve mon dossier d'arbre
`arbre-famille` et dis-moi comment y aller. »

**Claude ne connaît pas mon arbre, ou ne parle pas de généalogie.**
Il n'a pas été ouvert dans le dossier de l'arbre. Tape `/exit`, puis va dans ton
dossier (étape 3, partie F) et relance `claude`. À dire : « Dans quel dossier es-tu
ouvert ? Je veux travailler dans mon dossier d'arbre. »

**J'ai fermé le terminal, ou l'ordinateur s'est mis en veille, pendant que Claude
travaillait.**
Rouvre le terminal, va dans ton dossier et tape `claude --continue` : la dernière
conversation reprend. Puis dis : « On a été interrompus : regarde où tu en étais et
reprends. » Pour choisir une conversation plus ancienne : `claude --resume`, qui
affiche la liste. Sinon, « reprends mon arbre » suffit : le journal garde tout.

**Mon dossier est sur un disque externe et Claude ne le trouve plus.**
Le disque n'est pas branché. Branche-le, puis ouvre Claude dans le dossier.

**Mon dossier est dans un Drive (Google Drive, iCloud, OneDrive, Dropbox).**
À dire : « Mon dossier d'arbre est dans un Drive : aide-moi à le déplacer sur mon
ordinateur sans rien perdre. »

## GitHub

**L'invitation au template a expiré.**
Une invitation ne dure que 7 jours. Demande-en une nouvelle à la personne qui t'a
proposé le template, puis accepte-la dans l'e-mail (« Accept invitation »).

**GitHub me demande un second code (double authentification) et je suis perdu.**
C'est une protection de ton compte : en plus du mot de passe, un code à usage
unique. Dans la discussion claude.ai : « GitHub me demande d'activer la double
authentification (ou de saisir un code), je suis sur Mac (ou PC) : guide-moi pas à
pas. »

**Claude dit que l'enregistrement sur GitHub a échoué.**
À dire : « L'enregistrement sur GitHub a échoué : regarde pourquoi et dis-moi quoi
faire. » Le plus souvent, ta connexion à GitHub a expiré (tu te reconnectes quand
Claude te le demande), ou un fichier est trop gros (Claude le réduit).

**J'ai modifié quelque chose sur la page du template au lieu de ma copie.**
Ne touche plus à rien et préviens la personne qui t'a invité. À dire à Claude :
« J'ai modifié par erreur le template sur GitHub au lieu de ma copie : aide-moi à voir
ce que j'ai changé. »

## Le navigateur piloté

**« Ça ne marche pas » juste après une installation.**
Claude n'a pas encore redémarré : suis l'encadré en haut de cette page.

**La fenêtre du navigateur ne s'ouvre pas.**
Vérifie que tu as lancé Claude depuis le terminal, dans ton dossier. Puis dis : « La
fenêtre du navigateur ne s'ouvre pas. Vérifie ton connecteur et dis-moi ce que je
dois faire. » Claude vérifie, avec la commande `/mcp`, que son connecteur est bien
chargé, et répare ce qui manque.

**Claude dit que le profil du navigateur est verrouillé.**
Une autre fenêtre du navigateur piloté est restée ouverte. Ferme-la, puis dis :
« J'ai fermé l'autre fenêtre, réessaie. »

**Un site affiche « je ne suis pas un robot », demande un compte ou des conditions
à accepter.**
C'est normal. Fais-le toi-même dans la fenêtre ouverte, puis écris : « c'est
fait ».

**Un site refuse d'afficher un registre.**
À dire : « Le site ne s'affiche pas, propose-moi une autre façon de lire cet
acte. » Claude ne force jamais une protection. Il peut te demander d'ouvrir la
page toi-même et de lui envoyer une capture de l'acte.

## La page de l'arbre

**La page de l'arbre ne montre pas les derniers changements.**
Recharge la page : `⌘R` sur Mac, `F5` sur Windows. Si rien ne change, dis :
« Reconstruis la page de l'arbre et vérifie qu'elle s'affiche. »

**Sous Windows, je vois deux fichiers `arbre`.**
Windows cache la fin des noms de fichiers. Celui qui porte l'icône de ton
navigateur est la page (`arbre.html`) : c'est celui-là qu'on ouvre. L'autre
(`arbre.json`) contient les données ; n'y touche pas.

**Une personne me semble fausse.**
Dis-le à Claude : « Je pense que la fiche de Firmin est fausse, voici ce que je
sais : … » (exemple inventé). Il réexamine ses preuves.

## La conversation et l'abonnement

**Claude devient lent, se répète ou oublie ce qu'on vient de faire.**
La conversation est trop longue (encadré de l'[étape 6](06-une-seance-type.md)).
À dire d'abord : « Note où on en est dans le journal, je vais ouvrir une nouvelle
conversation. » Puis tape `/compact` pour la faire résumer, ou `/exit`, relance
`claude` et dis « reprends mon arbre ».

**Un message dit que la limite d'usage est atteinte.**
Tape `/usage` pour voir quand elle se libère, et attends. Si le message parle d'une
limite propre à un modèle, `/model` permet de passer sur un autre pour des tâches
simples, jamais pour lire et saisir un acte.

**Je ne sais pas quel modèle est actif.**
Tape `/status`. Pour revenir au modèle conseillé : demande à Claude lequel choisir,
puis tape `/model` et choisis-le (aujourd'hui Opus).

## Le site de la famille

**Cloudflare me demande une carte bancaire.**
Arrête-toi, ne saisis rien. À dire à Claude : « Cloudflare me demande une carte
bancaire à cet écran (voici une capture) : est-ce nécessaire ? » Si on te demande de
choisir une offre, choisis la gratuite (**Free**).

**Un proche ne reçoit pas le code pour entrer sur le site.**
Le code n'arrive que si son adresse est autorisée, il est envoyé dans un e-mail en
anglais et ne vaut que 10 minutes. Demande-lui de regarder dans ses courriers
indésirables (spam), et de réessayer avec exactement l'adresse que tu as donnée. À
dire à Claude : « Ma cousine ne reçoit pas le code pour entrer sur le site : vérifie
que son adresse est bien autorisée. »

**Le site n'est pas à jour.**
Après un enregistrement, compte quelques minutes, puis recharge la page. Sinon, à
dire : « Le site de la famille n'affiche pas les derniers changements : vérifie la
dernière mise à jour. »

## Le fichier des décès

**Le téléchargement du fichier des décès s'est arrêté.**
À dire : « Reprends le téléchargement du fichier des décès. » Il repart là où il
s'était arrêté.

**Je manque de place sur l'ordinateur.**
À dire : « Je n'ai pas assez de place pour le fichier des décès : comment faire
sans ? » Claude peut interroger ce fichier en ligne, sans compte, en attendant.

## Tu sais que c'est bon quand…

- la panne a disparu et Claude a repris là où vous en étiez ;
- si elle revient, tu sais quelle phrase lui dire.

Retour au [sommaire](00-sommaire.md).
