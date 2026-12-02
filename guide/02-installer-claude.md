# 2. Installer Claude

> **Tu n'es pas seul.** C'est l'étape où l'on bloque le plus souvent, et c'est
> normal. Ouvre la discussion Claude sur [claude.ai](https://claude.ai), colle la
> phrase d'aide du [sommaire](00-sommaire.md), puis : « guide-moi pas à pas pour
> installer Claude Code ». Joins une capture d'écran si un message s'affiche.

Tu vas installer **Claude Code dans le terminal**. C'est le chemin que suit tout ce
guide, et c'est là que Claude peut installer et piloter son navigateur (étape
4 bis). L'application de bureau, à la fin de cette page, est facultative.

Suis seulement la partie de ton ordinateur : **Mac** ou **Windows**.

## A. Claude Code dans le terminal

Le terminal est une fenêtre où l'on tape une ligne de texte, puis Entrée, au lieu
de cliquer. Il est déjà sur ton ordinateur. Tu n'y taperas que ce que ce guide te
donne : copie et colle les lignes plutôt que de les retaper.

### Sur Mac

Sur Mac, `⌘` est la touche Commande, à côté de la barre d'espace.

1. **Ouvrir le terminal** : appuie en même temps sur `⌘` et la barre d'espace,
   tape `Terminal`, puis Entrée. Une fenêtre avec du texte s'ouvre.
