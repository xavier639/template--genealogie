# Archives : modes d'emploi par département

Repères techniques notés en lisant de vrais registres. Les sites changent : si une
adresse ne répond plus, chercher le nouveau chemin, puis corriger cette fiche à la
prochaine « mise à jour de la méthode » (en attendant, noter le changement dans
`lecons.md`). `<Commune>` et `<cote>` sont à remplacer.

Règles communes à tous les sites :

- jamais forcer une protection anti-robot ; si une vérification s'affiche, la
  personne la passe dans la fenêtre, puis tu reprends ;
- un seul onglet de travail, rythme d'un lecteur humain, seulement les vues utiles ;
- quand un site sert ses images en IIIF ou par une adresse directe et sans
  protection, les télécharger une à une est plus rapide que la visionneuse ; quand
  il refuse le téléchargement direct, lire dans le navigateur piloté ;
- un seul agent à la fois dans le navigateur ;
- noter dans `journal.md` la cote, la vue et le lien de chaque acte.

## Plateformes communes à plusieurs services

- **Visualiseurs Ligeo** (Nièvre, Eure, Nord…) : l'API
  `/visualizer/api?arkName=&uuid=` renvoie une fenêtre d'environ 15 médias autour
  d'un uuid ; les images en pleine définition sont en `/images/<uuid>.jpg`. Pour un
  registre de plus de 800 médias, prévoir assez de pages (400) : sinon la liste
  s'arrête en silence et on croit que l'année manque.
