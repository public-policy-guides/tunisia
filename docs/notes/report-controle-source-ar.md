# Report vers l'édition AR — classes `.controle-source` (compensation), 18/12/2026

Chantier « tableaux bruts » (session socle). En français, 16 tableaux de `site/fr/compensation` portent
désormais la classe `.controle-source` sur leur légende (`{#tbl-… .controle-source}`) : pièces de
provenance d'une figure riche ou rapprochements de sources (tri : socle
`docs/notes/tri-tableaux-bruts-tunisie-compensation.md`, groupes A et B).

À reporter à l'identique dans `site/ar/compensation` (mêmes identifiants), par la session d'édition AR
après son commit en cours :

- `_carburants` : `carburants-beneficiaires`, `besoins-energie`, `prix-ministere`, `prix-ins`, `ajustements`
- `_depense` : `1971-1984`, `2003-2011`, `2012-2025`, `prevu-realise`
- `_institution` : `compte-caisse`
- `_electricite_gaz` : `eg-grilles-relais`, `eg-rapprochement`, `eg-cout-bad`
- `_exterieurs` : `bm-1982-1984`, `bm-1970-1984`, `fmi`

(préfixe `tbl-compensation-` partout). Ensuite : `uv run ppg-check-tables --record` (le cliquet
`tableaux-bruts.lock.yml` baisse de 16 ; il est à 247 au 18/12).

## Fiscalité, 19/12/2026

16 tableaux de `site/fr/fiscalite` portent la même classe (tri : socle
`docs/notes/tri-tableaux-bruts-tunisie-fiscalite.md`, groupes A, B et prévisions). À reporter dans
`site/ar/fiscalite` (préfixe `tbl-` ; la légende y est **au-dessus** du tableau) :

- `_depenses_fiscales` : `df-agregats`, `df-revisions`, `df-par-impot`, `df-par-impot-2022-2023`
- `_regimes_incitation` : `df-financiers`, `df-financiers-reperes`, `df-financiers-domaines`,
  `df-financiers-formes`, `df-financiers-domaines-complet`, `df-financiers-programmes`, `df-financiers-codes`,
  `df-foprodi`, `df-fonapra`, `df-ghazouani`
- `_contributions_conjoncturelles` : `ccj-previsions`
- `_taxes_fonds_speciaux` : `fst-fodec-previsions`

Le contrôle ne lit la légende placée au-dessus qu'à partir du socle `2a959eb` (correctif du 19/12) :
monter le socle (`uv lock --upgrade-package socle-socio-fiscal`) avant `ppg-check-tables --record`.
Cliquet à 231 au 19/12 (consigné avec le socle corrigé).

## Fiscalité, coupes courtes, 19/12/2026

5 tableaux de `site/fr/fiscalite` portent la classe `.tableau-prose` (groupe D du tri : coupes courtes ou
ponctuelles, lues comme de la prose). À reporter de même dans `site/ar/fiscalite` :

- `_droits_consommation` : `dc-emporter`
- `_tva` : `tva-suspension-dgi`
- `_regimes_incitation` : `ri-omc-2001`, `df-cout-2009-2011`
- `_depenses_fiscales` : `df-domaines`

Cliquet à 226 au 19/12 (socle `2a959eb`).

## Rémunérations publiques, 19/12/2026

13 tableaux de `site/fr/remunerations_publiques` sont classés (tri : socle
`docs/notes/tri-tableaux-bruts-tunisie-remunerations.md`, groupes A et C). À reporter dans
`site/ar/remunerations_publiques` (préfixe `tbl-`) :

- `.controle-source` : `_regime_indiciaire` `ugtt-2022` ; `_regime_statutaire_autonome` `statutaire-credits-registre`
- `.tableau-prose` : `_regime_conventionnel` `conventionnel-dirigeants-decomposition`, `conventionnel-montants-2026` ;
  `_regime_indiciaire` `ri-diplomates-poste`, `ri-ec-indemnites`, `ri-grille-reperes`, `ri-grille-fonctionnaires`,
  `ri-grille-temporaires`, `ri-grille-ouvriers` ; `_regime_marche_controle` `marche-controle-assurances-grille` ;
  `_regime_statutaire_autonome` `statutaire-effectifs`, `statutaire-recrutements`

Cliquet à 213 au 19/12.

## Fiscalité, barèmes et série des fonds spéciaux, 19/12/2026

