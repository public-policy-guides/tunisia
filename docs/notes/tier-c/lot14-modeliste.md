# Lot 14 — modeliste (greffes CC/judiciaire, règlements municipaux)

Worktree `/tmp/oft-lot14` (branche `tierc-lot14`, depuis origin/master 0.201.37), version 0.201.39, CHANGELOG #624. Ni commit ni push.
Scripts : `/tmp/tierc/l14_apply.py` (application), `l14_check.py` (contrôle vs CSV), `l14_snap.py`; tableau avant/après : `l14_avant_apres.txt`.

## Appliqué (19 fichiers `indemnite_specifique_mensuelle.yaml`, tous échelons)
- **Cour des comptes (8 grades)** et **judiciaire (8 grades)** : suppression de 2004-01-01, 2007-01-01, 2010-01-01, 2012-11-29, 2016-01-01 ; ajout de
  2002-07-01, 2003-07-01, 2004-07-01, 2005-07-01, 2006-01-01, 2006-07-01, 2007-07-01, 2008-07-01, 2009-07-01, 2010-07-01, 2012-07-01 (+35), 2013-01-01 (+35),
  2014-01-01 (lecture A : +20/+15 déplacé de 2016 ; référence note que la lecture B reste ouverte). Valeurs 2022-10-01, 2024-01-01, 2025-01-01 relevées :
  CC +70 (AG +35) ; JUD AC +165, A +156, GP +142, G +126, GA +115, H +110, AEC +70, AG +35 (CC : cumul 2012-13 ; JUD : plus décalage de niveau 95/86/72/56/45/40).
- **Municipal (attaché, contrôleur, surveillant)** : retrait de 2004-06-07 et 2010-01-01 ; ajout 2002-07-01, 2003-07-01, 2004-07-01, 2005-07-01, 2006-07-01, 2009-07-01, 2010-07-01.
- Chaque date ajoutée : `metadata.reference` (décret, art., JORT n° et page, note). Dates de signature des décrets judiciaires non relevées dans les notes : titre sans « du … » (dit dans le CHANGELOG/notes).
- Effectif : 25 échelons (ou 16 AG, 20 AEC) par grade ; 5 586 contrôles (valeurs en vigueur à chaque date « établi » du CSV, tous échelons) : **0 écart**.

## Valeurs échelon 1 (31/12 de 2001, 2005, 2010, 2013, 2016, 2025), avant → après
Voir `/tmp/tierc/l14_avant_apres.txt` ; exemples : AC CC 468,5 / 560,5 / 833,5 / 833,5 / 853,5 / 1153,5 → 468,5 / 590,5 / 833,5 / 903,5 / 923,5 / 1223,5 ;
AC JUD 373,5 / 465,5 / 738,5 / 738,5 / 758,5 / 1058,5 → 373,5 / 590,5 / 833,5 / 903,5 / 923,5 / 1223,5 ; attaché 343,5 / 416 / 597,5 / 673,5 → 343,5 / 440 / 597,5 / 673,5.

## Tests
`pytest tests/test_fichiers_parametres.py tests/test_basics.py tests/test_parameters.py` : 43 passed (94 s) ; chargement `CountryTaxBenefitSystem()` ok. `uv.lock` restauré (uv l’avait modifié).

## Écarts restants / non appliqué (volontairement)
- **Judiciaire avant 2002-07-01** : niveau toujours sous-évalué de 95/86/72/56/45/40 (« probable », décrets 1996-2001 non relus) : saut +123 etc. au 2002-07-01 ; entrées 1999-08-06 / 2001-01-01 intactes. (AG/AEC judiciaires pré-2002 corrects.)
- **AG/AEC CC et JUD au 2001-07-01** (508,5/488,5) : « a_reconstituer » (CC) / « probable » (JUD) → entrées 2001-01-01 conservées (six mois trop tôt probable). Note `metadata.notes` des AG judiciaires (« 2000-07-01 non modélisée ») non mise à jour.
- **Municipal** : tranches 2007-07-01 et 2008-07-01 « probables » non posées : l'entrée 2007-01-01 (488,5 / 387 / 317,75) est conservée (date probablement 6 mois trop tôt) ; le niveau 2008 (524,5…) est absent jusqu'au 2009-07-01. **Inspecteur** non touché (écart −29 probable ; 451 sans date d'effet établie ; ses entrées 2004-06-07/2007-01-01/2010-01-01 non dé-lissées).
- **Lecture B 2014** (trois crans) : non tranchée (lignes 2015-01-01 / 2016-01-01 du CSV ignorées).
- **TA** : non traité (consigne). Valeur_loi non numérique ('niveau inconnu + 75') ignorée.
- Pas de `href` aux références ajoutées (non relevés).
- 2019-1133 / 2020-767 (greffes) absents du modèle : lacune.

## Reports / Lacunes (à verser au backlog)
Lire décrets judiciaires 1996-2001, municipal 2007-1942 / 2008-4066, texte de base AG/AEC CC ; trancher A/B 2014 ; dates de signature des décrets judiciaires ; TA ; catégories 2019-2020 ; inspecteur ; hrefs pist.tn.
