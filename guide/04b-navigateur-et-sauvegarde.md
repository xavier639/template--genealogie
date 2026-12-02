# 4 bis. Donner un navigateur et une sauvegarde à ton IA

> **Tu n'es pas seul.** Claude fait les installations et te dit à chaque fois ce
> qu'il attend de toi. Si un message t'inquiète, demande-lui : « qu'est-ce que ça
> veut dire, et qu'est-ce que je dois faire ? »

## Pourquoi un navigateur

Les registres anciens (naissances, mariages, décès) sont en ligne sur les sites des
archives départementales. Beaucoup de ces sites ne s'ouvrent que dans un vrai
navigateur. Claude va donc installer **Chromium**, un navigateur gratuit, dans une
fenêtre à part qu'il pilote lui-même : tu le verras choisir la commune, feuilleter
le registre et lire l'acte, comme tu le ferais.

Cette fenêtre est séparée de ton navigateur habituel : elle ne touche ni à tes
onglets ni à tes mots de passe. Ses réglages sont gardés dans un dossier à part,
`genealogie-donnees`, dans ton dossier personnel, hors du dossier de l'arbre.

Le navigateur piloté ne marche que si Claude tourne **sur ton ordinateur**, ouvert
dans ton dossier. Il ne marche pas depuis la discussion sur claude.ai. **Pour cette
étape, utilise le terminal** : ouvre le terminal, va dans ton dossier, lance Claude.

## Pourquoi la sauvegarde

Ta copie sur GitHub (étape 3) devient la sauvegarde de ton arbre. Après chaque
changement (une fiche ajoutée, un acte lu), Claude enregistre le dossier sur
GitHub. Tu gagnes une copie en lieu sûr, l'historique de tout ce qui a changé, et
plus tard la mise à jour automatique du site de la famille.

## Ce que tu dis

Lance Claude dans ton dossier, puis :

> installe ce qu'il faut pour piloter mon navigateur, et montre-moi que ça marche

Claude vérifie ce qui manque sur ton ordinateur et l'installe : Python s'il n'est
pas encore là, un programme dont le navigateur a besoin (Node.js), le navigateur
Chromium et le « connecteur » qui lui permet de le piloter (un connecteur est un
petit module qui donne un nouvel outil à Claude). Il vérifie aussi qu'il peut
enregistrer sur GitHub.

Ce que tu fais toi-même pendant ce temps :

- répondre **Yes** quand Claude te demande la permission de lancer une commande
  (encadré « Quand Claude Code te demande la permission »,
  [étape 2](02-installer-claude.md)) ;
- valider une fenêtre d'autorisation si ton ordinateur en affiche une ;
- taper le mot de passe de ta session (celui de ton ordinateur) si le système le
  demande : c'est toi qui le tapes, jamais Claude. Sur Mac, si on te le demande
  dans le terminal, rien ne s'affiche pendant que tu tapes : c'est normal, tape-le
  puis Entrée ;
- sous Windows, si le Microsoft Store s'ouvre tout seul, ferme-le : Claude installe
  Python autrement ;
- te reconnecter à GitHub si Claude te le demande.

## Le redémarrage

À la fin, Claude te demande de le redémarrer. C'est normal et prévu.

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

<!-- capture : le message de redémarrage de Claude dans le terminal -->

## La démonstration

Après le redémarrage, Claude vérifie que chaque outil répond, puis il te montre.
Une fenêtre Chromium s'ouvre. Claude va sur le site des archives du département
d'un de tes ancêtres, choisit la commune, ouvre un registre et le feuillette, en
commentant ce qu'il fait. Si possible, il cherche un vrai acte de ta famille et te
le lit.

<!-- capture : la fenêtre Chromium ouverte par Claude sur un registre d'archives, à côté du terminal -->

### Ce que tu fais dans la fenêtre

Certains sites demandent une vérification « je ne suis pas un robot », un compte,
ou l'acceptation de leurs conditions d'utilisation. **C'est toi qui le fais**, dans
la fenêtre ouverte. Claude te le dit en une phrase, par exemple : « Le site des
archives demande ton compte : connecte-toi dans la fenêtre qui est ouverte, puis
dis-moi c'est fait. » Tu le fais, tu écris « c'est fait », il reprend.

Claude ne crée pas de compte à ta place et ne tape aucun mot de passe. La fenêtre
garde tes connexions d'une séance à l'autre : tu ne te reconnectes pas à chaque
fois.

Il navigue au rythme d'un lecteur humain, une page à la fois, et respecte les
règles des sites : il ne télécharge que les pages dont il a besoin.

## Tu sais que c'est bon quand…

- une fenêtre Chromium s'est ouverte et tu as vu Claude y feuilleter un registre ;
- Claude t'a dit que l'arbre est enregistré sur GitHub ;
- sur github.com, sur la page de ta copie (recharge-la), la dernière modification
  apparaît en haut de la liste des fichiers, avec une date comme « now » (à
  l'instant) ou « 3 minutes ago » (il y a 3 minutes).

Étape suivante : [5. Ranger tes documents](05-ranger-tes-documents.md).
