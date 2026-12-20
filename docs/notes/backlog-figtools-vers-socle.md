# Backlog — éliminer `site/figtools.py` (+ copies) au profit du socle

> **✅ FAIT (portage riche + dédup).** La version RICHE vit au socle dans un **nouveau** module
> `socle.figtools_riche` (cohabitation stricte : `socle.vues`/`quarto`/`frise`/`cache` intacts,
> leurs tests verts). `site/figtools.py` et `site-ar/figtools.py` sont des **shims de 45 lignes**
> (`from socle.figtools_riche import *` + injections langue/cache/police/IPC/en-tête figdata) ;
> `_helpers.py` ramené à 58 lignes (table/tableau_onglets délégués à `socle.vues`, barèmes IRPP
> conservés). Builds FR+AR **identiques** (ppg-verify sur 5 pages/langue), **zéro figdata**
> modifié (identité à l'octet). ⚠️ `pyproject.toml` pointe TEMPORAIREMENT le socle en
> `{ path = "../../socle-socio-fiscal", editable = true }` : **rebasculer sur la source git** après
> que l'humain aura relu et poussé le socle.


État (constat vérifié, aucun code modifié) : la bascule `site/figtools.py` →
`from socle.figtools import *` **n'est pas faisable à rendu constant sans porter d'abord
~900 lignes dans le socle et trancher deux questions d'architecture**. La prémisse « seul
l'i18n manque » est fausse.

## Ce qui est déjà couvert par le socle

`socle.vues` / `socle.quarto` : `table`, `tableau_onglets`, `series`/`meta` (sur `socle.cache`),
`download_button`, `bloc_source`/`source_line`/`notices_source`, `register_provenance`,
`base_legislative` (délègue à `dispositif`). `socle.frise` : famille escalier **pure**
(`abscisse_date`, `etats_escalier`, `valeur_escalier`, `moyenne_annuelle_escalier`,
`serie_escalier`, `fig_escalier`, `fig_escalier_constants`, tables, `marque_rupture`).

## Ce qui MANQUE au socle (bloquant la bascule — cf. `socle/docs/notes/a-remonter-dans-le-socle.md`)

1. **API divergente de `figure_tabs`.** Tunisie : `figure_tabs(fig, df, *series_ids, slug=,
   caption=, …)` (df pandas, vues multiples, itables, figdata, source_details, infobulles).
   Socle : `figure_tabs(fig, table_md: str, *, slug, caption, series_ids=(), disp=None)`
   (délègue à `quarto.figure_tabs`, bien plus pauvre). Signatures incompatibles ; 120 appels
   TN à la forme riche.
2. **i18n de rendu** : `lang()`, `t()`/`_UI`, `apply_lang_font` (police NotoNaskhArabic +
   repli DejaVu), `fig_text` (reshaping + bidi), `infobulle` (100 appels) — absents du socle.
3. **`write_figdata`** + `date_deja_inscrite` (figdata sourcé, en-tête de provenance, non-redatage
   byte-identique, sidecar .yml) — absent.
4. **Rendu itables** (datatable scrollable, export CSV/Excel) + **infobulles SVG** en ligne
   (`_svg_avec_infobulles`, `_image_vue`, `onglet_graphique`, `noms_des_vues`, vues multiples) — absent.
5. **`source_details`** (onglet Sources détaillé : lien web via `_ref_index`→`references.json`,
   fiche, périmètre, unité, base PIB, réserves) ; **repli des sources** (`SEUIL_REPLI_SOURCES`,
   `titre_sources_repliees`) — absents.
6. **`base_legislative` riche** : TN lit `_seriescache/<série>.liens.<lang>.yml` ; le socle lit un
   `dispositif`. Sources différentes.
7. **Orchestration escalier** `figure_escalier` / `fig_escalier_constants` (appellent le `figure_tabs`
   riche) : le socle note l'avoir **volontairement non porté**.

## Deux décisions d'architecture à trancher (humain) avant de porter

- **Q3 (cache)** : adopter le format **riche** `_seriescache` (`catalog.snapshot.yml`,
  `.liens.<lang>.yml`, CSV à colonnes libres) dans le socle, OU garder `socle.cache` simple
  (periode/valeur/base/source) et convertir ? `write_figdata`/`meta`/`series`/`base_legislative`
  fidèles **exigent** le format riche.
- **`figure_tabs` canonique** : la version riche TN remplace-t-elle la version simple de
  `socle.vues`/`socle.quarto` (utilisée par SN/CI/ML, **verrouillée par les tests** du socle,
  non vérifiable depuis ce dépôt) ? Sinon, cohabitation (p. ex. module `socle.figtools` riche +
  `socle.vues` simple conservé).

## Plan recommandé (quand décidé)

1. Trancher Q3 + canonicité `figure_tabs`.
2. Porter dans le socle (paramétré : résolveur `lang()` injectable, chemin de police AR injectable,
   dossier de cache en argument, `references.json` générique) : i18n, `write_figdata`, rendu
   itables+infobulles SVG, `source_details`, repli sources, `base_legislative` liens-yml, le
   `figure_tabs` riche et l'orchestration escalier. Tests verts + ruff. **Ne pas casser**
   `socle.vues`/`socle.quarto`/`socle.frise` existants ni leurs tests.
3. Côté `reperes-tunisie` : `pyproject` bascule TEMPORAIRE de `socle-socio-fiscal` sur
   `{ path = "../../socle-socio-fiscal", editable = true }`, `uv sync`.
4. `site/figtools.py` → `from socle.figtools import *` + reliquat TN (détection `-ar`, chemin police,
   `IPC_ESCALIER`, `_UI` surchargé). Idem `site-ar/figtools.py`. `_helpers.py` → `socle.vues`.
5. Garde-fou d'identité : avant/après, rendre `--strict` FR+AR, comparer pages clés via
   `ppg-verify --type rendu` (impôt-revenu FR, un chapitre caisses, l'arabe correspondant).
   Identité byte/contenu exigée.
6. Après push du socle par l'humain : rebasculer `pyproject` sur la source git.

## Rappel

- `site/figtools.py` et `site-ar/figtools.py` ne diffèrent QUE par `lang()` (AR détecte aussi
  le suffixe `-ar`). `_helpers.py` FR/AR identiques ; `_helpers.py` est déjà sur le socle
  (`socle.bareme`/`openfisca_params`), seul l'irréductible IRPP (barèmes datés) y reste.

## Figures riches partout (10/12/2026)

- [x] Contrôle `figures_riches` (socle e908928) : seules 2 figures signalées sur 272 pages rendues, deux schémas
  HTML sans données dans `site/fr/sante/_couverture.qmd` (#fig-sante-perimetres, #fig-sante-comptes-institutions).
  Classe `.figure-schema` ajoutée (non commité, arbre partagé avec la session arabe).
- [ ] Après la session arabe : tirer origin/main, `uv lock --upgrade-package socle-socio-fiscal` (≥ e908928), rendre le
  volume santé, golden, `ppg-verify-all` (figures_riches : 0), commit puis déploiement sur accord.

## Reversé du backlog du socle (D20, 20/12/2026 ; source : socle-socio-fiscal/docs/notes/a-reverser-aux-guides-2026-12-20.md)

#### 4. Copies locales d'onglet itables (reste de L. 1307, « Adoptions ») — cible `docs/notes/backlog-figtools-vers-socle.md`


- [ ] À reverser : « 3 copies locales d'onglet itables à remplacer par le composant du socle
  (`figtools_riche.tableau_tabs_md` / `quarto.figure_tabs(None, df)`) :
  `entreprises_publiques/figures/carte_controle.py`, `education/figures/fig_educ_scolaire.py`,
  `fig_educ_depense.py` » (relevé du 2026-12-12, non revérifié le 21/12).
