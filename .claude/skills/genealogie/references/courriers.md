# Courriers aux mairies et aux archives

**Rien n'est envoyé sans l'accord explicite de la personne**, donné pour chaque
courriel après relecture. Une autorisation vaut pour le message ou le lot nommé,
pas pour la suite. Tu ne saisis jamais de mot de passe ; la connexion à la
messagerie est faite par la personne.

Deux niveaux, selon `famille.json` → `messagerie` :

- `bouton` (pour tout le monde, rien à brancher) : tu écris la lettre, la page
  ouvre la messagerie de la personne avec tout rempli, elle relit et envoie ;
- `branchee` (option) : tu prépares les courriels en brouillon dans sa boîte et tu
  relèves les réponses.

## 1. Avant d'écrire

- Vérifier dans l'arbre et le journal que l'information n'a pas été trouvée
  entre-temps, et que le site d'archives n'est pas redevenu accessible.
- Vérifier s'il existe une **démarche officielle en ligne** (formulaire de la
  commune, de la ville, service national) et l'adresse courriel du service. Ne pas
  faire de doublon : une demande déjà faite par courriel ne se refait pas en ligne,
  et inversement.
- Prendre l'adresse dans l'**annuaire officiel** de l'administration ou sur Banatic
  (`sources.md` §6), pas dans un annuaire privé. Une adresse venue d'ailleurs porte
  « à vérifier » dans `dest.note`.
- Savoir qui a le droit de demander (`qui`) : un acte de plus de 75 ans, ou un acte
  de décès, se délivre à tous ; sinon, seuls la personne, ses ascendants,
  descendants et conjoint obtiennent la copie intégrale.

## 2. La lettre

- Noms complets, dates, lieux, parents, numéro d'acte s'il est connu ; le nom
  actuel des communes fusionnées.
- Rappeler, si c'est le cas, qu'un acte de plus de 75 ans (ou de décès) se délivre à
  tous.
- Pour une adresse générale de mairie : « à transmettre au service de l'état
  civil ».
- Demander une **copie intégrale** (elle porte les mentions en marge).
- Demander une réponse par courriel (photo ou scan) pour éviter un déplacement,
  jamais une consultation sur place ; proposer une enveloppe timbrée si le courriel
  est impossible.
