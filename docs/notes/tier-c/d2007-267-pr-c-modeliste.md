# Lot D. 2007-267 — PR c (0.201.57), compte rendu modéliste
PR : https://github.com/openfisca/openfisca-tunisia/pull/642 (branche tierc-d2007-267-c, worktree /tmp/oft-lot2007c, non fusionnée).

## Fait
- 21 grades, tous échelons (valeurs identiques entre échelons, vérifié) : contrôle général domaines 4, finances 4, services publics 4, pharmaciens 5, vétérinaires 4.
- −408 D à la 1re valeur postérieure (2010-12-31 pour les 3 contrôles ; 2013-01-01 sinon) et aux suivantes ; nulles laissées ; pas de palier 2007-04-01.
- Références : D. 2007-267 (p. 499) ajouté à chaque date corrigée avec note ; note de fichier « Lot D. 2007-267 PR c (0.201.57), probable : paliers 2000-2012 absents ». Version 0.201.57, CHANGELOG.

## Contrôle
attendu.csv (6 532 lignes) écrit avant ; ParameterNode rechargé : 6 532 comparées, 0 écart. test_fichiers_parametres, test_parameters, test_parametres_lisibles : 5 passés. Scripts : /tmp/lot2007/pr-c/{run,verif,ymlio}.py (hors PR).

## Décisions
1. Pharmacien biologiste (6e grade de la consigne) : déjà corrigé en PR a (957 en 2013, références D. 2007-267) → non retouché (pas de double soustraction). 5 pharmaciens traités.
2. Catégorie : saut de base au 1/4/2007 = +408 (A1) pour tous les grades (échelon 1 relevé sur les 21).
3. Aucun barème absolu postérieur : toutes les références sont des majorations (décrets 2008-4xxx/2012 globaux, 2014-1800, 2015-462, 2016-1, 2019-209/1133, 2020-130/141/767, 2022-797) ; donc pas d'ouverture de décret au JORT, aucun arrêt de chaîne.
4. Vraisemblance : aucune valeur négative ni inférieure à celle de 1999/2000 (assertion dans le script) ; plus bas : pharmacien 1097→689 (> 385).
5. Les références d'une date, jusque-là dict unique, deviennent liste (ancienne + D. 2007-267).

## Reports
- Reconstituer les paliers 2000-2012 (globaux 1996-2012) ; la valeur 2000→2013 reste un saut.
- ppg-align modèle ↔ guide non lancé (budget).
- Références de globaux 2005-2012 non relues au JORT (« Décret base + Σ globaux ») : leur nature de crans repose sur le libellé.
## Lacunes
- Plafond multi-indemnités et imputation entière du transfert : probable.
- Valeur de 1999/2000 des 5 pharmaciens et vétérinaires périmée (indemnité avant 2007 sans paliers).
