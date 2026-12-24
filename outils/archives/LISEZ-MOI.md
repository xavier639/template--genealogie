# Aides au téléchargement de registres (avancé)

Ces petits outils servent quand un service d'archives laisse télécharger les vues d'un
registre sans navigateur. Ils ne remplacent pas le navigateur piloté par Claude, qui reste
le chemin normal. Règles, toujours :

- seulement pour les sites qui le permettent (conditions d'utilisation lues et acceptées par
  la personne) ; jamais pour contourner une vérification « je ne suis pas un robot » ;
- quelques vues à la fois, celles dont on a besoin (pas tout un registre), avec une pause
  entre deux vues ;
- les vues téléchargées vont dans `travail/` (non enregistré) ; seule l'image de l'acte lu,
  réduite (`python3 outils/reduire.py`), entre dans `actes/`.

| Outil | Pour quels sites | Usage |
|---|---|---|
| `iiif.py` | les services qui publient leurs registres en IIIF (adresse de « manifest » visible dans la visionneuse ou le code de la page) | `python3 outils/archives/iiif.py <adresse du manifest> travail/<registre> 12 40-45` |
| `visualiseur.py` | les services dont la visionneuse répond à `/visualizer/api?arkName=…&uuid=…` (plusieurs archives départementales l'utilisent) | `python3 outils/archives/visualiseur.py <domaine> <ark> travail/<registre> 12 40-45` |
| `planches.py` | toutes : assemble deux vues réduites l'une sous l'autre, pour lire plus vite les marges d'un registre | `python3 outils/archives/planches.py travail/<registre> 40 49` |
| `marges.py` | toutes : découpe la marge de chaque page et les range 12 par planche, numérotées, pour repérer un nom sur des centaines de vues | `python3 outils/archives/marges.py travail/<registre> 40 90` |
| `moities.py` | toutes : coupe chaque double page en deux moitiés contrastées, pour lire le corps des actes quand la marge ne donne pas le nom | `python3 outils/archives/moities.py travail/<registre> 40 49` |

Les vues sont numérotées à partir de 1, comme dans la visionneuse. Chaque outil fait une
copie réduite et contrastée `r###.jpg` de chaque vue `v###.jpg`, plus lisible.
Ce qui marche ou non pour chaque service d'archives est noté dans le skill
(`references/archives-par-departement.md`) : y ajouter chaque découverte.
