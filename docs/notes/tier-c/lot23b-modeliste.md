# Lot 23 bis — modeliste (D. gouv. 2015-462 : +50 D, échelons 21-25 / 17-25)

Worktree `/tmp/oft-lot23b` (branche `tierc-lot23b`, depuis 0.201.48) ; **PR openfisca-tunisia #634**, version 0.201.49. CI lancée, non fusionnée. Script (non versé) : `/tmp/lot23bwork/`.

## Appliqué
- 4 fichiers `enseignants_lycees/<grade>/indemnite_specifique_mensuelle.yaml`, 24 blocs, **216 valeurs** (9 dates) relevées de +50 D (= échelon 1 du grade). Assertion avant écriture : valeur du modèle = CSV.
- Note de documentation par fichier (2015-462 ; échelons 2015-1165 ; ISM par grade 2015-1164, JORT 71 du 4/9/2015 ; alignement sur l'échelon 1 ; cumul probable ; contrôle indépendant : rien trouvé, aucune contradiction) et note ajoutée à la référence de chaque date.
- CHANGELOG : « non confirmée par une grille indépendante ».

## Contrôle
Modèle chargé relu contre le CSV : 216/216, **0 écart**. Tests (`test_fichiers_parametres`, `test_parameters`, `test_basics`, `test_parametres_lisibles`, `test_sous_ensembles`) : 48 passed (166 s). `uv.lock` non commité.

## Reports
- Lire D. 2000-948 (OCR) : échelons des deux « hors classe » établis par le modèle seul.
- Grille indépendante (bulletins 2016-2018, syndicats) pour confirmer le cumul.
- Date d'effet 1164/1165 = publication (4/9/2015) ; circulaire éventuelle rétroactive à vérifier.

## Lacunes
- Aucune grille indépendante ; cumul de 2015-462 « probable ».
