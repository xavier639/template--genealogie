# 1. Ce que tu vas obtenir

> **Tu n'es pas seul.** Une question sur cette page ? Colle la phrase d'aide du
> [sommaire](00-sommaire.md) dans la discussion Claude, avec le passage qui te
> pose problème.

## Ton arbre t'appartient

Ton arbre vit sur ton ordinateur, dans un dossier à toi. Aucune société de
généalogie ne l'héberge, aucun compte sur un site de généalogie n'est nécessaire,
rien n'est revendu ni partagé. C'est toi qui décides qui le voit : tu peux l'ouvrir
aux membres de ta famille que tu choisis, et à eux seuls. Et tu peux à tout moment
le télécharger pour l'importer dans Geneanet, MyHeritage, Filae ou un autre
logiciel.

> **Qui voit quoi**
>
> - **Claude.** Ce que tu montres à Claude pendant une séance (documents, actes,
>   questions) passe par les serveurs d'Anthropic, la société qui fait Claude,
>   pour être traité. Ton arbre n'est hébergé par personne d'autre que toi, mais
>   ce que tu fais lire à Claude voyage jusqu'à ses serveurs.
>   - **Le réglage à connaître.** Anthropic peut se servir de tes conversations
>     pour améliorer ses modèles si un réglage est activé. Tu choisis. Sur
>     claude.ai : clique sur ton nom, puis **Settings > Privacy** (Paramètres >
>     Confidentialité si ton interface est en français), et l'interrupteur
>     **« Help Improve our AI models »**. Lien direct :
>     [claude.ai/settings/data-privacy-controls](https://claude.ai/settings/data-privacy-controls).
>     Le même réglage vaut pour Claude Code ; dans Claude Code, la commande
>     `/privacy-settings` l'ouvre aussi. Si tu le désactives, tes nouvelles
>     conversations ne servent plus ; celles déjà utilisées le restent.
>   - **Combien de temps c'est gardé.** Réglage activé : 5 ans. Réglage désactivé :
>     30 jours. Une conversation que tu supprimes est effacée des serveurs sous
>     30 jours ; une conversation signalée par les systèmes de sécurité peut être
>     gardée jusqu'à 2 ans. Sur ton ordinateur, Claude Code garde aussi le texte de
>     tes séances pendant 30 jours.
> - **Le site de la famille**, si tu le mets en ligne (étape 7) : une copie de
>   l'arbre est hébergée chez Cloudflare, un hébergeur de sites, protégée et
>   visible des seules adresses e-mail que tu autorises. Sans mise en ligne, rien
>   n'est publié.
> - **GitHub** (étape 3) : la sauvegarde de ton dossier, dans un espace **privé**
>   que toi seul vois.
> - **Un Drive** (Google Drive, iCloud, OneDrive, Dropbox), si tu y ranges ton
>   dossier : le fournisseur le stocke, comme tes autres fichiers. Ce guide te
>   déconseille d'ailleurs de le faire (étape 3).
> - **Les sites d'archives et le fichier public des décès** : Claude y lit. Il n'y
>   envoie rien de ta famille, seulement les noms qu'il cherche.
> - **Les courriers** aux mairies partent de ta messagerie, envoyés par toi.

<!-- capture : l'écran Settings > Privacy de claude.ai avec l'interrupteur « Help Improve our AI models » -->

## La page de ton arbre

Ton arbre s'affiche dans une page, le fichier `arbre.html` de ton dossier. Tu
l'ouvres en double-cliquant dessus : elle s'ouvre dans ton navigateur habituel,
même sans internet. Un menu à gauche mène à ses différentes rubriques :

- **Arbre** : les cases de ta famille, génération par génération ;
- **Questions à répondre** : ce que Claude n'a pas pu trancher seul ;
- **Partager un souvenir** : pour que toi et tes proches racontiez ce que vous
  savez ;
- **Démarches** : les lettres aux mairies, prêtes à envoyer ;
- **À valider** : les personnes que Claude pense avoir trouvées et qui attendent
  ton avis ;
- **Histoires de famille**, **Carte**, **Héros** (soldats, résistants et destins
  singuliers), **Frise du temps**, **Toutes les personnes**.

<!-- capture : la page arbre.html avec un arbre de quelques générations (exemple inventé) -->
<!-- capture : une fiche ouverte, avec « Sa vie » et « Sources et actes » -->

Chaque personne a sa fiche : sa vie, les actes qui la prouvent, et un pourcentage
qui dit à quel point Claude est sûr de lui. Tu peux dire si c'est juste ou faux.
L'étape 6 explique tout cela en détail.

## Qui fait quoi

**Claude** cherche dans les archives en ligne, lit les vieux actes, les transcrit,
remplit l'arbre, construit la page, écrit les lettres aux mairies et sauvegarde
le tout. Il installe lui-même les outils dont il a besoin.

**Toi**, tu racontes ce que tu sais, tu déposes tes papiers de famille, tu tranches
les doutes, tu crées tes comptes et tu t'y connectes, tu passes les vérifications
« je ne suis pas un robot », et tu envoies les courriers. Claude ne tape jamais de
mot de passe ni de numéro de carte, et rien ne part sans ton accord.

## Ce qu'il te faut

- **Un ordinateur** : un Mac sous macOS 13 ou plus récent, ou un PC sous Windows 10
  (version 1809 ou plus récente) ou Windows 11, avec au moins 4 Go de mémoire vive
  et une connexion internet. Ni tablette ni téléphone : il faut un vrai ordinateur.
- **Un abonnement Claude payant.** L'offre gratuite de claude.ai ne donne pas
  accès à Claude Code. L'abonnement **Pro** suffit. La page officielle des tarifs
  l'affiche à **20 $ par mois**, ou **17 $ par mois** en paiement annuel (200 $
  payés d'avance). Ces prix sont en dollars et **hors taxes**. Le montant exact,
  taxes comprises, est affiché sur la page de paiement avant que tu valides. Les
  offres Max (100 $ par mois) et Ultra (200 $ par mois) donnent plus d'usage ; tu
  n'en as pas besoin pour commencer.
- **Une adresse e-mail.**
- **Un compte GitHub**, que tu as déjà si tu lis ce guide sur GitHub (sinon, voir
  l'Étape 0 du [LISEZ-MOI](../LISEZ-MOI.md)).

**Claude est le seul outil payant.** GitHub (la sauvegarde), Chromium (le
navigateur que Claude pilote) et Cloudflare (le site de la famille) sont gratuits.
Tu crées toi-même tes comptes ; Claude installe les outils.

### Si tu utilises ChatGPT

Ce projet fonctionne avec Claude. Si tu utilises ChatGPT, prends un abonnement
Claude pour ce projet ; tu peux garder ChatGPT pour le reste.

### L'abonnement a une limite d'usage

Même payant, l'abonnement fixe une quantité de travail par tranche de 5 heures et
par semaine. Cette limite est commune à la discussion Claude et à Claude Code. Une
longue séance de lecture d'actes peut l'atteindre : il suffit alors d'attendre la
tranche suivante. L'étape 6 explique comment la ménager.

## Prendre l'abonnement

1. Va sur [claude.ai](https://claude.ai) et crée un compte avec ton adresse e-mail
   (ou connecte-toi si tu en as déjà un).
2. Choisis l'offre **Pro** et paie avec ta carte. C'est toi qui le fais, sur le
   site. Vérifie le montant affiché avant de valider.
3. Pendant que tu y es, ouvre **Settings > Privacy** (Paramètres >
   Confidentialité) et règle l'interrupteur « Help Improve our AI models » comme
   tu le souhaites (voir l'encadré plus haut).

<!-- capture : la page des offres de claude.ai, offre Pro mise en évidence -->

## Tu sais que c'est bon quand…

- sur claude.ai, les réglages de ton compte affichent l'offre Pro (ou une offre
  supérieure). Plus tard, dans Claude Code, la commande `/status` te montrera aussi
  ton compte ;
- tu as choisi ton réglage de confidentialité ;
- tu sais en une phrase ce que fait Claude et ce que tu fais toi.

Étape suivante : [2. Installer Claude](02-installer-claude.md).