- Ton neutre et poli (« Je fais l'arbre de ma famille… »), court.
- Signature : prénom et nom de la personne, avec son adresse postale ; laisser la
  collectivité choisir entre une réponse par courriel et un retour postal. Dans
  `arbre.json`, la lettre finit par « [Ton prénom et ton nom] / [Ton adresse
  postale] » : la page met le nom de la personne connectée.
- Réponses aux autres généalogistes (MyHeritage, Geneanet…) : donner avant de
  demander. Chaque réponse apporte quelque chose tiré des actes déjà lus (date,
  parents, témoin, lien de parenté, référence de vue, photo proposée), pas
  seulement des remerciements ou des questions. Garder dans un fichier ce que
  chacun a donné et reçu. Dans la messagerie MyHeritage, coller le texte depuis le
  presse-papiers : la frappe lettre par lettre en perd.
- Copie d'un proche : seulement si `famille.json` → `copie_courriers` le prévoit,
  pour les sujets qu'il indique.

La lettre va dans `arbre.json` → `demarches` (format dans `site.md` §5) ;
`demandes-actes.md` garde l'historique des demandes.

## 3. Niveau de base : le bouton

1. Tu écris la démarche dans `arbre.json`, tu reconstruis la page et tu enregistres.
2. Tu dis à la personne : « La lettre est prête dans l'onglet Démarches. Le bouton
   ouvre ta messagerie avec le message déjà écrit : relis-le et appuie sur
   Envoyer. » Le bouton propose Gmail, Outlook, Yahoo, Free, ou la messagerie de
   l'ordinateur ; « Copier le texte » et l'impression servent pour un envoi par la
   poste ou une lettre longue.
3. Elle note « envoyé » dans l'onglet Démarches (sur le site) ou te le dit.
4. La réponse revient par elle : elle dépose la pièce reçue dans l'onglet
   « Démarches » du site ou dans le dossier, et note « répondu ». Tu ne consultes
   jamais sa boîte à ce niveau.

## 4. Boîte branchée (« branche ma boîte mail »)

Pour qui veut que Claude prépare les courriels dans sa boîte et relève les réponses.

### Brancher

1. Expliquer avant : « Avec ta boîte branchée, je pourrai lire tes courriels et
   préparer des brouillons. Je ne lirai que ce qui concerne la généalogie, je
   n'enverrai rien sans ton accord pour chaque message, et tu peux débrancher à tout
   moment. »
2. Outil conseillé : le **connecteur Gmail de Claude**, activé par la personne dans
   les réglages de Claude, sans projet technique à créer
   : sur claude.ai, Customize > Connectors (adresse directe :
   claude.ai/customize/connectors), Gmail, puis connexion à Google faite par
   elle. Les connecteurs ajoutés sur claude.ai sont disponibles automatiquement
   dans Claude Code au démarrage suivant ; vérifier avec `/mcp`. Il permet de
   chercher et lire, de préparer des brouillons, de ranger (libellés), d'envoyer
   et de répondre ; Claude demande une validation avant chaque envoi. Notre règle
   va plus loin : jamais d'envoi sans un « oui » de la personne pour ce message-là.
   Pour Outlook, Hotmail ou Live : connecteur **Microsoft 365**, même chemin, avec
   un compte personnel accepté (pièces jointes non prises en charge à l'envoi).
   Pour les autres messageries : rester au bouton pré-rempli.
3. Dire où débrancher : claude.ai, Customize > Connectors > le connecteur >
   Disconnect ; et, côté Google, myaccount.google.com/connections pour retirer
   l'autorisation. Pour le couper seulement dans ce dossier : `/mcp`.
4. Mettre `famille.json` → `messagerie` à `branchee`, noter dans `CLAUDE.md`. Si un
   redémarrage est nécessaire, suivre `installation.md`.

### Avec la boîte branchée

- **Brouillons d'abord**, puis la personne relit et donne son accord explicite
  pour chaque courriel ; sinon rien ne part.
- **Libellés** : « Généalogie » et un sous-libellé par famille (celles de
  `familles_demarches`), hors de la boîte de réception. Remettre les libellés sur
  le fil après chaque envoi : l'envoi d'un brouillon peut les retirer.
- **Registre des demandes** : chaque démarche d'arbre.json porte `etat` (a_faire, brouillon, envoye, attente_courrier, attente_xavier, close, sans_objet ; `attente_xavier` = action de l'utilisateur attendue), `etat_verifie_le`, `envoye_le` et, si besoin, `prochaine_action` / `relance_pas_avant`. Ne jamais annoncer l'état d'une demande de mémoire ni d'après un résumé : lancer `python3 outils/demarches.py`, vérifier dans la boîte et le journal, et mettre `etat` à jour dans le même commit que toute réponse, tout envoi ou toute clôture.
- **Relever la boîte** : de soi-même, une fois par jour au début de la séance, pour
  toutes les demandes en cours, sans attendre que la personne le rappelle. Chaque
  réponse est exploitée (acte → arbre et journal), rangée, ou donne lieu à une action
  proposée (paiement, réponse, relance).
- Ne lire que les fils de généalogie. Rien d'autre de la boîte n'entre dans le
  dossier.

## 5. Quand une réponse arrive

1. Lire la pièce jointe ; la ranger dans `actes/` (via `outils/reduire.py`) ;
   l'enregistrer comme source ; valider si la règle des deux actes est remplie ;
   clore la démarche (`statut`, ou la retirer d'`arbre.json` et la remplacer par la
   suivante) ; mettre à jour `demandes-actes.md` ; noter au journal.
2. **Si l'acte reçu est le bon** : proposer une réponse dans le même fil pour
   remercier et accuser réception (court, personnel, en citant ce que l'acte a
   apporté).
3. **Sinon** (mauvais acte, acte introuvable, renseignement manquant) : proposer une
   réponse qui donne plus de précisions pour les aider (autre orthographe, date
   élargie, noms des parents, commune voisine, table décennale), **sauf si c'est une
   impasse** (registre détruit, pas conservé en mairie) : alors seulement
   remercier, et noter l'impasse au journal et dans la démarche.
4. Ces réponses de suivi demandent l'accord de la personne comme tout envoi.
5. **Réponses automatiques** (accusés de réception, renvoi vers un formulaire) : ne
   pas répondre ; dire à la personne ce que le formulaire demande.

Avec le niveau de base, la personne te transmet la réponse (pièce déposée ou texte
collé) et rédige elle-même le remerciement, que tu peux lui proposer.
