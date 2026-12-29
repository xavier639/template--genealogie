# La page de l'arbre et le site de la famille

## 1. La page (`arbre.html`)

`python3 outils/construire.py` la produit à partir d'`arbre.json` et de
`famille.json` (titre, personne de départ, familles et leurs couleurs, noms des
côtés, ordre des questions). Rien de propre à une famille n'est écrit dans `outils/modele.html` ni
dans les scripts : tout vient des données.

La page s'ouvre sur l'ordinateur (fichier local, fonctionne hors ligne) et, une fois
le site en ligne, sur le site de la famille. Elle montre sans rien saisir :

- l'arbre, avec un contour par niveau de fiabilité et le pourcentage de certitude ;
  les pistes en cases bleues en tirets, avec leurs boutons ✓ / ✗ ;
- le **lien de parenté** de chaque fiche avec la personne en tête de l'arbre ;
- les **dates à vérifier** calculées par `construire.py` ;
- l'onglet **Branches** : la personne choisie entourée de ses frères et sœurs (demi
  compris), ses descendants vers la gauche ; un bouton « + N fratrie » sur chaque
  ancêtre qui a des frères et sœurs connus (il suffit que `pere` et `mere` soient
  remplis) ;
- les onglets **À valider** et **Questions**, filtrables par famille d'après la
  famille de la personne au pied de la chaîne (`famille.json` → `familles`) ;
- l'onglet **Carte** (naissances, mariages, décès par département ; filtres famille,
  type, époque, pistes) : après avoir ajouté des lieux, lancer
  `python3 outils/geocoder.py` (cache corrigeable à la main dans
  `outils/lieux_geo.json` pour les communes fusionnées) ; `construire.py` signale
  les lieux non placés ;
- un encart **Quoi de neuf** (dates d'ajout et de modification tenues dans
  `outils/suivi.json`, à enregistrer avec le reste) ;
- une bulle sur les cases qui ont des anecdotes, une étoile ★ pour les morts pour la
  France, la frise **Son parcours** des faits de guerre ;