Groupe C du tri fiscalité (barèmes légaux reproduits tels que publiés, en attendant leur datation au dispositif
puis `bareme_reel`) : 4 tableaux de `site/fr/fiscalite` portent `.tableau-prose`. À reporter dans
`site/ar/fiscalite` (préfixe `tbl-`) :

- `_impot_revenu` : `forfait-annexe-2-1990-services`, `forfait-annexe-2-1990-autres`, `forfait-annexe-2`
- `_contributions_conjoncturelles` : `ccj-banques`

`_taxes_fonds_speciaux` : le tableau `tbl-fst-serie` (1991-2025, trois colonnes) est remplacé en français par la
figure riche `fig-fst-serie` (module `site/fr/fiscalite/figures/fonds_speciaux.py`, libellés fr/ar déjà écrits ;
série `minfin-fonds-speciaux-tresor` snapshotée dans `data/seriescache/`). À reporter dans
`site/ar/fiscalite/_taxes_fonds_speciaux.qmd` : copier le module dans `site/ar/fiscalite/figures/`, même cellule, renvoi
`@tbl-fst-serie` → `@fig-fst-serie` dans la phrase qui précède, légende et note de lecture en arabe.

Cliquet à 208 au 19/12 (volume fiscalité fr : 0 tableau brut).

## Rémunérations publiques, grille des assurances, 19/12/2026

`_regime_marche_controle` : `tbl-marche-controle-assurances-dates` et `tbl-marche-controle-assurances-1983-1992`
(tableaux repliés de la chronologie de la convention) passent en `.controle-source` : provenance, texte par texte,
de la figure `fig-mt-cc-annexe-assurances` de l'annexe du volume « Le marché du travail ». Une phrase de renvoi
vers cette figure est ajoutée après la note du tableau `tbl-marche-controle-assurances-grille`. À reporter dans
`site/ar/remunerations_publiques/_regime_marche_controle.qmd` (classes et phrase).

Cliquet à 206 au 19/12.

## Rémunérations publiques : indemnité parlementaire en escalier (19/12)

`site/fr/remunerations_publiques/_fonctions_politiques.qmd` : nouvelle figure `fig-fp-indemnite-parlementaire`
(cellule `figtools.figure_escalier_csv`, relevé `releves/indemnite-parlementaire.csv`, dinars courants et de 2015 ;
trait interrompu de 1989 à novembre 2011 et après 2014 par des lignes `suppression`) ; le tableau
`tbl-fp-indemnite-parlementaire` passe en `.controle-source` (provenance de la figure) et sa note de lecture de 1967
est reformulée. À reporter en ar : relevé traduit (colonne `texte`), cellule, classe. Cliquet à 205 au 19/12.

## Rémunérations publiques : quatre escaliers et une provenance (19/12, matin)

Même méthode que l'indemnité parlementaire (relevé `site/fr/remunerations_publiques/releves/*.csv`, cellule
`figtools.figure_escalier_csv`, dinars courants et de 2015) ; plusieurs courbes par relevé (colonne `courbe`) :

- `_regime_marche_controle` : `fig-marche-controle-banques-grilles` (relevé `banques-grilles.csv`, bas et haut de la
  grille, 2012-2021, `jusqu_a=2021`) ; `tbl-marche-controle-banques-avenants-grilles` → `.controle-source`.
- `_regime_statutaire_autonome` : `fig-statutaire-magistrature-niveau` (relevé `magistrature-niveau.csv`, niveau
  calculé à chaque majoration, 1995-2028, trois grades ; `etiquettes_valeurs="extremes"`) ;
  `tbl-statutaire-magistrature-niveau` → `.controle-source` ; `tbl-statutaire-mil-solde` → `.controle-source`
  (registre texte par texte, sans figure : taux 1979-1987 incertains, décrets modificatifs non identifiés).