- **Plateforme « archive/recherche »** (Hauts-de-Seine, Seine-Saint-Denis,
  Aveyron, Val-d'Oise…) : recherche par URL, manifeste IIIF lu par `fetch` depuis la
  page.
- **Visionneuses à `data-visionneuse-url`** (Paris, Maine-et-Loire…) : chaque ligne
  de résultat porte un lien JSON qui donne les adresses des vues.
- **Visionneuses IIIF lues dans le navigateur** : une grande taille mise dans une balise
  `<img>` peut expirer sans erreur. Passer par `fetch` depuis la page, puis
  `URL.createObjectURL(blob)`, afficher l'image, puis faire une capture enregistrée sur le
  disque.
- **Téléchargement refusé par le navigateur et par le site** : capture d'écran de
  l'onglet, l'acte coupé en deux moitiés pour rester lisible. Ne pas changer les réglages
  du navigateur, ne pas monter de serveur local.
- **Archinoé v2** (Oise…) : `genereImage.html` répond par le chemin `/cache/…` de l'image ;
  il se lit à la racine du site, pas sous `/v2/`.

## 02 Aisne

- Images IIIF ouvertes directement :
  `/iiif/FRAD002_EC/FRAD002_<film>/FRAD002_<film>_<nnnn>.jpg/full/1600,/0/default.jpg`
  (ou `pct:x,y,l,h` à la place de `full` pour recadrer).
- Fin d'Ancien Régime : beaucoup de curés ont ajouté à la fin de chaque année un
  **index alphabétique** (naissances, mariages, puis décès à part) avec numéro et
  date. Afficher les vignettes du registre, repérer les pages en colonnes, lire
  l'index, puis aller à l'acte.

## 12 Aveyron

Recensements à partir de 1876 seulement (`/archive/recherche/rencensement/n:127`,
ark `11971`, IIIF `/iiif/FRAD012_6_M/...`).

## 14 Calvados

Depuis décembre 2026, `curl` reçoit un refus (403) : passer par le navigateur piloté.
Recherche par `fetch` depuis une page du site : formulaire
`ecf01748-923d-463a-8d80-bd4142582bcd`, paramètre
`controlledAccessGeographicName[]=<Commune> (Calvados, France)` (**accents
obligatoires**, contrairement à l'Eure). Liste des vues par `/visualizer/api?arkName=&uuid=`,
puis afficher `/images/<uuid>.jpg` et faire des captures zoomées. Les formulaires imprimés de décès de 1810-1815
ne prévoient pas les parents. Aide : voir `outils/archives/LISEZ-MOI.md` (visualiseurs reconnus), sinon le navigateur piloté.

## 15 Cantal

- Site www.archives.cantal.fr : état civil en ligne jusqu'en 1932, recensements
  1836-1946, matricules, contrats de mariage. Registres paroissiaux en général à
  partir du XVIIe siècle.
- Le site peut refuser un navigateur piloté : la personne passe la vérification,
  ou ouvre la page et envoie l'image.
- Images IIIF 2 lisibles seulement depuis la page du site (pas depuis un script
  hors navigateur) : identifiant `v1.` + base64 de
  `{"type":"record","fiche":F,"image":I,"pos":P}` **sans le remplissage `=`** (avec
  `==`, réponse 404) ; image en `/iiif/2/<identifiant>/full/2000,/0/default.jpg`,
  à afficher dans l'onglet puis à capturer.
- Pour parcourir un recensement ou une table : assembler dans un `canvas` les
  colonnes utiles (nom, prénom, année) de 5 ou 6 vues côte à côte et faire une
  seule capture. Dans un gros registre, chaque section a son propre `image` et ses
  `pos` à partir de 0 ; trouver le nombre de vues par dichotomie sur la réponse du
  serveur.

## 24 Dordogne

- Registres en ligne par commune, une notice par année et par type dès 1830
  (filtre Commune ; changer `from=` dans l'URL pour paginer ; cliquer l'œil de la
  ligne).
- Les mariages de chaque année finissent par une table alphabétique : lire la
  dernière image d'abord.
- Les actes de décès du milieu du XIXe siècle donnent parents et commune de
  naissance du défunt.
- Images IIIF téléchargeables directement (vues numérotées à partir de 0) : plus
  rapide que la visionneuse, et lecture en pleine résolution pour recadrer.
  Conditions de réutilisation gratuites à accepter une fois dans la visionneuse.
  L'adresse de la visionneuse se termine par `/image/<B>` ; l'image se lit alors
  avec un simple `curl` :
  `/_recherche-images/show/<B+287318>/image/<B>/<vue depuis 0>/full/1400,/0/default.jpg`
  (décalage constaté sur plusieurs registres ; le vérifier sur la vue 0).

## 27 Eure

- Recherche d'état civil : commune **sans accent**
  (`0-controlledAccessGeographicName[0]=<Commune> (Eure, France)&1-date=AAAA`, avec
  `mode=list&resultsPerPage=80`), sinon « aucun résultat ». Les résultats sont dans
  le HTML.
- Téléchargement direct sans blocage. Visualiseur Ligeo. Aide :
  `outils/archives/visualiseur.py`.
- Les **tables décennales microfilmées** (cotes « 8 Mi ») réunissent plusieurs
  communes et plusieurs décennies dans une seule unité de plusieurs centaines de
  vues. Faire une planche des bandeaux de haut de page toutes les 40 vues pour
  trouver la décennie, puis une planche de toutes les vues de la zone. Les années
  s'y suivent (« Suite des mariages 1813 »), classées par initiale à l'intérieur.

## Registres paroissiaux imprimés de la fin de l'Ancien Régime

Dans plusieurs régions, les dernières décennies avant 1792 sont des cahiers
imprimés, un par an et par type (baptêmes et mariages, puis inhumations) ; une
petite paroisse tient en quelques vues par an. Faire une planche des hauts de
pages pour repérer les cahiers. Parrains et témoins « de la paroisse de X » sont
un indice de la paroisse d'origine de la mère, donc de son mariage.

## 49 Maine-et-Loire

- État civil en ligne jusqu'en 1902 seulement ; après, à la mairie. Recensements
  1936 et 1946 en ligne, sans index. Matricules 1872-1921.
- Portail recherche-archives.maine-et-loire.fr : filtre « Commune » dans le panneau
  de droite, puis lecture par zoom de la colonne des noms. Les images ne se
  téléchargent pas hors du navigateur.
- **Matricules** : pas de recherche par nom. Filtre « Classe », puis « Table
  alphabétique annuelle » du bureau de recrutement (une trentaine de vues), relever
  le numéro de matricule, puis ouvrir le registre de la bonne tranche. Repère : vue
  ≈ numéro × (nombre de vues / 500) dans un registre de 500 numéros, puis ajuster en
  lisant le numéro en haut à droite.
- **Dans le navigateur piloté** : les lignes de résultats sont des `tr` dont un
  enfant porte `data-visionneuse-url` ; attendre 3 s après la navigation ;
  `fetch(url)` puis `.json().medias[0].sources[k].src` ; afficher l'image dans un
  `div` fixe plein écran, fond noir. Marges : 6 vues × 2 bandes (`pct:0,0,11,100` et
  `pct:50,0,11,100`) par capture ; la position varie selon le registre (parfois
  `pct:6` et `pct:54`). Page double entière (`full/2400,`) : lisible pour repérer
  les mariages. Lire un acte : la page coupée en haut et bas, côte à côte
  (`pct:x,0,50,50` et `pct:x,50,50,50`).
- **Garder l'image d'un acte** : le serveur refuse le téléchargement direct.
  Afficher l'acte seul (`<img src="…/pct:x,y,w,h/2400,/0/default.jpg">` plein
  écran), puis faire une capture enregistrée sur le disque, **sans réduction**
  (une capture réduite donne un fichier réduit) ; passer l'image par
  `outils/reduire.py` et la ranger dans `actes/`.
- Ne pas renvoyer dans le résultat d'un script de longues chaînes contenant
  l'adresse de la page : la sortie est bloquée.
- Deux copies des registres paroissiaux : la communale a souvent les noms en marge
  (lecture rapide en bandes), la départementale non ; leurs plages d'années
  diffèrent.

## 51 Marne

- Site archives.marne.fr, fonctionne très bien. Recherche directe :
  `https://archives.marne.fr/search/results?formUuid=6977c5eb-072c-470c-8dfa-6d6488a2d71e&sort=date_asc&mode=table`
  avec `0-controlledAccessGeographicName[]=<Commune> (Marne, France)` (libellé exact,
  nom **actuel** de la commune), `3-date=AAAA` et
  `4-controlledAccessPhysicalCharacteristic[]=` parmi « baptêmes - naissances »,
  « mariages », « sépultures - décès », « tables décennales ». La recherche par
  commune et année, sans type, liste tables et registres d'un coup.
- Images IIIF 3 : manifeste `https://archives.marne.fr/iiif/ark:/86869/<ark>/manifest.json`,
  images en `…/full/max/0/default.jpg` (les tailles réduites échouent).
  Télécharger, puis lire en mosaïque de 4 vues réduites pour repérer, en recadrage
  pour lire.
- Villes : le dernier registre de chaque année finit par une table A-Z (date de
  déclaration, numéro d'acte) ; les tables annuelles des mariages sont en fin du
  2e registre de l'année, les deux époux y figurent. Les tables décennales ne sont
  pas en ligne pour toutes les décennies.
- Cotes : état civil en `2 E <n°>/…` (un registre par an et par type), tables
  décennales en série M. Images de microfilm grises à fond noir : renforcer le
  contraste. Méthode efficace pour les tables : découper seulement les marges (nom
  et numéro d'acte) de plusieurs vues et les assembler.
- Registres paroissiaux de village : un cahier par an, ouvert par une page imprimée
  « Pour le greffe » ; baptêmes et mariages d'abord, puis sépultures. Une commune
  fusionnée a un registre par ancienne paroisse : les essayer toutes.
- Aide : voir `outils/archives/LISEZ-MOI.md` (visualiseurs reconnus), sinon le navigateur piloté.

## 52 Haute-Marne

Consultation (sous-domaine « recherche », hébergeur Anaphore) protégée par une
vérification anti-robot qui s'affiche même dans un navigateur piloté : la personne
la passe, ou ouvre la page et envoie la photo de l'acte. Entrées : document
`FRAD052_00000001E` (collection départementale, par commune) ; tables décennales
`FRAD052_00000164M`. Une fois la vérification passée, les images
(`/viewer/show/full/E/1E/AD52_<cote>_<NNN>_01/AD52_<cote>_<NNN>_01_<vue>.jpg`) se
lisent dans la page seulement ; dans l'overlay, mettre `max-width:none`, sinon la
feuille de style du site écrase l'image.

## 54 Meurthe-et-Moselle

La recherche n'aboutit qu'en tapant la commune dans le champ et en cliquant la
suggestion ; ensuite l'API `visionneuse-infos` donne les adresses des images.

## 55 Meuse

Site archives.meuse.fr. Recherche :
`…/search/results?formUuid=32239fba-c3ac-416c-b0f7-889cfa87214a&mode=list&facet_media=image&0-controlledAccessGeographicName[]=<COMMUNE>`
(nom en capitales). Pas de manifeste IIIF, et `curl` reçoit un refus (403) : passer par le navigateur piloté.
Conditions gratuites, pas d'anti-robot.
Deux séries par paroisse : l'original resté à la commune (« E dépôt NNN ») et le
double du greffe (« 2 E NNN ») ; une lacune de l'une est souvent couverte par
l'autre.

## 57 Moselle, 80 Somme

En téléchargement direct hors navigateur : erreur 403 ou page vide. Passer par le
navigateur piloté, sans déguiser un script en navigateur. En Moselle, les registres
allemands de 1871-1918 ont un registre des publications (*Aufgebote*) qui nomme déjà
les parents des futurs époux.

- **Somme** : l'adresse d'un registre s'obtient en cliquant dans l'arborescence de gauche ;
  les vues sont listées par `/iiif/ark:/58483/<ark>/manifest.json`. Les vignettes
  `_thumbnail.jpg` servent à repérer les tables de fin d'année.
- **Metz avant 1793** : commencer par les tables alphabétiques des archives municipales
  (1566-1792, toutes paroisses, avec date et paroisse), puis ouvrir le registre. Le site
  renvoie parfois une erreur 503 passagère : réessayer doucement.

## 58 Nièvre

- Site archives.nievre.fr : chercher « <Commune> : registres paroissiaux » (cotes
  `4 E <n°>/1` à `/4`, environ un registre par décennie) ou « actes d'état civil »
  (`5Mi19 …`) ; tables décennales en `5 Mi TD`.
- La visionneuse s'ouvre dans un nouvel onglet : champ « Média » pour sauter à une
  vue ; refermer le panneau des vignettes avant de zoomer. Environ 8 à 12 vues par
  an dans un registre de village ; chaque année s'ouvre sur une page imprimée
  « REGISTRE … pour l'année ».
- **Accès direct** (Ligeo) : fiche ark → uuid ; `visualizer/api?arkName=&uuid=` ;
  `/images/<uuid>.jpg` en pleine définition, sans captcha ni licence.
- La collection du greffe a souvent des lacunes de plusieurs décennies : voir
  `lire-un-acte.md` §1 (vérifier une paroisse voisine, puis chercher la collection
  communale et les notaires).
- Recherche par commune : le mot-clé doit porter les accents et les tirets
  (`/search/results?target=controlledAccessGeographicName&keyword=<COMMUNE EN
  MAJUSCULES ACCENTUÉES>`) ; sans eux, « Aucun résultat ». Un lieu absent est souvent
  un hameau : ses actes sont dans la paroisse mère.
- Tables décennales `5 Mi TD` : à partir de 1802. Pour 1793-1802, lire les tables
  annuelles en fin de cahier.
- Notaires d'Ancien Régime : l'inventaire est en ligne (formulaire « Notaires », par
  étude et par année ; la facette « Multimédias » dit si c'est numérisé), mais peu
  d'images avant les répertoires de la fin du XVIIIe siècle. Vérifier avant de
  promettre une piste.

## 59 Nord

Pas d'IIIF ; API `/visualizer/api?arkName=&uuid=` (15 images autour), images
`/images/<uuid>.jpg`.

## 60 Oise

Visualiseur `ressources.archives.oise.fr/v2/ad60/visualiseur/registre.html?id=…` :
la liste déroulante des années donne le numéro de la première vue de chaque année.
Aller à une vue : un vrai triple-clic dans le champ du numéro de page, saisir le
numéro, puis Entrée (le remplir par script ne fait pas changer de vue).
Registres récents (cotes `3E…`) : image plein écran en remplaçant `_0001_` par le
numéro de vue dans l'adresse de l'image en cache ; registres anciens (`EDT…`) :
image produite à la demande, passer par la visionneuse. Registres où naissances,
mariages et décès sont mêlés dans l'ordre des dates : un acte peut commencer en bas
d'une vue et finir sur la suivante.
Beaucoup de petites communes ont une **table à la fin de chaque année** : quand la
commune du mariage est inconnue, remonter année par année depuis le premier enfant.
L'identifiant de visionneuse du registre de la décennie précédente est souvent
celui-ci moins 1, et les registres paroissiaux d'une commune sont souvent à l'id du
premier registre d'état civil moins 1.

## 61 Orne

Le site a déjà été fermé plusieurs mois pour travaux : vérifier qu'il est ouvert
avant de prévoir une recherche.

## 69 Rhône (Lyon)

- Avant 1852, la Guillotière, la Croix-Rousse et Vaise ont leurs propres registres,
  aux Archives municipales de Lyon (recherches.archives-lyon.fr, plateforme Ligeo,
  accès sans protection anti-robot).
- Un acte déclaré par des voisins peut porter « parents sans renseignements » : il
  ne donne que le lieu de naissance déclaré, à vérifier.

## 70 Haute-Saône

- Fonds « Etat civil 1792 1872 » (`/archive/fonds/FRAD070_Etatcivil17921872/view:33097`),
  cliquer la commune, puis lire les arks dans le HTML (titre « COMMUNE 1813/1822 »
  suivi de son ark).
- Les registres de 1792-1822 commencent souvent par la **table décennale** (vues
  2-12) et chaque année finit par une **table annuelle** : deux raccourcis avant de
  feuilleter. Le premier registre « 1792-1802 » peut commencer par le registre
  paroissial de 1792.
- Registres paroissiaux : fonds `/archives/archives/fonds/FRAD070_Registresparoissiaux/view:56332`,
  même principe (commune, puis arks des tranches d'années).
- Pour repérer une année, survoler les vignettes `<iiif>/full/220,/0/default.jpg` :
  chaque année a une page de titre par type d'acte. Au-delà de 2 400 px de large le
  serveur ne renvoie rien : pour lire un détail, découper en pixels
  (`<iiif>/x,y,l,h/full/0/default.jpg`).
- Images IIIF : `/ark:/77977/<ark>/manifest` donne une image par vue ; une capture
  faite juste après l'ouverture d'une image montre souvent encore la précédente :
  attendre environ 3 secondes.
- Registres matricules (« Soldats ») : bon second acte pour un homme né après
  1850 (date et lieu de naissance, noms des parents).

## 72 Sarthe

- Navigateur seulement (anti-robot sur les téléchargements directs ; ne jamais le
  forcer). La visionneuse renvoie parfois à l'accueil après une longue lecture :
  rouvrir par l'URL de l'unité.
- L'adresse IIIF ouverte seule renvoie à l'accueil ; un `fetch` depuis la page de
  recherche, puis un affichage en blob (image plein écran) fonctionne. Planches de
  marges en `canvas` (deux bandes par vue), puis zoom sur chaque moitié.
- La commune se choisit dans une fenêtre surgissante ; un mot partiel liste
  plusieurs communes.
- Trouver les numéros d'un registre : sur la page de résultats, chaque ligne porte
  un attribut `data-visionneuse-url` ; un `fetch` de cette adresse renvoie un JSON
  dont le texte contient `show/<n>/image/<id>/<vue>`. Un même registre peut être
  coupé en deux fiches (« BMS 1690-1720 » et « … (suite) »), avec des numéros
  différents.

## 75 Paris

- Site archives.paris.fr : naissances 1860-1924, mariages 1860-1950, décès
  1860-1986 ; tables décennales 1860-1932 (puis annuelles pour mariages et décès).
- Pas de recherche par nom dans les actes : par type, arrondissement et année. Les
  tables décennales se cherchent par nom (champ `#nom_de_la_personne_recherchee`),
  mais l'ordre alphabétique n'y est qu'approximatif. Les tables décennales des
  mariages 1923-1932 se cherchent comme les naissances (nom et arrondissement).
- Registres matricules de la Seine, classes 1859-1921 : champ `#nom_du_soldat`,
  joker `*`.
- Navigateur piloté pour la recherche ; chaque résultat porte un
  `data-visionneuse-url` (JSON) qui donne les `src` des vues, téléchargeables en
  IIIF (`{src}/full/full/0/default.jpg`, ou une zone `{src}/x,y,l,h/full/0/default.jpg`).
- Visionneuse capricieuse : si « Visualiser les images » ne rouvre rien, recharger
  l'URL de recherche sans la partie `#/_recherche-api/…`, attendre 3 s, recliquer.
- **Mariages et décès 1933-1954** : pas de tables décennales ; les « Tables
  annuelles » (type et année, volumes par tranche de lettres et par arrondissement)
  donnent le numéro d'acte ; puis « Consulter les actes d'état civil », filtre type
  et date de l'acte : la ligne de l'arrondissement indique le registre et la plage
  de numéros.
- **Avant 1860 : état civil reconstitué** (Archives numérisées → État civil de
  Paris → État civil reconstitué). D'abord les fichiers (champ Nom : boîtes de
  fiches triées par nom puis date ; la fiche donne la date et l'arrondissement
  ancien), puis les actes (type et date de la fiche : lots du jour triés par ordre
  alphabétique). Les extraits reconstitués donnent souvent des actes complets.
- Naissances après 1924 : demande à la Ville de Paris (etatcivil.paris.fr), voir
  `courriers.md`.

## 77 Seine-et-Marne

Plateforme GAIA : images `docnumserv/getImageVisualiseur/...` lisibles en
téléchargement direct.

## 78 Yvelines

- Site archives.yvelines.fr : URL de recherche directe par commune (paramètre
  `…[q][]=<Commune>` dans l'adresse de « Registres paroissiaux et d'état civil »,
  `resultSize=100`). Les images ne se lisent que dans la visionneuse.
- **Méthode la plus rapide** : l'année exacte d'abord (table décennale propre à la
  commune, souvent une cote de la série `4E` couvrant tout le XIXᵉ siècle), puis la table alphabétique à
  la fin de chaque année du registre (numéro d'acte et folio), puis l'acte. On
  saute en saisissant le numéro de vue ; une année de village ≈ 5 à 10 vues.
- La table décennale d'arrondissement (toutes les communes, par nom) sert à trouver
  la commune, mais l'année tombe souvent dans la reliure : la confirmer par la table
  de la commune. L'autre microfilm (`2Mi-EC` au lieu de `5Mi`) est parfois plus
  lisible.
- Les extraits `[Extrait]` d'une commune peuvent contenir la table d'une
  commune voisine : lire l'en-tête de page.
- Aller droit à un registre : bouton « Filtre Cote », taper la cote, Entrée. Le
  bouton des images porte l'adresse `/_recherche-api/visionneuse-infos/…` : sa
  réponse liste une source par vue (`medias[0].sources`, index 0 = vue 1), lisible
  par `fetch(src + '/full/<largeur>,/0/default.jpg')` depuis la page du site.
- Registres paroissiaux sans noms en marge ni table annuelle (fréquent avant 1786) :
  prévoir une lecture acte par acte, une dizaine de vues par an.
- Registres de l'an II à l'an VI : souvent par cahiers annuels séparés
  (naissances, mariages, décès), chacun avec sa table ; un nom peut être indexé sans
  particule : chercher aux deux lettres.
- Dans certaines communes, chaque décennie de la table décennale commence par les
  mariages.
- **Sans visionneuse** : dans une page du site, `fetch(<adresse visionneuse-infos>)`
  donne `medias[0].sources[i].src` = `/_recherche-images/show/<n>/image/<id>/<vue>` ;
  cette adresse renvoie le JPEG (dans la page seulement : session requise), et
  `…/<vue>/pct:x,y,l,h/1500,/0/default.jpg` le recadre. On compose ses planches
  (4 vues par écran) puis on zoome.
- **Ancien Régime : chercher le double du greffe.** Pour les mêmes années, il y a
  souvent une collection communale et une copie du greffe, avec des numéros voisins.
  Si une vue est illisible (taches, encre qui traverse), ouvrir la même date dans
  l'autre collection avant d'abandonner.
- Chercher aussi, dans la liste des registres de la commune, une « collection
  communale » couvrant toute la période (« 1606-1792 », quelques dizaines de vues) :
  c'est parfois un **répertoire annuel des noms**.
- Pour repérer les bornes d'un registre : chercher la dernière vue qui répond, puis
  lire la date en tête des première, médiane et dernière vues.

## 88 Vosges

Site recherche-archives.vosges.fr : État civil, lieu puis années ; un registre
paroissial par an (greffe, série 4 E), visionneuse page par page.

## 89 Yonne

- archives.yonne.fr : gratuit, à lire dans le navigateur (page de vérification au
  premier accès : la laisser à la personne si elle demande un clic).
- Deux collections pour une même paroisse : la communale (`4 E`) a souvent les noms en
  marge, le double du greffe (`2 E`) rarement. Regarder les deux avant d'écrire
  « lacune ».
- Afficher quatre doubles pages entières à la fois se lit mieux que des bandes de marge
  étroites, qui coupent le nom de famille. Après une quarantaine d'écrans, le serveur
  ralentit : attendre une dizaine de secondes.

## 91 Essonne

- Depuis décembre 2026, `curl` reçoit un refus (403) : passer par le navigateur
  piloté, `/visualizer/api` depuis la page, images `/images/<uuid>.jpg` (très
  grandes : les afficher avec un décalage CSS pour lire une zone).
- IIIF `full/max` seulement, une image à la fois (sinon page de captcha).
- Recherche sans navigateur :
  `/search/results?formUuid=63a201cb-bad5-4257-83fc-6f844178c9d8&mode=list&3-referenceCode=<cote>`
  (ou le champ titre `1-title-scopeAndContent-…=<COMMUNE> registre paroissial`).
- Quand une table décennale communale ne contient que naissances et décès, la copie
  du greffe « Tables décennales du canton de … » (série 4E) contient les mariages de
  chaque commune. Une année rognée dans la reliure se retrouve par les tables
  annuelles en fin de registre.
- La collection du greffe a parfois des lacunes de plusieurs décennies : chercher la collection communale.
- Deux séries : « 4E/… » (greffe) et « EDEPOTnn 2E/… » ou « GG » (communale).

## 92 Hauts-de-Seine, 93 Seine-Saint-Denis

Même plateforme : `/archive/recherche/etatcivil/n:217`, ark `79690`, manifeste lu par
`fetch` dans la page. Seine-Saint-Denis : anti-robot à passer par la personne.

## 95 Val-d'Oise

Anti-robot « boscop » qui se règle seul en quelques secondes. Recherche directe :
`archives.valdoise.fr/archive/resultats/EtatCivilNumerise/n:419?RECH_Commune=<Commune>&RECH_Unitdate_exacte=<année>&type=EtatCivilNumerise`.
Licence gratuite (moins de 100 000 images) à accepter. Champ « page courante » pour
sauter à une vue ; la table décennale (`4 E …`) donne date et graphie en une vue.

## Belgique : AGATHA (agatha.arch.be)

- Compte à créer et connexion par la personne.
- « Sources généalogiques » → onglet État civil → commune choisie **à la souris**
  dans la liste (sinon refus) → cocher actes ou index → période.
- Tables décennales dans des volumes multi-communes ; bien lire la colonne « idem »
  (do) pour l'année : on confond facilement deux années voisines.
- Registres paroissiaux : chercher d'abord l'**index alphabétique** de la paroisse
  (enfant, père, mère, date, folio ; mariages indexés au nom de l'homme et de la
  femme), puis ouvrir le registre au folio voulu en tapant l'URL `.../0_<folio>_r`
  (ou `_v`).
- Visualiseur sans adresse d'image : zoomer avec ses boutons, déplacer par
  cliquer-glisser, capturer. L'index « Analyses d'actes » couvre mal avant 1850 :
  passer par les tables.
- Registres d'« actes mélangés » à plusieurs actes par page : estimer le numéro
  d'acte à partir de la vue (n° ≈ actes par vue × (vue − 1re vue de l'année) + 1),
  puis ajuster.
- Lien d'une source : `/data/images/…/0_NNNN`.
- L'index « Analyses d'actes » des mariages après ~1850 donne souvent les **quatre
  grands-parents** des époux : le mariage d'un petit-enfant sert de second acte pour
  une génération entière. Les boutons « Consulter » ouvrent un onglet : remplacer
  d'abord `window.open` par une fonction qui garde l'adresse, cliquer, puis naviguer
  vers les adresses `/fr/search/genealogie/<id>` gardées.
- Un décès survenu dans une autre commune est **recopié** dans le registre de la
  commune de domicile (acte de transcription) : la table de celle-ci le liste.
- Le titre d'un registre peut être faux (une paroisse voisine sous le nom d'une
  autre) : lire l'en-tête des premières pages.
- Dans les tables et actes de décès, beaucoup d'enfants homonymes : lire l'âge
  avant tout le reste.

## Annuaire de tous les départements

Point de départ quand un département n'a pas encore de fiche ci-dessus. Adresses
relevées en décembre 2026 ; si l'une ne répond plus, chercher « archives
départementales <nom> » et corriger la ligne à la prochaine mise à jour de la
méthode. La plupart des départements métropolitains mettent en ligne l'état civil
ancien et les recensements, gratuitement ; vérifier sur place les années couvertes.

| Dép. | Site | Remarque |
|---|---|---|
| 01 Ain | archives.ain.fr | |
| 02 Aisne | archives.aisne.fr | |
| 03 Allier | archives.allier.fr | |
| 04 Alpes-de-Haute-Provence | archives04.fr | |
| 05 Hautes-Alpes | archives.hautes-alpes.fr | |
| 06 Alpes-Maritimes | archives06.fr | |
| 07 Ardèche | archives.ardeche.fr | |
| 08 Ardennes | archives.cd08.fr | |
| 09 Ariège | archives.ariege.fr | |
| 10 Aube | archives-aube.fr | |
| 11 Aude | archivesdepartementales.aude.fr | |
| 12 Aveyron | archives.aveyron.fr | |
| 13 Bouches-du-Rhône | archives13.fr | |
| 14 Calvados | archives.calvados.fr | |
| 15 Cantal | archives.cantal.fr | |
| 16 Charente | lasource.archives.lacharente.fr | |
| 17 Charente-Maritime | archives.charente-maritime.fr | |
| 18 Cher | archives18.fr | |
| 19 Corrèze | archives.correze.fr | |
| 2A Corse-du-Sud, 2B Haute-Corse | archives.isula.corsica | un seul service pour la Corse ; registres incomplets (destructions de 1943 à Bastia) |
| 21 Côte-d'Or | archives.cotedor.fr | |
| 22 Côtes-d'Armor | archives.cotesdarmor.fr | |
| 23 Creuse | archives.creuse.fr | |
| 24 Dordogne | archives.dordogne.fr | |
| 25 Doubs | archives.doubs.fr | |
| 26 Drôme | archives.ladrome.fr | |
| 27 Eure | archives.eure.fr | |
| 28 Eure-et-Loir | archives28.fr | |
| 29 Finistère | archives.finistere.fr | |
| 30 Gard | archives.gard.fr | |
| 31 Haute-Garonne | archives.haute-garonne.fr | |
| 32 Gers | archives32.fr | |
| 33 Gironde | archives.gironde.fr | |
| 34 Hérault | archives-pierresvives.herault.fr | |
| 35 Ille-et-Vilaine | archives.ille-et-vilaine.fr | |
| 36 Indre | archives36.fr | |
| 37 Indre-et-Loire | archives.touraine.fr | |
| 38 Isère | archives.isere.fr | |
| 39 Jura | archives39.fr | |
| 40 Landes | archives.landes.fr | |
| 41 Loir-et-Cher | archives41.fr | |
| 42 Loire | archives.loire.fr | |
| 43 Haute-Loire | archives43.fr | |
| 44 Loire-Atlantique | archives.loire-atlantique.fr | |
| 45 Loiret | archives-loiret.fr | |
| 46 Lot | archives.lot.fr | |
| 47 Lot-et-Garonne | archivesdepartementales.lotetgaronne.fr | |
| 48 Lozère | archives.lozere.fr | |
| 49 Maine-et-Loire | archives.maine-et-loire.fr | |
| 50 Manche | archives-manche.fr | |
| 51 Marne | archives.marne.fr | |
| 52 Haute-Marne | archives.haute-marne.fr | |
| 53 Mayenne | archives.lamayenne.fr | |
| 54 Meurthe-et-Moselle | archives.meurthe-et-moselle.fr | |
| 55 Meuse | archives.meuse.fr | |
| 56 Morbihan | patrimoines-archives.morbihan.fr | |
| 57 Moselle | archives57.com | |
| 58 Nièvre | archives.nievre.fr | |
| 59 Nord | archivesdepartementales.lenord.fr | |
| 60 Oise | archives.oise.fr | |
| 61 Orne | archives.orne.fr | |
| 62 Pas-de-Calais | archivespasdecalais.fr | |
| 63 Puy-de-Dôme | archivesdepartementales.puy-de-dome.fr | |
| 64 Pyrénées-Atlantiques | archives.le64.fr | |
| 65 Hautes-Pyrénées | archivesenligne65.fr | |
| 66 Pyrénées-Orientales | ledepartement66.fr/lesarchivesenligne/ | |
| 67 Bas-Rhin, 68 Haut-Rhin | archives.alsace.eu | portail commun ; registres souvent en allemand ou en latin |
| 69 Rhône et Métropole de Lyon | archives.rhone.fr | |
| 70 Haute-Saône | archives.haute-saone.fr | |
| 71 Saône-et-Loire | archives71.fr | |
| 72 Sarthe | archives.sarthe.fr | |
| 73 Savoie | patrimoines.savoie.fr | registres sardes avant 1860 |
| 74 Haute-Savoie | archives.hautesavoie.fr | registres sardes avant 1860 |
| 75 Paris | archives.paris.fr | état civil d'avant 1860 en grande partie détruit en 1871 (fichiers reconstitués) |
| 76 Seine-Maritime | archivesdepartementales76.net | |
| 77 Seine-et-Marne | archives.seine-et-marne.fr | |
| 78 Yvelines | archives.yvelines.fr | |
| 79 Deux-Sèvres, 86 Vienne | archives-deux-sevres-vienne.fr | portail commun |
| 80 Somme | archives.somme.fr | |
| 81 Tarn | archives.tarn.fr | |
| 82 Tarn-et-Garonne | archives82.fr | |
| 83 Var | archives.var.fr | |
| 84 Vaucluse | memento.vaucluse.fr | |
| 85 Vendée | archives.vendee.fr | |
| 87 Haute-Vienne | archives.haute-vienne.fr | |
| 88 Vosges | archives.vosges.fr | |
| 89 Yonne | archives.yonne.fr | |
| 90 Territoire de Belfort | archives.territoiredebelfort.fr | |
| 91 Essonne | archives.essonne.fr | |
| 92 Hauts-de-Seine | archives.hauts-de-seine.fr | |
| 93 Seine-Saint-Denis | archives.seinesaintdenis.fr | |
| 94 Val-de-Marne | archives.valdemarne.fr | |
| 95 Val-d'Oise | archives.valdoise.fr | |
| 971 Guadeloupe | archivesguadeloupe.fr | état civil ancien aussi aux ANOM |
| 972 Martinique | patrimoines-martinique.org | état civil ancien aussi aux ANOM |
| 973 Guyane | archives.ctguyane.fr | état civil ancien aussi aux ANOM |
| 974 La Réunion | chercher « archives départementales de La Réunion » | site en refonte en décembre 2026 ; aussi aux ANOM |
| 976 Mayotte | chercher « archives départementales de Mayotte » | état civil ancien surtout aux ANOM |

ANOM (Archives nationales d'outre-mer) : anom.archivesnationales.culture.gouv.fr,
état civil des colonies et de l'Algérie avant 1962.
