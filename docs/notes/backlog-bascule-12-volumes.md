# Backlog — bascule des 12 volumes restants (précis → reperes/socle)

État : **12 volumes basculés** dans `site/` et ajoutés à `site/_quarto.yml` (12 nouvelles
`- part:` après « Marché du travail », + annexes). Recopie **verbatim** du précis
`precis/fr/<volume>/`. Build strict **VERT** et simulation CI **OK** (voir plus bas).

Volumes (trigramme) : agriculture (agr), compensation (cmp), cotisations_sociales (cot),
education (edu), entreprises_publiques (ent), environnement (env), finances_locales (fl),
informel (inf), prestations_sociales (pre), remunerations_publiques (rem), sante (san),
transport (tra).

## Résultat par volume

| Volume (tri) | Chapitres + annexes basculés | Tables `.md` identiques |
|---|---|---|
| agriculture (agr) | 8 chap | — (aucune table) |
| compensation (cmp) | 10 chap | 8/8 |
| cotisations_sociales (cot) | 10 chap + 2 ann (+ fragment `_cot_encadre_caisses`) | 21/21 |
| education (edu) | 7 chap | — |
| entreprises_publiques (ent) | 20 chap + 3 ann | — |
| environnement (env) | 6 chap | — |
| finances_locales (fl) | 9 chap | 10/10 |
| informel (inf) | 5 chap | — |
| prestations_sociales (pre) | 7 chap + 1 ann (+ fragment `_pre_encadre_caisses`) | 15/16 (voir ci-dessous) |
| remunerations_publiques (rem) | 6 chap + 1 ann | 2/2 |
| sante (san) | 5 chap | 3/3 |
| transport (tra) | 8 chap | — |