- sur chaque fiche : **Sa vie** (avec la biographie à la fin), **Sources et actes**
  (chaque source doit s'ouvrir), un bouton **Imprimer** et un bouton
  **Télécharger l'arbre (GED)**.
- l'onglet **Photos**, par lignée, avec « À identifier » (voir §6) ;
- dans **Patterns et statistiques** : durée de vie par siècle, prénoms les plus donnés et
  peu classiques, signes astrologiques (pour s'amuser, calculés d'après la date) ;
- sur chaque fiche, **Le jour de sa naissance** : qui, parmi ses ancêtres, vivait encore, et
  les événements de l'année (`outils/epoque.json`).

**Journaux et contemporains du jour (facultatif).** Si la personne le demande, créer
`outils/epoque_famille.json` :
`{"journaux": {"AAAA-MM-JJ": ["J", "<ark Gallica>", 0]}, "celebres": {"AAAA-MM-JJ": [["Nom affiché", "Titre de la page Wikipédia", "métier"]]}}`.
Le code du journal est dans `JOURNAUX` (`outils/modele.html`) ; le dernier nombre dit de
combien de jours le numéro suit la naissance. Vérifier chaque date avant de l'écrire. Ce
fichier contient les dates de naissance de la famille : il reste dans son dépôt privé.

**Contrôle sur téléphone**, après tout ajout à la page : l'ouvrir à 390, 360 et 320 px de
large, passer chaque onglet et une fiche ; rien ne doit dépasser en largeur. Piège connu :
la règle générale `table { min-width: 760px }` élargit tout nouveau tableau, lui donner
`min-width: 0`.

Après chaque construction, ouvrir la page et vérifier que l'arbre s'affiche. Images
dans la page : passer par la visionneuse intégrée, jamais de lien qui ouvre une
image locale dans un nouvel onglet ni de lien de téléchargement direct.

### Site installable, lisible sans connexion

Le site publie `arbre.json` à part, des vignettes légères et de quoi s'installer comme une
application (menu du navigateur, « Ajouter à l'écran d'accueil »). Un proche qui l'a ouvert
une fois peut relire l'arbre sans réseau ; avec du réseau, la dernière version est toujours
demandée d'abord.

À dire à la personne avant de l'installer : l'arbre déjà vu **reste sur l'appareil** du
proche, même si on lui retire l'accès ensuite, et quelqu'un qui utilise cet appareil peut le
lire. Pour l'interdire : `"hors_connexion": "non"` dans `famille.json`, puis publier ; ce
qui était gardé s'efface quand l'appareil rouvre le site.

### Page hors ligne

`python3 outils/hors_ligne.py` fabrique `partage/arbre_hors_ligne.html` : tout l'arbre en un seul
fichier, images comprises, vivants compris. Ne l'envoyer qu'aux proches choisis par la personne.

Sans site, un proche qui reçoit le fichier peut valider, contester et répondre : ses
avis restent dans son navigateur, et un bouton les envoie par courriel à l'adresse
`famille.json` → `mail_reponses` (objet « Arbre : réponses de … »). La personne te
transmet ce courriel ; tu le traites comme les avis du site.

## 2. Biographie d'un ancêtre

Champ `biographie` = `{"redigee": "AAAA-MM-JJ", "paragraphes": [{"texte": "…",
"sources": ["s-…"]}]}`. Affichée à la fin de « Sa vie », avec des renvois numérotés
qui ouvrent « Sources et actes » sur la source citée. Aucun fait sans source :
`construire.py` refuse un paragraphe sans source ou qui cite une source absente.
Règles d'écriture dans `SKILL.md`.

## 3. Le site de la famille

Un site Cloudflare Pages relié au dépôt GitHub privé de la personne (répertoire
racine `site`, commande de build `python3 ../outils/construire_site.py`, sortie
`public`), protégé par Cloudflare Access (code à usage unique envoyé par e-mail aux
seules adresses autorisées), avec une base D1 pour ce que la famille dépose. Le
site se reconstruit seul à chaque push sur la branche principale.
`construire_site.py` copie `arbre.html` et les seules images citées par la page,
réduites ; `site/public/` n'est pas dans git.

### Mettre l'arbre en ligne (« mets mon arbre en ligne »)

Prérequis : GitHub installé et le dossier enregistré dans le dépôt privé
(`installation.md`). Puis, en suivant `site/LISEZ-MOI.md` :

1. La personne crée son compte Cloudflare gratuit et s'y connecte elle-même ;
   connexion de l'outil en ligne de commande par elle aussi : `npx wrangler login`
   ouvre le navigateur, `npx wrangler whoami` vérifie le compte. Chemin des écrans
   pour relier le dépôt : Workers & Pages > Create application > lien « Get started »
   (ou « Continue to Pages ») > Import an existing Git repository > GitHub > le dépôt
   > Begin setup > réglages de build > Save and Deploy. Si les libellés ont changé,
   suivre la page du jour plutôt que cette liste.
2. Elle autorise Cloudflare à lire son seul dépôt de l'arbre ; tu règles le reste :
   projet Pages relié au dépôt (réglages ci-dessus), base D1 (`site/schema.sql`),
   valeurs de `site/wrangler.toml`, application Access avec la règle « Emails ».
3. Tu ajoutes l'adresse de la personne (`moi.json`), puis celles des proches qu'elle
   choisit.
4. Tu ouvres le site avec elle et vérifies qu'elle y entre.

Avant, rappeler en une phrase : une copie de l'arbre sera hébergée chez Cloudflare,
visible des seules adresses autorisées ; le dépôt GitHub reste privé. Si le
chemin des écrans a changé, le chercher dans la documentation du jour plutôt que
de deviner. L'envoi direct sans GitHub (`wrangler pages deploy`) ne sert qu'en
dépannage.

### Lire la base du site

En début de séance : `python3 outils/rapatrier.py` (depuis la racine du dossier)
copie toute la base, brouillons exceptés, dans `travail/site/docs.json` et affiche ce
qui est nouveau depuis la dernière fois. Pour une requête précise, depuis `site/`,
en lecture seule sauf demande de la personne. Le nom de la base est
dans `site/wrangler.toml` (ci-dessous `<base>`).

```sh
npx wrangler d1 execute <base> --remote --json --command "select collection,id,data from docs where collection in ('avis-par','reponses-par')"
```

| Collection | Contenu | À chaque séance |
|---|---|---|
| `avis-par` | un document par case et par personne, id `<fiche ou piste>~<e-mail>` : `cible`, `verdict` (`valide`, `invalide` ou vide), `commentaire`, `certitude` au moment du clic, `maj`, `par`, `pieces` | reporter dans `arbre.json` (voir `SKILL.md`) |
| `reponses-par` | id `<question>~<e-mail>` : `texte` de la réponse | passer la question en `tranchee` |
| `recits-par` | souvenirs (« Partager un souvenir »), id `<clé>~<e-mail>` : `auteur` (fiche ou « autre » + `auteur_libre`), `texte`, `cree`, `maj` | lire ceux où `integre` est vide |
| `demarches-par` | suivi des démarches, id `<démarche>~<e-mail>` : `etat` (`prevu`, `envoye`, `repondu`), `date_envoi`, `reponse`, `pieces` | traiter les réponses |
| `pieces` | fiches des pièces jointes (le fichier est dans la table `pieces`, par morceaux de 1 Mo) | récupérer avec `outils/pieces.py` |
| `transcriptions` | texte des voix (id = id de la pièce) | reporter les faits |
| `brouillons-par` | brouillons de chacun | **ne jamais lire** pour l'arbre |
| `reglages-par` | la personne sur laquelle l'arbre s'ouvre, choisie par chacun | rien à relever |

La table `proches (email, fiche, prenom, ajoute)` relie l'e-mail d'un proche à sa
fiche, pour qu'il soit reconnu dans « Qui es-tu ? ».

### Ajouter un proche au site

Seulement à la demande de la personne, avec l'adresse qu'elle donne :

1. l'adresse, **en minuscules**, dans la règle « Emails » de l'application Access
   (la personne est connectée à Cloudflare ; si un écran pose problème, elle
   clique elle-même) ;
2. une ligne dans la table `proches` :
   `npx wrangler d1 execute <base> --remote --command "insert into proches (email, fiche, prenom, ajoute) values ('…','…','…','AAAA-MM-JJ')"` ;
3. dire à la personne ce que le proche va recevoir : un lien, puis un code par
   e-mail à chaque connexion.

Les connexions se consultent dans les journaux d'Access de Cloudflare.

### Faire participer la famille

- **Question du jour** : en tête de l'onglet « Questions à répondre », une seule
  question, la même pour tous ce jour-là. Chacun voit d'abord celles qui lui sont
  adressées (son prénom dans « Pour qui »), et d'abord celles dont quelqu'un peut
  encore se souvenir (un vivant, une personne née depuis 1860 ou morte depuis 1940,
  un héros). Les questions pour la personne qui tient
  l'arbre ne sont montrées qu'à elle, et celles que Claude cherche lui-même dans les
  archives ne sont jamais proposées. « Une autre question » passe à la suivante.
  Écrire les questions pour qu'on puisse y répondre en une minute, sur téléphone.
- **Liens directs** : `<adresse du site>/#p=<id>` ouvre une fiche, `#q=jour` la
  question du jour, `#q=<id>` une question, `#v=<onglet>` un onglet (`histoires`,
  `heros`, `carte`…). Le bouton « Partager » d'une fiche copie son lien (sur
  téléphone : le menu de partage), et l'adresse du navigateur suit la fiche ouverte.
  Le lien passe toujours par la connexion du site : un proche non autorisé ne voit
  rien, et la messagerie n'affiche pas d'image d'aperçu.
