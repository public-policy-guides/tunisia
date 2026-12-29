# Lot D. 2007-267, PR b (0.201.53), compte rendu modéliste

Branche `tierc-d2007-267-b` (worktree /tmp/oft-lot2007b, depuis origin/master 0.201.52). Indemnité : risque de contagion (D. 90-1291, 91-1880, visés par D. 2007-267).

## Fait
5 grades × 25 échelons (identiques entre échelons, vérifié) : infirmier (B 232), infirmier major (A2 340), technicien supérieur (A3 297), TS major (A1 408), TS principal (A2 340).
- 2007-04-01 = valeur CSV (131 / 159,5 / 151 / 183,5 / 159,5) ; 2007-07-01 = valeur CSV (151 / 187,5 / 175,5 / 214,5 / 187,5). Modèle 2007-07-01 − CSV = M exactement pour les 5 grades (vérifié par assertion).
- Toutes les valeurs > 2007-07-01 (2010-07-01 … 2025-01-01, 16 dates) − M. 2010-07-01 = CSV pour les 5 grades.
- Aucune valeur « à terme » datée avant 2007-04-01 (le modèle n'avait pas de 2007-01-01 ; 1re valeur 2004-07-01) : rien à ramener.
- Aucun barème absolu postérieur à 2007 trouvé dans metadata.reference (crans D. 2008-4048, D. 2015-462, D. gouv. 2016-1, 2019-209 : majorations).
- Chaque date posée/modifiée porte une référence D. 2007-267 (+ T3 D. 2007-1673 pour les deux paliers 2007) et une note ; note de fichier « Lot D. 2007-267 PR b (0.201.53), probable » avec le contrôle EPS / inspection.

## Contrôle
Attendu écrit avant : /tmp/lot2007/b/pr-b-attendu.csv (80 lignes). Rechargement des YAML : 2000 valeurs contrôlées (5 grades × 16 dates × 25 échelons), 0 écart.
Tests : test_fichiers_parametres, test_parameters, test_parametres_lisibles : 5 passés (134 s). Bump 0.201.53 + CHANGELOG.

## Reports
- `ppg-align` modèle ↔ guide non lancé (budget) : à faire côté repères sur ces 5 grades.
- Autres grades de ces deux corps (infirmier principal, général, major principal ; TS général, major principal) : pas dans le périmètre (pas de valeur_loi).
- Cran 2011 éventuel (hors catalogue), T1/T2 2005-2006 non lues, relecture des crans 2015-2025 contre un texte absolu.
- Références par date dupliquées sur 25 échelons (volumineux, même style que la PR a).

## Lacunes
- Imputation entière de M sur l'ISM : probable, non prouvée ; contrôle EPS (D. 2014-2438) : +253-314 D sans transfert, −87-94 D avec ; résidu non expliqué.
- Pas de barème absolu postérieur à 2007 pour le risque de contagion.
- Numéro de PR du CHANGELOG à vérifier.
