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
