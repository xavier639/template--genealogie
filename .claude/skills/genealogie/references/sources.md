# Les sources et comment s'en servir

Les modes d'emploi propres à chaque service d'archives sont dans
`archives-par-departement.md`.

## 1. Ordre de recherche

1. **Fichier Insee local** pour toute personne née après 1870 (une seconde, sans
   IA ni réseau).
2. **Tables décennales** de la commune où la famille vit, avant de feuilleter un
   registre (index par nom sur dix ans : méthode la plus rapide), puis tables
   annuelles en fin de registre, puis l'acte.
3. **Registres** (état civil, paroissiaux avant 1792).
4. **Matricules militaires, recensements, listes électorales**, puis
   enregistrement et notaires.
5. **Courrier à la mairie ou aux archives** quand l'acte n'est pas en ligne
   (`courriers.md`).
6. **Presse ancienne** pour un destin qui sort de l'ordinaire, ou une légende de
   famille : §9.

## 2. Fichier Insee des décès (depuis 1970)

Nom, prénoms, date et lieu de naissance, date et lieu de décès, numéro d'acte.
Données publiques de data.gouv.fr (jeu « Fichier des personnes décédées » ; la
version agrégée en Parquet, environ 650 Mo, est celle qu'installe
`outils/insee_installer.py`). Pages : https://www.data.gouv.fr/datasets/fichier-des-personnes-decedees
(fichiers de l'Insee, mis à jour chaque mois) et
https://www.data.gouv.fr/datasets/agregation-des-fichiers-des-personnes-decedees
(le fichier unique au format Parquet, de 1970 à aujourd'hui). Sans téléchargement :
recherche en ligne sans compte sur https://deces.matchid.io (site indépendant de l'Insee).

- **Copie locale** : `~/genealogie-donnees/insee/deces.parquet` (Windows :
  `%USERPROFILE%\genealogie-donnees\insee\deces.parquet`), hors du dossier de
  l'arbre et jamais dans un Drive ni dans git. Si elle manque :
  `python3 outils/insee_installer.py` (procédure dans `installation.md`).
  Proposer de la retélécharger quand elle a plus de trois mois.
- **Ancêtres proches** : `python3 outils/insee_generations.py` liste, pour les six premières
  générations, les fiches du même nom et les naissances voisines ; `python3 outils/insee_remplir.py`
  cherche les décès manquants (lire son aide avec `--help` avant de le lancer : il peut écrire dans
  l'arbre).
- **Rapprochement** : `python3 outils/rapprocher_insee.py` compare toutes les
  personnes et pistes nées après 1870 (non vivantes) au fichier. Le rapport
  `import/insee-rapport.md` classe les fiches par ressemblance (date de naissance,
  commune, sexe). Lire d'abord les personnes sans décès connu. Une note de 6 (date
  et lieu de naissance identiques) suffit pour saisir le décès « selon le fichier
  Insee, acte n° X (acte non lu) » avec la source `s-insee` ; en dessous, une note
  « à vérifier ».
- **Code commune** : le traduire avec `https://geo.api.gouv.fr/communes/<code>`.
- **En ligne, sans compte** (repli si la copie locale manque, et pour une
  recherche floue sur des orthographes approchées) : matchID,
  `https://deces.matchid.io/deces/api/v1/search?lastName=Kerbrat&firstName=Anselme&fuzzy=false&size=200`
  (exemple inventé ; autres paramètres `birthDate`, `birthCity`,
  `birthDepartment`, `deathDate`, `page`). Les réponses sont paginées : regarder
  `total`. Si matchID limite l'usage, lire les fichiers annuels `deces-AAAA.txt`
  du jeu de données.
- **Fratries récentes** : même nom et même commune de naissance, à ± 18 ans des
  ancêtres nés après 1875, puis tri avec la date du mariage des parents (aucun
  enfant avant). Très efficace pour les noms rares, à éviter pour les noms courants
  dans une grande ville. Toujours confirmer par un acte : un « frère » Insee peut
  être un cousin.
- **Génération manquante** : la recherche par prénom et nom aide à trouver la
  génération intermédiaire quand l'écart d'âge est trop grand.
- **Règle** : une ligne Insee est un index, pas une preuve. Elle ne donne jamais
  les parents ; elle enregistre les femmes sous leur nom de naissance.

## 3. Archives départementales

État civil et registres paroissiaux numérisés, tables décennales, recensements,
matricules, parfois notaires et enregistrement. Chaque site a ses habitudes :
lire `archives-par-departement.md` avant d'en ouvrir un.

- Avant 1792 : registres paroissiaux (souvent en latin). Les registres d'avant
  1793 de la commune où vit la famille sont à ouvrir avant les communes voisines.
- Naissances et mariages de moins de 75 ans : pas en ligne ; seuls la personne,
  ses ascendants, descendants et conjoint en obtiennent la copie intégrale.
- **Recensements** : en France, peu sont indexés par nom ; il faut les lire page à
  page. Les réserver à une commune et une année déjà ciblées. À partir de 1906, ils
  donnent l'année et la commune de naissance de chaque habitant.
- **Avis de licence de réutilisation libre** (licence ouverte Etalab 2.0, ou
  conditions gratuites semblables) dans les visionneuses : on peut cliquer
  « J'accepte » pour un usage familial. Cela ne vaut que pour ces conditions
  gratuites, pas pour un compte, des cookies non essentiels ou des conditions
  payantes : demander à la personne.

## 4. Registres militaires

- **Registres matricules** : classe = année des 20 ans ; la fiche est rangée dans
  le département du domicile à 20 ans, pas forcément celui de la naissance.
  Beaucoup d'archives les indexent par nom ; sinon, table alphabétique annuelle du
  bureau de recrutement, numéro de matricule, puis registre de la bonne tranche.
- **Le Grand Mémorial** (donnees.culture.gouv.fr) : index national des matricules
  de toutes les archives départementales. Le chercher d'abord. Requête :
  `https://donnees.culture.gouv.fr/?nom=<nom>&prenoms=<1er prénom>&op=Rechercher`,
  **sans filtre d'année** (le filtre écarte des fiches existantes), puis trier
  soi-même sur l'année de naissance. Les résultats mêlent fiches matricules (cote
  et numéro) et morts pour la France. Pour une « passe registres de guerre » sur
  tout l'arbre : chaque homme né entre 1835 et 1930.
- Le bureau noté sur une fiche « Mort pour la France » peut être celui d'une
  réinscription (déménagement), pas celui du recrutement d'origine.
- **Mémoire des hommes** (www.memoiredeshommes.defense.gouv.fr ; l'ancienne adresse
  a un certificat invalide) : morts pour la France, sépultures, registres
  napoléoniens (1683-1815), journaux des marches et opérations (JMO). Recherche
  transversale. Pour les JMO, les identifiants d'image se lisent par l'API de
  visionneuse appelée depuis la page de résultats ; le nombre de vues se trouve en
  testant `<n>/info.json`.
- **Prisonniers de guerre 1914-1918** : archives du CICR (grandeguerre.icrc.org),
  toutes nationalités. À consulter pour chaque soldat « disparu » ou « prisonnier »
  d'une fiche matricule.
- **Archives municipales** : correspondance sur les blessés, prisonniers et tués,
  sépultures militaires, listes des monuments aux morts (souvent dans les séries
  « affaires militaires » et « police locale », en salle de lecture).
- **Guide de recherche sur l'histoire des familles** des Archives nationales.
- **Descendre jusqu'à la compagnie ou la batterie.** La fiche matricule donne souvent la
  petite unité. Chercher son journal de marche, pas seulement celui du régiment : une
  citation peut y être recopiée avec le nom. Lire aussi le jour de la blessure : le
  régiment n'était pas forcément au combat.
- **Écrire « son régiment » ou « sa batterie »** tant qu'aucun document ne prouve que
  l'homme y était ce jour-là, et le dire dès le titre : prouvé, très probable ou possible.
- **Soldats de 1792-1815 encore en vie en 1857** : chercher le père et le fils parmi les
  médaillés de Sainte-Hélène (relevés en ligne, par nom).
- **Naturalisations** : FranceArchives indexe une partie des décrets par nom et donne la
  cote du dossier (BB/11) ; la salle de lecture virtuelle des Archives nationales ajoute
  le numéro de dossier et parfois l'image du décret. Chercher là avant le Journal
  officiel. La copie du dossier se demande depuis l'espace personnel de la personne :
  préparer le texte, elle se connecte et donne son accord avant l'envoi. La session
  expire vite : remplir et envoyer dans la foulée.

## 5. Index et arbres en ligne

- **Index gratuits** : FamilySearch (compte gratuit, créé par la personne
  elle-même), relevés des cercles généalogiques départementaux, relevés
  collaboratifs de Geneanet. Toujours remonter à l'image de l'acte.
- **Arbres d'autres chercheurs** (Geneanet, MyHeritage, Filae…) : indices, 60 % au
  plus ; ne retenir que ceux qui citent leurs références.
- **ADN** : les correspondances confirment ou contredisent une branche, ne
  remplacent pas un acte.

## 6. Adresses des mairies et des services

- **Annuaire officiel** de l'administration, gratuit et sans clé :
  `https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records`,
  avec `where=code_insee_commune="…" and pivot like "mairie"`, ou
  `nom like "Archives départementales"`.
- **Banatic** (ministère de l'Intérieur) pour vérifier une commune ou un
  regroupement, plutôt que les annuaires privés.
- Une adresse venue d'ailleurs porte « à vérifier ».

## 7. Sites qui demandent la personne

Certains sites refusent un navigateur piloté (vérification anti-robot, captcha) ou
demandent un compte : c'est la personne qui passe la vérification ou se connecte
dans la fenêtre ouverte, puis tu reprends ; ou elle ouvre la page elle-même et
t'envoie l'image. Cas connus : Archives du Cantal (en partie), MemorialGenWeb
(captcha sur les recherches et les fiches), Archives de la Haute-Marne,
Archives de la Seine-Saint-Denis, FranceArchives, Roglo ; Geneanet refuse les
robots ; FamilySearch et AGATHA (Belgique) demandent un compte. Une session dans
un environnement en ligne (pas sur l'ordinateur de la personne) peut aussi être
bloquée par le réseau (Archives du Puy-de-Dôme, Mémoire des hommes, Gallica).

## 8. Dans chaque pays, les registres équivalents

Quand une lignée passe dans un autre pays, chercher **dans ce pays** l'équivalent de
chaque source française : état civil et paroisses, recensements, registres
militaires (conscription, matricules), morts de guerre, journaux de marche. Lire
chaque acte étranger comme un acte français : la règle des deux actes s'applique
pareil.

| Pays | État civil et paroisses | Recensements | Militaire | Morts de guerre et récits |
|---|---|---|---|---|
| Belgique | AGATHA (agatha.arch.be, compte de la personne) : tables décennales par commune (volumes multi-communes), actes, index alphabétiques paroissiaux | registres de population communaux (dès 1846) | registres de milice (tirage au sort à 19-20 ans), par province ; de 1795 à 1814, conscription française | *Livre d'or* et listes de soldats belges morts en 1914-1918 (War Heritage Institute) ; historiques régimentaires |
| Moselle annexée (1871-1918) | Archives de la Moselle (registres allemands) | Archives de la Moselle | matricules français avant 1871 ; armée allemande ensuite (Verlustlisten 1914-1918, des.genealogy.net) | Volksbund (sépultures allemandes) |
| Royaume-Uni | GRO (index gratuits), FreeBMD, paroisses (souvent payant) | recensements 1841-1921 (payants, index FreeCEN) | The National Archives : Medal Index Cards WO 372 (index gratuit), dossiers WO 363/364 | CWGC (gratuit), *Lives of the First World War* (IWM) |
| Algérie, Maroc (Français) | ANOM, état civil d'Algérie (gratuit) | — | matricules du département d'origine en France | Mémoire des hommes |

**Fiche détaillée par pays** (Algérie, Maroc, Tunisie, Sénégal, Royaume-Uni,
Irlande, Allemagne, Autriche, Suisse, Pays-Bas, Pologne, Espagne, Portugal, Italie,
Grèce, Finlande, Norvège) : `pays-etrangers.md`, à lire avant d'aborder un ancêtre
né hors de France.

Ce tableau se complète quand une nouvelle lignée passe une frontière (et la leçon
va dans `lecons.md`). Les modes d'emploi d'AGATHA sont dans
`archives-par-departement.md`.

## 9. Presse ancienne

Les journaux racontent ce que les registres taisent : procès, crimes, faits divers,
accidents, naufrages, incendies, faillites, décorations, élections, nécrologies.
C'est la meilleure source pour les générations dont personne ne se souvient. Dès
qu'un ancêtre a un destin qui sort de l'ordinaire, ou qu'une légende de famille
circule, chercher son nom :

- **Gallica** (BnF) : presse nationale et régionale, revues, *Gazette des tribunaux*
  (procès), *Journal officiel* (décorations, naturalisations) ; recherche plein
  texte, gratuit ;
- la presse locale numérisée par les archives départementales et les bibliothèques
  municipales, souvent plus détaillée pour un fait local ;
- à l'étranger : Europeana Newspapers, BelgicaPress (Belgique), Delpher (Pays-Bas),
  e-newspaperarchives.ch (Suisse), Chronicling America (États-Unis) ;
- RetroNews (BnF) est payant au-delà de la consultation simple : le dire à la
  personne, ne pas s'abonner.

Comment :
- la recherche porte sur un texte lu par une machine : essayer plusieurs graphies,
  le nom avec la commune, le nom avec le métier ;
- un homonyme est vite pris pour l'ancêtre : vérifier lieu, date, âge, métier et
  conjoint avant de rattacher l'article ;
- un article dit ce qui a été écrit, pas ce qui est prouvé (rumeurs, erreurs,
  sensationnel). Le citer comme source (journal, date, page, lien), puis chercher
  l'acte, et pour un procès le dossier aux archives départementales (cour d'assises,
  tribunal correctionnel, série U) ;
- une découverte dure (crime, condamnation, internement, abandon) : la dire d'abord
  à la personne, qui décide si et comment elle va sur le site que la famille lit.