- `entreprises_publiques` : les sous-parties internes (I–VI) du volume source sont **aplaties**
  en une seule `- part:` (Quarto n'imbrique pas les parties) ; ordre et contenu des chapitres
  conservés.
- Fichier `remunerations_publiques/_demo_figure_onglets.qmd` **non basculé** : il n'est pas dans
  le `_quarto.yml` source (page de démonstration hors livre).
- **Tables** : 55/56 `.md` basculées sont octet-identiques à la source. Seule exception :
  `tables/circulaire_42_annexe_2.md` — **données identiques**, seul le commentaire HTML de
  provenance a été neutralisé (mention du modèle, cf. « Mentions interdites »).

## Références et glossaire

- **Références.** Fusion dans `site/references.json` des `references.json` des 12 volumes **et**
  du `references.json` partagé `precis/fr/references.json`, dédoublonnés par `id` (les entrées
  préexistantes sont intactes). **+2718 entrées** ajoutées. Build strict : **références OK
  (3927 admissibles), 0 citation inadmissible**.
- **Glossaire.** `glossaire.yml` : **+492 notions** (160 → 652), tirées verbatim de
  `precis/glossaire.yml` pour chaque ancre `#g-…` citée par les 12 volumes (champs `id`,
  `acronyme`, `statut`, `references`, `voir_aussi`, `fr`, `ar` ; `source_definition` et
  `source_traduction` retirés — hors schéma socle). **0 ancre `#g-…` orpheline** (toutes les
  notions citées existent au précis). Infobulles régénérées.

## Outillage réutilisé / étendu

- **Shim figtools (`site/figtools.py`)** : `from socle.figtools_riche import *` réexpose les
  fonctions publiques. Deux noms **privés** (préfixe `_`, non ré-exportés par `import *`) sont
  désormais importés explicitement car utilisés par les figures éducation :
  `_image_vue`, `_DECLAREES`. **Aucune fonction figtools réellement manquante au socle** (tout
  est présent dans `socle.figtools_riche` ; seul le mécanisme `import *` masquait les noms `_`).
- **Modules helper copiés du précis `scripts/` vers `site/`** (même parti que
  `dinars_constants.py`, `tarifs.py`… des bascules antérieures) :
  - `serie_tarifs_bt.py` + `serie_tarifs_mt.py` (dépendance de bt) — libellés `NOMS` du tarif
    basse tension, utilisés par `figures/electricite.py` ;
  - `augmentations.py` — `DECRETS`/`charge()` utilisés par `figures/augmentations.py`
    (collision de nom figure/helper : le `.py` en racine prime sur le dossier de données
    `site/augmentations/`).
- **Répertoires de données bruts copiés** (lus directement par des modules de figures) :
  `compensation/releves/` → `site/releves/`, `entreprises_publiques/listes/` → `site/listes/`,
  `remunerations_publiques/augmentations/` → `site/augmentations/`.
- **55 modules `figures/*.py`, 119 fichiers `tables/*`, 566 `figdata/*`** copiés (collisions
  inter-volumes et avec l'existant vérifiées octet-identiques : tables `cnrps_maladie`,
  `cnrps_retraite`, `perte_emploi`, `prevoyance_pensionnes`, `cnrps_indemnites_familiales`,
  modules `cnss_*` déjà présents — tous identiques).

## Retouches mécaniques (préfixage — pas de réécriture de contenu)

Le préfixage par trigramme impose d'ajuster les **liens/includes intra-volume** pour qu'ils
pointent vers le fichier renommé (sinon lien mort). Aucune autre modification de contenu.

- `_cot_index.qmd` / `_pre_index.qmd` : `{{< include _encadre_caisses.qmd >}}` →
  `_cot_encadre_caisses.qmd` / `_pre_encadre_caisses.qmd` (les deux encadrés diffèrent entre
  volumes et de l'encadré caisses existant : d'où le fragment préfixé propre à chaque volume).
- `_pre_annexe_circulaire_42.qmd` : lien `(_prestations_familiales.qmd#…)` → `(_pre_…)` (×2).
- `_rem_index.qmd` (×5) et `_rem_regime_indiciaire.qmd` (×4) : liens vers chapitres frères
  `(_regime_*.qmd)` / `(_fonctions_politiques.qmd)` → préfixe `_rem_`.
- `figures/assistance.py` (prestations) : chargement par chemin du déflateur du marché du
  travail (`…/marche_travail/figures/deflateur.py` dans la disposition du précis) adapté au
  monolithe → `HERE / "deflateur.py"` (le déflateur est copié dans le même `site/figures/`).

## Mentions interdites (modèle) neutralisées dans le publié

5 pages contenaient « openfisca » dans des **commentaires HTML** (TODO/PROVENANCE verbatim du
précis), qui fuient dans le HTML. Neutralisés **uniquement dans les commentaires** (le code
`import openfisca_tables` des chunks `echo: false` ne fuit pas) : `_fl_impots_immeubles`,
`_fl_impots_activite`, `_pre_non_contributives`, `_pre_prestations_familiales`,
`_pre_annexe_circulaire_42` + le commentaire de tête de `tables/circulaire_42_annexe_2.md`.
Remplacements : `openfisca-tunisia` → « base de paramètres interne », `OpenFisca-Tunisie` →
« le modèle interne », refs GitHub `openfisca/…#NNN` → « réf. interne #NNN », etc. **0 mention
interdite** dans tout `site/_site/**/*.html` après neutralisation.

## Validation

- **Rendu AVEC modèle (peuple `_freeze`)** :
  `uv run --with-editable ../../openfisca-tunisia socle-rendre --racine . --site site --strict`
  → **références OK (3927), 0 mention interdite, rendu réussi (146/146 pages)**. VERT.
- **Simulation CI SANS modèle** :
  `uv run socle-deployer verifier --racine . --site site --site site-ar:ar --rendu`
  → **OK** (site/_freeze : 88 sorties figées ; sync sans modèle + rendu CI-like OK pour `site`
  et `site-ar`). Le cache `_freeze` versionné suffit.

## Reports / lacunes

1. **Crossref non résolu (hérité de la source, verbatim)** : `@tbl-ep-enr-jalons` dans
   `_ent_energie` (×2). Les deux tableaux `{#tbl-ep-registre-enr}` et `{#tbl-ep-enr-jalons}`
   sont dans un même bloc `:::: {.chronologie-repliable}` ; Quarto n'indexe pas l' id du second.
   Structure recopiée telle quelle du précis — **non corrigé** (le corriger serait une
   réécriture de contenu). À remonter au précis si on veut l'ancre résolue.
2. **Liens inter-volumes `../<volume>/…html` morts** : comme pour les bascules antérieures
   (retraites, caisses, mt), les renvois `](../cotisations_sociales/…)`, `](../retraites/…)`,
   `](../index.html)`, etc. sont recopiés verbatim et pointent dans le vide dans le monolithe
   (chaque volume du précis était un site séparé). Plusieurs centaines d'occurrences.
3. **TODO verbatim du précis** : commentaires `<!-- TODO (documentaliste/rédacteur/…) -->`
   recopiés tels quels (sauf neutralisation des mentions du modèle, point ci-dessus).
4. **Warnings Quarto « Unable to parse table from raw html block »** sur plusieurs annexes
   (`_ent_annexe_*`, `_mt_annexe_*`) : tableaux en HTML brut non ré-analysés — cosmétique,
   hérité, sans incidence sur le rendu.
5. **`_demo_figure_onglets.qmd`** (remunerations) non basculé (hors livre, cf. supra).
6. **Édition arabe (`site-ar/`) non traitée** — passe ultérieure, hors périmètre.

## Figtools → socle (backlog socle)

Rien à remonter : toutes les fonctions `figtools.*` appelées par les 12 volumes existent dans
`socle.figtools_riche`. Seule subtilité, déjà gérée côté shim : `import *` ne ré-exporte pas
les noms `_image_vue` / `_DECLAREES` (préfixe `_`). Si le socle veut les rendre disponibles
sans import explicite, les ajouter à un `__all__` de `figtools_riche`.

## Non fait / à surveiller (côté humain)

- **Git** : fichiers laissés prêts, **non committés** (commit/push par l'humain après relecture).
- `pyproject.toml` garde le socle en `git ssh` ; le rendu avec modèle utilise `--with-editable
  ../../openfisca-tunisia` (modèle non dépendance du site). Inchangé.
