# 4. La première séance

> **Tu n'es pas seul.** À partir de maintenant, Claude Code est ton premier appui :
> si quelque chose t'échappe pendant la séance, dis-le-lui simplement (« je n'ai
> pas compris », « où est ce dossier ? »). Il t'explique pour ton ordinateur.

## Lancer la séance

1. Ouvre Claude dans ton dossier d'arbre (étape 3, partie F).
2. Écris :

   > commençons mon arbre

C'est tout. Claude mène la séance, une question à la fois.

Pendant la séance, Claude te demandera parfois la permission de lancer une
commande : réponds **Yes**. Si tu ne comprends pas ce qu'il veut faire, réponds
**No** et demande-lui de t'expliquer (encadré « Quand Claude Code te demande la
permission », [étape 2](02-installer-claude.md)).

<!-- capture : le terminal avec Claude lancé dans le dossier et la phrase « commençons mon arbre » -->

## Ce que Claude va te demander

D'abord quatre petites questions, pour bien te guider ensuite :

1. **Ton prénom.**
2. **Mac ou PC.** Il pourrait le voir tout seul, mais il te le demande : ensuite, il
   ne te donne que les consignes de ton ordinateur.
3. **Ton adresse e-mail.** Elle lui sert à choisir le bon bouton de messagerie pour
   les lettres aux mairies, à préparer plus tard le site de la famille, et à t'y
   reconnaître. Elle reste dans ton dossier, sur ton ordinateur.
4. **Où est rangé ton dossier** (ordinateur, disque externe ou Drive).

Il vérifie aussi quel modèle de Claude est actif. Pour la généalogie, il conseille
un modèle fort inclus dans ton abonnement, qui lit bien sans user trop vite ta
limite (aujourd'hui Opus, celui qui est choisi d'office). L'étape 6 en dit plus.

Pour construire ta page, Claude a besoin de **Python**, un programme gratuit. S'il
manque, Claude te propose de l'installer (au plus tard à l'étape 4 bis) : accepte.
Sous Windows, si le **Microsoft Store** s'ouvre tout seul, ferme-le et laisse
Claude faire l'installation.

Ensuite, il démarre ton arbre. Deux portes d'entrée, au choix.

### Porte 1 : déposer un document

Mets un document dans le dossier `documents/` de ton arbre : ton livret de famille,
celui de tes parents, un faire-part, un vieil arbre dessiné, l'export d'un site de
généalogie… Une photo prise avec ton téléphone suffit, pourvu qu'elle soit nette
(l'[étape 5](05-ranger-tes-documents.md) explique comment la faire passer sur
l'ordinateur). Dis à Claude « je l'ai déposé ». Il le lit et en tire les noms, les
dates et les lieux.

Une **pièce d'identité** (carte d'identité, passeport) marche aussi. Dis-le à
Claude avant : il crée un dossier `documents/identite/`, où tu la déposes. Ce
dossier n'est jamais sauvegardé sur GitHub ni mis sur le site. Claude n'en tire que
l'état civil : nom, prénoms, date et lieu de naissance. Il ne recopie ni le numéro
ni la photo, et il te propose de retirer la pièce une fois lue.

### Porte 2 : raconter ce que tu sais

Réponds simplement à ses questions : ta naissance (date, lieu), les endroits où tu
as vécu, tes parents, tes frères et sœurs, tes grands-parents, peut-être tes
arrière-grands-parents. Avec les dates et les lieux que tu connais, même
approximatifs.

« Je ne sais pas » est une réponse normale : c'est justement le travail de la
recherche.

## Un début suffit

**Tu n'as pas besoin de tout savoir, ni de tout écrire avant de commencer.** Dès que
Claude a ta fiche et celles de tes parents, il construit ta page et te la montre.
Le reste se complète au fil des séances.

Ce que tu racontes entre dans l'arbre comme « connu de la famille ». Ce que Claude
lit sur un document entre avec ce document pour preuve. Les actes trouvés ensuite
viendront confirmer, ou corriger.

Exemple inventé : Anselme Kerbrat dit à Claude que son père s'appelle Firmin
Kerbrat et qu'il est né « vers 1948, à Valmont ». Claude crée la fiche de Firmin
avec ces informations, marquées « connu de la famille ». Le jour où Anselme dépose
le livret de famille de ses parents, la fiche gagne une preuve et la date exacte.

## Les vivants

Claude te posera ensuite une question importante. Ton arbre contient des personnes
vivantes : toi, peut-être tes parents, tes frères et sœurs, et leurs dates et
lieux de naissance sont des données personnelles. Si tu ouvres un jour le site à ta
famille, ces informations seront visibles des proches que tu autorises, et il vaut
mieux avoir l'accord des personnes concernées. Tu choisis donc si les vivants
figurent avec leurs dates et leurs lieux, ou seulement avec leur prénom, juste ce
qu'il faut pour relier l'arbre. Tu pourras changer d'avis plus tard : dis-le
simplement à Claude.

Il te demandera aussi qui tu imagines inviter sur le site, sans les adresses pour
l'instant. Rien n'est mis en ligne aujourd'hui.

## À la fin de la séance

Claude :

- te propose la première recherche, par exemple l'acte de mariage de tes
  grands-parents ;
- te propose d'installer son navigateur et la sauvegarde : c'est l'étape suivante,
  et tu peux enchaîner tout de suite ou une autre fois ;
- te propose de télécharger le fichier public des décès (voir étape 6) ;
- note tout dans le journal de ton dossier (`journal.md`), pour reprendre la
  prochaine fois exactement là où vous vous êtes arrêtés.

La prochaine fois, ouvre le terminal, va dans ton dossier, lance Claude et dis :
« reprends mon arbre ».

## Tu sais que c'est bon quand…

- tu ouvres la page de l'arbre (double-clic sur `arbre.html`, ou recharge-la si
  elle était déjà ouverte : `⌘R` sur Mac, `F5` sur Windows) et tu vois ta case et
  celles de tes parents à la place du message « Ton arbre est vide » ;
- tu as répondu à la question des vivants ;
- Claude t'a dit quelle sera la prochaine recherche.

Étape suivante : [4 bis. Un navigateur et une sauvegarde](04b-navigateur-et-sauvegarde.md).
