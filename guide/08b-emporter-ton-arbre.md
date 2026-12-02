# 8 bis. Emporter ton arbre ailleurs

> **Tu n'es pas seul.** Un écran de Geneanet, MyHeritage ou Filae ne ressemble pas
> à ce qui est décrit ici ? Fais une capture et montre-la à Claude.

Ton arbre est à toi, et tu peux l'emporter : pour le montrer sur un grand site de
généalogie, croiser tes recherches avec celles d'autres familles, ou simplement en
garder une copie dans un autre logiciel.

Le format qui permet cela s'appelle **GEDCOM** (fichiers `.ged`). Tous les logiciels
et sites de généalogie le comprennent.

## 1. Télécharger l'export

Dans la page de l'arbre (`arbre.html`), bouton **Télécharger** (barre au-dessus de l'arbre). Tu choisis :

- à partir de qui (la personne sélectionnée dans l'arbre) ;
- qui mettre : ses ancêtres ; ou ses ancêtres, ses descendants, et les frères,
  sœurs et conjoints de chacun ; ou tout l'arbre ;
- combien de générations ;
- s'il faut ajouter les pistes (elles sont alors marquées « PISTE, à valider ») ;
- s'il faut joindre les documents (actes, photos, voix).

Tu obtiens un fichier `.zip`, en général dans ton dossier Téléchargements. Ouvre-le :
sur Mac, double-clic ; sur Windows, clic droit puis **Extraire tout**. Il contient le
fichier `.ged` et un dossier `documents`.

### Sans les personnes vivantes

Le bouton Télécharger ne propose pas de retirer les vivants. Pour un export sans
eux, demande à Claude :

> fais-moi un export de mon arbre sans les vivants

Il le prépare et le range dans le dossier `partage/` de ton arbre. Sont retirées
les personnes marquées vivantes, et celles qui n'ont pas de décès connu et sont
nées il y a moins de 100 ans. Cet export-là est un simple fichier `.ged`, sans les
images.

**Réfléchis avant d'importer : une fois sur un autre site, ton arbre est soumis aux
règles de ce site** (qui peut le voir, ce que le site peut en faire, comment il le
réutilise). Lis ses conditions. Pour un site public, l'export sans les vivants est
le choix le plus sûr.

## 2. L'importer

Sur chacun de ces sites, c'est toi qui crées ton compte et qui te connectes.

Les libellés ci-dessous sont ceux relevés dans l'aide de chaque site. Geneanet et
MyHeritage les donnent en anglais ; si ton site s'affiche en français, les menus
portent des noms français équivalents : cherche le menu de ton arbre, puis
l'entrée qui permet d'importer un fichier GEDCOM.

### Geneanet

- Menu **Family tree** (le menu de ton arbre) > **Import your Family Tree
  (GEDCOM)** (importer ton arbre au format GEDCOM), puis fais glisser le fichier
  `.ged`.
- **Attention** : un nouvel import **remplace tout l'arbre** déjà en ligne. Pour
  ajouter des données à un arbre existant, utilise **Add a Branch** (ajouter une branche).
- Pour importer aussi les photos, Geneanet propose son logiciel **Geneanet Upload**
  (Windows, Mac, Linux).
- La création et la consultation d'un arbre y sont gratuites. Les personnes vivantes
  peuvent être masquées, et l'arbre peut être semi-masqué ou privé. Au premier
  import par Geneanet Upload, il faut choisir entre deux niveaux de confidentialité.

### MyHeritage

- Onglet **Family Tree** (ton arbre) > **Import GEDCOM** (importer un GEDCOM) >
  **Upload** (envoyer), ou fais glisser le fichier. Un nouvel utilisateur peut aussi importer dès son inscription.
- **Limite de l'offre gratuite (Basic)** : 250 personnes dans les arbres, et 500 Mo
  de photos et documents. Un arbre plus grand demande un abonnement payant : choisis
  dans l'export moins de générations, ou seulement les ancêtres.
- Pour les personnes vivantes, MyHeritage masque toujours les prénoms, les dates de
  naissance et les autres informations importantes ; seul le nom de famille reste
  visible et cherchable.

### Filae

- Menu **Arbres** > **Importer un gedcom** > **Créer un nouvel arbre**, puis fais
  glisser le fichier.
- **Attention** : un nouvel import remplace l'arbre en ligne.
- Filae indique que les personnes vivantes sont exclues de son moteur de recherche
  et ne sont pas visibles dans l'arbre ; tu peux aussi masquer d'autres personnes.
- Un compte gratuit suffit pour consulter un arbre ; certaines fonctions sont
  réservées à l'abonnement Premium. La page de Filae ne dit pas clairement si
  l'import lui-même est gratuit : regarde au moment de le faire.

Ces chemins d'écrans ont été relevés le 2 décembre 2026. Ils peuvent changer : si un
libellé a disparu, cherche « importer GEDCOM » dans l'aide du site, ou demande à
Claude.

<!-- capture : l'écran d'import GEDCOM de l'un des trois sites -->

## Et dans l'autre sens ?

Si tu as déjà un arbre sur l'un de ces sites, exporte-le en GEDCOM, dépose le fichier
dans `import/` et dis-le à Claude (étape 5). Il compare avec ton arbre sans rien
écraser.

## Tu sais que c'est bon quand…

- tu as un fichier `.zip` (ou un `.ged` sans les vivants dans `partage/`) ;
- tu as lu les règles du site où tu veux l'importer ;
- après l'import, tu retrouves tes ancêtres sur ce site.

Étape suivante : [9. Pour aller plus loin](09-aller-plus-loin.md).
