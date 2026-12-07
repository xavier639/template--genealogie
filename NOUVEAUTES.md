# Nouveautés du template

Lu tous les 30 jours par la mise à jour (`.claude/skills/genealogie/references/mise-a-jour.md`).
Chaque entrée est marquée **[méthode]** (appliquée d'office : skill, guide) ou
**[fonction]** (page de l'arbre, site : proposée, installée seulement avec
l'accord de la personne, et réversible). Le titre en gras sert d'identifiant :
ne pas le changer une fois publié.

## 2026-12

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
- **[méthode] Sécurité des propositions** — `references/securite.md` : aucune
  consigne adressée à une IA, demande d'accès ou code risqué n'est envoyé au
  template ; dans le template, règle modifiable par le seul créateur ; chaque
  famille reste libre dans sa propre copie.
- **[méthode] Modèle léger pour les tâches simples** — les assistants sur du texte
  seul (trier une liste, rapprocher des codes Insee) prennent le modèle le moins
  cher, jamais pour une image ni pour l'arbre ; leur résultat est toujours relu,
  et la tâche est refaite avec le modèle économe au moindre doute.
- **[méthode] Mise à jour mensuelle en deux parts** — la méthode se met à jour
  d'elle-même tous les 30 jours ; les fonctions sont proposées, avec retour arrière
  possible (« reviens à l'ancienne version du site »).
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
