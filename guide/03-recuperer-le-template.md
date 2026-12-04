# 3. Récupérer le template et choisir où le ranger

> **Tu n'es pas seul.** Bloqué sur un écran de GitHub ? Fais une capture et
> montre-la à Claude (discussion claude.ai, ou Claude Code si tu l'as lancé) :
> « Je suis sur Mac (ou PC), je suis à l'étape 3 du guide, voici ce que je vois. »

Le template est un dossier tout prêt : la méthode de Claude, la page de l'arbre, les
outils. Tu vas en faire **ta copie privée** sur GitHub, puis la faire venir sur ton
ordinateur.

## A. Ton compte GitHub

Le template est public : pas besoin d'invitation. Il te faut seulement un compte
GitHub gratuit ; si tu n'en as pas encore, suis « Avant l'étape 3 : un compte
GitHub » dans le fichier [LISEZ-MOI](../LISEZ-MOI.md), puis reviens ici.

GitHub garde des dossiers en lieu sûr, avec l'historique de chaque changement : si
une séance se passe mal, on peut revenir en arrière. Ta copie y sera **privée** :
toi seul la vois. Ta famille, elle, verra l'arbre par le site protégé de l'étape 7,
jamais par GitHub.

## B. Ta copie, le seul endroit où tu travailles

Le template sert de point de départ à d'autres familles. Tu ne travailles jamais
dedans : tu en fais une copie à toi, et c'est **dans ta copie, et seulement là**,
que vit ton arbre. Ne modifie rien sur la page du template lui-même. De son côté,
Claude vérifie qu'il n'envoie jamais rien vers le template.

Pour savoir où tu es : l'adresse de ta copie commence par `github.com/` suivi de
**ton** identifiant.

## C. Créer ta copie privée

Sur la page du template (l'onglet que tu as gardé ouvert) :

1. Clique sur le bouton vert **Use this template**, en haut à droite, puis sur
   **Create a new repository**.
2. Donne un nom à ta copie, par exemple `arbre-famille`.
3. Choisis **Private**. C'est essentiel : ton arbre contiendra des noms, des dates
   et des lieux de naissance.
4. Clique sur **Create repository from template** (le bouton peut aussi s'appeler
   « Create repository »).

Te voilà sur la page de ta copie. Elle est à toi.

<!-- capture : l'écran « Create a new repository » avec le nom rempli et Private coché -->

## D. Choisir où ranger le dossier sur ton ordinateur

Trois possibilités :

| Où | Ce que ça donne |
|---|---|
| **Sur l'ordinateur**, dans ton dossier personnel | **Le cas recommandé.** GitHub fait la sauvegarde en ligne. |
| Sur un **disque dur externe** | Pratique s'il y a beaucoup d'images. Le disque doit être branché à chaque séance. GitHub fait la sauvegarde. |
| Dans un **Drive synchronisé** (Google Drive, iCloud, OneDrive, Dropbox) | **Déconseillé.** Le Drive et GitHub synchroniseraient le même dossier chacun de leur côté, et ces deux synchronisations peuvent l'abîmer. |

**Tu n'as pas besoin de Drive.** Tout vit dans le dossier de l'arbre et sur GitHub :
les images d'actes, les papiers de famille que Claude a lus. Ce que ta famille
dépose sur le site (photos, voix, souvenirs) est gardé par le site lui-même. Si tes
papiers de famille sont déjà dans un Drive, tu les copieras dans le dossier
(étape 5), ou tu diras à Claude où les lire.

**Ton dossier personnel** est le dossier à ton nom, celui qui contient Documents,
Téléchargements, Images. Pour le trouver :

- sur Mac, dans le Finder, appuie sur `⌘⇧H` (Commande, Majuscule et H), ou menu
  **Aller > Départ** ; il porte une petite maison et ton nom ;
- sur Windows, dans l'Explorateur de fichiers : **Ce PC > Disque local (C:) >
  Utilisateurs > ton nom**.

Attention : sur certains ordinateurs, les dossiers **Documents** et **Bureau** sont
synchronisés avec iCloud (Mac) ou OneDrive (Windows) sans qu'on y pense. Le dossier
personnel lui-même est le plus sûr. En cas de doute, Claude vérifie pour toi.

## E. Faire venir ta copie sur l'ordinateur

C'est Claude qui s'en charge.

1. Ouvre le terminal (étape 2 : `⌘` + barre d'espace puis `Terminal` sur Mac ;
   `Windows + X` puis Terminal sur Windows). Il s'ouvre dans ton dossier personnel.
2. Tape `claude` puis Entrée. Si Claude te demande s'il peut faire confiance aux
   fichiers de ce dossier, réponds oui (voir l'encadré « Quand Claude Code te
   demande la permission », [étape 2](02-installer-claude.md)).
3. Dis-lui, en remplaçant le nom par celui de ta copie :

   > Récupère ma copie du template de généalogie depuis GitHub : elle s'appelle
   > arbre-famille. Range-la dans mon dossier personnel, hors de tout Drive.

   (Pour un disque externe : « Range-la sur mon disque externe », en le nommant.)

4. Claude installe ce qu'il lui faut pour parler à GitHub. Il te demandera
   plusieurs fois ta permission : réponds **Yes**.
   - Sur Windows, il installe « Git for Windows » : accepte.
   - Sur Mac, une fenêtre peut te proposer d'installer les « outils de ligne de
     commande » : accepte. Cela peut prendre plusieurs minutes ; laisse faire
     jusqu'au bout.
5. Claude te demande ensuite de te connecter à GitHub. Il affiche un code, ton
   navigateur s'ouvre sur une page GitHub (en anglais) : colle le code, puis
   accepte. C'est toi qui te connectes ; Claude ne voit pas ton mot de passe. Si
   GitHub te demande ton second code (double authentification), donne-le.
6. Quand Claude dit que c'est fait, un dossier `arbre-famille` est apparu dans ton
   dossier personnel. Tape `/exit` pour quitter Claude.

<!-- capture : le terminal avec le code GitHub affiché, et la page GitHub où le coller -->

## F. Ouvrir Claude dans ton dossier

À chaque séance, Claude doit être ouvert **dans le dossier de l'arbre** : c'est là
qu'il trouve sa méthode et tes données. La première fois, il te demandera s'il peut
faire confiance aux fichiers de ce dossier : réponds oui.

### Avec le terminal (la façon utilisée dans tout le guide)

**Sur Mac :**

1. Ouvre le terminal.
2. Tape `cd` suivi d'une espace (sans appuyer sur Entrée).
3. Ouvre le Finder, va dans ton dossier personnel (`⌘⇧H`), trouve le dossier
   `arbre-famille` et fais-le glisser dans la fenêtre du terminal : son chemin
   complet s'écrit tout seul.
4. Appuie sur Entrée, puis tape `claude` et Entrée.

<!-- capture : le dossier glissé depuis le Finder dans la fenêtre du Terminal, après « cd » -->

**Sur Windows**, première façon, si ton Windows le propose :

1. Ouvre l'Explorateur de fichiers et va dans ton dossier personnel (Ce PC > Disque
   local (C:) > Utilisateurs > ton nom).
2. Fais un clic droit sur le dossier `arbre-famille`. Si tu vois « Ouvrir dans le
   Terminal » (parfois caché sous « Afficher plus d'options »), clique dessus : le
   terminal s'ouvre directement dans le dossier.
3. Tape `claude` puis Entrée.

Sinon, la méthode de la barre d'adresse :

1. Dans l'Explorateur, entre dans le dossier `arbre-famille`.
2. Clique dans la barre d'adresse en haut de la fenêtre : le chemin du dossier
   apparaît, déjà sélectionné. Copie-le (`Ctrl + C`).
3. Ouvre le terminal. Tape `cd "` (cd, une espace, un guillemet), colle le chemin
   (`Ctrl + V`), tape `"` pour fermer le guillemet, puis Entrée.
4. Tape `claude` puis Entrée.

<!-- capture : la barre d'adresse de l'Explorateur Windows avec le chemin sélectionné -->

Tu feras ce geste à chaque séance : ouvre le terminal, va dans ton dossier, lance
Claude.

### Avec l'application de bureau (facultatif)

Onglet **Code**, environnement **Local**, puis **Open folder…** et choisis le
dossier `arbre-famille`. Pratique pour discuter ; pour l'installation du navigateur
(étape 4 bis), reviens au terminal.

## Tu sais que c'est bon quand…

- sur github.com, ta copie existe sous ton identifiant, et une petite étiquette
  **Private** est affichée à côté de son nom ;
- sur ton ordinateur, le dossier `arbre-famille` contient le fichier de la page.
  Sur Mac, il s'appelle `arbre.html`. Sur Windows, il s'affiche souvent sous le nom
  `arbre`, avec l'icône de ton navigateur (Windows cache la fin des noms) ; ne le
  confonds pas avec `arbre.json` (qui peut s'afficher aussi sous le nom `arbre`,
  mais avec une autre icône) ;
- en double-cliquant sur ce fichier, ton navigateur affiche « Ton arbre est vide
  pour l'instant. Ouvre Claude dans ce dossier et dis : commençons mon arbre » ;
- tu sais ouvrir Claude dans ce dossier.

<!-- capture : la page arbre.html vide, avec la phrase « commençons mon arbre » -->

Étape suivante : [4. La première séance](04-premiere-seance.md).
