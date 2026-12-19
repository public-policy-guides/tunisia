# Jargon du texte engendré — étape 7 du helper de section (2026-12-07, non commité)

Suite de `backlog-anti-jargon.md` (§ « Jargon du texte engendré »). `ppg-check-jargon` sur le
site assemblé : **399 → 1** tournure. Détail et méthode :
`socle-socio-fiscal/docs/notes/plan-helper-section-dispositif.md`, « Étape 7 ».

## Fait (non commité, à relire)

- `data/reserves-lecteur.yml` : 74 règles (« lu à l'image » → « saisi à la main », « couche
  texte » → « texte numérique / du document », « non lu / non transcrit / dépouillé » → « non
  repris », dates de saisie retirées ; aucun fait retiré) ; `data/seriescache/catalog.snapshot.yml`
  régénéré (`uv run python scripts/reserves_lecteur.py`, `--verifier` OK).
- `site/fr/series-longues.qmd` + `figures/series_longues.py` (`COLONNES_RECETTES` : onglet
  « Données » sans `lecture` ni `page_fichier` ; exige le socle portant `colonnes_table`).
- `compensation/figures/compensation.py` : `_texte()` — `_lisible` ne s'appliquait plus depuis
  pandas 3 (colonnes `str`) ; deux références de prix (1997, 1998) réécrites. Les tableaux de la
  compensation perdent donc aussi leurs backticks.
- `figures/annexe_budget.py`, `annexe-budget-etat.qmd`, `transport/index.qmd` (« dépouillés » →
  « tirés »), `entreprises_publiques/_secteur_financier.qmd` (×4), `retraites/_secteur_public.qmd`,
  `retraites/figures/taux_equilibre.py` (docstring), `fiscalite/figures/timbre_montants.py`,
  `finances_locales/figures/finances_locales.py`, `prestations_sociales/figures/logement.py`
  (colonne « Édition » = langue seule), `education/figdata/fig_educ_scolaire_{flux,bac}.csv(.yml)`
  (mentions de fabrication retirées) et trois sidecars régénérés par `fig_educ_*_montants.py` /
  `fig_educ_aides_dinars_constants.py`.
- Rendu fr (`ppg-assemble`, socle local `--with-editable`), recette OK, pytest 89 OK. Golden :
  seule `series-longues` régresse en cellules (4683 → 4239 = colonnes retirées, attendu).

## Reste

- `retraites/_secteur_prive.qmd` l. 691 : « aucune donnée n'a été retrouvée » → « on ne dispose
  d'aucune donnée » (fichier modifié par la session de l'édition arabe : non touché).
- ~~Relever le verrou du socle, recapturer le golden~~ : fait le 2026-12-07. `uv.lock`
  69a7fee → d8f8f11 ; golden recapturé au format 2 (346 pages ; apostrophes normalisées dans les
  titres ; cellules en baisse de quelques unités sur les pages à figures — colonnes de fabrication
  retirées de l'onglet « Données » — et `series-longues` 4683 → 4236) ; pytest 89 OK. L'édition arabe
  est suspendue (clé Gemini) : ses fichiers (`socle.toml` `[traduction]`, `site/ar/*.html`, notes et
  script AR) restent hors commit ; `site/fr/retraites/_secteur_prive.qmd` (titres `.unnumbered`) part
  avec le rendu FR qui en dépend. Commit à faire (git bloqué dans la session du 2026-12-07).
- Édition arabe : `site/ar/series-longues.qmd` construit sa table à part (colonne `lecture` à
  retirer de même) ; motifs arabes du contrôle non écrits (socle).
- Remonter à tunisia-data : un champ lecteur distinct pour `caveats`/`perimetre` éviterait ces
  réécritures (déjà noté dans `backlog-anti-jargon.md`).
