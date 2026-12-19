# Backlog — bascule du volume caisses (précis → reperes/socle)

État : volume caisses basculé dans `site/` (chapitres `_caisses_index.qmd`, `_histoire.qmd`,
`_statut_cadre.qmd`, `_comptes_regimes.qmd`, `_etat_caisses.qmd`, `_comptes_longue_periode.qmd` ;
annexe `_chronologie.qmd`), ajouté au `_quarto.yml` comme partie « Caisses » + annexe. Build OK
par `uv run ppg-render --root . --site site --strict` : **références OK (992 admissibles)**,
**0 citation `[?]`** et **0 renvoi croisé non résolu** dans les 7 pages caisses, **0 mention
« openfisca » dans tout le publié** (`grep` sur `site/_site/**/*.html`). `uv run --extra dev
pytest -q` : 3/3 (identité références + barèmes + dispositif IRPP).

Recopie **verbatim** du précis `precis/fr/caisses/`. Seule retouche : neutralisation d'une
mention du modèle dans un commentaire HTML tenu à la main de `_etat_caisses.qmd`
(`openfisca/openfisca-tunisia#474 … #475` → `réf. interne`). Les mentions « tunisia-data »
(entrepôt de données, non le modèle) des docstrings des modules de figures sont conservées, comme
pour retraites — code/docstrings, non publiés.

## Réutilisé sans extension

- **Shim figtools inchangé.** Les 7 fonctions `figtools.*` appelées par les chapitres et les 7
  modules `site/figures/` caisses (`series`, `figure_tabs`, `infobulle`, `marque_rupture`,
  `fig_text`, `apply_lang_font`, `lang`) existent déjà dans `site/figtools.py`. **Aucune fonction
  figtools manquante** — rien à remonter vers `socle.vues`. Les chapitres caisses n'utilisent
  **pas** `openfisca_tables` (aucun tableau engendré).
- **Séries déjà présentes.** Les 8 séries utilisées (`cnss-retrospective-ressources-emplois`,
  `cnss-produits-charges-techniques`, `cnss-resultat-exercice`, `cnrps-ratios-charges-produits`,
  `cnrps-ue-jumelage-2021`, `ins-comptes-organismes-securite-sociale`, `lf-tableau-a-caisses`,
  `irpp-ratios`) étaient déjà dans `data/seriescache/` (copie en bloc du précis), octet-identiques,
  avec leur provenance dans `catalog.snapshot.yml`.
- **Tables : aucune.** Le volume caisses n'a pas de dossier `tables/` dans le précis et n'inclut
  aucun `tables/*.md`. Rien à snapshoter, `cmp` sans objet (0/0).

## Références et glossaire

- **References.** 48 clés de bibliographie manquantes ajoutées depuis
  `precis/fr/caisses/references.json` (38 citées dans le texte + 10 issues de la provenance des
  séries de figures — `lf-1985…1992`, `lf-2002`, `mas-pap-2025`, `mas-rap`). Dédoublonnage par
  `id`, les 944 entrées préexistantes intactes → **992**. `test_identite_precis.py` étendu
  (`SECTIONS += [CAISSES]`) : les ajouts sont vérifiés verbatim vs le précis.
- **Glossaire.** 16 notions ajoutées à `glossaire.yml` (7 des 23 ancres `#g-…` du volume
  préexistaient : cnss, cnrps, cnam, cavis, css, rsa, rsaa). Converties du format précis au format
  socle (FR seul ; `ar` et `source_definition` retirés — `socle.glossaire` ne rend ni les
  références ni la source de définition). Les 23 ancres `#g-…` résolvent (0 lien mort).

## Reports / lacunes

1. **Liens inter-volumes morts.** `_caisses_index.qmd` et les chapitres renvoient à des volumes
   non basculés (`../cotisations_sociales/…`, `../retraites/…`, `../prestations_sociales/…`) et aux
   pages de site `../index.html`, `../a-propos.html`, `../annexe-pib.html` : rendus, mais pointent
   dans le vide. Même situation que la bascule retraites (point 1).
2. **TODO du précis repris verbatim.** Commentaires `<!-- TODO (documentaliste / rédacteur /
   bibliographe) -->` recopiés tels quels (CSS datée, transferts CNRPS à sourcer, répartition du
   compte de diversification, relecture des originaux papier) — travail documentaire côté précis.
3. **`number-depth: 4`** du dépôt (vs 5 au précis) : titres de niveau 5 non numérotés ; sans
   incidence sur les renvois (`@sec-…` par identifiant).
4. **Référence perdue à la conversion du glossaire.** Le `source_definition` (ex. `loi60-30` pour
   `cnss`) des entrées précis n'est pas repris — conforme au parti retraites/fiscalité, puisque
   `socle.glossaire` ne l'affiche pas.
