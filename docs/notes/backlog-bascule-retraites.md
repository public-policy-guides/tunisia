# Backlog — bascule du volume retraites (précis → reperes/socle)

État : volume retraites basculé dans `site/` (chapitres `_retraites_index.qmd`,
`_secteur_public.qmd`, `_secteur_prive.qmd`, `_regard_banque_mondiale.qmd`, include
`_encadre_caisses.qmd`), build OK par `uv run ppg-render --root . --site site --strict`.
Tables snapshots octet-identiques au précis (24/24, vérifié par `cmp` et par
`tests/test_identite_precis.py`), 0 citation `[?]` et 0 renvoi croisé non résolu dans les
pages retraites, 0 mention « openfisca » dans le publié. Références OK (944 admissibles).

Recopie **verbatim** du précis `precis/fr/retraites/`. Seules retouches : neutralisation des
mentions du modèle (`openfisca-tunisia 0.1xx` → `paramétrage interne` dans deux commentaires
HTML tenus à la main ; `voir openfisca-tunisia#438 et #459` → `voir réf. interne` dans une
phrase de `_secteur_prive.qmd`). `import openfisca_tables as ot` conservé (code, non publié,
comme pour la fiscalité).

## Ce qui a été réutilisé sans extension

- **Shim figtools/_helpers inchangé.** Toutes les fonctions `figtools.*` appelées par les
  chapitres et les 9 modules `site/figures/` du volume (`series`, `register_provenance`,
  `figure_tabs`, `figure_escalier`, `serie_escalier`, `marque_rupture`, `fig_text`,
  `apply_lang_font`, `lang`) existent déjà dans `site/figtools.py`. `ot.markdown_avec_legende`
  existe dans `site/openfisca_tables.py`. **Aucune fonction figtools manquante rencontrée** —
  rien de nouveau à remonter au socle au-delà de ce que note déjà le backlog fiscalité.
- **Séries déjà présentes.** Les 16 séries utilisées (cnss-effectifs, caisses-effectifs-minfin,
  cnss-*-taux-equilibre, cnrps-taux-equilibre, retraites-*, rsna-actualisation-salaires,
  ipc-longue-periode…) et leurs `.liens.fr.yml` étaient déjà dans `data/seriescache/` (copie
  en bloc du précis). 5 séries de droit codé sont déclarées par `register_provenance` dans les
  modules de figures (pas d'entrée snapshot requise).

## Reports / lacunes à traiter

1. **Liens inter-volumes morts.** Les chapitres renvoient en Markdown à des volumes non
   basculés : `../cotisations_sociales/…`, `../caisses/…`, « Prestations sociales »,
   « Les rémunérations dans le secteur public », et aux pages de site `../index.html`,
   `../a-propos.html`, `../annexe-pib.html`. Ces liens sont rendus mais pointent dans le vide
   tant que ces volumes/pages ne sont pas basculés.

2. **Onglet « Base législative » des tableaux absent, par choix.** Les `tables/*.liens.yml`
   du précis (qui renvoient à l'explorateur de paramètres du modèle,
   `parameters.tn.tax-benefit.org`) n'ont **pas** été copiés, pour ne pas exposer le modèle :
   `markdown_avec_legende` n'émet donc pas l'onglet « Base législative » sous les 24 tableaux
   retraites. Même parti que la fiscalité. (Les figures en escalier, elles, gardent leur onglet
   « Base législative » via `base_legislative` et les `.liens.fr.yml` de `data/seriescache/`,
   dont les URL `tax-benefit.org` sont déjà publiées côté fiscalité — pattern établi du dépôt.)

3. **Glossaire fiscalité toujours incomplet (lacune fiscalité, pas retraites).**
   `glossaire.yml` ne porte que le sous-ensemble IRPP + les **61 notions retraites ajoutées
   ici** (toutes les ancres `#g-…` du volume retraites résolvent). Les termes propres à la
   fiscalité (TVA, droits de douane…) n'y sont toujours pas : `ppg-render` régénère
   `_glossaire.qmd` depuis `glossaire.yml`, donc leurs infobulles/liens restent cassés dans les
   pages fiscalité — voir `backlog-bascule-fiscalite.md`, point 2, à traiter en même temps.

4. **TODO du précis repris verbatim.** Les commentaires `<!-- TODO (documentaliste / rédacteur)
   -->` du précis (articles à lire, histoire d'avant 1959, coordination des régimes, comptes
   individuels de 2019, etc.) sont recopiés tels quels ; ils décrivent le travail documentaire
   restant côté précis, non côté bascule.

5. **Profondeur de numérotation.** `_quarto.yml` du dépôt est à `number-depth: 4` quand le
   livre retraites du précis est à 5 : les titres de niveau 5 (rares) ne sont pas numérotés.
   Sans incidence sur les renvois (`@sec-…` par identifiant).

6. **`.gitignore` corrigé.** La règle `site/figures/` ignorait les **modules Python source**
   des figures (les PNG générés vont dans `site/_fig/`, désormais ignoré à leur place). Sans ce
   correctif, le build publié (CI/Pages) aurait manqué tous les modules de figures des deux
   volumes.

## État du dépôt au moment de la bascule

Le `HEAD` précédent (`b799e65`) ne contenait que le squelette IRPP ; le volume fiscalité complet
était présent sur le disque mais **non commité**. Le commit de la bascule retraites verse donc
l'ensemble de l'état de travail (volumes fiscalité + retraites + correctif `.gitignore` + test
d'identité étendu aux deux volumes). Les artefacts générés au rendu (figdata, PNG `_fig`) ne
peuvent plus être séparés par volume, d'où ce commit unique.
