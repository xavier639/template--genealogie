-- Base D1 du site privé de l'arbre : un document JSON par (collection, id)
-- (avis sur les fiches, réponses aux questions, souvenirs, démarches, brouillons, transcriptions).
CREATE TABLE IF NOT EXISTS docs (
  collection TEXT NOT NULL,
  id         TEXT NOT NULL,
  data       TEXT NOT NULL CHECK (json_valid(data)),
  maj        TEXT NOT NULL,
  PRIMARY KEY (collection, id)
);

-- Pièces jointes (photos, audios, PDF), découpées en morceaux de 1 Mo : une valeur D1 ne dépasse pas 2 Mo.
-- La fiche de chaque pièce (nom, type, taille, auteur) est un document de la collection « pieces ».
CREATE TABLE IF NOT EXISTS pieces (
  id   TEXT NOT NULL,
  n    INTEGER NOT NULL,
  data BLOB NOT NULL,
  PRIMARY KEY (id, n)
);

-- Les proches autorisés sur le site : leur e-mail et leur fiche dans l'arbre (pour reconnaître qui écrit).
-- Rempli par Claude quand la personne ajoute un proche ; l'accès lui-même est donné dans Cloudflare Access.
CREATE TABLE IF NOT EXISTS proches (
  email  TEXT PRIMARY KEY,
  fiche  TEXT,
  prenom TEXT,
  ajoute TEXT NOT NULL
);
