# Lot 19 — modeliste (contrôle économique, EPS / jeunesse et sports, inspection du travail)

Worktree `/tmp/oft-lot19` (branche `tierc-lot19`, depuis origin/master 0.201.43) ; **PR openfisca-tunisia #629**, version 0.201.44. Non fusionnée.
Méthode du lot 18 : édition au niveau texte par script, assertions sur les anciennes valeurs (une échelle uniforme par fichier : toutes passées), `value: null` non nécessaire ici (aucun arrêt), note d'en-tête sur chaque paramètre.

## Appliqué (19 fichiers)
- **Q1 contrôle économique** (6 grades) : tranches D. gouv. 2016-1 (1/1/2016, 1/7/2016, 1/1/2017, 1/4/2017, 1/4/2018), 2019-209, 2019-1133 (1/1/2020), 2020-767 ajoutées ; valeurs 2022-10-01, 2024-01-01, 2025-01-01 relevées du cumul (ex. IG 1339,5 / 1439,5 / 1539,5) ; référence du 2013-07-30 renommée « recherches économiques » (« enquêtes » = traduction française de D. 2013-3114).
- **Q2 EPS / JS** (5 grades) : clé 2016-01-26 remplacée par 2014-07-11 (D. 2014-2438, même valeur) ; crans 2016-1, 2019-209 (cumul : 663 → 933 pour le professeur), 1133, 767, 797.
- **Q3 inspection du travail** (4 grades) : valeur 0,0 du 2010-10-29 retirée (ainsi que l'ancienne note « indécidable » et la `documentation`) ; série 2010-07-01 → 2025 posée (D. 2010-2770, 2011-3314, 2012-2968 ×2, 2014-1779, puis crans généraux ; IG 502 → 1623). `traitement_de_base` (4 grades) : date 2010-10-29 → 2010-07-01, valeurs inchangées.

## Contrôles
- 4 576 couples (paramètre × échelon × date) du CSV relus dans le modèle chargé : tous conformes, **sauf 114 lignes « 2016-01-26 »** des 5 grades EPS/JS (573 / 642 / 623 / 717 de D. 2016-153) : le CSV les donne « rien à changer » alors que le cumul des tranches 2016-1 (dès 2016-01-01) y donne 702, etc. Le CSV est incohérent avec lui-même sur ce point ; la valeur de 2016-153 est celle de 2014-07-11, déjà antérieure ; **choix : valeur cumulée conservée** (la clé 2016-01-26 n'existe plus).
- Aucune formule ni aucun test ne lit ces séries (grep hors `parameters/`).
- `pytest tests/test_fichiers_parametres.py tests/test_parameters.py tests/test_basics.py` : 43 passed (64 s) ; `uv.lock` restauré.
- Degrés : 2013-3114 et 2014-2438 datés de la publication (probable) ; lecture cumulative des crans (probable) ; 2010-2769 (traitement de base) sans clause propre (probable).

## Reports
- **D. gouv. 2016-1 non appliqué aux autres corps** (indemnités de son art. 1) : le nombre de fichiers ISM concernés n'a pas été compté (liste des indemnités non rapprochée corps par corps) ; aucun n'a la date 2016-01-01 (constat du juriste). À instruire.
- Tranches 2012-2013 (D. 2012-2986/2987, +35 +35) et baisse 756 → 573 des 5 grades EPS/JS : indécidable, non posées.
- `personnels_enseignants_jeunesse_sports` (hors lot) : 2014-2438, 2016-1 absents ; date 2019-11-01 vs 209 = 2019-03-01.
- Valeur 2016-01-26 du CSV (ci-dessus) à confirmer côté juriste.
- Hrefs `pist.tn` : posés seulement pour les fascicules déjà cités dans le modèle (2019 n° 20 et 100, 2020 n° 94, 2022 n° 120) ; pas de lien pour 2016 n° 2, 2010-2014.
- `official_journal_date` non renseignée (convention du modèle inchangée).

## Lacunes
D. 2019-209 : pages non revérifiées (arabe seul) ; D. 2013-3112 art. 15 : page non établie ; D. 2011-3314, 2014-1779, 2016-1 absents du catalogue avec pages/titre français ; aucune clause d'effet pour 2013-3114 et 2014-2438.
