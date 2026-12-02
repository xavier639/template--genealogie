# Bonnes pratiques des généalogistes professionnels

Ce qui suit vient des standards publiés par les professionnels américains (BCG,
NGS, Elizabeth Shown Mills), qui font référence dans le monde, et des règles
françaises (CNIL, Code du patrimoine). Pour chaque règle : ce qu'elle dit, puis ce
qu'on en fait dans l'arbre. La méthode de travail de Claude est dans le skill
`genealogie` (`.claude/skills/genealogie/`). Les exemples à noms sont inventés.

## 1. Le standard de preuve généalogique (Genealogical Proof Standard)

Publié par le Board for Certification of Genealogists (BCG) en 2000, repris dans
son manuel *Genealogy Standards*. Une conclusion (identité, filiation, événement)
n'est tenue pour prouvée que si elle remplit cinq conditions :

1. **Recherche raisonnablement exhaustive** : avoir consulté toutes les sources
   qui pourraient contenir la réponse, pas seulement la première trouvée.
   *Chez nous* : avant de passer une piste en personne, lister dans le journal
   les sources vues ET celles qui restent (registres, tables, matricules,
   recensements, successions, notaires). Exemple de dossier solide : trois actes
   concordants, et les recherches négatives documentées.
2. **Citation complète et exacte de chaque source** : qui, quoi, quand, où, et
   où on l'a consultée (cote, vue, lien). *Chez nous* : champs `detail`, `url` et
   image dans `actes/` ; toujours la cote du registre quand le site la donne.
3. **Analyse et corrélation** : évaluer chaque source et chaque information,
   puis les confronter. *Chez nous* : identifier par plusieurs critères à la fois ;
   vérifier que les âges concordent d'un acte à l'autre (exemple inventé :
   27 ans en 1884, 28 ans en 1885, donc né vers 1857).
4. **Résolution des contradictions** : quand deux sources divergent, expliquer
   laquelle on retient et pourquoi. *Chez nous* : écrire la contradiction dans
   la fiche plutôt que la gommer (exemple inventé : née le 10 janvier selon son
   acte de naissance, le 6 selon son mariage ; on garde l'acte de naissance,
   témoin direct de l'événement).
5. **Conclusion écrite et argumentée** : un texte qui explique le raisonnement.
   *Chez nous* : le champ `pourquoi` de chaque fiche, qui doit pouvoir être lu
   seul et convaincre un tiers.

Une conclusion peut toujours être revue si une nouvelle source apparaît.

## 2. Évaluer : source, information, preuve (Elizabeth Shown Mills, *Evidence Explained*)

Trois niveaux à ne pas confondre :

- **La source** est l'objet : **originale** (le registre, ou son image
  numérisée) ou **dérivée** (transcription, relevé, index, arbre en ligne,
  table décennale). Une table décennale ou un arbre en ligne est une source
  dérivée : il faut remonter à l'acte.
- **L'information** dépend de celui qui la donne : **primaire** si l'informateur
  a vu l'événement (le père qui déclare une naissance du jour), **secondaire**
  s'il le rapporte (l'âge d'un défunt donné par un voisin), **indéterminée**
  si on ne sait pas. Un même acte mélange les deux : dans un acte de décès, la
  date du décès est primaire, l'âge et les parents du défunt sont secondaires.
