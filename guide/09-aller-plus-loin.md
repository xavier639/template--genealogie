# 9. Pour aller plus loin

> **Tu n'es pas seul.** Ces options sont facultatives. Avant d'en activer une,
> demande à Claude : « explique-moi ce que ça change pour moi ».

## Brancher ta boîte mail

Avec le bouton de la rubrique Démarches (étape 8), tout le monde peut écrire aux
mairies sans rien brancher. Si tu préfères que Claude prépare lui-même les
courriels et suive les réponses, tu peux relier ta boîte mail à Claude.

### Ce que ça change

- Claude prépare chaque courriel **en brouillon** dans ta boîte.
- Tu le relis, et tu donnes ton accord **pour ce message-là**. Sans ton « oui »,
  rien ne part.
- Claude relève les réponses, au plus une fois par jour ou quand tu lui signales
  un retour, et les range sous un libellé « Généalogie », hors de ta boîte de
  réception.
- Il range l'acte reçu dans ton dossier, met l'arbre à jour et te propose une
  réponse (remerciement, ou précisions si ce n'est pas le bon acte).

### Ce que Claude voit

Une fois la boîte branchée, Claude a techniquement accès à ta boîte : il peut y
chercher et lire des courriels, préparer des brouillons, ranger, envoyer et
répondre. La méthode qu'il suit lui interdit de lire autre chose que les échanges
de généalogie, et d'envoyer quoi que ce soit sans ton accord pour chaque message.
Le connecteur lui-même demande aussi, par défaut, une validation avant chaque
envoi. Si cet accès te gêne, reste au bouton : il fait très bien l'affaire.

### Brancher

C'est toi qui fais la connexion, sur le site claude.ai.

**Gmail :**

1. Sur claude.ai, va dans **Customize > Connectors** (Personnaliser > Connecteurs
   si ton interface est en français). Adresse directe :
   [claude.ai/customize/connectors](https://claude.ai/customize/connectors).
2. Choisis **Gmail** et connecte-toi avec ton compte Google.
3. Si Claude Code est ouvert, quitte-le avec `/exit`, relance-le dans ton dossier,
   et dis :

   > branche ma boîte mail

   Les connecteurs ajoutés sur claude.ai apparaissent dans Claude Code au démarrage
   suivant. Claude vérifie que tout répond, puis prépare les libellés.

**Outlook, Hotmail, Live ou MSN :** même chemin, avec le connecteur
**Microsoft 365** (**Connect**, puis choisis ton compte personnel). Il permet de
lire, rédiger, envoyer et ranger, mais pas de joindre une pièce à un envoi.

**Autre messagerie** (Orange, Free, Yahoo, La Poste…) : pas de connecteur ; le
bouton de la rubrique Démarches reste le bon chemin.

<!-- capture : la page Customize > Connectors de claude.ai avec Gmail et Microsoft 365 -->

### Débrancher

- Sur claude.ai : **Customize > Connectors** (Personnaliser > Connecteurs),
  choisis le connecteur, puis **Disconnect** (Déconnecter) et confirme.
- Côté Google, retire aussi l'autorisation sur
  [myaccount.google.com/connections](https://myaccount.google.com/connections).
  Côté Microsoft, dans les réglages de ton compte Microsoft.
- Pour le couper seulement dans le dossier de l'arbre, sans le débrancher : dans
  Claude Code, tape `/mcp`. Une liste s'affiche : déplace-toi avec les flèches du
  clavier, valide avec Entrée, et quitte la liste avec Échap. Choisis le
  connecteur et désactive-le.

## Transcrire les voix

Tes proches peuvent enregistrer leur voix sur le site (un souvenir raconté, une
réponse à une question). L'enregistrement reste tel quel. En option, Claude peut le
transcrire en texte, sur ton ordinateur, pour en tirer les noms et les dates.

Dis à Claude : « installe la transcription des voix ». Il t'explique ce qu'il faut
installer avant de le faire. Une transcription peut se tromper sur les noms propres :
en cas de doute, Claude te demandera de réécouter.

## Recevoir les améliorations du template

Le template d'origine s'améliore avec le temps : méthode, page, outils. Ta copie ne
change pas toute seule. Pour récupérer les nouveautés, dis :

> mets à jour la méthode

Claude récupère la dernière version du template, te montre en mots simples ce qui
change, et te demande ton accord avant d'écrire quoi que ce soit. Il ne touche
jamais à ton arbre, à ton journal, à tes documents ni aux leçons propres à ta
famille. Il te faut pour cela avoir toujours accès au template sur GitHub.

Si un jour cet accès t'est retiré, ton arbre reste à toi et continue de marcher
exactement comme avant : seules les mises à jour de la méthode s'arrêtent.

Rappel : tu travailles dans ta copie, jamais sur la page du template lui-même.

## Tu sais que c'est bon quand…

- si tu as branché ta boîte : Claude t'a montré un premier brouillon, et rien n'est
  parti sans ton accord ;
- si tu as installé la transcription : Claude t'a montré le texte d'une première
  voix ;
- si tu as mis à jour la méthode : Claude t'a dit ce qui a changé, et ta page
  s'ouvre toujours.

Étape suivante, en cas de souci : [10. Si ça coince](10-si-ca-coince.md).
