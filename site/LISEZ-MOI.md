# Le site privé de ton arbre

Ce dossier contient le site de ton arbre, prêt à être mis en ligne sur
**Cloudflare Pages** (gratuit). Une fois en ligne, tes proches ouvrent un lien,
tapent leur adresse e-mail, reçoivent un code à 6 chiffres (valable 10 minutes),
et entrent. Seules les adresses que tu as autorisées peuvent entrer. Ils y voient
l'arbre, valident les fiches (✓ / ✗), répondent aux questions et déposent leurs
souvenirs, photos et enregistrements.

Chacun crée **son propre site, sur son propre compte Cloudflare**, relié à **son
propre dépôt GitHub privé**. Ensuite, à chaque enregistrement de l'arbre par
Claude, le site se met à jour tout seul en deux minutes environ.

Pour commencer, dis à Claude : **« mets mon arbre en ligne »**. Il suit cette
procédure avec toi. Ce qui suit te dit qui fait quoi : **c'est toi qui fais les
clics dans les écrans de Cloudflare (en anglais), guidé pas à pas par Claude**, qui
te dit quoi cliquer et remplit lui-même les fichiers et la base.

> Procédure écrite d'après la documentation officielle de Cloudflare consultée le
> 2 décembre 2026. Les écrans de Cloudflare changent souvent : si un libellé ne
> correspond pas, dis à Claude ce que tu vois, il s'adapte.

## Avant de commencer

- Ton dossier est enregistré dans ton dépôt GitHub **privé** (étape 4 bis du guide).
- Node.js est installé (Claude le vérifie : il sert à l'outil `wrangler`).

## Ce que tu fais toi-même

1. **Créer ton compte Cloudflare** gratuit sur cloudflare.com, avec ton adresse
   e-mail et un mot de passe que tu choisis. Si Cloudflare te demande de choisir
   une offre, choisis la gratuite (**Free**). **Si une carte bancaire t'est
   demandée, arrête-toi et dis-le à Claude avant de saisir quoi que ce soit.**
2. **Connecter l'outil de Claude à ton compte** : Claude lance `npx wrangler login`,
   une page Cloudflare s'ouvre, tu cliques sur « Allow ».
3. **Autoriser Cloudflare à lire ton dépôt GitHub**, et seulement lui : au moment
   où Cloudflare te le propose, choisis « Only select repositories » et coche le
   dépôt de ton arbre.
4. **Faire les clics dans les écrans de Cloudflare** que Claude t'indique (voir
   ci-dessous) : il te dit où cliquer et quoi choisir, écran par écran.
5. **Te connecter au site** la première fois, avec le code reçu par e-mail. Cet
   e-mail est en anglais et arrive parfois dans les courriers indésirables (spam).

## Ce que fait Claude, et les écrans où il te guide

Les étapes 2 et 3 se passent dans les écrans de Cloudflare : c'est toi qui cliques,
Claude te dit quoi faire. Les étapes 1, 4 et 5, Claude les fait lui-même.

1. **Crée la base de données** du site (Cloudflare D1, gratuite) et y installe les
   tables : `npx wrangler d1 create genealogie`, puis
   `npx wrangler d1 execute genealogie --remote --file=schema.sql`
   (depuis le dossier `site`). Il recopie l'identifiant de la base dans
   `wrangler.toml`.
2. **Te guide dans les écrans** pour relier le projet au dépôt (c'est toi qui
   cliques) :
   Workers & Pages > Create application > lien « Get started » (ou « Continue to
   Pages ») > Import an existing Git repository > GitHub > ton dépôt >
   Begin setup. Réglages à donner :
   - répertoire racine (Root directory) : `site`
   - commande de build : `python3 ../outils/construire_site.py`
   - répertoire de sortie : `public`

   puis Save and Deploy.
3. **Te guide pour protéger le site** avec Cloudflare Access (Zero Trust, gratuit
   jusqu'à 50 personnes ; c'est toi qui cliques) :
   - Zero Trust > Integrations > Identity providers : ajouter **One-time PIN**
     (le code par e-mail) ;
   - Access > Applications : ajouter une application « Self-hosted » pour
     l'adresse du site (`…pages.dev`), avec une règle « Allow » de type
     « Emails » qui contient ton adresse ;
   - dans le projet Pages, protéger aussi les prévisualisations (réglage « Access
     policy »).
4. **Remplit `wrangler.toml`** : nom du projet, identifiant de la base, nom de ton
   équipe Zero Trust (le début de `…cloudflareaccess.com`) et étiquette « AUD » de
   l'application Access. Ces valeurs ne sont pas secrètes. Il enregistre et envoie
   sur GitHub : le site se reconstruit.
5. **Vérifie** avec toi que le site s'ouvre, qu'il te demande ton code, et que tes
   ✓ / ✗ sont bien enregistrés.

## Ajouter un proche

Dis à Claude : « ajoute ma cousine Ginette au site, son adresse est
ginette@exemple.fr » (exemple inventé). Il ajoute l'adresse, **en minuscules**, dans la règle « Emails » de
l'application Access (en te guidant si un écran demande un clic de ta part), et la
relie à la fiche de la personne dans la base (table
`proches`). Tu lui envoies toi-même le lien du site.

Pour retirer quelqu'un : même chemin, Claude enlève l'adresse.

## Qui s'est connecté ?

Zero Trust > Insights & Logs > Logs > Access authentication logs : une ligne par
connexion (adresse, date, autorisé ou refusé).

## Ce que contient ce dossier

| Fichier | Rôle |
|---|---|
| `functions/api/[[route]].js` | L'API du site : avis, réponses, souvenirs et pièces jointes de chacun, signés de son adresse. Chacun ne modifie que les siens. |
| `schema.sql` | Les tables de la base D1 (`docs`, `pieces`, `proches`). |
| `wrangler.toml` | Les réglages du projet, à remplir par Claude. |
| `public/` | Fabriqué à chaque mise en ligne par `outils/construire_site.py` ; jamais enregistré dans GitHub. |

## Limites de l'offre gratuite (relevées le 2 décembre 2026)

Pages : 20 000 fichiers et 25 Mo par fichier, 500 mises en ligne par mois.
D1 : 500 Mo par base. Zero Trust : 50 personnes. `outils/construire.py` affiche la
taille du dossier à chaque construction et prévient bien avant les limites.

## Dépannage : mettre en ligne sans GitHub

Si GitHub bloque, Claude peut envoyer le site directement :
`python3 outils/construire_site.py` puis
`npx wrangler pages deploy site/public --project-name <nom-du-projet>`.
Dans ce cas, le site ne se met plus à jour tout seul. Pour revenir ensuite à
GitHub sans rien perdre, Claude crée un projet relié au dépôt (procédure
ci-dessus) en gardant **la même base D1** et la même application Access : les
avis et souvenirs déjà déposés sont dans la base, ils restent.
