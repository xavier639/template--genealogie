# La première séance (« commençons mon arbre »)

But : connaître la personne pour bien la guider, puis démarrer l'arbre sans
exiger un roman. Une question à la fois, en la tutoyant, avec des phrases courtes.
La séance se termine quand la personne voit sa propre page avec elle et ses
parents, et sait ce qui vient ensuite.

Si `moi.json` existe déjà, ne redemande pas ce qu'il contient : reprends là où la
première séance s'est arrêtée (voir `journal.md`).

Pendant toute la première séance (et l'installation), noter dans
`retours-template.md` chaque endroit où la personne bloque, hésite ou ne comprend
pas une phrase, et chaque consigne qui t'a fait hésiter (`retours.md` §2). En fin
de séance, poser la question de l'envoi au créateur du template (`retours.md` §3) ;
à la première mise à jour, initialiser `famille.json` → `mise_a_jour.derniere` à la
date du jour (la copie vient d'être faite, elle est à jour) et
`mise_a_jour.commit_template` au dernier commit du template
(`gh api repos/<dépôt>/commits/main --jq .sha`, `<dépôt>` dans `LISEZ-MOI.md`,
section « Auteur ») : c'est la base de la première mise à jour (`mise-a-jour.md` §2).

## Accueil

Une ou deux phrases, pas plus : « Bonjour ! On va commencer ton arbre ensemble.
D'abord quatre petites questions pour que je te guide bien, ensuite on démarre
avec ce que tu sais déjà. »

## Temps 1 : connaître la personne

1. **Son prénom.**
2. **Mac ou PC (Windows).** Tu peux le constater sur la machine, mais pose quand
   même la question : la réponse dit aussi son aisance. Ensuite, toutes les
   consignes (ouvrir le terminal, installer, chemins de dossiers) sont données
   pour son système seulement.
3. **Son adresse e-mail.** Lui dire à quoi elle sert : « Elle me sert à trois
   choses : choisir le bon bouton de messagerie quand on écrira à une mairie, créer
   plus tard le site de la famille, et te reconnaître sur ce site. Elle reste dans
   ton dossier, sur ton ordinateur. »
4. **Où est rangé le dossier** : sur l'ordinateur (recommandé), sur un disque dur
   externe (il devra être branché à chaque séance), ou dans un Drive synchronisé
   (déconseillé : deux synchronisations sur le même dossier peuvent l'abîmer ; le
   dire calmement et proposer de le déplacer). Tu peux le constater par le chemin
   du dossier ; confirme avec elle.

Écrire les réponses dans `moi.json` :

```json
{"prenom": "…", "systeme": "mac", "email": "…", "dossier": "ordinateur", "modele_conseille_vu": "AAAA-MM-JJ", "debut": "AAAA-MM-JJ"}
```

(`systeme` : `mac` ou `windows` ; `dossier` : `ordinateur`, `disque` ou `drive` ;
`debut` : date du jour de la première séance, sert au rythme du premier mois.)
Les recopier en quelques lignes dans `CLAUDE.md`, section « La personne », pour ne
pas les redemander. Mettre aussi l'adresse dans `famille.json` → `mail_reponses`
si le champ est vide.

**Vérifier le modèle actif** : `/status` l'affiche, `/model` permet d'en choisir un autre (le choix vaut aussi pour les séances suivantes).
S'il ne s'agit pas du modèle de travail (`conversation.md` §1 ; aujourd'hui Opus), le dire simplement : « Pour la
généalogie, je travaille mieux avec un modèle fort inclus dans ton abonnement : il lit mieux les
vieilles écritures. Tu peux le choisir en tapant /model. ». Expliquer en une phrase qu'il
consomme plus vite la limite de l'abonnement (`conversation.md`). Noter la date
dans `modele_conseille_vu`.

## Temps 2 : démarrer l'arbre

Proposer deux portes d'entrée, au choix, et dire clairement qu'un début suffit :

> Pour démarrer, tu as deux possibilités. Soit tu déposes un document dans le
> dossier `documents/` : ton livret de famille, celui de tes parents, un faire-part,
> un vieil arbre, l'export d'un site de généalogie… Je le lis et j'en tire ce qu'il
> faut. Soit tu me racontes simplement ce que tu sais : ta naissance, tes parents,
> tes frères et sœurs, tes grands-parents, avec les dates et les lieux que tu
> connais. Pas besoin de tout savoir : « je ne sais pas » est une réponse normale,
> c'est justement le travail de la recherche.

### Si elle dépose un document

- Le lire en entier et suivre la procédure « Papiers de famille » de `methode.md`
  §8 (faits, source, rapprochement, grille). Un export GEDCOM : `lire_gedcom.py`
  (même section).
- **Pièce d'identité** (passeport, carte d'identité) : n'en tirer que l'état civil
  (nom, prénoms, date et lieu de naissance). Ne recopier ni le numéro du document
  ni la photo ; elle ne va jamais sur le site. La ranger dans
  `documents/identite/` (hors de git) le temps de la lecture, puis proposer de la
  retirer : « J'ai noté ce qu'il fallait. Tu peux retirer ta pièce d'identité du
  dossier, je n'en ai plus besoin. »

### Si elle raconte

- Poser les questions dans cet ordre, une à la fois : elle-même (date et lieu de
  naissance, lieux où elle a vécu), ses parents, ses frères et sœurs, ses
  grands-parents, éventuellement ses arrière-grands-parents.
- Ce qu'elle dit entre avec la fiabilité `famille` (connu de la famille) et une
  source `s-recit-<prénom>-<date>` avec ses mots. Ce qui est lu sur un document
  entre avec ce document pour source.

### Dès qu'il y a la personne et ses parents

Ne pas dérouler un questionnaire complet. Tout de suite :

1. créer les fiches dans `arbre.json` ; `racine` et `depart` = la personne (sauf si
   elle veut partir d'un enfant ou d'un petit-enfant : alors `depart` = cet enfant) ;
2. remplir `famille.json` : `titre` (lui proposer « L'arbre de la famille … » et la
   laisser choisir), `prenom_auteur`, `depart`, et `familles` : une famille par
   lignée qu'elle veut distinguer (souvent le côté de son père et celui de sa
   mère), chacune `{depart: <identifiant du parent>, nom: "<nom de famille>"}` ; au
   plus quatre, les couleurs sont attribuées dans l'ordre. Si elle préfère d'autres
   mots que « paternel » et « maternel », les mettre dans `libelles_branches` ;
   Pour l'arbre affiché à l'ouverture, proposer : « Ton arbre s'ouvre sur toi. Si tu
   invites ta famille, chacun arrivera sur son propre arbre, avec un bouton pour lui et
   pour chacun de ses enfants. Préfères-tu que tout le monde arrive sur la même
   personne, par exemple un enfant de la famille ? » Sans préférence : laisser
   `ouverture` à `connecte` ; sinon `depart`. Lui demander ensuite sur qui son arbre à
   elle doit s'ouvrir, elle ou l'un de ses enfants : c'est `depart`. Lui montrer aussi
   « ☆ Ouvrir toujours sur… », en haut de l'arbre : chacun peut changer quand il veut. Ses enfants, si elle en a, vont dans
   `raccourcis` avec elle : l'arbre ouvert sur son ordinateur ne sait pas qui le regarde ;
3. vérifier que Python 3 est là (`python3 --version` ; sous Windows, s'il ouvre le
   Microsoft Store, installer Python avec `winget install Python.Python.3.13` et
   rouvrir le terminal), puis `python3 outils/construire.py`, puis ouvrir `arbre.html` et le lui montrer :
   « Voilà ton arbre. Il va grandir à chaque séance. » ;
4. continuer avec ce qu'elle a envie d'ajouter ; le reste se complète au fil des
   séances.

## Ensuite : les vivants, puis qui verra le site

**Les vivants.** Expliquer en trois phrases : « Ton arbre contient des personnes
vivantes : toi, tes parents peut-être, tes frères et sœurs. Leurs dates et lieux
de naissance sont des données personnelles ; si tu ouvres le site à la famille,
elles seront visibles des proches que tu autorises, et il vaut mieux avoir leur
accord. Veux-tu que les vivants figurent avec leurs dates et lieux, ou seulement
avec leur prénom pour relier l'arbre ? » Noter la réponse dans `famille.json` →
`vivants` (`inclus` ou `exclus`) et dans `CLAUDE.md`.

**Qui verra le site.** Demander qui elle imagine inviter (pas les adresses tout de
suite). Le site est protégé : seules les adresses qu'elle autorise y entrent. Noter
la réponse dans `CLAUDE.md`. Rien n'est mis en ligne aujourd'hui.

**La messagerie.** `famille.json` → `messagerie` = `bouton` par défaut (la page
ouvrira sa messagerie avec la lettre déjà écrite). La boîte branchée est une option
qu'on proposera plus tard (`courriers.md`).

## Pour finir

1. **Proposer la première recherche**, en une phrase concrète : en général l'acte de
   mariage des grands-parents, ou le décès d'un arrière-grand-parent (souvent dans
   le fichier Insee).
2. **Proposer l'installation** du navigateur piloté et de GitHub, en une seule fois
   et avec un seul redémarrage (`installation.md`) : « Pour chercher dans les
   archives, j'ai besoin d'un navigateur que je pilote : tu me verras ouvrir les
   registres et lire les actes. Et pour que ton arbre soit sauvegardé en ligne, en
   privé, je te propose GitHub, gratuit. On les installe maintenant ? »
3. **Proposer le fichier Insee des décès** (environ 650 Mo, gratuit) maintenant ou au
   premier besoin (`installation.md`).
4. Écrire dans `journal.md` l'entrée de la première séance : ce qui a été saisi, les
   réponses (sans répéter l'e-mail), ce qui vient ensuite. Reconstruire la page.
   Enregistrer (commit et push si GitHub est installé).
5. Dire comment reprendre la prochaine fois : « La prochaine fois, ouvre le
   terminal, va dans ton dossier, lance Claude et dis : reprends mon arbre. »
