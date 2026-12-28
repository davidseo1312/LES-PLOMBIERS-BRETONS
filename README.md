# Les Plombiers Bretons — Plomberie · Dégorgement (Bretagne)

Site vitrine statique orienté conversion : **8 pages métier** (plomberie et
dégorgement × 4 départements bretons) et **74 articles de conseils
d'urgence** géolocalisés, générés à partir de gabarits uniques.

- **Téléphone :** 02 20 06 00 75 · **E-mail :** contact@les-plombiers-bretons.fr
- **Domaine prévu :** https://les-plombiers-bretons.fr (à changer dans `tools/data.py` si besoin)
- **Zones :** Côtes-d'Armor (22), Finistère (29), Ille-et-Vilaine (35), Morbihan (56)

## Générer le site

```bash
python3 tools/build.py
```

Aucune dépendance. Le script écrit toutes les pages HTML, `sitemap.xml` et
`robots.txt` à la racine. Les URL sont sans extension : chaque page est un
`index.html` dans son propre dossier, servi tel quel par n'importe quel
hébergeur (Hostinger, OVH, Netlify, GitHub Pages…).

| URL | Rôle |
| --- | --- |
| `/` | Accueil |
| `/plomberie-depannage-{dept}/` | 4 pages Plomberie |
| `/degorgement-canalisation-{dept}/` | 4 pages Dégorgement |
| `/conseils/`, `/conseils/{dept}/`, `/conseils/{article}/` | Rubrique conseils paginée et 74 articles |
| `/contact/` | Formulaire de devis |
| `/mentions-legales/`, `/politique-de-confidentialite/`, `/cgu/` | Pages légales |

## Où modifier quoi

| Fichier | Contenu |
| --- | --- |
| `tools/data.py` | Coordonnées, identité légale, prestations, tarifs, FAQ, avis, légendes photo |
| `tools/articles.py` | Les 58 articles de conseils départementaux (un dictionnaire par article) |
| `tools/articles_villes.py` | Les 16 articles ciblés sur une ville |
| `tools/build.py` | Gabarits HTML de toutes les pages |
| `assets/css/style.css` | Design (couleurs dans `:root`) |
| `formulaire.php` | Réception des demandes de rappel (destinataire : contact@les-plombiers-bretons.fr) |

## Design

Charte alignée sur le logo : **bleu marine `#0b2a5b`** et **bleu roi
`#1557c0`** pour la structure, **gris acier** pour le texte et les fonds
neutres, et **orange `#d4600f` réservé aux boutons d'appel**. Titres en
**Montserrat**, texte en **Inter** — deux fontes libres (OFL) hébergées
localement, sans aucune requête vers un service tiers. **Angles droits**
partout (une seule règle en tête de `style.css`), seul le voyant « en ligne »
reste rond.

**Logo** : `assets/img/logo-original.png` (fichier fourni, marges blanches
retirées), décliné en `logo-200.webp` et `logo-400.webp` pour l'en-tête et le
pied de page, et en favicon carré sur fond blanc (`favicon-48.png`,
`favicon.png` 180 px pour iPhone, `favicon-512.png`).

**Un seul formulaire par page**, en bas (`cta_final()`, ancre `#devis`) :
tous les boutons « Être rappelé » y descendent. En haut de page, la place du
formulaire est prise par une photo d'intervention (`photo_hero` dans
`tools/data.py` pour les pages métier). Sur la page Contact, ce formulaire du
bas est la version détaillée (département, type de panne, urgence, message).

## Articles de ville (SEO local)

**16 articles** ciblent la commune la plus peuplée de chaque département :
Saint-Brieuc (22), Brest (29), Rennes (35) et Lorient (56). Quatre par ville,
deux en plomberie et deux en dégorgement, chacun sur une **situation
d'urgence** et une requête que l'on tape sous le coup du problème.

| Ville | Plomberie | Dégorgement |
| --- | --- | --- |
| **Saint-Brieuc** | tuyau éclaté · eau marron au robinet | sanibroyeur bouché · baignoire bouchée |
| **Brest** | robinet qui ne se ferme plus · eau chaude qui sent l'œuf pourri | lavabo bouché · objet tombé dans les WC |
| **Rennes** | fuite sous le receveur de douche · fuite sur la colonne d'eau d'immeuble | canalisation bouchée après travaux · WC qui se vide tout seul / gargouille |
| **Lorient** | mitigeur de douche bloqué · fuite au pied des WC | siphon de sol bouché · canalisation cassée ou affaissée |

**Pas de cannibalisation**, et c'est vérifié :

- chacune des 16 situations n'est traitée **nulle part ailleurs** sur le site,
  ni dans les 58 articles départementaux, ni dans un autre article de ville ;
- **aucun mot-clé n'est partagé** entre deux articles. Les génériques
  « plombier + ville » et « débouchage + ville » sont volontairement laissés aux
  pages métier : chaque article vise « situation + ville » (« lavabo bouché
  Brest », « fuite colonne d'eau Rennes »…) ;
- contenu comparé texte contre texte sur les 74 articles : au plus **1,3 %
  d'expressions de cinq mots en commun** avec l'article le plus proche.

**Ce qui les rend locaux** : un bloc « quartier par quartier » (cinq quartiers
réels de la ville, avec ce qui change selon le bâti), les vraies communes
alentour en pied de bloc (`AUTOUR` dans `tools/build.py`), et un balisage
`City` (lieu de l'article et zone desservie) à la place du seul département.
Le bandeau affiche « Urgence Brest (29) ».

## Photos et équipe

Toutes les photos sont en place, **six par métier** :

- **Plomberie** : fuite sous évier, chaudière, canalisation encastrée, WC
  suspendu, mitigeur de douche, recherche de fuite acoustique ;
- **Dégorgement** : WC, évier, douche et regard extérieur au furet,
  hydrocurage haute pression, inspection caméra.

Sur chaque page métier, la photo de l'équipe accompagne la carte des communes.
La liste et la marche à suivre pour en changer sont dans
`assets/img/photos/LISEZ-MOI.txt`.

**Bandeau équipe** (tout en haut de l'accueil et de la page contact, juste sous l'en-tête) : la photo de **Maxime, Pierre et
Jérôme** devant le camion, en pleine largeur, avec le prénom de chacun posé
sous lui, puis une bande marine avec le texte et le bouton d'appel. Prénoms et
positions : `EQUIPE` dans `tools/data.py` ; le bandeau : `bandeau_equipe()`
dans `tools/build.py`.

## ⚠ À compléter avant mise en ligne

- **Identité légale** (`SITE` dans `tools/data.py`) : forme juridique, siège,
  SIREN/SIRET, RCS, TVA, nom du dirigeant — obligatoires dans les mentions
  légales (LCEN art. 6-III, C. com. R.123-237).
- **Assurance** : assureur et numéro de contrat (mentions légales).
- **Médiateur de la consommation** (mentions légales).
- **Avis clients et tarifs** : repris comme exemples ; à remplacer par vos
  avis réels et vos propres tarifs.
- **Hébergeur** : Hostinger par défaut, à confirmer.