- `_regime_conventionnel` : `fig-conventionnel-dirigeants-representation` (relevé `dirigeants-representation.csv`,
  catégories G à C, 1978-2015 ; trou d'octobre 2006 à janvier 2014, fin au décret de 2015) ;
  `tbl-conventionnel-dirigeants-representation` → `.controle-source`.
- `_regime_indiciaire` : `fig-ri-emplois-fonctionnels-evolution` (relevé `emplois-fonctionnels-indemnite.csv`, sept
  emplois, 1972-2015 ; trous de juin 1983 à septembre 1990 et de septembre 1998 au décret suivant) ;
  `tbl-ri-emplois-fonctionnels-evolution` → `.controle-source`.

À reporter en ar : relevés traduits (colonne `texte`), cellules, classes. Cliquet à 200 au 19/12.

## Éducation et entreprises publiques (19/12)

Classes posées en fr (légende seule ; aucune donnée changée) — à reporter sur les tableaux ar homologues, s'ils
existent (pas de volume ar `education` ni `entreprises_publiques` au 19/12 : report sans objet pour l'instant).

- `.controle-source` (provenance de la figure citée) : `tbl-educ-boursiers` (`fig-educ-boursiers`),
  `tbl-educ-superieur-contribution-1997` et `-2016` (`fig-educ-superieur-contribution`), `tbl-educ-ministeres`
  (`fig-educ-depense-ministeres`), `tbl-educ-nature-educ` et `-sup` (`fig-educ-depense-nature`),
  `tbl-educ-enseignants` (`fig-educ-enseignants`), `tbl-educ-eleves-court` et `-annuel` (`fig-educ-eleves`),
  `tbl-ep-cdf` (`fig-ep-cdf`) ; `tbl-ep-cessions-ecarts` (rapprochement, sans figure).
- `.tableau-prose` : `tbl-educ-droits-inscription`, `-repas-lit`, `-credits-offices`, `-nature-fp`, `-programmes`,
  `-fp-cheque-programmes`, `-scolaire-cours` ; `tbl-ep-liste-rapports`, `-ttn-comptes-publies`,
  `-liquidateurs-{patrimoine-foncier,stock,creances,materiels,reste}`, `-editions`, `-restr-banques`,
  `-restr-transport`.

Cliquet à 172 au 19/12.

## Prestations sociales (19/12)

Classes posées en fr (légende seule) — à reporter dans `site/ar/prestations_sociales` (volume ar existant) :

- `.controle-source` : `tbl-nc-effectifs` (provenance de `fig-nc-beneficiaires`), `tbl-nc-enfants` et `tbl-nc-pib`
  (rapprochements de sources, sans figure).
- `.tableau-prose` : `tbl-ar-capital-deces-age`, `tbl-ar-versements`, `tbl-log-mef-ressources`, `tbl-log-mef-prets`,
  `tbl-nc-amg2-plafonds`, `tbl-nc-rentree-scolaire`, `tbl-nc-pnafn-arretes`, `tbl-nc-continuite`,
  `tbl-nc-suivi-projet`.

Cliquet à 160 au 19/12.
- (19/12, suite) `_non_contributives` : `fig-nc-familles-accueil` (relevé `releves/familles-accueil.csv`, deux aides,
  1997-2026, base 2023 : l'indice s'arrête en 2023) ; `tbl-nc-familles-accueil` replié en `.controle-source` ;
  le renvoi de la prose passe à la figure. Cliquet à 157.
- (19/12, suite) éducation `_aides` : `fig-educ-tarifs-pension` (relevé `releves/tarifs-pension.csv`, quatre tarifs,
  1966-1988, trait arrêté fin 1988 par une ligne de suppression : arrêtés postérieurs non relevés ; base 2023) ;
  `tbl-educ-tarifs-pension` replié en `.controle-source`. Cliquet à 156.
- (19/12, suite) éducation `_aides` : `fig-educ-cantines-credits` et `fig-educ-credits-bourses` (module
  `figures/fig_educ_credits_aides.py`, figdata extraits de `fig_educ_aides_dinars_constants.csv`, qui gagne les
  bourses à l'étranger) ; `tbl-educ-cantines-credits` et `tbl-educ-credits-bourses` repliés en `.controle-source`.
  Cliquet à 154.
- (19/12, suite) prestations `_logement_social` : `fig-log-previsions` (relevé `releves/log-previsions.csv`, module
  `figures/logement_previsions.py`, dinars courants et de 2025, arrondi commercial comme le tableau) ;
  `tbl-log-previsions` replié en `.controle-source` ; deux renvois de la prose passent à la figure. Cliquet à 153.
- (19/12, après-midi) compensation, fin du volume fr : les grilles datées avaient déjà leur figure en escalier
  (prix courants et 2025) ; les tableaux en sont la provenance → `.controle-source` + « Provenance de la @fig-… » à
  la légende : `_carburants` `prix-arretes`, `prix-one` (→ `fig-compensation-prix-pompe`) ; `_electricite_gaz`
  `eg-mt-jo`, `eg-mt-1994`, `eg-mt-2004`, `eg-mt-2014` (→ `eg-tarifs-mt`), `eg-ht-jo`, `eg-ht-1994`, `eg-ht-2004`
  (→ `eg-tarifs-ht`), `eg-cout-2008-2012` (→ `eg-cout-prix-kwh`), `eg-cout-one` (→ `eg-cout-prix-kwh` et
  `eg-cout-prix-gaz`) ; `_produits_base` `charges-produits` (→ `par-produit`) ; `_transport` `transport-tarifs-reperes`
  (→ `transport-tarifs-arretes`), `transport-ins` (→ `transport-tarifs`), `transport-scolaire`
  (→ `transport-abonnements-prix`). `.tableau-prose` : `eg-recette-moyenne`, `produits-2009-2011`, `bm-2013`
  (`_incidence`), `transport-comptes`. Compensation fr : 0 tableau brut. Cliquet à 134.
- (19/12, après-midi) environnement : `_depense` `env-transferts` (→ `fig-env-transferts`), `env-onas-concordance`
  (rapprochement de deux annexes) en `.controle-source`, `env-mission` en `.tableau-prose` ; `_depollution`
  `env-fodep-previsions` (→ `fig-env-fodep`), `env-esthetique-previsions` (→ `fig-env-esthetique`) en `.controle-source`.
  Marché du travail : `_politiques_emploi` nouvelle `fig-mt-pe-fne-lf` (relevé `releves/fne-lf.csv`, module
  `figures/fne_budget.py`, dinars courants et de 2025) et `tbl-mt-pe-fne-lf` en `.controle-source` ; `mt-pe-fne-postes`,
  `mt-pe-contrats`, `mt-pe-indemnites` en `.tableau-prose` ; `_negociations` `mt-non-couverts` en `.tableau-prose`
  (majorations par round, en fourchettes : pas une série de niveaux). Cliquet à 124.
- (19/12, après-midi) petits volumes fr. `.tableau-prose` : cotisations `_maladie` `amu-rsna`, `amu-regimes`,
  `_pensions` `pensions-rsna`, `quote-part-rsna` (taux courts, colonnes de texte et de lecture) ; santé `_histoire`
  `sante-histoire-structures`, `-personnel` ; retraites `_secteur_public` `cnrps-rav-financement`, `-excedents`,
  `-departs` ; transport `_aerien_maritime` `transport-am-sonotrak`, `-ommp`, et `_depense` deux tableaux sans légende
  (crédits par nature 2017-2021, crédits 2011-2013) entourés de `::: {.tableau-prose}` ; finances locales
  `_transferts` `fl-fccl-prelevements`, `fl-fccl-criteres`, `fl-perequation-base` ; agriculture `_depense` tableau
  sans légende 2014-2018 entouré de `::: {.tableau-prose}` ; informel `_estimations` `inf-est-femmes-salaires`.
  `.controle-source` : échanges `echanges-facon`, `echanges-d7` (passage et rapprochement) ; investissement
  `invest-etat-rubriques` (passage du budget aux comptes) ; santé `sante-histoire-cnss` (extrait de la série tracée au
  livre Retraites, lien `../retraites/index.html#fig-effectifs-cnss` ajouté à la légende). Cliquet à 102.
- (19/12, après-midi) pages de contrôle interne `dev-qa-{annees,d61,d62,d62-fin,secteurs,tva}.qmd` : corps entouré de
  `::: {.controle-source}` (pages hors menus ; pas de pendant ar connu). Annexes : `annexe-pib` `pib-ecart-1983-1997`,
  `pib-ecart-1997-2015` (→ `fig-pib-bases`), `pib-base-2015-retropole` ; `annexe-budget-etat` `bud-confisques`
  (bouclage du déficit) en `.controle-source`. Reste `bud-recettes-execution` (pas de figure : vue « recettes » à
  ajouter à `fig-bud-execution`). Cliquet à 86.
- (19/12, après-midi) rémunérations : `_regime_statutaire_autonome` `statutaire-credits` (années repères, calcul en
  dinars de 2015) et `index` `remu-effectifs-autorises` (six lois de finances) en `.tableau-prose`. Cliquet à 84.
- (19/12, fin d'après-midi) `annexe-budget-etat` : nouvelle `fig-bud-recettes-execution` (fonctions
  `vues_execution_recettes`/`table_execution_recettes` de `figures/annexe_budget.py`, libellés fr/ar ; série
  `budget-recettes-vote-realise`, entrée ajoutée au catalogue figé) ; `tbl-bud-recettes-execution` en
  `.controle-source`. Cliquet à 83.
- (19/12, soir) éducation `_aides` : `educ-pret-montants` en `.tableau-prose` (décision de l'utilisateur : la nomenclature
  des niveaux change à chaque arrêté, aucune correspondance établie par les textes). Cliquet à 82.
