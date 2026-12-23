# Backlog — volume « L'investissement »

Ouvert le 2026-12-22 (lot 4, chantier « sections à compléter »).

## Recherches (ancres RECHERCHE des chapitres ; `docs/recherches.yml` absent de ce dépôt, fiches à créer)

- [ ] **r-invest-agents-2003** (`_fbcf.qmd`, @sec-invest-taux) : ventilation de la FBCF par agent de la
  série rétrospective BCT (PL203180) — composantes qui ne somment pas au total (104-112 % en 1983-1986,
  93-95 % en 1997-2005), administration absente en 1988 et 1991, bascule entreprises → ménages en 2003
  et part haute des ménages en 1983-1989. Relire les rapports annuels de la BCT de ces années.
- [ ] **r-invest-rubriques-equipement** (`_etat.qmd`, @sec-invest-etat-cadre) : définition des rubriques
  « investissements directs », « financement public », « fonds du Trésor », « dépenses de développement
  imprévues » (circulaires de préparation du budget, nomenclature du titre II).

## Données manquantes

- [ ] FBCF **par produit** (bâtiment, travaux publics, matériel de transport, équipement) : non relevée
  dans tunisia-data (`cnat-fbcf` ne lit que secteur, branche, entreprises par branche, APU par domaine).
- [ ] Ventilation par agent de la BCT au-delà de 2005 : non publiée (« 0,0 » affiché) ; base reproduite
  non établie avant 1992 et après 2022.
- [ ] Table de passage entre nomenclatures de branches de la base 1997 (codes) et de la base 2015.
- [ ] Rubriques de l'équipement (investissements directs, financement public…) en série longue
  1986-2025 : seules 2015 et 2018-2023 sont au chapitre (valeurs reprises de l'ancienne présentation,
  totaux recoupés ; rubriques à relire au classeur `minfin-repartition-depenses-xls`).
- [ ] Statut du chiffre de 2025 des dépenses d'équipement (classeur LF 2026 : réalisé provisoire ?).
- [ ] D.92 de l'administration centrale identique en 2021 et 2022 (1 008,0 MD) : vérifier au PDF.
- [ ] Bénéficiaires des transferts en capital (D.9) de l'administration centrale : non publiés.
- [ ] Investissement direct étranger (BCT, balance des paiements ; FIPA) : chapitre non écrit (série
  `bct-balance-paiements-mbp6` à examiner).
- [ ] Budget d'équipement voté 1961-1986 : relevé au volume des entreprises publiques
  (`budget-equipement-lois-de-finances.csv`) ; un raccord vers la série réalisée 1986-2025 reste à faire.

## Textes et références

- [ ] Relire au JORT les art. 3, 5 et 6 de la loi n° 67-53 et la loi organique n° 96-103 (citations
  reprises de l'annexe « Le budget de l'État ») ; relever les parties du titre II.
- [ ] Définitions de P.51g, D.9, D.92, D.99 : citer la présentation du SCNT97 (`ins-scnt97-presentation`), page.

## Glossaire (terminologue)

- [ ] Poser : `fbcf` (formation brute de capital fixe), `taux-investissement`, `titre-ii` (dépenses de
  développement), `transferts-en-capital` (D.9), `aides-investissement` (D.92), `depenses-equipement`,
  `base-comptes-nationaux` ; puis les ancrer dans `_fbcf.qmd` et `_etat.qmd`.

## Outillage

- [ ] `scripts/reconstruire_comptes.py` échoue à l'écriture des encadrés (`socle.encadre_comptes.phrase()`
  : arguments `unite_flux` et `unite` manquants) — écart de version du socle ; `compte-apu-flux.csv`
  a bien été réécrit avant l'erreur.
- [ ] `ppg-structure` réécrit aussi les résumés de volume dans `site/fr/index.qmd`, `plan-comptes.qmd`,
  `plan-thematique.qmd` (changement voulu : nouveau résumé du volume).