- **La preuve** n'existe que par rapport à une question précise : **directe**
  (l'acte répond seul), **indirecte** (plusieurs indices combinés répondent),
  **négative** (une absence là où on attendait une présence, qui est elle-même
  un indice). Ne pas confondre avec un **résultat négatif** (on n'a pas trouvé,
  peut-être parce qu'on a mal cherché).

*Chez nous* :
- dans `pourquoi`, dire de quel type est la preuve (« preuve directe : acte de
  naissance », « preuve indirecte : prénom, lieu, âges ») ;
- âges au décès, dates de naissance données dans un mariage = informations
  secondaires : moins de poids que l'acte de naissance ;
- exemple de preuve négative utile : un enfant absent des naissances d'une
  commune où tous ses frères et sœurs sont nés indique que la famille y est
  arrivée après sa naissance ;
- chaque recherche négative est notée dans le journal avec les graphies
  essayées, pour qu'on sache si c'est une vraie absence ou un trou de recherche.

## 3. Le cercle de l'ancêtre (principe FAN, Elizabeth Shown Mills)

FAN = *Friends, Associates, Neighbors* (amis, associés, voisins), aussi appelé
recherche en grappe. Quand un ancêtre est introuvable, on étudie son entourage :
d'abord la famille et la belle-famille, puis les porteurs du même nom dans le
secteur, puis les témoins, parrains, voisins, associés, et enfin l'entourage de
cet entourage. Les gens se déplaçaient en groupe et se rendaient service : les
témoins d'un mariage mènent souvent au village d'origine.

*Chez nous* : c'est la règle « connaître le village, pas seulement la branche »,
en plus systématique.
- Relever **tous les témoins** de chaque acte (nom, âge, lieu, lien).
- Quand une piste se bloque, chercher les témoins : un oncle témoin d'un mariage,
  un autre oncle témoin d'une naissance, tous deux du même village, désignent le
  lieu où chercher la génération précédente.

## 4. Organisation de la recherche

- **Une question de recherche à la fois**, formulée précisément (« qui sont les
  parents d'Eulalie Vasseur, née vers 1802 ? », exemple inventé) : c'est le rôle
  des `questions` d'`arbre.json`.
- **Journal de recherche** (research log) : sources consultées, dates, résultat
  positif ou négatif, graphies essayées. *Chez nous* : `journal.md`, à tenir
  aussi pour les recherches négatives.
- **Travailler du connu vers l'inconnu**, une génération à la fois, sans sauter.
- **Arbres en ligne et index** : des indices, jamais des preuves. Toujours
  remonter à l'image de l'acte.
- **ADN** : confirme ou infirme une branche, ne remplace pas un acte ; c'est le
  seul moyen de trancher un doute de paternité biologique.

## 5. Déontologie et données personnelles (France)

- **Délais de consultation** (Code du patrimoine) : les actes de naissance et de
  mariage sont librement communicables 75 ans après la clôture du registre ;
  les actes de décès, tout de suite. Avant ces délais, seuls les intéressés et
  leur famille directe peuvent obtenir copie.
- **Publication en ligne** (recommandation de la CNIL sur la réutilisation des
  données personnelles d'archives publiques) : ne pas publier d'informations sur
  des personnes vivantes sans leur accord ; empêcher l'indexation par les
  moteurs de recherche des personnes nées depuis moins de 120 ans ; occulter
  les mentions marginales récentes. Les arbres publics (Geneanet, MyHeritage)
  masquent en général les vivants pour cette raison.
- **Chartes des professionnels** : la profession n'a pas de statut légal en
  France, mais ses chambres et syndicats ont des chartes (Généalogistes de
  France, 2013 révisée en 2022 ; UPro-G) : secret professionnel, protection des
  données, honnêteté sur ce qui est prouvé ou non.

*Chez nous* : la place des vivants dans l'arbre est le choix de la personne qui
le tient, posé à la première séance et noté dans `famille.json` (`vivants`) et
dans `CLAUDE.md`. Le site de la famille n'est visible que des adresses qu'elle
autorise ; il vaut mieux avoir l'accord des proches vivants qui y figurent. Ces
règles servent aussi à savoir ce qu'on peut obtenir (délais de communicabilité,
copies demandées en mairie) et ce qu'on ne trouvera pas en ligne (actes de moins
de 75 ans). Si l'arbre devait un jour être publié hors de la famille, elles
s'appliqueraient pleinement.

## 6. Ce qu'on applique concrètement

1. Dans chaque `pourquoi` : type de preuve (directe, indirecte), sources
   originales ou dérivées, et la contradiction résolue s'il y en a une.
2. Dans chaque transcription : relever tous les témoins avec âge, domicile et
   lien (pour le principe FAN).
3. Dans le journal : chaque recherche négative avec les graphies essayées et la
   plage d'années.
4. Une piste ne passe en personne qu'après une recherche raisonnablement
   exhaustive, et selon la règle de validation du skill (deux actes originaux lus
   qui énoncent le lien) ou l'accord de la personne.
5. Cote du registre dans `detail` quand le site la donne.

## Sources

- [Genealogical Proof Standard (Wikipédia)](https://en.wikipedia.org/wiki/Genealogical_Proof_Standard)
- [The Genealogical Proof Standard, chapitre 1 (BYU)](https://books.byui.edu/docx/12240)
- [Board for Certification of Genealogists](https://bcgcertification.org/?p=1086)
- [The Great Mix-Up: Sources, Information, Evidence, and Proof (NGS Monthly)](https://ngsmonthly.ngsgenealogy.org/the-great-mix-up-sources-information-evidence-and-proof/)
- [QuickLesson 17 : The Evidence Analysis Process Map (Evidence Explained)](https://evidenceexplained.com/content/quicklesson-17-evidence-analysis-process-map)
- [The Historical Biographer's Guide to Cluster Research, the FAN Principle](https://www.genealogyblog.com/?p=17380)
- [Using the FAN Club Principle (Legacy Tree)](https://www.legacytree.com/sv/blog/cousin-next-door-using-fan-club-principle)
- [Archives publiques sur Internet : quelles données personnelles ? (CNIL)](https://www.cnil.fr/fr/archives-publiques-sur-internet-quelles-sont-les-donnees-personnelles-concernees)
- [Recommandation CNIL sur la réutilisation de données personnelles d'archives publiques](https://cnil.fr/sites/cnil/files/2023-10/recommandation_reutilisation_de_donnees_personnelles_darchives_publiques.pdf)
- [La CNIL fait de la pédagogie avec la généalogie (RFG)](https://www.rfgenealogie.com/infos/la-cnil-fait-de-la-pedagogie-avec-la-genealogie)
- [Généalogistes professionnels (Geneawiki)](https://fr.geneawiki.com/wiki/Chambres_syndicales)
- [L'UPro-G adopte sa propre charte déontologique (RFG)](https://www.rfgenealogie.com/infos/l-upro-g-adopte-sa-propre-charte-deontologique)
