# 5. Ranger tes documents

> **Tu n'es pas seul.** Tu ne sais pas où mettre un papier ? Dépose-le dans
> `documents/` et dis à Claude ce que c'est : il le range lui-même.

Les papiers de famille sont la meilleure source pour les générations récentes : il
n'y a pas encore de registre en ligne pour elles. Un livret de famille, un
faire-part, une image pieuse, une lettre, un carnet, un arbre dessiné par un oncle :
tout peut servir.

## Les dossiers

Ton dossier d'arbre contient plusieurs sous-dossiers. Tu n'en utilises que deux ou
trois. **Ne touche à aucun autre fichier du dossier** : c'est Claude qui s'en
occupe.

| Dossier | Ce qu'on y met | Qui s'en occupe |
|---|---|---|
| `documents/` | tes papiers de famille : photos ou scans | **toi** |
| `documents/identite/` | une pièce d'identité, le temps que Claude la lise (Claude crée ce dossier quand tu le lui demandes) | **toi**, puis Claude |
| `import/` | l'export d'un arbre fait sur un autre site (un fichier `.ged`) | **toi** |
| `partage/` | les exports que Claude prépare pour toi (par exemple ton arbre sans les vivants) | Claude ; tu y prends les fichiers |
| `actes/` | les images d'actes, réduites et bien nommées | Claude |
| `recherches/` | les notes de lecture de Claude | Claude |

**Ce que tu mets dans `documents/` est sauvegardé sur ton GitHub privé**, comme le
reste de l'arbre. Seul `documents/identite/` ne l'est jamais : il n'est ni
sauvegardé sur GitHub ni mis sur le site.

## Les gestes de base

### Faire passer une photo du téléphone à l'ordinateur

- **La méthode qui marche partout** : sur ton téléphone, envoie-toi un e-mail à
  toi-même, avec la photo en pièce jointe. Ouvre ensuite cet e-mail sur
  l'ordinateur et enregistre la pièce jointe (ci-dessous).
- **Avec un iPhone et un Mac** : AirDrop. Sur l'iPhone, ouvre la photo, touche le
  bouton de partage, puis AirDrop et le nom de ton Mac. La photo arrive dans le
  dossier Téléchargements du Mac.

Prends la photo bien en face, à la lumière du jour, sans reflet, et vérifie que tous
les mots se lisent.

### Enregistrer une pièce jointe reçue par e-mail

Ouvre l'e-mail sur l'ordinateur. Sur la pièce jointe, cherche le bouton de
téléchargement (souvent une flèche vers le bas) ou fais un clic droit dessus et
choisis l'enregistrement. Le fichier arrive en général dans ton dossier
**Téléchargements**.

### Copier un fichier dans `documents/`

1. Ouvre le dossier où se trouve le fichier (par exemple Téléchargements).
2. Fais un clic droit sur le fichier, puis **Copier**. (Sur Mac, le clic droit se
   fait aussi en cliquant avec deux doigts sur le pavé tactile, ou en maintenant la
   touche `control` enfoncée.)
3. Ouvre ton dossier d'arbre, puis le dossier `documents`.
4. Fais un clic droit dans un espace vide de la fenêtre, puis **Coller** (sur Mac,
   « Coller l'élément »).

Tu n'as pas besoin de renommer le fichier.

### Ouvrir un fichier .zip

Certains sites envoient leurs exports dans un fichier `.zip` (un paquet de
fichiers compressés). Sur Mac, double-clique dessus : un dossier apparaît à côté.
Sur Windows, fais un clic droit dessus, puis **Extraire tout**.

## Déposer un document

1. Copie le fichier dans `documents/` (gestes ci-dessus).
2. Dis à Claude ce que c'est et d'où ça vient : « J'ai déposé le livret de famille
   de mes grands-parents, il est chez ma tante. »

Pour une **pièce d'identité**, dis-le à Claude avant : il crée le dossier
`documents/identite/`, et tu y déposes la pièce directement.

Pour un export d'un site de généalogie (Geneanet, MyHeritage, Filae…), exporte ton
arbre depuis le site au format GEDCOM (le format d'échange des logiciels de
généalogie), copie le fichier `.ged` dans `import/`, et dis-le à Claude. Si le site
te le demande, c'est toi qui te connectes.

<!-- capture : le dossier de l'arbre ouvert dans le Finder ou l'Explorateur, avec documents/ et import/ en évidence -->

## Ce que Claude en fait

- Il lit **tout** le document et en sort chaque fait : qui, quoi, quand, où, avec
  la phrase exacte.
- Il en fait une **source** dans ton arbre, avec la transcription complète.
- Il compare chaque personne avec celles de l'arbre. Une personne déjà présente
  gagne une preuve ; une personne nouvelle devient une **piste**, que tu valideras.
- Il range les images d'actes dans `actes/`, réduites pour ne pas alourdir le
  dossier, avec un nom qui dit tout. Exemple inventé :
  `1923-05-12_mariage_Kerbrat_Anselme_Valmont_acte1.jpg`.
- Il te pose des questions précises sur ce qui manque, plutôt que de deviner.

L'image d'un papier qui concerne des personnes vivantes ne va dans l'arbre
qu'avec ton accord. Claude ne garde que les faits de famille : jamais d'adresse, de
montant ni rien qui touche à une succession.

Pour un export GEDCOM, Claude compare chaque personne avec ton arbre et te dit
lesquelles y sont déjà, lesquelles ont une date différente (il en fait une
question), et lesquelles sont nouvelles (il en fait des pistes). Il ne modifie rien
dans ton arbre sans passer par ces étapes.

## Si tes papiers sont dans un Drive

Copie-les dans `documents/`. Ou dis à Claude dans quel dossier de ton Drive les lire :
« Mes papiers de famille sont dans Google Drive, dossier Famille. » Il les lit là où
ils sont, sans déplacer ton dossier d'arbre dans le Drive.

## Tu sais que c'est bon quand…

- ton premier document est dans `documents/` ;
- Claude t'a dit ce qu'il en a tiré, et les nouvelles personnes apparaissent dans
  la rubrique **À valider** ou dans l'arbre (recharge la page : `⌘R` sur Mac, `F5` sur
  Windows) ;
- s'il s'agissait d'une pièce d'identité, Claude t'a proposé de la retirer.

Étape suivante : [6. Une séance type](06-une-seance-type.md).
