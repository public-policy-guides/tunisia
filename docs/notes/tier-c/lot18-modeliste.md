# Lot 18 — modeliste (corps éteints, greffes judiciaires 1999-2001, règlements municipaux)

Worktree `/tmp/oft-lot18` (branche `tierc-lot18`, depuis origin/master 0.201.42) ; **PR openfisca-tunisia #628**, version 0.201.43. Non fusionnée.
Convention des lots 16-17 : `value: null` à la date d'arrêt, référence au décret, note d'en-tête. Édition par script au niveau texte (mise en forme des fichiers conservée), assertions sur les anciennes valeurs.

## Appliqué (23 fichiers)
- **Q1 conciliation** (3 grades) : ISM arrêtée au 2010-07-01 (art. 24 D. 2010-2768, établi) au lieu de 2010-10-29 ; 2008-07-01 (590 ; général 600) et 2009-07-01 (636 ; 646) ajoutés ; valeur 683/693 du 2010-07-01 remplacée par `null` ; clé 2010-10-29 supprimée ; note d'en-tête reportée. `traitement_de_base` (3 grades) : `null` au 2010-07-01 (établi).
- **Q1 règlements municipaux** : `traitement_de_base` (4 grades) : `null` au 2012-06-08 (probable, dit dans la note et la référence). ISM inchangée.
- **Q2 greffes judiciaires** (8 grades) : niveau 1999-08-06 (404,5 / 335,5 / 293,5 / 236 / 166,75 / 150,75), tranche 2000-07-01 ajoutée (436,5 … ; AG 476,5, AEC 456,5), 2001-01-01 → 2001-07-01 (468,5 … 180,75 ; AG/AEC 508,5 / 488,5 datés). Références D. 99-2311, 2000-1452, 2000-2452, 2001-1149.
- **Q3 ISM règlements municipaux** : inspecteur (451 → 480 → 507 → 534,5 → 562,5 → 603,5 → 644,5 → 686,5 aux 1er juillet 2004-2010 ; clés 2007-01-01 et 2010-01-01 retirées ; 2011-02-01 : 733,5 → 762,5) ; A/C/S : 2007-01-01 → 2007-07-01, tranche 2008-07-01 ajoutée (524,5 / 416 / 341,75), référence du 2009-07-01 mise à jour (elle disait la tranche 2008 non modélisée).

## Contrôles
- 86 lignes du CSV (1652 couples paramètre × échelon) relues dans le modèle chargé après écriture : toutes conformes, sauf **une divergence volontaire** : inspecteur 451 D, date **2004-06-07 → 2004-06-15** (CSV : « décaler ou garder » ; la date de signature n'est pas une date d'effet ; publication retenue, probable). Avant écriture, assertions sur les anciennes valeurs (une échelle uniforme par fichier : toutes passées).
- Aucune formule ni aucun test ne lit ces séries (grep : seulement `CHANGELOG.md`, parameters).
- `pytest tests/test_fichiers_parametres.py tests/test_parameters.py tests/test_basics.py` : 43 passed (62 s) ; `uv.lock` restauré.
- Ligne « 2007-04-01 traitement_de_base » : non touchée, dernière valeur avant arrêt.

## Reports
- Notes de référence du 2002-07-01 des greffes judiciaires (« décrets 1996-2001 non relus, niveau à reprendre ») devenues obsolètes : non réécrites.
- Cran +76 du 2011-02-01 des quatre grades et D. 2011-1262 non relus ; D. 2002-2837, 2003-1219 non relus.
- Niveaux 1993-1998 des greffes judiciaires (établis dans la note du juriste) non posés : hors champ du modèle (statut D. 99-1623).
- Vérifier les valeurs de `inspection_du_travail_et_de_conciliation` (hors lot).
- Valeurs `traitement_de_base` des corps de la sûreté après intégration : aucune série.

## Lacunes
D. 2012-518 : aucune clause d'effet, aucune note DGI (date probable) ; D. 98-1425 absent du catalogue ; pages de l'art. 2 des D. 2008-4066 / 2008-4069 et de D. 2000-2452 art. 2 (p. 2582) à confirmer ; `official_journal_date` non renseignée sur les nouvelles références.
