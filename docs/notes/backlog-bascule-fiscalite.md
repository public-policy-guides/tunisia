# Backlog — bascule du volume fiscalité (précis → reperes/socle)

État : volume fiscalité (13 chapitres + 2 annexes) basculé dans `site/`, build OK par
`uv run socle-rendre --racine . --site site`. Tables snapshots byte-identiques au précis
(0/40), 0 citation `[?]`, 0 mention du modèle dans le publié, 78 figures + 42 figdata rendus.

## Reports / lacunes à traiter

1. **figtools reste l'outillage local copié, pas un shim socle.** `site/figtools.py`,
   `openfisca_tables.py`, `tarifs.py`, `dinars_constants.py`, `taux_bareme.py`, `bic_regimes.py`
   et le paquet `site/figures/` sont des copies verbatim du précis (seul `_CACHE` repointé vers
   `data/seriescache/`). Le vrai travail de bascule — réécrire `figtools.figure_tabs` et la
   famille `figure_escalier` comme shim mince au-dessus de `socle.quarto` — reste à faire.
   `socle.quarto.figure_tabs` ne couvre aujourd'hui que le squelette 3 onglets (table Markdown
   statique) ; il manque : onglet Données **itables** + export, figdata sourcé
   (`write_figdata`, provenance commentée), infobulles SVG, onglet « Base législative »
   (`base_legislative` lisant `<série>.liens.<lang>.yml`), la famille escalier
   (`fig_escalier`, `constants_escalier`, `figure_escalier`), `source_line/bloc_source`,
   `source_details`. → candidats à remonter dans `socle.quarto` / `socle.cache`.

2. **`glossaire.yml` racine non régénéré.** Le glossaire publié vient du `_glossaire.qmd`
   copié verbatim (rend correctement) ; le `glossaire.yml` racine (tooling socle.dispositif)
   garde encore le sous-ensemble IRPP. À étendre au glossaire fiscalité complet depuis
   `precis/glossaire.yml` (sous-ensemble FR des termes utilisés) sans casser les tests IRPP.

3. **Dépendances ajoutées** à `pyproject.toml` (extra `site`) : `itables`, `pyyaml` —
   requises par le figtools copié. Un shim socle pur les rendrait inutiles.

4. **`references.bib` non repris** : la bibliographie publiée est le `references.json` fusionné
   (fiscalite 319 + commun fr 613 = 932 entrées). Le `../references.bib` (4 Ko) du précis n'a
   pas été intégré ; vérifier qu'aucune clé citée n'y vit exclusivement (build : 0 `[?]`, donc
   a priori rien de manquant).

5. **Collision de noms `tarifs`** : `site/tarifs.py` (module) coexiste avec `site/tarifs/`
   (données CSV). Fonctionne (le module régulier prime sur le namespace package) mais fragile ;
   à surveiller si l'ordre d'import change.

6. **`irpp.qmd` (page socle manuelle) retirée** du `_quarto.yml`, remplacée par
   `_impot_revenu.qmd` du précis. Le fichier reste sur disque, non référencé.

7. **Séries budgétaires coloniales (1891-1969)** — fichiers du papier « Fiscal Capacity and Dualism
   in Colonial States » (Cogneau, Dupraz, Mesplé-Somps, JEH 2021), reçus des auteurs le 07/12/2026 et
   rangés hors dépôt (dossier de données de la diffusion). **Licence acquise le 08/12/2026** (D. Cogneau, par mail) :
   reprise des séries sous CC BY-SA 4.0 en citant l'article JEH 2021 et le dépôt openICPSR 133361 ; FrEmpireMiliSub.dta
   reçu le même jour. Recoupement Tunisie avec les comptes publiés (sources-afrique-ouest, backlog-cogneau-tunisie.md) :
   pas d'omission notable ; mais leurs « recettes fiscales » rangent timbre et enregistrement (16-25 % des impôts) en
   monopoles → corriger avant tout usage pour la structure de l'impôt ; 1924-1925 tirées du budget prévisionnel ;
   série publiée continue 1893-1955 sourcée page par page disponible (feuille « Série publiée 1893-1955 »).
   `FrEmpirePubFin.xlsx` : Tunisie, 74 années de 1891 à 1969, dépenses par fonction, recettes par
   type d'impôt, subventions, emprunt, population, déflateur, PIB par tête (F 1937 PPA, par tête) ;
   `FrEmpirePersonnel.xlsx` : effectifs et salaires publics, 5 années. À intégrer au compte des APU
   reconstruit une fois l'autorisation obtenue ; sources primaires en bonne partie sur Gallica.
