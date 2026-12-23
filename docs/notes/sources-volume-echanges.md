# Sources du volume « Les échanges extérieurs » (lot 4, décembre 2026)

Le volume passe de la présentation seule à trois chapitres : `_commerce.qmd`,
`_balance_paiements.qmd`, `_reste_du_monde.qmd`. La présentation (`index.qmd`) est raccourcie ;
son contenu est déplacé, sans perte, dans les chapitres.

## Ancres

Toutes les ancres de l'ancienne présentation sont conservées : `#sec-echanges-presentation`,
`#sec-echanges-plan` (dans `index.qmd`) ; `#sec-echanges-familles`, `#sec-echanges-facon`
(dans `_commerce.qmd`) ; `#sec-echanges-comptes` (devient le titre du chapitre
`_reste_du_monde.qmd`), `#sec-echanges-p61`, `-p71`, `-p62`, `-p72`, `-d1-recue`, `-d1-versee`,
`-redevance-gaz` (remontée du niveau 3 au niveau 2), `-d7-versee`, `-d75-recue` ; `#fig-echanges-familles`,
`#tbl-echanges-facon`, `#tbl-echanges-d7`, `#tbl-echanges-passage`. Les pages changent : un lien
externe vers `echanges/index.html#sec-echanges-facon` doit viser `echanges/_commerce.html#…`.
Nouvelles ancres : `#sec-echanges-commerce`, `-regimes`, `-bdp`, `-bdp-presentations`,
`-mbp5-mbp6`, `-solde-courant`, `-envois`, `-change`, `-passage`.

## Séries utilisées (relevés dans `site/fr/echanges/releves/`, copiés de tunisia-data)

| Relevé | Série tunisia-data (fichier) | Source citée | Période |
|---|---|---|---|
| `commerce-regime-1998-2023.csv` | `ins-commerce-exterieur-par-regime` (`data/processed/ins-publications/commerce_exterieur_par_regime_1998_2023.csv`) | `ins-annuaire`, tableau 14.2 | 1998-2023 |
| `bdp-ra-1978-1996.csv` | `bct-ra-bdp-1978-1996` (`data/processed/bct/bct_ra_bdp_1978_1996.csv`, `retenu`, source `ra`) : paiements courants, revenus du travail | `bct-ra-1982` … `bct-ra-1996` (colonne `cle`) | 1978-1996 |
| `bdp-mbp5-1994-2021.csv` | `bct-balance-paiements-mbp5` (`bct_balance_paiements_mbp5.csv`, `retenu`, occurrence 1) : recettes et dépenses courantes, marchandises FOB, économies sur salaires, tourisme, redevance gaz, transferts unilatéraux, revenus du capital ; solde = recettes − dépenses, calculé | `bct-balance-paiements` | 1994-2021 (solde dès 1995) |
| `bdp-mbp6-2019-2024.csv` | `bct-balance-paiements-mbp6` (`bct_balance_paiements.csv`, dernière édition par année) : compte courant, biens et services, revenus primaire et secondaire, voyages, transferts personnels, envois de fonds | `bct-bdp-2022`, `-2023`, `-2024` | 2019-2024 |
| `change-dinar-usd-1960-2025.csv` | `change-dinar` (`data/processed/banque-mondiale/change_dinar.csv`) | `wb-wdi` | 1960-2025 |

Déjà en place avant ce lot : `echanges-rapprochement` (figure des trois familles), le module
`scripts/passage_comptes.py` et les encadrés `site/fr/encadres-comptes/*.md` (passage aux comptes).
Le PIB des parts calculées vient de `data/seriescache/pib-courant-par-base.csv` (bases 1983, 1997,
2015 ; segments 1992-1996, 1997-2009, 2010-2024).

Faits de méthode repris de la fiche `tunisia-data/sources/bct-balance-paiements.md` et du
catalogue : raccord MBP5/MBP6 (`bct_bdp_raccord_mbp5_mbp6.csv`, écart des crédits courants −26,8 %,
−26,3 %, −25,1 % en 2019-2021) ; postes raccordés exactement ; écart des économies sur salaires
aux envois de fonds (−1 018,3 à +182,6 MD) ; raccord RA / publication 106 (284 valeurs sur 310) ;
RA / MBP5 1994-1996 (paiements courants 50 à 88 MD). Note de la BCT : `bct-bdp-2022`, pp. 68-71.

## Ruptures

- Balance des paiements : quatre présentations non chaînées (RA 1965-1977 ; RA et publication 106
  1978-1996 ; MBP5 1994-2021 ; MBP6 2019-2024). Tracées côte à côte, jamais raccordées.
- Envois de fonds : libellés « économies sur salaires » (1978-1979), « revenus du travail »
  (1980-1986), « revenus de facteurs » (1984-1992, travail et capital mêlés, non tracés),
  « économies sur salaires » MBP5, « envois de fonds des travailleurs » MBP6.
- Commerce par régime : révision du seul régime off shore en 2004-2005 ; deux segments 1998-2003
  et 2004-2023.
- PIB : parts par segments de base ; aucune part avant 1992.

## Lacunes

1. Glossaire : pas d'entrée pour FOB, CAF, travail à façon (services de fabrication), balance des
   paiements, MBP5/MBP6, revenu primaire/secondaire, envois de fonds, transferts personnels.
2. Envois de fonds 1987-1993 et balance 1987-1993 en présentation de la publication 106 (éditions
   1987-1996 non lues) ; rubrique 1965-1977 à isoler dans `bct-ra-bdp-1964-1977`.
3. Cours du dinar contre l'euro (et le franc), taux de change effectifs nominal et réel, textes du
   régime de change : absents de tunisia-data.
4. Ventilation du commerce par groupement sectoriel (tableau 14.2) et par produit (`cnat-produits`) :
   non exploitée.
5. Écart de 2005 entre douane et biens des comptes nationaux (+11 %, +7 %) : non expliqué.
6. Écarts D.1 reçue et P.72 entre balance des paiements et compte du reste du monde : non expliqués
   (TODO documentaliste, `_reste_du_monde.qmd`).
7. Figure « Ce que pèse … » de la présentation : non faite.
8. Compte de capital et compte financier (investissements directs, dette extérieure, réserves) :
   non traités.
