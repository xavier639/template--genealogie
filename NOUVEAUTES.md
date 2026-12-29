# Nouveautés du template

Lu tous les 30 jours par la mise à jour (`.claude/skills/genealogie/references/mise-a-jour.md`).
Chaque entrée est marquée **[méthode]** (appliquée d'office : skill, guide) ou
**[fonction]** (page de l'arbre, site : proposée, installée seulement avec
l'accord de la personne, et réversible). Le titre en gras sert d'identifiant :
ne pas le changer une fois publié.

## 2026-12

- **[fonction] Chacun arrive sur son arbre (29/12)** — sur le site privé, la page s'ouvre sur
  l'arbre de la personne connectée, avec un bouton « Arbre de » pour elle et pour chacun de ses
  enfants, à côté des personnes choisies pour tous. Il faut que son adresse soit reliée à sa
  fiche (`site/LISEZ-MOI.md`). Pour que tout le monde arrive sur la même personne : `"ouverture":
  "depart"` dans `famille.json`. Un bouton « ☆ Ouvrir toujours sur… » laisse
  chacun choisir sa vue d'arrivée ; le choix est retenu. Reprendre `outils/modele.html`,
  `outils/rapatrier.py` et `site/functions/api/[[route]].js`, reconstruire la page, publier.
- **[fonction] Images protégées, outils sous Windows (25/12)** — `outils/reduire.py` ne remplace
  plus une image qui porte déjà le même nom (`acte.png` et `acte.jpg` dans le même dossier) : il
  le signale et n'y touche pas. Les outils lisent et affichent les accents sous Windows.
  `verifier_seance.py` ne s'arrête plus quand la page n'est pas encore construite et ne signale
  plus GitHub à ceux qui ne l'utilisent pas. Nouveau contrôle : `python3 outils/tests_outils.py`.
  Reprendre tout le dossier `outils/`. Pour revenir en arrière : reprendre ces fichiers dans
  l'historique.
- **[fonction] Site beaucoup plus rapide, saisies conservées (25/12)** — sur un grand arbre, la
  page pouvait se figer à l'ouverture, surtout sur téléphone. Les liens de parenté sont calculés
  une seule fois, et « À valider » s'affiche par paquets de 40 (**Voir la suite**). Une réponse,
  un suivi de démarche ou un souvenir en cours n'est plus perdu quand la page se met à jour ou que
  le réseau coupe. **Enchaîner** ne saute plus de fiche et ses raccourcis n'agissent que sur la
  fiche affichée. Si le site ne répond pas, la page le dit et réessaie. Export GEDCOM et
  complément d'impression corrigés. Côté outils : `arbre.json` reste intact si un script est coupé
  (`outils/ecrire.py`), `assembler.py` ne remplace jamais une image, une archive du journal
  modifiée est signalée, une boucle de parenté est refusée. Reprendre ensemble `outils/` et
  `site/functions/`, puis reconstruire et publier. Pour revenir en arrière : reprendre ces
  fichiers dans l'historique.
- **[fonction] Correctifs de sécurité et photos conservées (25/12)** — mise à jour conseillée
  à tous ceux qui ont mis leur arbre en ligne. Compléter un commentaire déjà envoyé ne détache
  plus ses photos ; le site vérifie mieux ce que chaque proche envoie, et les fichiers déposés
  sont toujours rangés dans le dossier prévu. `outils/promouvoir.py` refuse deux sources qui
  montrent la même image, un parent déjà en place ou un conflit noté sur la piste. Une
  démarche « pas avant » une date redevient à relancer une fois la date passée. À reprendre
  ensemble : `outils/` et `site/functions/`, puis reconstruire et publier. Contrôle :
  `node outils/tests_site.mjs`. Pour revenir en arrière : reprendre ces fichiers dans
  l'historique.
- **[méthode] Trouver le second acte d'un parent d'avant 1792 (25/12)** — un ordre de
  recherche (baptême de l'ancêtre, sépulture du parent veuf, baptême du premier enfant),
  les pièges des noms en marge, et une fiche pour les archives de l'Yonne.
- **[fonction] Reprendre une séance plus vite (24/12)** — `ETAT.md`, refait à chaque
  construction, résume les derniers travaux, les décisions et demandes en attente ; les mois
  passés du journal se rangent dans `journal/`, copiés sans changement ;
  `outils/extraire.py` lit une seule fiche ou une lignée. Claude relit moins de texte et
  garde plus de place pour les recherches. Pour revenir en arrière : reprendre les fichiers
  d'`outils/` dans l'historique (le journal rangé reste lisible tel quel).
- **[fonction] Trouver quoi raconter, et lire un registre plus vite (24/12)** —
  `outils/histoires_potentiel.py` liste les faits déjà lus mais pas racontés et les ancêtres
  à chercher dans les recensements, matricules ou successions ; `outils/auditer_lieux.py`
  signale une commune écrite de plusieurs façons, sans rien changer ; `marges.py` et
  `moities.py` (`outils/archives/`) découpent les vues d'un registre pour repérer un nom.
- **[fonction] Site plus rapide, installable et lisible sans connexion (24/12)** — le site
  charge l'arbre à part et des vignettes plus légères ; il s'ajoute à l'écran d'accueil du
  téléphone comme une application et se relit sans réseau. À savoir avant d'accepter :
  l'arbre déjà vu reste sur l'appareil de chaque proche, même si son accès est retiré plus
  tard. Pour garder la vitesse sans cela : `"hors_connexion": "non"` dans `famille.json`.
  Rien à changer dans Cloudflare. Pour revenir en arrière : reprendre l'ancien
  `outils/construire_site.py` dans l'historique.
- **[fonction] Preuves vérifiées par les outils (24/12)** — une piste ne devient plus une
  personne prouvée si deux actes différents n'ont pas chacun leur image dans `actes/` :
  `outils/promouvoir.py` refuse et dit ce qui manque. À chaque construction, un résumé signale
  ce qui est à relire (fiche prouvée sans image, conjoint noté d'un seul côté, image que rien
  ne cite) sans rien modifier ; liste complète avec `python3 outils/controles.py`. Les fiches
  déjà dans l'arbre ne changent pas. Les demandes d'actes datées `2026-12-24` comptent enfin
  pour les relances, et `python3 outils/demarches.py --relances` prépare la liste, sans rien
  envoyer. Pour revenir en arrière : reprendre ces fichiers d'`outils/` dans l'historique.
- **[méthode] Copie de registre = acte** — la copie d'un registre original mise en ligne par
  des archives compte comme un acte ; un carnet de famille, un index ou un arbre en ligne, non.
- **[fonction] Mémoire des impressions (24/12)** — après chaque tirage, la page demande s'il
  est bien sorti et pour qui, puis garde un bordereau : la date, les personnes du dessin, les
  fiches imprimées et leurs actes. La fois suivante, la fenêtre d'impression rappelle ce qui a
  déjà été remis et propose **N'imprimer que le complément** : les fiches modifiées (elles
  remplacent les anciennes), les ancêtres trouvés depuis, et seulement les images d'actes pas
  encore imprimées. **Noter sans imprimer** enregistre un tirage déjà fait ; **Oublier** en
  retire un. Sur le site en ligne, mettre aussi à jour `site/` (nouvelle collection
  `impressions-par`) ; sans site, la mémoire reste dans le navigateur. Pour revenir en
  arrière : reprendre l'ancien `outils/modele.html` dans l'historique.
- **[fonction] Sortir facilement d'une fiche sur téléphone (24/12)** — sur iPhone, le bouton
  « Fermer » de la fiche passait sous la barre du navigateur. La fiche suit maintenant la
  hauteur réellement visible ; une croix ronde reste en bas à droite ; on ferme aussi en
  tirant l'en-tête vers le bas, en touchant le fond, ou avec le « retour » du navigateur.
  Les fenêtres (impression, photos, mentions) ont une croix en haut et se ferment d'un
  clic à côté. Pour revenir en arrière : reprendre l'ancien `outils/modele.html` dans
  l'historique.
- **[fonction] Éventail lisible jusqu'à la dernière génération (23/12)** — chaque branche
  prend la largeur que demandent ses ancêtres connus, au lieu de parts toutes égales : les
  noms se lisent même après la 11e génération. Bouton **Parts : Ajustées / Égales** au-dessus
  de l'éventail (« Égales » montre mieux ce qui manque). Même principe à l'impression à partir
  de 6 générations, avec une case pour l'enlever dans « Plus de réglages » : l'affiche est
  beaucoup plus petite. Pour revenir en arrière : reprendre l'ancien `outils/modele.html`
  dans l'historique.
- **[fonction] Page de l'arbre à jour (23/12)** — reprise de l'atelier d'origine :
  onglet **Photos** par lignée, où la famille dépose des photos et dit qui est dessus
  (« À identifier ») ; statistiques plus riches (durée de vie par siècle, plus longues
  vies avec les vivants, prénoms les plus donnés et leur sens, prénoms peu classiques,
  signes astrologiques) ; sur chaque fiche, **Le jour de sa naissance** : les ancêtres
  encore en vie ce jour-là et les événements de l'année ; page qui ne déborde plus sur
  téléphone. Pour l'onglet Photos en ligne, mettre aussi à jour le dossier `site/`. Pour
  revenir en arrière : reprendre l'ancien `outils/modele.html` dans l'historique.
- **[méthode] Croisements entre familles : possibles ou prouvés seulement** — « Quand nos
  familles se croisent » ne raconte plus deux vies parallèles : il faut le même endroit au
  même moment, ou un acte commun. Le titre dit ce qui est prouvé et ce qui est possible.
- **[méthode] Pas d'acte, pas de clic** — Claude ne confirme ni ne rejette une
  correspondance sans pouvoir nommer l'acte lu ; sinon elle reste en attente.
- **[méthode] Leçons de décembre** — comparer les signatures avant de relier deux branches
  du même nom ; chercher dans un index sans l'article et sous l'autre époux ; lire les
  tables de tout le canton quand la commune du mariage est inconnue ; calculer le sosa
  avant d'ouvrir une lignée ; un registre détruit devient une anecdote ; journal de marche
  de la compagnie ou de la batterie ; dossiers de naturalisation ; accès aux archives de la
  Somme et de Metz.
- **[méthode] Mariages de 1793 qui citent l'acte de naissance** — Claude lit en
  entier la ligne « vu l'acte de naissance de … » d'un mariage révolutionnaire
  avant de chercher le baptême : elle donne le jour, la paroisse et la graphie du
  nom de la mère (`lire-un-acte.md` §2).
- **[méthode] Promotion des frères, sœurs et enfants** — `outils/promouvoir.py`
  ne savait rendre « prouvée » qu'une piste père ou mère. Il accepte maintenant
  un frère ou une sœur (rattaché aux mêmes parents que la personne de référence,
  qui doivent déjà être des fiches) et un enfant. Toujours avec deux actes lus
  qui énoncent le lien.

- **[méthode] Visionneuse d'archives : images d'un seul registre** — `outils/archives/visualiseur.py`
  ne garde plus que les images de l'ark demandé. L'API de certaines visionneuses
  (archives de l'Eure) renvoie aussi des images du registre voisin, et la liste
  pouvait mélanger deux registres : la vue 340 tombait en 1717 dans un registre
  annoncé 1738-1763. Rien à faire : les listes déjà enregistrées (`liste.json`)
  peuvent être supprimées pour être refaites.
- **[méthode] Rejeter une correspondance : lire la page, pas la liste** — le résumé de la liste peut
  montrer l'âge d'un autre témoin ; on ouvre la page avant de rejeter, et « Annuler le rejet »
  répare une erreur. Avec trois autres leçons : séries contrôlées page par page, homonyme
  tranché par un acte de la même année, piste débloquée par sa naissance.

- **[méthode] Un autre agent en parallèle** — Claude demande une fois si un autre
  agent (autre fenêtre Claude, Codex, Cursor, agent en ligne) travaille sur le même
  arbre en même temps, et note la réponse dans `moi.json` (`agents_paralleles`).
  Si oui, chacun prend son périmètre (une lignée, une plage de sosa, un service
  d'archives) avec `outils/presence.py` et le rend à la fin : deux agents ne font
  plus le même travail. Si non, rien ne change.
- **[méthode] Sources qui racontent une vie** — `references/sources-histoires.md` :
  recensements, fiches matricules, successions et notaires, presse ancienne,
  annuaires et listes électorales, lus en complément de l'état civil pour le
  foyer, le métier, le départ ou la guerre. Ils ne prouvent pas un lien et ne
  changent ni la fiabilité ni la certitude d'une fiche ; l'archive et le récit
  familial restent séparés.
- **[fonction] Page de l'arbre à jour (19/12)** — reprise de l'atelier d'origine :
  page plus lisible (texte en 16 px, rien sous 12 px, contrastes RGAA 3.2 et
  3.3, petits boutons d'au moins 24 px, `lang="fr"`) ; un seul affichage pour
  tous (plus d'interrupteur Famille / Chercheur ni de cercles) ; frères et sœurs
  en pistes comptés à part ; en-tête court sur téléphone et tablette ; « Toutes »
  les générations sans plafond. La page peut aussi charger `arbre.json` à part
  quand le site le publie séparément. Pour revenir en arrière : reprendre
  l'ancien `outils/modele.html` dans l'historique.

- **[méthode] Un mois avant de relancer une mairie** — Claude attend au moins
  un mois après l'envoi avant de proposer une relance, surtout pour une première
  demande : les mairies et les archives répondent quand elles peuvent. Tant que
  le registre n'est pas mis à jour (entrée suivante), Claude applique le mois
  même si `demarches.py` affiche « à relancer » plus tôt.
- **[fonction] Registre des demandes : relance à 30 jours** — `outils/demarches.py`
  ne signale une relance qu'après 30 jours (`RELANCE_JOURS`, 21 auparavant), en
  accord avec la règle du mois. Une ligne change ; pour revenir en arrière,
  remettre 21.
- **[méthode] Liste « À trancher »** — `A-TRANCHER.md`, à la racine, rassemble
  tout ce qui attend une décision : une partie écrite à la main (décisions en
  attente, branches en pause), puis, refaites à chaque `construire.py`, les
  correspondances MyHeritage classées DOUTE, les questions ouvertes de l'arbre
  par destinataire et les pistes notées. Claude y ajoute toute décision qu'il
  ne peut pas prendre seul, pour ne rien oublier d'une séance à l'autre.
- **[méthode] Contrôle de séance** — `python3 outils/verifier_seance.py` au début
  et à la fin de chaque séance : relève de la boîte (si branchée), registre des
  demandes, reports dans l'arbre, page reconstruite, Git. Claude ne fait pas son
  compte rendu tant qu'il ne répond pas « OK ».
- **[méthode] Droits sur les contributions** — à ta première proposition
  d'amélioration, Claude te demande une seule fois si tu acceptes que les droits
  sur tes contributions validées reviennent au créateur du template, et retient ta
  réponse. Chaque envoi demande toujours ton accord. Fichiers : `CONTRIBUTING.md`,
  `references/retours.md`.
- **[méthode] Registre des demandes d'actes** — chaque demande (mairie, archives)
  porte un état précis dans `arbre.json` (à faire, brouillon, envoyée, acte attendu
  par la poste, action de votre part, close). `python3 outils/demarches.py` liste
  les demandes ouvertes et signale celles à relancer. Claude ne donne plus l'état
  d'une demande de mémoire : il lance le registre et vérifie la boîte.
- **[méthode] Courriel avant courrier, la boîte relevée sans attendre** — une
  demande d'acte passe d'abord par la démarche en ligne ou un courriel ; le courrier
  postal vient seulement sans réponse. Si la boîte est branchée, Claude la relève
  de lui-même une fois par jour, au début de la séance.
- **[méthode] Montrer les recherches difficiles** — à la fin de la démonstration,
  Claude explique qu'il travaille surtout en arrière-plan et qu'on le verra
  chercher quand c'est difficile ou qu'il faut une aide. Ensuite, quand un acte
  ne se trouve pas du premier coup (communes voisines, registres page à page,
  autres sites), il l'annonce et fait au moins une partie de la recherche dans
  la fenêtre visible, au rythme d'un humain, en laissant ouverts les onglets
  parcourus (sept au plus). Une ou deux fois par séance, au hasard, il montre
  aussi le travail en cours, et plus souvent le premier mois (nouveau réglage
  `debut` dans `moi.json`). Le commentaire parle de l'ancêtre, pas de la
  technique. « Montre-moi » repasse en mode visible. Fichiers :
  `.claude/skills/genealogie/SKILL.md`, `references/installation.md`,
  `references/premiere-seance.md`.
- **[fonction] Démarche sans courrier** — une recherche à faire soi-même (registres
  aux archives, contrôle d'actes) n'affiche plus un cadre vide ni un bouton
  « Copier » qui copiait « undefined » : la carte dit « Rien à envoyer ». Le skill
  précise comment écrire ces démarches (`type` = `sur-place`). Signalé par un
  utilisateur. Fichiers : `outils/modele.html`,
  `.claude/skills/genealogie/references/site.md`.
- **[méthode] Par quoi commencer : demander, puis guider ou proposer** — Claude
  demande d'abord ce que la personne veut remonter ou prouver en priorité (lignée
  paternelle, maternelle, cercles, ou une personne ou question précise), puis si elle
  le guide ou s'il propose. S'il propose, il donne trois recherches au plus, classées
  selon les chances d'avoir un résultat dans la séance, chacune avec sa raison. Quand
  un ancêtre bloque, il note la démarche possible et passe à la suite dans la même
  priorité, au lieu de s'entêter sur le côté paternel. Proposé par un utilisateur.
  Fichier : `.claude/skills/genealogie/SKILL.md`.
- **[fonction] Une seule recherche** — le champ « Trouver dans cet arbre » disparaît :
  la recherche du haut (⌘K, par nom, prénom, nom d'épouse ou lieu, pistes comprises)
  ouvre l'arbre sur la personne, éclaire sa lignée depuis la personne au centre et
  affiche le fil « X : ancêtre de …, à n générations ». Corrige aussi un blocage de la
  page : après un long calcul, l'animation du zoom pouvait passer par un zoom négatif
  et figer l'onglet. Fichier : `outils/modele.html`.
- **[fonction] Chemin jusqu'à l'ancêtre cliqué** — un clic sur une case de l'arbre
  affiche au-dessus le même fil que la recherche : « X : ancêtre
  de …, à n générations », avec chaque personne du chemin, cliquable, depuis la
  personne au centre. Pour un frère ou une sœur d'un ancêtre, le fil va jusqu'à cet
  ancêtre. Fichier : `outils/modele.html`.
- **[fonction] Combien de personnes dans l'arbre** — sous le titre, un petit bloc
  toujours visible donne les ancêtres directs de la personne de départ, ses
  descendants s'il y en a, les frères et sœurs (les siens et ceux de chaque
  ancêtre) et les liens indirects (conjoints, alliances, cousins), avec le total de
  la lignée avec frères et sœurs. Une barre montre la part de chacun. Les pistes à
  vérifier ne sont pas comptées. Fichier : `outils/modele.html`.
- **[fonction] Pays d'origine des ancêtres** — l'onglet Patterns et statistiques
  de famille gagne une carte « Pays d'origine » : les ancêtres directs nés hors de
  France, par pays, du plus proche au plus lointain. Elle rappelle que certains
  pays accordent leur nationalité aux descendants. Fichier : `outils/modele.html`.
- **[méthode] Nationalité par un ancêtre** — Claude prévient de lui-même, une fois
  par pays, quand un ancêtre direct né hors de France entre dans l'arbre. Sur
  demande (« regarde si je pourrais demander la nationalité de… »), Claude lit
  les règles officielles à jour du pays, les compare à l'arbre et dit ce qui reste
  à prouver, sans trancher le droit (le consulat ou un avocat confirme). Fichier :
  `.claude/skills/genealogie/references/nationalite.md`.
- **[méthode] Roumanie : Dobrogea** — la fiche Roumanie gagne une partie sur la
  Dobrogea (Constanța, Tulcea), ottomane jusqu'en 1878 : villages aux noms turcs ou
  tatars renommés (surtout en 1964), et les sites qui ont servi à une utilisatrice
  (archives départementales, pages des paroisses de l'archevêché de Tomis, mairies,
  dictionnaires de localités, revues numérisées, presse locale). Fichier :
  `.claude/skills/genealogie/references/pays-etrangers.md`.
- **[fonction] Branches : lignées rangées au plus près** — dans la vue Branches,
  une lignée courte ne réserve plus de place jusqu'aux dernières générations :
  chaque branche se glisse au plus près de sa voisine, sans la chevaucher, et les
  places vides (« Père à trouver ») sont des cases basses. Sur un arbre de
  660 personnes, l'arbre complet perd 21 % de hauteur et chacun se rapproche de
  ses parents. Fichier : `outils/modele.html`.
- **[fonction] Éventail : zoom jusqu'aux générations lointaines** — le zoom de
  l'éventail n'est plus bloqué à 250 % : il va jusqu'à rendre lisible la plus petite
  part (vers 1 000 % avec 11 générations). Les textes des petites parts restent à
  leur taille et deviennent lisibles en zoomant. Fichier : `outils/modele.html`.
- **[fonction] Éventail : couleurs des familles seulement** — le choix « Couleurs :
  Familles / Époque » est retiré : l'éventail garde les couleurs des quatre familles.
  Le panneau « Les générations » garde le nom de l'époque, sans la règle de couleurs.
  Fichier : `outils/modele.html`.
- **[fonction] Éventail : générations en haut et sur les côtés** — les générations
  ne sont numérotées que dans l'écart du bas, entre le côté père et le côté mère :
  les numéros essayés en haut et sur les côtés gênaient la lecture des noms.
  Fichier : `outils/modele.html`.
- **[fonction] Héros : quelle guerre, quand, avec qui** — sous le nom de chaque
  héros (onglet Héros et encart « Ses faits » de la fiche), un bandeau donne le
  conflit, les dates, l'unité, le lieu et, quand c'est vrai, sous les ordres de qui.
  Il vient du champ `contexte` de chaque fait ; à défaut, le conflit est déduit de
  l'année citée. Fichiers : `outils/modele.html`, `SKILL.md`.
- **[méthode] Presse ancienne, et questions à la portée des souvenirs** — pour un
  destin qui sort de l'ordinaire ou une légende de famille, Claude cherche dans la
  presse ancienne (Gallica, presse locale numérisée, presse étrangère), vérifie les
  homonymes, cite l'article puis cherche l'acte ; une découverte dure est dite
  d'abord à la personne. Les questions à la famille portent d'abord sur ce dont on
  peut encore se souvenir (jusqu'aux arrière-arrière-grands-parents de chacun).
  `references/sources.md` §9, `references/methode.md` §9.
- **[fonction] Les onglets longs ne passent plus sous le pied de page** — sur
  ordinateur et tablette, un onglet long (questions, démarches, histoires…) défile
  dans sa zone ; avant, sa fin glissait sous le pied de page. L'arbre et la carte ne
  changent pas. Fichier : `outils/modele.html`.
- **[fonction] Question du jour, liens directs et message de la semaine** — en tête
  de l'onglet « Questions à répondre », une seule question par jour, d'abord celles
  adressées à la personne connectée et celles dont un proche peut encore se
  souvenir, avec « Une autre question » et « Partager ».
  Un lien `#p=<id>` ouvre une fiche, `#q=jour` la question du jour ; la fiche a un
  bouton « Partager ». `outils/resume_semaine.py` prépare le message de la semaine
  pour la famille, avec le lien de la question du jour (adresse du site dans
  `famille.json` → `adresse_site`). Fichiers : `outils/modele.html`,
  `outils/resume_semaine.py`, `famille.json`, `references/site.md`.
- **[méthode] Ce qui est nouveau sur le site, en début de séance** —
  `outils/rapatrier.py` copie la base du site dans `travail/site/docs.json` (jamais
  envoyé sur GitHub) et affiche ce qui a été déposé ou modifié depuis la dernière
  séance, par collection et par auteur. Plus rien ne passe inaperçu. Les brouillons
  ne sont jamais lus. `SKILL.md` (déroulé, étape 2), `references/site.md`.
- **[méthode] Avant d'ouvrir un registre** — avant de lire un registre page par
  page, Claude relit la fiche de l'énigme (`recherches/enigmes/`), vérifie que le
  registre n'a pas déjà été lu (`outils/explorees.py deja`), cherche d'abord dans
  les relevés des autres (Geneanet, FamilySearch, cercle du département, Bigenet,
  GeneaBank, tables), puis choisit la commune suivante parmi les voisines pas encore
  lues (`explorees.py autour`). Chaque registre lu, trouvé ou non, est noté. Les
  pistes se trient avec `outils/trier_pistes.py` : on commence par celles où un
  seul point manque. `SKILL.md`, section « Avant d'ouvrir un registre ».
- **[fonction] Nouveau logo : le sablier d'orbites** — deux orbites croisées
  dessinent un sablier ; les quatre lignées sont aux extrémités, aux couleurs de
  la page, et la personne de départ est le soleil au centre. Remplace l'ancien logo,
  aussi dans l'icône de l'onglet. Rien d'autre ne change.

- **[méthode] Question en fin de séance pour proposer ses améliorations** — dès
  qu'une amélioration de méthode ou de l'interface marche, Claude la note et le
  dit ; en fin de séance, il regarde toujours ce qui a changé dans la copie depuis
  la dernière fois et demande : « Tu as amélioré … : je le propose au créateur du
  template ? » Si la séance s'arrête avant, la question revient au début de la
  suivante. `SKILL.md`, `references/retours.md` §4.
- **[fonction] Nouveau logo, auteur et mentions légales** — la page porte un nouveau
  logo (dôme de planétarium posé sur l'horizon, secteurs de l'éventail, quatre astres
  aux couleurs des lignées) et la même icône d'onglet ; en bas, le logo de
  Design 4 Change, l'auteur et un lien « Mentions légales » ; chaque impression
  porte la mention de l'auteur et de l'éditeur. Fichier : `outils/modele.html`.
- **[fonction] Zoom adapté aux grands arbres** — « Tout voir » montre maintenant
  tout l'arbre, même très grand : la limite basse du zoom (8 %) descend
  d'elle-même jusqu'à ce qu'il tienne à l'écran, sans passer sous 0,5 %. Sous
  10 %, le niveau s'affiche avec une décimale. Fichier : `outils/modele.html`.
- **[méthode] Héros inscrits tout de suite** — un fait de guerre ou de bravoure
  trouvé en séance va aussitôt dans `heros`, page reconstruite ; contrôle de
  l'onglet Héros en fin de séance ; fiche matricule et base des morts pour la
  France cherchées pour les hommes nés entre 1840 et 1930. `SKILL.md`.
- **[méthode] Quand nos familles se croisent** — nouvel outil
  `outils/croisements.py` : il cherche un même acte rattaché à deux côtés, une
  personne nommée dans un acte de l'autre côté (témoin, parrain, déclarant) et
  des communes partagées à la même époque. Claude vérifie chaque indice sur
  l'acte avant de l'écrire dans `croisements`, déjà affiché dans Histoires.
  `SKILL.md`.
- **[fonction] Impression : cahier des ancêtres et choix des fiches** — la fenêtre
  d'impression ajoute à l'éventail (ou à l'arbre) un cahier en A4 : les héros et
  les histoires de famille, puis une fiche par ancêtre avec ses preuves (images
  des actes en option), numérotée comme sa case. On choisit les fiches sur un
  éventail cliquable (la personne seule, elle et tous ses ancêtres, ou la ligne
  qui la relie au centre), par génération ou par groupe (même nom, héros,
  histoires, pistes, prouvés), sans limite de générations : un onglet ▲ au bord
  fait monter l'éventail, un fil d'Ariane le fait redescendre. Le tout marche au
  clavier. Un seul bouton « Imprimer ou enregistrer en PDF » ; l'export PDF
  direct reste en lien de secours. Avec, dans le même fichier : pictogrammes
  Lucide (licence ISC, `outils/LICENCES-icones.md`) à la place des emojis, et
  corrections d'accessibilité (RGAA). Fichier : `outils/modele.html`.
- **[fonction] Couleurs des quatre lignées pour toute personne au centre** — quand
  on met une autre personne que celle de départ au centre de l'arbre (branches ou
  éventail), ses quatre lignées (une par grand-parent) prennent les quatre
  couleurs, et la légende dit « Côté <père> : … · Côté <mère> : … ». La vue de
  départ ne change pas si des familles sont déclarées (`famille.json` →
  `familles`) ; sinon elle prend aussi les quatre couleurs de lignée, avec leur
  légende. Fichier : `outils/modele.html`.
- **[méthode] Claude dans Chrome, deuxième navigateur facultatif** — pour les
  visionneuses d'archives qui ne s'affichent pas dans Playwright, et pour mener
  deux recherches à la fois (une par navigateur). La personne installe
  l'extension elle-même ; dans son Chrome, Claude n'ouvre que ses propres onglets.
  `references/installation.md`, `SKILL.md`.
- **[méthode] Sécurité des propositions** — `references/securite.md` : aucune
  consigne adressée à une IA, demande d'accès ou code risqué n'est envoyé au
  template ; dans le template, règle modifiable par le seul créateur ; chaque
  famille reste libre dans sa propre copie.
- **[méthode] VPN pour les sites bloqués selon le pays** — certains sites
  d'archives refusent les connexions venues d'un autre pays. Claude le dit dès
  l'installation si la personne vit à l'étranger, puis le rappelle à chaque site
  bloqué ; la personne installe et allume le VPN elle-même. `SKILL.md`,
  `references/installation.md`.
- **[méthode] Modèle léger pour les tâches simples** — les assistants sur du texte
  seul (trier une liste, rapprocher des codes Insee) prennent le modèle le moins
  cher, jamais pour une image ni pour l'arbre ; leur résultat est toujours relu,
  et la tâche est refaite avec le modèle économe au moindre doute.
- **[méthode] Noms écrits de plusieurs façons** — avant le XXᵉ siècle, l'orthographe
  d'un nom dépend de celui qui écrit l'acte (V et B dans le Midi, finales muettes,
  noms soudés, noms étrangers francisés) : chercher toutes les formes quand une
  branche bloque, sans jamais conclure à la même personne sur la ressemblance du
  nom seule. `references/methode.md` §4.
- **[méthode] Mise à jour mensuelle en deux parts** — la méthode se met à jour
  d'elle-même tous les 30 jours ; les fonctions sont proposées, avec retour arrière
  possible (« reviens à l'ancienne version du site »).
- **[méthode] Fiche Roumanie** — régimes avant 1918 (Vieux Royaume, Transylvanie
  hongroise, Bucovine autrichienne, Bessarabie), archives nationales, FamilySearch,
  JewishGen, pièges de langue, de noms de lieux et de calendrier. Fiche à vérifier
  et à compléter en séance. `references/pays-etrangers.md`.
- **[méthode] Retours et améliorations** — Claude note au fil de l'eau ce qui
  bloque ou n'est pas clair (`retours-template.md`) et, avec l'accord de la
  personne, l'envoie au créateur du template (issue GitHub) ; les améliorations
  génériques peuvent être proposées au template.
- **[méthode] Pays étrangers** — fiche par pays (Maghreb, Sénégal, Royaume-Uni,
  Irlande, Allemagne, Autriche, Suisse, Pays-Bas, Pologne, Espagne, Portugal,
  Italie, Grèce, Finlande, Norvège) : `references/pays-etrangers.md`.
- **[méthode] Avant 1792** — sources dans l'ordre, notaires et contrôle des actes,
  baptême visé par les âges et la fête du saint, double du greffe, homonymes
  (`methode.md` §11) ; nouveaux repères d'archives (Aisne, Cantal, Haute-Saône,
  Oise, Yvelines, Belgique).
- **[méthode] Photos déposées** — toute photo déposée sur le site (même dans un
  PDF) va sur la fiche sans attendre, avec une question à son auteur.
- **[méthode] Agents de lecture** — un agent qui conclut « rien » doit lister les
  vues vraiment lues ; ~25 vues au plus par agent.
- **[fonction] Patterns et statistiques de famille** — nouvel onglet, le dernier de
  la barre : calculé tout seul, pour toute la famille ou par famille de
  `famille.json`, ce qui se répète (durée de vie par sexe, prénoms transmis ou
  redonnés, remariages, enfants morts jeunes, mères mortes peu après une naissance,
  métiers, dates qui se répondent). Une lecture psychogénéalogique reste repliée et
  toujours présentée comme hypothèse. Fichier : `outils/modele.html`.
- **[fonction] Éventail par époque et faits des héros** — l'éventail peut colorer
  chaque case selon l'époque (règne, régime) et ses générations sont plus lisibles ;
  la fiche d'un héros porte un encart « Ses faits ». Les grands-parents en piste
  prennent eux aussi la couleur de leur lignée. Fichier : `outils/modele.html`.
- **[méthode] Un sondage n'est pas un négatif** — écrire les vues lues et les
  années non lues ; lire les années autour de l'acte cherché (`methode.md` §2).
- **[méthode] Deux séries par paroisse, transcriptions, notoriété** — une lacune de
  l'original n'est pas une lacune du double du greffe ; décès à l'hôpital recopié
  au domicile ; acte de notoriété = naissance introuvable (`methode.md` §4).
- **[méthode] Mariages successifs et âges gonflés** — la sépulture du père dit
  combien de fois il s'est marié ; borner un remariage par les naissances ;
  « originaire de » ouvre la paroisse de baptême ; âge d'un vieillard à vérifier
  par « mineur / majeur » (`methode.md` §5).
- **[méthode] Qui est un héros** — fait de guerre ou acte de bravoure documenté
  seulement ; le reste va dans les anecdotes (`methode.md` §7).
- **[méthode] Lire vite un registre, suite** — recaler les bandes de marges à chaque
  cahier ; registres sans noms en marge lus par un agent ; registres reliés dans le
  désordre ; année d'une table décennale lue en grand (`lire-un-acte.md` §3 et §7).
- **[méthode] Repères d'archives** — cinq départements complétés ou ajoutés dans
  `archives-par-departement.md` (deux séries par paroisse, numéros d'un registre,
  recherche accentuée, grande ville avant 1852).
- **[méthode] Aides au téléchargement sans faux navigateur** — `iiif.py` et
  `visualiseur.py` se présentent sous un nom honnête, jamais sous celui d'un
  navigateur.

- **09/12/2026** : Archives de la Haute-Saône et des Yvelines, deux astuces de lecture (attendre ~3 s avant de lire une image IIIF ; ouvrir un registre des Yvelines directement par sa cote).

- **09/12/2026** : trois leçons de méthode, une marge peut nommer le couple de l'acte voisin (relire acte par acte à la date donnée par une source) ; modifier une fiche par son identifiant exact ; dans un tri, ne comparer que les dates de la personne elle-même.

- 09/12/2026 : nouvelles leçons d archives (accents dans les filtres de commune, registres reliés à rebours, garde-fous des correspondances MyHeritage).
