# Sources du volume « La consommation et les niveaux de vie »

Note du rédacteur, lot 4 (décembre 2026). Volume passé de « présentation seule » à trois chapitres :
`_comptes.qmd`, `_enquete.qmd`, `_prix.qmd`. Entrepôt de données : `~/projets/tunisia-data` (noté `TD/`).
Statuts : **vérifié** = relu dans le fichier source ce jour ; **calculé** = calcul du guide sur valeurs
vérifiées ; **à vérifier** = repris d'un fichier traité sans relecture du document d'origine.

## Séries utilisées

| Chapitre | Série / relevé | Source | Période | Statut |
|---|---|---|---|---|
| comptes | `bct-pib-emplois-long` (cache) | BCT, portail statistique, PL203150/PL203180 (`bct-stat-comptes-nation`) | 1974-2024 | à vérifier (valeurs non relues sur le portail) |
| comptes | `cnat-secteurs`, `cnat-produits`, `cnat-d63` (cache) | INS, comptes de la nation, base 2015 (`ins-cnat-2015`) | 2015-2025 | repris du volume tel que livré |
| comptes | `releves/conso-finale-recouvrement-bases-2015-2017.csv` | `cnat-produits` (ensemble) + `pib-courant-par-base` | 2015-2017 | calculé |
| enquête | `releves/ebcnv-depense-division-2010-2021.csv`, `ebcnv-depense-quintile-region-2015-2021.csv`, `ebcnv-pauvrete-2005-2021.csv` | INS, note de synthèse EBCNV 2021, févr. 2023 (`ins-ebcnv-2021-note-synthese`), tableaux 1-7 et 10 | 2005-2021 | vérifié (pdftotext de `TD/data/raw/ins-publications/ebncv-2021/EBCNV2021_Note_synthese.pdf`) |
| enquête | `releves/ebcnv2021-depense-division-decile.csv` | INS, annexe 3 (`ins-ebcnv-2021-annexe3`), feuille DPA_5Cfiffres, via `TD/data/processed/ins-enquete-menages/enbcnv2021_depense_par_personne_produit.csv` | 2021 | vérifié (totaux = note de synthèse, tableau 4) |
| prix | `ipc-longue-periode`, `bct-ipc-base2015` (cache), raccordés par `scripts/dinars_constants.ipc()` | BCT, rapports annuels 1963-1975 ; INS, Annuaire statistique (tableaux 13.7, 13.6) ; BCT, rapports annuels 2018-2025 | 1962-2025 | à vérifier (fiches de l'entrepôt) |
| prix | `releves/ipc-postes-2021-2025.csv` | BCT, Bulletin des statistiques financières (`bct-bsf`), via `TD/data/processed/bct/ipc_base2010.csv` | 2021-2025 | à vérifier : numéro du bulletin non relevé ; intitulé « base 2010 » périmé, indice général = base 2015 |

Pages de la note de synthèse : numéros **imprimés** (= page du PDF − 1).

## Constats qui ont orienté la rédaction

1. **« Consommation privée » (BCT, emplois du PIB) = P.3 des ménages (comptes de secteur) + D.631.**
   2015 : 63 583,8 − 62 317,7 = 1 266,1 = D.631 ; égalité au dixième en 2016 (1 292,4 / 1 292,3) et 2017
   (1 343,8). Somme privée + publique = consommation finale globale (79 663,4 en 2015). Calculé.
2. **Rupture de base 1997 → 2015** : sur 2015-2017, la consommation finale globale pèse 1,9 à 2,3 points
   de PIB de plus en base 1997. La série BCT accole les bases (1992-1996 : 1983 ; 1997-2009 : 1997 ;
   2010-2022 : 2015 ; ailleurs non établie). Figure coupée par segment.
3. **Seuils de pauvreté 2015→2021 : +48,7 %** en courant contre +40,0 % pour l'IPC général (base 1970) ;
   la note ne dit pas quel indice a servi (renvoi CEPALC). Constat, non expliqué.
4. **Taux de 2019 (13,8 %)** : estimation économétrique sur panel, non tracée.
5. **IPC 2025** : 186,3/176,8 = +5,37 %, la BCT imprime 5,3 % (écart déjà signalé par le catalogue).
6. **IPC base 1970 et base 2015 coexistent** sur 2015-2023 (2022 : 8,31 % contre 8,24 %).

## Lacunes

- L1. Enquêtes budget-consommation **1968-2005** (dépense, coefficients, pauvreté selon les méthodes
  successives) : absentes de `TD/`. Seuls 2010 (structure), 2005-2010 (pauvreté) via la note de 2021.
- L2. **Déciles 2010 et 2015** ; annexes de 2015 ; annexe 2 de 2021 au-delà du logement.
- L3. **Pondérations de l'IPC** (base 2015 et paniers antérieurs), dates des changements de base de l'INS,
  note méthodologique de l'indice : absentes. Ancre `RECHERCHE r-conso-ipc-ponderations` posée dans
  `_prix.qmd` ; **fiche à créer** (docs/recherches.yml absent de ce dépôt).
- L4. Enquête complémentaire 2023 sur les coefficients budgétaires (annoncée p. 9) : non trouvée dans `TD/`.
- L5. Consommation privée/publique **avant 1974** (UNdata séries 10 et 20, comptes des années 1960).
- L6. IPC **avant 1962** (Protectorat) ; IPC par poste avant 2021 (base 2010, 2010-2014, dans un fichier
  qui mêle deux bases).
- L7. Adresse de téléchargement de la note de synthèse (déposée sans origine).
- L8. Raccord enquête ↔ comptes (P.3) : aucune publication de l'INS identifiée.

## Glossaire (terminologue)

Ancres employées : `#g-consommation-finale`, `#g-coefficient-budgetaire`, `#g-quintile-niveau-de-vie`.
À créer : seuil de pauvreté, taux (incidence) de pauvreté, pauvreté extrême, indice de Gini, indice des prix
à la consommation, transferts sociaux en nature, consommation finale effective, décile.