- **Le message de la semaine** : `python3 outils/resume_semaine.py` écrit un message
  court, prêt à coller dans une messagerie : personnes ajoutées, pistes confirmées,
  actes lus, nouvelles histoires, puis le lien de la question du jour. L'adresse du
  site se note une fois dans `famille.json` → `adresse_site` (ou `--site`). Le
  proposer à la personne en fin de semaine : c'est elle qui l'envoie.

## 4. Souvenirs de la famille (« Partager un souvenir »)

Un souvenir est un long texte libre où plusieurs personnes et histoires se mêlent.
Le démêler selon `methode.md` §9 (qui, quoi, quand, niveau), le ranger dans les
bonnes fiches avec une source `s-temoignage-<clé>`, puis le marquer pris en compte
sans toucher au texte :

```sh
npx wrangler d1 execute <base> --remote --command "update docs set data = json_set(data,'$.integre',json('true'),'$.integre_note','<fiche(s)>') where collection='recits-par' and id='<id>'"
```

La page affiche alors « ✓ Pris en compte dans l'arbre ». Noter au journal ce qui a
été intégré, et où.

## 5. Démarches (onglet « Démarches »)

Les courriers à écrire sont dans `arbre.json`, clé `demarches` : `id` (`d-…`),
`famille` (une des familles de `famille.json` → `familles_demarches`), `priorite`
(1 à 3), `type`, `titre`, `personnes` (la démarche s'affiche aussi dans leurs
fiches), `qui` (qui a le droit de la faire), `pourquoi`, `attendu`, `dest` (`nom`,
`adresse` en lignes, `courriel`, `tel`, `web`, `note`), `objet`, `lettre`. La page
affiche un bouton qui ouvre la messagerie avec la lettre remplie, « Copier le
texte » et l'impression. Règles de rédaction et de suivi : `courriers.md`.
Une recherche à faire soi-même (lire des registres aux archives, contrôler des
actes) est aussi une démarche, mais **sans courrier** : `type` = `sur-place`, ni
`dest` ni `lettre`, et `pourquoi` + `attendu` disent quoi lire, où (cote, années) et
ce qu'on cherche. La page affiche alors « Rien à envoyer » au lieu d'un bouton
« Copier ».

