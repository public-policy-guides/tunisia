# Lot 15 — ISM : compte rendu du modéliste (worktree /tmp/oft-lot15, branche tierc-lot15, 0.201.40, pas de commit)

## Fichiers
79 fichiers `indemnite_specifique_mensuelle.yaml` + `CHANGELOG.md` (entrée 0.201.40, PR #625) + `pyproject.toml` (0.201.40). `uv.lock` restauré.
Outillage (hors dépôt) : `/tmp/tierc/l15_apply.py`, `l15_run.py` (journal `l15_log.json`), `l15_snap.py`, `l15_check2.py`, `l15_check3.py` ; instantanés `l15_avant.json` / `l15_apres.json`.

## Effectifs (1 754 paramètres modifiés)
- Q1 crans généraux (729) : primaire 255 (209, 1133, 767, 797) ; service social 161 (idem) ; conservation foncière 186 et rédacteurs 103 (209, 1133, 767, pas 797) ; conseillers des services publics 24 (209, 1133, 797, pas 767).
- Q2 inspecteur principal de la vie scolaire : 22 (D. 2012-2971 +35 au 2012-05-01, +35 au 2013-01-01 ; puis A1).
- Q3 : 1 003 paramètres : ingénierie D. 2020-73 (86), HU D. 2020-80/81/82 (64/66/66), plein-temps D. 2020-83 (130), contrôle D. 2020-127/128/129/130/141 (84 chacun), D. 2020-142 universités (98), D. 2020-143 technologues (73). Total posé au seul 2021-07-01 remplacé par quatre tranches (2020-01-01, 2020-07-01, 2021-01-01, 2021-07-01), valeur finale identique (vérifié : écart au 2021-07-01 = crans seuls, +270). Crans 209/1133/767 (A1, +90 ×3) ajoutés.
  Non scindés (total gardé au 2021-07-01, crans ajoutés), faute de tableau relu : D. 2020-141 contrôleur et adjoint (48) ; D. 2020-142 maître-assistant et assistant (50).

## Contrôles
- Avant/après sur les 14 372 échelons ISM : 1 754 changés, tous au journal ; 0 changé hors périmètre ; 0 valeur antérieure à 2019-03-01 modifiée ; chaque date ajoutée a sa référence (titre, href, note).
- Écarts par date vérifiés (tableaux `l15_check3.py`) : ex. contrôle général, tranche 1 : +375 D au 2020-01-01 (195 + 90 + 90), +835 au 2021-01-01, +270 dès 2021-07-01.
- `pytest tests/test_fichiers_parametres.py tests/test_basics.py tests/test_parameters.py` : 43 passés (102 s) ; chargement `CountryTaxBenefitSystem()` OK.

## Valeurs 2025 changées (montant ajouté à la valeur 2025)
- Primaire : +435 (maître, éd. manuelle), +465 (maître d'application, 2 grades), +540 (les 7 autres, A2).
- Service social : +570 (A1 ×3 grades), +540 (A2), +465 (A3), +435 (B), +400 (C/D).
- Conservation foncière : +270 (A1 ×3, A2), +245 (A3), +225 (B), +205 (agent de constatation, préposé). Rédacteurs : +270 (5 grades).
- Conseillers des services publics : +480 (24).
- Inspecteur principal de la vie scolaire : +640 (795 → 1 435 ; pas de valeur 2025 avant).
- Les 1 003 de Q3 : +270 chacun.
(Dans l'avant, G1/G2 n'avaient pas de valeur datée 2025 : montant = écart de la valeur en vigueur au 2025-01-01.)

## Écartés et pourquoi
- Agents de conciliation (corps intégré, D. 2010-2768), contrôleurs des règlements municipaux (corps supprimé, D. 2012-518), cadre commun vétérinaires (indemnité non listée) : pas de prolongation ; la série 2010/2012 n'est pas arrêtée dans ce lot (à faire : voir Reports).
- Chercheurs agricoles : sauts 1603,5 à 3095,5 au 2021-07-01 inexpliqués (non touchés). Enseignants du supérieur agricole : mêmes sauts (450 à 1 000) que les universités, mais le titre du D. 2020-142 ne vise que universités et EPST sous tutelle de la recherche : non touchés (le CSV du juriste les range sous 142 : à trancher).
- Géologues (D. 2020-100, arabe non lu ; 767 omet la géologie), D. 2020-101, vétérinaires HU : non touchés.
- D. 2020-114 (conseillers des services publics, JORT n° 17, p. 565) : absent du modèle, tranches non modélisées (les 24 échelons n'ont que les crans généraux). D. 2020-79 (ingénieurs formateurs) : fichier du modèle non identifié. D. 2020-84/85 (plein-temps pharmaciens et dentistes hospitalo-sanitaires, dates 14/2/2020) : le modèle n'a pas leurs totaux 2020-2021 (hors périmètre ; lacune, voir ci-dessous).
- EPS / JS, contrôle économique (question 3), 315 A1 de 2019-1133 : hors périmètre.

## Points d'attention
- Dates des décrets de majoration vérifiées au catalogue : 14/2/2020 (D. 2020-73, 79-85, JORT n° 14 du 18/2) ; 25/2/2020 (D. 2020-114, 127-130, 141-143 ; JORT n° 17 du 28/2, n° 18 du 3/3, n° 19 du 6/3). Pages = celles du tableau relevées par le juriste (catalogue : page du titre).
- D. 2012-2971 : page 3135 à confirmer (la référence le dit) ; dates 2012-05-01 / 2013-01-01 d'après le juriste (art. 3 non relu). Les grades voisins du corps (795 en 2001, 1154 en 2017) n'ont pas ces +35 de 2012, et notre grade n'a pas le relèvement de 2017 : incohérence signalée dans la référence, non traitée.
- Catégories des grades : issues de la grille du modèle (« catégorie du grade (statut) » dans les notes) ; non revérifiées au statut. « Professeur émérite » classé A2 avec les 6 autres grades A2 du primaire (juriste).
- Dans les notes G3 les montants par tranche viennent du juriste (tableaux lus) ; pas de relecture JORT dans ce lot.
- Pas de colonne « avant/après » par échelon dans un fichier : les instantanés JSON la portent.

## Reports
- Revérifier au statut les catégories (primaire, service social, conservation foncière, rédacteurs).
- Arrêter les séries des agents de conciliation (à partir de 2010-10-29) et des contrôleurs des règlements municipaux (2012-06-08) : la valeur actuelle court au-delà de la disparition du corps ; non traité (consigne : seulement ne pas prolonger).
- Lire D. 2020-141 (contrôleur, adjoint), D. 2020-142 (maître-assistant, assistant), D. 2020-100 et 101 ; ajouter D. 2020-114, 79, 84, 85 ; créer les tranches 2020-2021 des pharmaciens et dentistes hospitalo-sanitaires (le modèle n'a que 2015 + crans).
- Relèvement 2017 de l'inspecteur principal de la vie scolaire (D. 2017-347/349 ?).
- D. 2012-2984/2983 : tableaux p. 3149-3150 non relus (valeurs 2013 du modèle non recoupées par ce lot).

## Lacunes
- Textes en arabe seul (JORT n° 20 de 2019 ; D. 2020-100) ; pages du catalogue = titre, pas tableau.
- Libellé « travailleurs sociaux du ministère des affaires sociales » (liste de 1133) vs « agents du service social des administrations publiques » (D. 2012-2967) : périmètre du service social à confirmer.
