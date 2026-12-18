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