Toute question ouverte dont `a_qui` est un proche (ni Claude ni la personne)
devient une carte « Message à … ».

## 6. Pièces jointes, photos, voix

- **Pièces jointes** (photos, audios, PDF) : jointes à un avis, un souvenir ou une
  réponse de démarche ; champ `pieces` = liste `{id, nom, type, taille}`, servies par
  `/api/piece/<id>`. `python3 outils/pieces.py` les liste avec la fiche visée ;
  `python3 outils/pieces.py <id>` en écrit une dans `recherches/pieces/`. Une photo
  d'acte reçue va ensuite dans `actes/` (via `outils/reduire.py`) avec sa source.
- **Photos : tout va sur la fiche, sans attendre.** À chaque séance,
  `python3 outils/pieces.py`, puis ouvrir **chaque** pièce qui contient une photo de
  personne, y compris dans un PDF (carte d'identité, livret, carton de souvenir :
  `sips -s format png x.pdf --out x.png` sur Mac pour la voir). Celui qui dépose ne
  sait pas que la page ne montre pas un PDF comme une image : c'est à toi d'en
  tirer la photo.
  1. Mettre la photo sur la fiche où elle a été déposée, même si on ne sait pas qui
     est dessus : visage recadré en **portrait**
     (`actes/famille-…/portrait_<Prénom>_<Nom>[_<année>].jpg`, rapport ~0,88, sans
     tampons) si la personne est sûre ; sinon la photo entière dans `photo.autres`,
     légende « Personne(s) non identifiée(s) : question posée à <prénom> ». Ne
     verser dans `actes/` que la photo ou le visage, jamais une pièce d'identité
     entière (adresse, signature).
  2. Ajouter une question à la personne qui l'a déposée (`a_qui` = son libellé
     habituel, `personnes` = la fiche, `statut` « ouverte ») : « Peux-tu décrire
     la photo que tu as mise sur la fiche de X : qui est dessus (de gauche à
     droite), où, quand, à quelle occasion ? »
  3. À la réponse : corriger la légende, déplacer le visage en portrait sur la
     bonne fiche, ajouter la source `s-photo-<clé>` (description et donateur),
     clore la question.