2. **Installer Claude Code** : copie cette ligne, colle-la dans la fenêtre
   (`⌘V`), puis appuie sur Entrée :

   ```
   curl -fsSL https://claude.ai/install.sh | bash
   ```

   L'installation n'affiche pas de barre de progression. Attends que le terminal te
   rende la main (une nouvelle ligne vide où l'on peut taper).
3. **Ferme la fenêtre du terminal (`⌘W`) et ouvres-en une nouvelle** (même geste
   qu'au point 1). C'est nécessaire pour que le terminal trouve Claude.
4. **Vérifier** : tape cette ligne, puis Entrée :

   ```
   claude --version
   ```

   Une ligne s'affiche avec un numéro de version, du type `2.1.0 (Claude Code)`
   (ton numéro sera sans doute différent).

Si le terminal te demande un jour ton mot de passe (le mot `Password` s'affiche),
c'est celui de ta session sur le Mac. Pendant que tu le tapes, **rien ne s'affiche,
pas même des points** : c'est normal. Tape-le en entier, puis Entrée.

### Sur Windows

1. **Ouvrir le terminal** : appuie en même temps sur `Windows + X`, puis choisis
   **Terminal** (ou **Windows PowerShell**) dans le menu. Ne choisis pas la ligne
   qui porte « (admin) » : ce n'est pas nécessaire.
   Une fenêtre s'ouvre. **Regarde le début de la ligne** : s'il commence par
   `PS C:\Users\...>`, tu es dans PowerShell, c'est ce qu'il faut. S'il n'y a pas de
   `PS`, lis la note après le point 4.
2. **Installer Claude Code** : copie cette ligne, colle-la dans la fenêtre
   (`Ctrl + V`, ou clic droit), puis appuie sur Entrée :

   ```
   irm https://claude.ai/install.ps1 | iex
   ```

   Si un avertissement te prévient que tu colles plusieurs lignes ou du texte
   copié, choisis « Coller quand même ».
   L'installation n'affiche pas de barre de progression. Attends que le terminal te
   rende la main.
3. **Ferme la fenêtre et ouvres-en une nouvelle** (même geste qu'au point 1).
4. **Vérifier** : tape cette ligne, puis Entrée :

   ```
   claude --version
   ```

   Une ligne s'affiche avec un numéro de version, du type `2.1.0 (Claude Code)`
   (ton numéro sera sans doute différent).

**Si ta ligne ne commence pas par `PS`** (tu es dans l'ancienne « invite de
commandes »), utilise cette ligne à la place de celle du point 2 :

```
curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd
```

Tu n'as pas besoin d'être administrateur de l'ordinateur. À l'étape 3, Claude
installera « Git for Windows », un outil dont il a besoin pour parler à GitHub :
accepte.

<!-- capture : le terminal Mac après claude --version, avec le numéro de version -->
<!-- capture : PowerShell sous Windows, avec le début de ligne PS C:\Users\... -->

### Première connexion

Dans le terminal, tape `claude` puis Entrée. Ton navigateur s'ouvre : connecte-toi
avec ton compte Claude et accepte. Reviens au terminal : Claude t'attend.

Au premier lancement, Claude Code peut aussi te poser une ou deux questions de
réglage. Lis-les ; en cas de doute, copie la question dans la discussion claude.ai
et demande quoi répondre.

Pour écrire à Claude dans le terminal, tape ton message puis Entrée. Les mots qui
commencent par `/`, comme `/exit`, sont des commandes de Claude Code : tu les
tapes telles quelles, puis Entrée.

Pour quitter Claude, tape `/exit` puis Entrée. Prends l'habitude de quitter ainsi,
plutôt que de fermer la fenêtre : Claude termine proprement. Tu le relanceras à
l'étape 3.

> **Quand Claude Code te demande la permission**
>
> Claude Code demande ton accord avant certaines actions. Les questions sont en
> anglais. Les deux que tu verras le plus :
>
> - **« Do you trust the files in this folder? »** (« Fais-tu confiance aux fichiers
>   de ce dossier ? »). Elle apparaît la première fois que tu lances Claude dans un
>   dossier. Réponds **oui** pour ton dossier d'arbre, et pour ton dossier personnel
>   quand ce guide te fait lancer Claude là.
> - **Une demande d'autorisation pour une commande** : Claude veut installer
>   quelque chose ou lancer un outil, et te propose **Yes** (oui),
>   **Yes, and don't ask again** (oui, et ne plus me demander pour ce genre de
>   commande) ou **No** (non). On choisit en général avec les flèches du clavier, puis Entrée.
>
> Conseil : réponds **Yes**. Si tu ne comprends pas ce que Claude veut faire,
> réponds **No** et demande-lui : « explique-moi ce que tu voulais faire ». Si tu as
> répondu No par erreur, dis-lui simplement : « j'ai dit non par erreur,
> recommence ».

> **J'ai un message d'erreur**
>
> - **« command not found » ou « n'est pas reconnu »** après `claude --version` :
>   la fenêtre du terminal date d'avant l'installation. Ferme-la, ouvres-en une
>   nouvelle et réessaie.
> - **Toujours une erreur** : tape `claude doctor` puis Entrée. Claude Code fait son
>   propre diagnostic.
> - **Rien ne s'affiche pendant longtemps** : l'installation ne montre pas sa
>   progression. Laisse quelques minutes à la fenêtre avant de conclure.
> - **Ton système est trop ancien** : il faut macOS 13 ou plus récent, ou
>   Windows 10 version 1809 ou plus récente.
> - **Dans tous les cas** : prends une capture d'écran du message (`⌘⇧4` sur Mac,
>   `Windows + Maj + S` sur Windows) et joins-la dans la discussion claude.ai avec :
>   « Je suis sur Mac (ou PC), j'installe Claude Code et j'ai ce message. Que
>   dois-je faire, pas à pas ? »
>
> Le guide officiel du terminal pour débutants, en anglais, est aussi là :
> https://code.claude.com/docs/en/terminal-guide

## B. L'application de bureau (facultative)

L'application de bureau est pratique pour discuter avec Claude dans ton dossier,
avec des fenêtres et des boutons. **Pour l'installation du navigateur (étape
4 bis), utilise le terminal.** Tu peux sauter cette partie.

### Sur Mac

1. Télécharge l'application :
   https://claude.ai/claude-code/desktop-download?platform=mac
2. Ouvre le fichier téléchargé (dans le dossier Téléchargements) et suis les
   indications à l'écran. Sur Mac, cela revient en général à faire glisser Claude
   dans le dossier Applications.
3. Lance Claude depuis le dossier Applications. Si le Mac te prévient que
   l'application a été téléchargée sur Internet, clique sur **Ouvrir**.
   Connecte-toi avec ton compte.

### Sur Windows

1. Télécharge l'application :
   https://claude.ai/claude-code/desktop-download?platform=win-x64
   (Il existe aussi un installateur pour les PC à processeur ARM. Si tu ne sais pas
   ce que c'est, prends celui-ci.)
2. Ouvre le fichier téléchargé et suis l'installation. Si un écran bleu « Windows a
   protégé votre ordinateur » apparaît, clique sur **Informations
   complémentaires**, puis **Exécuter quand même**. Fais-le seulement pour un
   fichier que tu viens de télécharger depuis claude.ai.
3. Lance Claude et connecte-toi avec ton compte.

### Dans l'application

L'application a un onglet **Code** : c'est Claude Code, avec des fenêtres. Pour
travailler dans un dossier, tu choisis l'environnement **Local** (ton ordinateur),
puis **Open folder…** et le dossier.

<!-- capture : l'application de bureau, onglet Code, avec Local sélectionné et le bouton Open folder… -->

## Tu sais que c'est bon quand…

- dans le terminal, `claude --version` affiche une ligne du type
  `2.1.0 (Claude Code)` ;
- en tapant `claude`, Claude Code démarre et te répond quand tu lui écris
  « bonjour » ;
- tu sais le quitter avec `/exit`.

Étape suivante : [3. Récupérer le template](03-recuperer-le-template.md).
