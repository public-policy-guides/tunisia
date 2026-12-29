# Lot 24 — compte rendu du modéliste

PR : https://github.com/openfisca/openfisca-tunisia/pull/635 (branche `tierc-lot24`, 0.201.50, CI lancée, non fusionnée).

## Fait
- 31 fichiers `indemnite_specifique_mensuelle.yaml` (conseillers des services publics, 5 grades d'animateurs, grades jeunesse et sports) ; 183 lignes du CSV appliquées, 3 053 valeurs (échelon × date), chaque date référencée (`metadata.reference`), note de fichier « probable ».
- Conseillers : chaîne 2015-01-01 à 2018-04-01 ; 2017-07-07 (tranche 13+, +370 D) avec `official_journal_date` 2017-07-07 ; +320 / +690 D dès 2019-03-01.
- Animateurs : 2013-01-01 (+35), 2016, 2017-2018 ; 2017-01-06 → 2017-01-01 ; +160 / +145 D dès 2019.
- J&S : 2016-01-01 et 2017-01-01 (2016-01-26 pour les 2 classes exceptionnelles) ; rien ≥ 2019.
- Contrôle : modèle rechargé relu contre le CSV, 0 écart sur 3 053 valeurs. Tests `test_fichiers_parametres`, `test_parameters`, `test_parametres_lisibles` : 5 passés (aucun test ne lit ces paramètres). Presse du 29/4/2020 confirme 2017-813 ; crans 2017-2018 non confirmés, aucune contradiction.

## Décisions à relever
- Animateurs : la ligne « 2017-01-06 » du CSV est posée au **2017-01-01** (effet du palier général de 2016-1), pas au 17/1/2017 (publication de 2017-69) : sinon le palier serait absent du 1 au 16/1/2017. La publication est dans la référence. À contester si l'on préfère la publication.
- Classes exceptionnelles J&S : la ligne 2016-01-26 (relevée) est appliquée en plus de 2016-01-01/2017-01-01.
- `official_journal_date` posé seulement pour 2017-07-07 (seule date égale à une publication connue).

## Reports
- Inspection pédagogique (chaîne 2002-2014 à modéliser, ligne 2015-01-01 à 720 à reprendre) ; chaîne ISM des conseillers 1998-2014 (valeur 0 fausse) ; 4 grades d'animateurs (853, 943, 967, 1 087 D) avec `traitement_de_base` ; indemnité spécifique mensuelle J&S (2014-2149, 2015-1229, 2015-2719, 2015-2720) ; dates d'effet de 2017-813 / 2017-69 (circulaire) ; guide : tableau de 2017-813 = cliché au 1/7/2016.
- Question ouverte : lecture (ii) des crans 2017-2018 (le tableau remplace tout).

## Lacunes
- Aucune source indépendante des crans 2017-2018 ni de l'exclusion du « spécifique » J&S ; textes 2017-69, 2019-209 en arabe seul ; pages de 2017-69 non vérifiées ; applicabilité de la 2e tranche de 2012 aux animateurs à confirmer.
