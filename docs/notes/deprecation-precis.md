# Déprécier le précis au profit des repères : état et plan (2026-12-04, soir)

Relais pour la session « precis ». État constaté en lecture seule, rien n'a été modifié.
**Mise à jour (même soir) : le § 2 (points 1 à 3) est fait, voir § 5.**

> **Correction (2026-12-04, plus tard dans la soirée).** Ce constat porte sur le `master` LOCAL du
> précis, qui a 306 commits de retard sur `origin/master` (fusion de la PR #851, le 2026-11-29).
> Le précis publié contient donc des volumes et des pages absents des repères. Le tableau de
> référence, qui donne pour chaque élément sa destination (porté, à porter, à vérifier,
> inspiration, regénérable, abandon), est dans **`inventaire-archivage-precis.md`**. La
question de l'humain : les repères sont-ils au niveau du précis, et peut-on déprécier le précis ?
**Réponse : le contenu est presque au niveau, mais on ne peut pas encore déprécier le précis.**

## 1. Ce qui est au niveau

- `precis-socio-fiscal-tunisie` (branche `master`) : aucun commit sur `precis/` depuis le
  2026-12-01, dernier commit le 2026-12-02. La comparaison de `bascule-socle-generaliste.md` (§ 2)
  reste donc valable :
  - au moins 98 % des 5-grammes du précis sont retrouvés dans chaque chapitre, en FR comme en AR ;
  - les nombres de titres, tableaux, figures et citations sont égaux ;
  - `references.json` et `tables/` étaient identiques au précis (test `test_identite_precis`,
    retiré le 2026-12-10 : le précis est archivé et les repères divergent désormais, à commencer par
    les notices arabes des lois tirées du fascicule arabe).
- AR : les 12 volumes sont les mêmes que dans le précis (108 pages).

## 2. Ce qui manque dans les repères

1. **Huit pages générales FR**, absentes de `site/fr/` :
   - `annexe-budget-etat` (3 609 mots, 13 figures) ;
   - `annexe-dette-publique` (3 705 mots, 12 figures) ;
   - `principes-structure`, `index-institutions`, `comment-lire`, `annexe-sources`,
     `parcours-atmp`, `correspondance-instruments`.

   Les modules `site/fr/figures/annexe_budget.py` et `annexe_dette.py` sont déjà là.
2. **`ar/a-propos`** n'est pas porté.
3. **Les 12 notions de glossaire** des pages générales (`fr/annexe-comptes-nation`, 11 notions)
   et `g-chiffre-affaires-imposable` (`ar/fiscalite`) : elles existent dans le `glossaire.yml` du
   précis, pas dans celui des repères. Tant qu'elles manquent, la vérification du site
   (`socle-recette`) échoue avec le nouveau socle.
4. **Volume « Entreprises publiques »** : présent mais **non commité** (757 fichiers sous
   `site/fr/entreprises_publiques`). C'est le chantier de la session programme-socle (restructuration,
   pilote « industrie ») : **ne pas y toucher sans la coordonner** (`collie walky who`).

## 3. Ce qui empêche de déprécier le précis

1. **Du travail non fusionné dans le précis**, absent de `master` comme des repères :
   - PR #956 (« Backlog : reprise… », branche `docs/backlog-reprise-2026-11-30`, copie de travail
     `~/projets/precis-wt-integration`) : 308 commits d'avance, 471 fichiers de `precis/`
     touchés (+185 000 lignes), et 65 fichiers non commités ;
   - PR #875 (RFC 0001, le plan de l'ouvrage, `precis-wt-rfc`) : 352 fichiers ;
   - PR #871 (mouvements par opération, `precis-wt-propmouv`) : 325 fichiers ;
   - PR #884 (sommaire par situation de vie) ;
   - nouveaux volumes de ces branches : industrie, énergie, logement, synthèse, cadre,
     consommation, investissement, encadrés de comptes ;
   - `precis-wt-backlog` et `precis-wt-compensation-produits-base` : aucun commit d'avance, un fichier
     non commité chacun.

   **Décision humaine** pour chaque PR : la porter dans les repères ou l'abandonner.
2. **Outillage resté dans le précis.**
   - Le précis a 14 workflows, les repères un seul (`pages.yml`). Il manque notamment
     `translation-sync`, `verify-translation`, `biblio-zotero`, `verifier-liens-externes`,
     `release-please`, `verifier-snapshots`, `apercu-menage`, `rendre-les-livres`, `pas-d-infra` et
     `verifier-conventions`.
   - Le précis a 94 scripts, les repères 18 (`openfisca_tables.py` est déjà porté). Les scripts de
     traduction FR → AR (`translate_sync.py`, etc.), Zotero et `recherches.py` sont absents.
   - Conséquence : **l'édition arabe ne peut pas être maintenue depuis les repères**.
   - Plan de portage générique : `socle-socio-fiscal/docs/notes/plan-recuperation-precis.md`
     (partiellement exécuté).
3. **Dépôts qui lisent encore le précis**, à faire pointer vers les repères :
   - `mcp-socio-fiscal-tunisie` : `precis.py` lit `precis/<langue>/<volume>/*.qmd`, en copie
     locale ou par clonage ;
   - `tunisia-data` : `tunisia_data/catalogue/citations.py`, `scripts/rne_borne_publications.py`
     (`PRECIS_SOCIO_FISCAL_DIR`) ;
   - `tunisie-simulateur-paie` : `app/openfisca_client.py`, `PRECIS_BASE` pointe vers
     `benjello.github.io/precis-socio-fiscal-tunisie` ;
   - `carnet-recherche` : `analyses/p6/tableau_ecart.py` lit `precis/_seriescache` ;
   - `precis-diffusion` (`scripts/revue_boite.py`) et `espaces/intendance.py`.
