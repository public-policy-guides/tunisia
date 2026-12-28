# Lot 16 — modeliste (ISM : décrets 2020, chercheurs agricoles, greffes du tribunal administratif)

Worktree `/tmp/oft-lot16` (branche `tierc-lot16`, depuis origin/master 0.201.40) ; version 0.201.41, CHANGELOG #626. Ni commit ni push.
Scripts : `/tmp/tierc/l16_run1.py` (tranches 2020), `l16_run2.py` (greffes TA), `l16_run3.py` (chercheurs), `l16_snap.py`, `l16_check.py` ; instantanés `l16_avant.json` / `l16_apres.json`.

## Appliqué (842 paramètres, 9 dossiers)
1. **Tranches 2020** (4 tranches cumulatives ; références : titre « Décret … du …, art. 1, JORT n° … du …, p. … », href, note) :
   - D. 2020-141 contrôleur / adjoint des domaines (48 params) et D. 2020-142 maître-assistant / assistant (50) : total du 2021-07-01 remplacé ; valeur finale inchangée. **Correction de piège** : maître-assistant = 164/162/162/162 (650), pas 170/160/160/160.
   - D. 2020-100 géologues (86 : général, en chef, principal, géologue) : tranches + crans 2019-209 et 2019-1133 (+90 chacun, « probable » dans la note) ; D. 2020-767 non appliqué (géologie omise). Valeurs ≥ 2021-07-01 : +180. Adjoint et divisionnaire non touchés (non visés).
   - D. 2020-101 urbanistes (86 ; divisionnaire non visé), D. 2020-114 conseillers des services publics (23, échelons 3-25), D. 2020-85 dentistes hospitalo-sanitaires (133) **et** doublon `medecins_dentistes_sante_publique` (133, mêmes valeurs).
   - JORT n° 16 : href = copie française du catalogue (tricoteuses, redirection 302) car la version française n'existe pas sur pist.tn ; pages = traduction française (547/548), dites dans la note.
2. **Chercheurs agricoles** (97) : convention du dépôt `value: null` (ex. `retraite/cnrps/maximum_annuites_liquidables.yaml`). Valeur `null` au **2015-02-06** (publication du D. 2015-709, art. 1, p. 403 ; aucune clause d'effet : « probable »), valeurs 2021-2025 et leurs références retirées, note d'en-tête corrigée. Tests : passent.
3. **Greffes du TA** (186) : six grades de base : 23 dates de 1993-02-02 à 2014-01-01 (D. 93-151, D. 93-2306 aux 1/7/1993-94-95, 1996-2001, tranches 2002-2010, +13 au 2006-01-01, +35 au 2012-07-01 et 2013-01-01, D. 2014-2597 lecture A) ; entrées 2004-10-22, 2007-01-01, 2010-01-01, 2016-01-01 retirées. AG et AEC : valeurs 2004-2010 conservées, 2012-11-29 et 2016-01-01 remplacés par 2012-07-01, 2013-01-01, 2014-01-01. Valeurs ≥ 2019-03-01 relevées (A) : AC +165, A +156, GP +142, G +126, GA +115, H +110, AEC +70, AG +35. Notes : lecture B probable et ouverte ; 1993-02-02 = date de publication (aucune clause d'effet) ; 1996 déduit de 97-887 ; 2005 greffier déduit.

## Contrôles
- Avant/après (14 372 paramètres) : **842 changés, tous dans le périmètre** (aucun autre dossier).
- Valeurs 2025 changées : domaines/universités 0 ; géologues +180 ; urbanistes +750/+550/+450/+300 ; conseillers +750/+650/+550/+450 ; dentistes +1000/+800/+700/+600/+550/+500 ; greffes TA ci-dessus ; chercheurs agricoles : plus de valeur.
- Contre `valeur_loi` du CSV : 7 236 contrôles (726 paramètres, valeur en vigueur à chaque date établie, hors 2015/2016 lecture B et hors 2022+ greffes vérifiées par écart) : **0 écart**.
- 29 hrefs pist.tn : tous 200.
- `pytest tests/test_fichiers_parametres.py tests/test_basics.py tests/test_parameters.py` : 43 passed (93 s) ; `CountryTaxBenefitSystem()` charge ; `uv.lock` restauré.

## Hors périmètre / non touché (liste)
D. 2020-79 (aucun fichier) ; D. 2015-14 (indemnité de permanence) ; supérieur agricole (saut 2021 sans décret) ; lecture B de 2014 ; **D. 2020-84 pharmaciens** (correspondance grade-fichier « probable » seulement : pharmacien_biologiste_major = spécialiste major, etc. ; tableau 250/200/175/150/145-135/125 à poser si confirmée par le statut D. 2019-771) ; conseillers échelon 2 (même valeur que l'échelon 3 mais « 3e-5e » ne le couvre pas).

## Reports
- Pharmaciens 2020-84 : confirmer la correspondance au statut D. 2019-771.
- AG/AEC TA : entrées lissées 2007-01-01 / 2010-01-01 conservées (niveaux 2004-2008 non trouvés ; dé-lissage à faire).
- Tranches des décrets 2020-100/101 : pages arabes non relues ; rectificatifs JORT 2020 non cherchés.
- Chercheurs agricoles avant 2015 : 0 non étayé ; date d'effet du D. 2015-709 (clause absente).
- Doublon `medecins_dentistes_sante_publique` / `hospitalo_sanitaires` : à fusionner côté modèle.

## Lacunes
Niveaux 2004-2008 des AG/AEC du TA ; pièce externe pour la lecture A/B de 2014 ; page 3124 du D. 2012-2960 lue au lot 14 seulement ; décrets 1996 (art. 1 non relu).
