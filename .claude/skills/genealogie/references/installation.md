# Installations que fait Claude

C'est toi qui installes : la personne ne tape pas de commande compliquée. Elle fait
seulement ce que toi tu ne dois pas faire : créer ses comptes, se connecter, passer
les vérifications « je ne suis pas un robot », accepter une autorisation dans une
fenêtre. Jamais de mot de passe ni de carte bancaire saisis par toi.

Le pilotage du navigateur ne marche que si Claude Code tourne **sur l'ordinateur
de la personne**, lancé dans le dossier de l'arbre, pas depuis une session dans le
cloud ni depuis la simple discussion. Si tu n'y es pas, dis-le : « Ouvre le
terminal, va dans ton dossier, lance Claude, et redemande-moi. »

Consignes données pour son système seulement (`moi.json` → `systeme`).

**Si une étape coince** : aider d'abord (§8 « Pannes connues », une action à la
fois), puis noter le blocage dans `retours-template.md` (`retours.md` §2), même s'il
a été résolu : c'est ce qui permet d'améliorer le guide. Noter aussi tes propres
hésitations sur ces consignes. Dès que GitHub ou le navigateur piloté marche,
envoyer ces retours selon `retours.md` §3 (accord de la personne d'abord).

## 1. Regrouper pour un seul redémarrage

Claude Code ne voit un nouveau connecteur, un skill modifié ou un réglage changé
qu'au début d'une conversation. Donc :

1. faire d'abord tout ce qui ne demande pas de redémarrage (vérifier Python, Node,
   git, installer l'outil GitHub, connexion GitHub, création du dépôt, fichier
   Insee) ;
2. ajouter en une fois tout ce qui en demande (connecteur de navigateur, autres
   connecteurs) ;
3. écrire le point de reprise dans `journal.md` (ce qui est installé, ce qui reste) ;
4. un seul redémarrage, avec le message ci-dessous ;
5. après le redémarrage, vérifier puis faire la démonstration.

Le redémarrage n'est utile que pour un connecteur ajouté en ligne de commande
(navigateur ou autre) : relancer Claude Code puis vérifier avec `/mcp`. Les skills
et la plupart des réglages sont pris en compte sans redémarrer (si une méthode
mise à jour n'apparaît pas, taper `/reload-skills`). Un connecteur ajouté sur
claude.ai (comme Gmail) apparaît au démarrage suivant de Claude Code.

## 2. Le message de redémarrage

Toujours le même, juste après l'installation :

> C'est installé. Pour que je puisse m'en servir, il faut que je redémarre :
> je ne vois les nouveaux outils qu'au début d'une conversation.
> 1. Tape `/exit` puis Entrée (ou ferme la fenêtre du terminal).
> 2. Rouvre le terminal, va dans ton dossier comme tout à l'heure, et tape `claude --continue` : on reprend la même conversation.
> 3. Dis-moi : « reprends l'installation ».
> Rien n'est perdu : j'ai noté où on en est.

`claude --continue` reprend la dernière conversation du dossier ; `claude --resume`
(ou `/resume` une fois dans Claude) montre la liste des conversations passées.
Dans l'application de bureau, rouvrir le dossier dans l'onglet Code suffit.
Rappeler, sur sa machine, comment ouvrir le terminal et aller dans le dossier si
c'est la première fois.

## 3. Après le redémarrage (« reprends l'installation »)

1. Relire le point de reprise dans `journal.md`.
2. **Vérifier que chaque outil est là** avant de continuer : le connecteur de
   navigateur répond (ouvrir une page simple) ; `git` et l'outil GitHub
   répondent et la connexion est active ; le fichier Insee s'ouvre.
3. Si un outil manque : dire simplement ce qui ne s'est pas chargé, vérifier la
   configuration du connecteur (`/mcp` liste les connecteurs et leur état ;
   `claude mcp list` dans le terminal),
   corriger, et redemander un redémarrage seulement si c'est nécessaire.
4. Sinon, passer à la démonstration.

### Si la personne vit à l'étranger, ou cherche à l'étranger

Le dire dès l'installation : certains sites d'archives refusent les connexions
venues d'un autre pays (des archives françaises vues depuis l'étranger, des
archives étrangères vues depuis la France). Un VPN avec une sortie dans le pays du
site règle souvent le problème. La personne le choisit, l'installe et l'allume
elle-même ; Claude ne l'installe pas. Le rappeler ensuite à chaque site bloqué
(règle dans `SKILL.md`).

## 4. Le navigateur piloté

Une fenêtre Chromium à part, visible, qui ne touche ni aux onglets ni aux mots de
passe du navigateur habituel ; même chose sur Mac et PC.