4. **Publication et suivi** :
   - le site du précis (`benjello.github.io/precis-socio-fiscal-tunisie`) est en ligne : il faut
     des redirections vers les repères ;
   - 44 tickets ouverts à transférer ou à fermer ;
   - `docs/` du précis (conventions, agents, `portage-collectif.md`, `recherches.yml`,
     `architecture-donnees.md`) : décider ce qui va au socle ou aux repères.

## 4. Plan proposé (ordre)

1. Geler le précis : bandeau « remplacé par les repères » dans le README et sur le site, plus aucun
   nouveau contenu sur `master`.
2. Porter les 8 pages générales FR, `ar/a-propos` et les 12 notions de glossaire ; faire passer
   la vérification du site avec le socle local. Coordonner avec programme-socle pour le commit du
   volume « Entreprises publiques ».
3. Décision humaine sur les PR #956, #875, #871 et #884, puis portage de ce qui est retenu.
4. Faire pointer les dépôts dépendants (§ 3.3) vers les repères.
5. Outillage : porter la traduction AR (et le reste du § 3.2 jugé utile), ou acter que l'arabe
   reste figé.
6. Redirections du site, transfert des tickets, puis archivage GitHub (lecture seule).

## Commandes utiles

- Rendu des repères :
  `RUN="uv run --extra site --with-editable ../../socle-socio-fiscal --with-editable ../../openfisca-tunisia"`,
  puis `$RUN socle-assembler --manifeste structure-fr.yml --racine site --sortie site/_site --optimiser`
  (et de même pour `structure-ar.yml`).
- Vérification du site (recette) et capture de référence (golden) : `bascule-socle-generaliste.md`, § 3.
- Écart d'une branche du précis : `git -C ../../precis-socio-fiscal-tunisie diff --stat master <branche> -- precis/`.

## 5. Reprise du 2026-12-04 au soir : étape 2 faite (non commitée)

Étape 2 du plan faite, sauf la coordination « Entreprises publiques ». Rien n'est commité.

- **8 pages générales FR** copiées telles quelles du précis (`site/fr/*.qmd`) et ajoutées à
  `pages_generales` dans `structure-fr.yml`. Fichiers d'appui copiés : `correspondance-instruments.csv`,
  `ebauche-table.css`, `sources_collections.yml`, `sources_tutelles.yml`. `scripts/correspondance.py`
  est porté avec un seul changement de chemin : `precis/fr` devient `site/fr`.
- **`ar/a-propos`** porté et ajouté à `structure-ar.yml`. Le paragraphe « كيف يتمّ إنتاجه » citait
  OpenFisca, une mention interdite par la recette. Il est remplacé par la traduction du texte FR actuel,
  avec un renvoi à `../fr/comment-constitue.html`. **À relire par un arabisant.**
- **Glossaire** : les 12 notions étaient déjà dans `glossaire.yml` (commit `fee0b31`). Le contrôle
  « ancres orphelines » passe.
- **Jargon** (recette, contrôle bloquant), deux corrections :
  - `figures/annexe_budget.py` : `table_missions_execute()` retire les colonnes `fichier` (chemins
    `data/raw/…`) et `page_pdf`. Cela s'écarte du précis.
  - `data/reserves-lecteur.yml` : nouvelles règles pour `finances-publiques-indicateurs`,
    `-execution`, `-charge-interet`, `change-dinar`, `dette-exterieure-echeancier` et
    `-creanciers` (noms de colonnes et renvois `docs/…`). Le script a été relancé.
- **Vérifications** :
  - `socle-recette` : OK, avec le socle local et avec le socle épinglé ;
  - golden recapturé (284 pages) : seules les 9 pages nouvelles avaient changé. Le golden contenait
    déjà des changements non commités du volume EP (session programme-socle) : ils sont conservés ;
  - `socle-deployer verifier --rendu` : OK ;
  - `pytest` : 3/3 ;
  - site réassemblé avec `--sans-rendu --optimiser`.
- **À commiter** (après relecture) : les `.qmd`, `.html` et `_files/` des 9 pages, les fichiers
  d'appui ci-dessus, `scripts/correspondance.py`, `structure-*.yml`, `data/reserves-lecteur.yml`,
  `data/seriescache/catalog.snapshot.yml`, `figures/annexe_budget.py`, `golden/contenu.json`,
  ainsi que `site/fr/_fig/fig_bud_*`, `fig_pib_*` et `figdata/fig_bud_*` (rendus de nouveau).
  **Ne pas inclure** `site/fr/entreprises_publiques/`, `scripts/conservation_chapitre.py` ni
  `docs/notes/backlog-entreprises-publiques.md` : ils appartiennent à une autre session.

### Reports et lacunes (backlog)

- **Citation introuvable** : la clé `minfin-resultats-provisoires-2017-01` apparaît dans
  `annexe-dette-publique` et vient du catalogue tunisia-data. Elle manque dans `references.json`,
  aussi bien dans le précis que dans les repères, et le rendu affiche « minfin-…? ». Il faut ajouter
  la notice ou corriger la clé à la source.
- **Le test du CSV de correspondance** (clés bibliographiques, fichiers et ancres) n'a pas été porté
  depuis le précis.
- **`ar/a-propos` est plus court que le FR** : la traduction du précis date d'avant les sections FR
  récentes. Il faudra resynchroniser avec l'outillage de traduction (§ 3.2).
- **Les pages générales AR** autres que `index` et `a-propos` ne sont pas portées : dans le précis, ce
  sont des ébauches de 8 mots.
- Les étapes 1 (gel du précis), 3 (décisions sur les PR), 4 à 6 du § 4 restent à faire. Les
  étapes 1 et 3 demandent une décision humaine.
