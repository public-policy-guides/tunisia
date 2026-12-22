# Sources du volume « L'investissement »

Note du 2026-12-22 (rédacteur, lot 4). Statuts : **lu** = valeur tirée du cache de séries
(`data/seriescache/`, construit depuis tunisia-data) ; **repris** = valeur déjà présente dans la
présentation antérieure, recoupée en partie ; **à vérifier** = non relu à la source primaire.

## Séries utilisées

| Série (tunisia-data) | Source et clé | Contenu utilisé | Chapitre | Statut |
|---|---|---|---|---|
| `bct-pib-emplois-long` | BCT, série rétrospective PL203150/PL203180 [`bct-stat-comptes-nation`] | PIB courant et FBCF 1974-2024 ; FBCF par agent (entreprises, administration, ménages) 1974-2005 | `_fbcf` §taux | lu ; taux FBCF/PIB calculé |
| `cnat-fbcf` | INS, Comptes de la nation, 15 éditions [`ins-cnat-2015`] | FBCF par secteur (bases 1997 et 2015), entreprises publiques / sociétés privées, par branche (base 2015), APU par domaine | `_fbcf`, `index` | lu ; édition la plus récente par (base, année) |
| `tn.ins_s13_editions` | INS, comptes des secteurs, base 2015 [`ins-cnat-2015`] | D.9, D.92, D.99 versés par l'administration centrale, 2015-2025 | `_etat` §transferts | lu |
| `budget-desagregation-nature` | Ministère des Finances, répartition économique des dépenses [`minfin-repartition-depenses-xls`] | Dépenses d'équipement réalisées et dépenses hors dette, 1986-2025 | `_etat` §longue période, `index` | lu ; 2025 à vérifier (classeur LF 2026) |
| `denominateurs-depenses-etat-pib` | PIB retenu par année et son segment | PIB 1986-2025 (dénominateur), PIB 2023 de l'édition 2021-2025 | `_etat`, `index` | lu |
| relevé `releves/equipement-rubriques-2015-2023.csv` | ministère des Finances ; INS | Rubriques de l'équipement 2015, 2018-2023 ; FBCF et D.9 de S.1311 | `_etat` §calcul | rubriques **reprises** (somme = total, recoupé) ; FBCF et D.9 lus |

Textes : loi n° 67-53 (art. 3, 5, 6), loi organique n° 96-103, loi organique n° 2004-42, loi organique
n° 2019-15 (art. 15) — citations reprises de l'annexe « Le budget de l'État », **à relire au JORT**.
Clés `loi-67-53-lob` et `loi-org-96-103-lob` copiées à l'identique de `site/fr/fiscalite/references.json`
dans `site/fr/investissement/references.json` ; les autres clés sont dans `site/fr/references.json`.

## Ruptures

1. **Bases de l'INS dans la série BCT** : non établie avant 1992 ; base 1983 (1992-1996) ; base 1997
   (1997-2009) ; base 2015 (2010-2022) ; non établie après 2022. Accolées sans rétropolation ; les
   taux FBCF/PIB sont cohérents dans l'année (même source), pas entre segments.
2. **INS base 1997 contre base 2015** : en 2015, FBCF 16 808,8 contre 18 841,8 MD (+12,1 %). Les deux
   segments de 2005-2025 ne se raccordent pas ; nomenclatures de branches sans table de passage.
3. **Ventilation par agent de la BCT** : composantes ≠ total en 1983-1986 (104-112 %) et 1997-2005
   (93-95 %) ; administration absente 1988 et 1991 ; bascule entreprises → ménages en 2003.
4. **Budget** : titres I/II (loi de 1967, jusqu'en 2019) puis missions et programmes (2020) ; la série
   d'équipement du ministère enjambe la rupture sans dire le rattachement des natures de 2020.
5. **PIB dénominateur de l'équipement** : base 1983 présumée 1986-1991 ; PIB propre au ministère
   2002-2004 et 2025 (non rattaché à une base).
6. **FBCF de l'État contre équipement** : rapport 0,87 (2015) → 0,54 (2023) ; FBCF + D.9 couvrent 0,98 à
   1,12 de l'équipement en 2015-2020, 0,77 à 0,89 depuis 2021 (encadré engendré `passage-fbcf.md`).

## Lacunes

Voir `docs/notes/backlog-investissement.md` : FBCF par produit ; ventilation par agent après 2005 ;
rubriques de l'équipement en série longue ; bénéficiaires des transferts en capital ; IDE (non traité) ;
définitions SCN à citer ; glossaire à poser.