1. **Prérequis** : Node.js 20 ou plus récent. Vérifier `node --version`. S'il manque, l'installer
   (installeur officiel pour Mac ou Windows ; sur Mac, un gestionnaire de paquets
   s'il est déjà là). La personne peut devoir valider une fenêtre d'autorisation ou
   taper le mot de passe de sa session : c'est elle qui le fait.
2. **Ajouter le connecteur de navigateur Playwright** à Claude Code
   (paquet officiel `@playwright/mcp`), pour tous les dossiers de la personne et
   avec un **profil persistant** dans `~/genealogie-donnees/navigateur/`
   (Windows : `%USERPROFILE%\genealogie-donnees\navigateur\`) :
   `claude mcp add --scope user playwright -- npx @playwright/mcp@latest --user-data-dir "<chemin complet du profil>"`
   La fenêtre est visible par défaut (ne jamais ajouter `--headless`). Après le
   redémarrage, vérifier dans `/mcp` que « playwright » est connecté. Si l'option
   a changé de nom, lire l'aide du jour (`npx @playwright/mcp@latest --help`).
   Le profil garde les connexions faites par la personne (compte d'archives,
   Geneanet) d'une séance à l'autre. Il n'est jamais dans le dossier de l'arbre, ni
   dans un Drive, ni dans git.
3. **Installer le navigateur** pour Playwright : `npx playwright install chromium`.
   Si le connecteur réclame un autre navigateur à la première ouverture, suivre son
   message (il donne la commande exacte).
4. Point de reprise au journal, puis le message de redémarrage.

### Deuxième navigateur, facultatif : Claude dans Chrome

À proposer quand une visionneuse d'archives ne s'affiche pas dans la fenêtre
Playwright (images blanches, lecteur qui ne charge pas, site qui refuse ce
navigateur), ou quand la personne veut avancer sur deux recherches à la fois.

1. **C'est la personne qui installe** l'extension officielle « Claude » de
   Chrome (Chrome Web Store) et s'y connecte avec son compte Claude.
2. Dans Claude Code, la relier : commande `/chrome` (ou lancer `claude --chrome`).
   Si la commande a changé, lire l'aide du jour (`claude --help`, `/help`).
3. Vérifier en ouvrant une page d'archives dans un nouvel onglet du groupe de
   Claude, puis en faisant une capture.

Ce Chrome est **le navigateur habituel de la personne**, avec ses comptes et ses
mots de passe : tu n'y ouvres que tes propres onglets, tu ne lis ni ne touches
aux autres, tu ne remplis aucun formulaire. Captcha, connexion, licence payante :
c'est elle, comme dans Playwright. Bon à savoir : la capture d'écran ne marche
que sur l'onglet actif de la fenêtre ; si elle échoue, rester dans l'onglet
sélectionné plutôt que de réessayer.

Deux recherches à la fois : une dans Playwright, une dans Chrome, jamais deux
assistants sur le même navigateur.

### Démonstration

Après le redémarrage, laisser la fenêtre visible et commenter ce que tu fais, en
phrases courtes :

1. ouvrir le site des archives du département d'un ancêtre connu (ou, à défaut, une
   page d'archives en ligne sans protection) ;
2. choisir la commune, ouvrir un registre, feuilleter jusqu'à une table ;
3. si possible, chercher un acte réel de la famille (un décès récent, un mariage de
   grands-parents) et le lire à voix haute, à l'écrit ;
4. si une vérification ou une connexion s'affiche : « Le site demande une
   vérification : fais-la dans la fenêtre ouverte, puis dis-moi c'est fait. »

À la fin, expliquer en deux phrases : « La plupart du temps, je travaille en
arrière-plan, c'est plus rapide et tu n'as pas besoin de regarder. Quand une
recherche est difficile, ou s'il faut ton aide (connexion, vérification), je
t'appelle et tu me vois chercher dans cette fenêtre. »

Règles de navigation : celles de `SKILL.md` (un seul onglet de travail, rythme
humain, pas d'aspiration, jamais forcer une protection).

## 5. GitHub

Ce que ça apporte, à dire simplement : « Une sauvegarde en ligne privée de tout ton
dossier ; l'historique de chaque changement, pour revenir en arrière si une séance
s'est mal passée ; et plus tard, la mise à jour automatique du site de la famille. »

1. **La personne crée son compte** gratuit sur github.com (elle choisit son
   identifiant et son mot de passe ; tu peux ouvrir la page dans le navigateur
   piloté si elle le souhaite).
2. **Installer git et l'outil GitHub (`gh`)** s'ils manquent (sur Mac, git peut
   demander les outils en ligne de commande d'Apple : la personne valide la
   fenêtre). Vérifier `git --version` et `gh --version`.
3. **Connexion** : la personne se connecte elle-même, par la voie la plus simple du
   jour : `gh auth login --web --git-protocol https`, qui affiche un code, ouvre le
   navigateur, et la personne colle le code puis accepte. Installer `gh` : sur Mac
   `brew install gh` si Homebrew est là ; sur Windows
   `winget install --id GitHub.cli --source winget`, puis ouvrir une **nouvelle
   fenêtre** de terminal (un nouvel onglet ne suffit pas).
   Régler le nom et l'adresse des commits sur ceux de son compte GitHub (l'adresse
   anonyme fournie par GitHub si elle préfère).
4. **Le dépôt privé.** Cas habituel (guide, étape 3) : la personne a créé sa copie
   privée sur GitHub à partir du template (« Use this template »), et tu l'as récupérée
   sur l'ordinateur (`gh repo clone <son-identifiant>/<sa-copie> <dossier>`) ; le
   dépôt existe déjà, vérifier seulement qu'il est **privé**
   (`gh repo view --json visibility`) et que `git push` fonctionne. Cas
   exceptionnel (dossier reçu autrement, sans dépôt) : créer le dépôt privé d'office,
   à son nom, depuis le dossier de l'arbre (`gh repo create <nom> --private --source . --push`).
   Ne jamais envoyer vers le template lui-même : si `git remote -v` pointe vers
   lui, s'arrêter et le dire. Expliquer : « Un dépôt privé n'est visible que de toi. Ta famille verra l'arbre
   par le site protégé, pas par GitHub. »
5. **Avant le premier envoi**, vérifier `.gitignore` : `documents/identite/`,
   `travail/`, `partage/`, `site/public/` sont exclus ; aucun fichier Insee ni profil
   de navigateur dans le dossier. Vérifier que le dossier n'est pas dans un Drive
   synchronisé (ne jamais combiner git et un Drive sur le même dossier).
6. Premier commit et push sur la branche principale.
7. Désormais, **après chaque modification de l'arbre** : reconstruire, commit, push,
   et le dire en une phrase (`SKILL.md`).

Si la personne demande un jour à rendre le dépôt public : expliquer les
conséquences (tout le monde verrait les actes, les dates et les lieux de naissance)
et le déconseiller tant qu'il contient des vivants.

## 6. Le fichier Insee des décès

À la fin de la première séance ou au premier besoin.

1. Prévenir : « Je vais télécharger le fichier public des décès depuis 1970 :
   environ 650 Mo, gratuit, données publiques de data.gouv.fr. Ça prend quelques
   minutes selon ta connexion. Il sera rangé hors de ton dossier d'arbre. »
2. Vérifier la place libre sur le disque (prévoir au moins le double). Si le dossier
   de l'arbre est sur un disque externe, demander où ranger le fichier.
3. Installer ce qu'il faut (module Python `duckdb`) s'il manque.
4. `python3 outils/insee_installer.py` : il télécharge vers
   `~/genealogie-donnees/insee/deces.parquet` (Windows :
   `%USERPROFILE%\genealogie-donnees\insee\deces.parquet`), reprend un
   téléchargement coupé et dit l'âge du fichier.
5. Contrôler que le fichier s'ouvre, puis lancer `python3 outils/rapprocher_insee.py`
   pour montrer un premier résultat.
6. Plus de trois mois après : proposer de le retélécharger.

Si le téléchargement est impossible (peu de place, connexion lente) : utiliser
l'interrogation en ligne sans compte (matchID, `sources.md` §2) en attendant.

## 7. Autres dépendances

Python 3 (avec Pillow pour les images) est nécessaire aux outils ; Node.js aussi pour
`wrangler` (site). Installer à la demande seulement, en expliquant en une phrase à
quoi ça sert. La transcription des voix (`outils/avance/transcrire.py`) est
facultative et ne s'installe que si la personne le demande.

## 8. Pannes connues

- **« Ça ne marche pas » juste après une installation** : la conversation n'a pas
  été relancée. Redonner le message de redémarrage.
- **Le connecteur ne s'affiche pas après redémarrage** : Claude n'a pas été relancé
  dans le bon dossier, ou le connecteur a été ajouté pour un autre dossier ; vérifier
  la portée de l'ajout.
- **Node absent ou trop ancien** : le connecteur ne démarre pas ; installer une
  version récente.
- **Chromium manquant** : le connecteur répond mais ne peut pas ouvrir de page ;
  installer le navigateur pour Playwright.
- **Le profil du navigateur est verrouillé** : une autre fenêtre du navigateur piloté
  est restée ouverte ; la fermer.
- **Un site affiche une vérification** : c'est normal ; la personne la passe dans la
  fenêtre.
- **Un site ne répond qu'à un vrai navigateur** : ne pas insister par script ; lire
  dans le navigateur piloté, ou la personne ouvre la page et envoie l'image.
- **Envoi refusé par GitHub** : connexion expirée (la personne se reconnecte), ou
  fichier trop gros (le réduire avec `outils/reduire.py` ou le mettre dans
  `travail/`).
- **GitHub bloque la personne** : le site peut être envoyé directement en dépannage
  (`wrangler pages deploy`) ; passer ensuite à GitHub sans rien perdre, en reliant
  le projet Cloudflare au dépôt ou en créant un projet relié à Git qui garde la même
  base D1 et la même protection Access.
- **Le téléchargement Insee s'arrête** : relancer `insee_installer.py`, il reprend.