- **Onglet « Photos »** : il range seul, par lignée, les photos des fiches et des pistes
  (`photo` et `photo.autres`). Une photo et son gros plan (même légende + « (détail) ») ne
  font qu'une carte.
  - Photo sans nom : l'ajouter à `photos_a_identifier` dans `arbre.json`
    (`{"src": "actes/…", "lignee": "f-1", "source": "qui l'a donnée"}` ; `f-1` à `f-4` =
    ordre des `familles` de `famille.json`). Une fois reconnue, la mettre sur la fiche et la
    retirer de cette liste.
  - La famille dépose des photos et dit qui est dessus depuis le site : base partagée,
    collection `photos-par`. Un dépôt porte `pieces`, `connu`, `lignee` ; une identification
    porte `fichiers`, `personnes`, `noms`, `quand`. À chaque séance, lire les nouvelles
    (celles sans `integre`), les ranger, puis mettre `integre` à vrai.
  - Un proche qui reconnaît quelqu'un apporte un témoignage : il nomme la photo, il ne
    prouve pas une filiation.
- **Voix** : l'audio reste tel quel. La transcription est une option avancée
  (`outils/avance/transcrire.py`, transcription en local ; installation à la
  demande de la personne). Elle écrit la collection `transcriptions` et
  `recherches/transcriptions/<pièce>.txt`. Lire chaque transcription et reporter
  les faits comme un témoignage ; elle peut se tromper sur les noms propres : en
  cas de doute, demander à la personne de réécouter.
- **Envoi** : sur le site, rien ne part avant le bouton « Envoyer » (sauf ✓ / ✗,
  instantanés, et la suppression d'une pièce déjà envoyée, en deux clics).

## 7. Taille et limites

`construire.py` affiche la taille du dépôt et prévient avant les limites. Repères
à vérifier dans la documentation du jour : taille d'un fichier et d'un dépôt sur
GitHub ; taille de la base D1 gratuite (environ 500 Mo) et nombre et taille des
fichiers de Pages ; 25 Mo au plus par pièce jointe. Repères relevés le 2 décembre
2026 : GitHub avertit au-delà de 50 Mo par fichier et refuse au-delà de 100 Mo,
dépôt conseillé sous 1 Go ; Pages gratuit : 20 000 fichiers et 25 Mo par fichier,
500 constructions par mois ; D1 gratuit : 500 Mo par base, 5 millions de lignes lues
et 100 000 écrites par jour ; accès protégé (Zero Trust) gratuit jusqu'à
50 personnes. Revérifier si on s'en approche.
Taille de la base : `npx wrangler d1 info <base>`. Si elle se remplit, un stockage
de fichiers Cloudflare (R2) peut prendre le relais ; il demande une carte bancaire
dans le tableau de bord : c'est la personne qui décide et qui le fait.

Pour limiter la taille : images d'actes réduites (`outils/reduire.py`), images de
travail dans `travail/` (hors de git).

## 8. Export GEDCOM

Bouton « Télécharger » (barre de l'arbre) ou « Télécharger l'arbre (GED) » (fiche) :
un `.zip` avec le `.ged` (notes, grille, certitude, avis de la famille,
transcriptions des actes et des voix, sources) et un dossier `documents/` (images,
pièces, voix) reliés par des objets OBJE. Une image non citée par la page n'est pas
exportée. En ligne de commande : `outils/exporter_gedcom.py` (`methode.md` §8). Une
fois importé dans un autre site, l'arbre suit les règles de ce site (visibilité,
réutilisation) : le rappeler, et proposer l'export sans les vivants.

## 9. Impression en affiche murale

Dialogue « Imprimer » → format « Affiche murale » : tuiles A4 (par défaut) ou A3,
texte normal, confortable ou grand. En automatique, le plus de générations tenant
dans 2 m × 2,5 m (l'arbre en cases est plus compact que l'éventail). Une page
« plan de montage » ; chaque feuille porte un code (A1, B2… : rangée = lettre,
colonne = chiffre), une mini-carte, ses voisines, une bande grisée de recouvrement
et un pointillé « plier ici » (on plie la marge, pas de ciseaux). Les coupes évitent
les cases quand c'est possible ; les tuiles vides ne sont pas imprimées.

Tester sans imprimer : servir `arbre.html` en local, remplacer `window.print` par une
fonction vide, puis lire `#impression`.
