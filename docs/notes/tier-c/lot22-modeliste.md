# Lot 22 — modeliste (service social, travailleurs sociaux, primaire)

Worktree `/tmp/oft-lot22` (branche `tierc-lot22`, depuis origin/master 0.201.46) ; **PR openfisca-tunisia #632**, version 0.201.47, CI lancée (non fusionnée). Édition au niveau texte (script hors dépôt `/tmp/lot22work/`, non versé) ; aller-retour exact vérifié sur les 28 fichiers avant modification ; valeurs anciennes assertées avant écriture. `uv.lock` non commité.

## Convention retenue pour une fin de série
Celle des grades éteints du dépôt (conciliateurs, contrôleurs des règlements municipaux, lot 18) : une date à `value: null` sur **chaque échelon**, avec une entrée `reference` à cette date et une note au niveau du fichier (`metadata.notes`). Dans le modèle chargé, la valeur est alors `None` à partir de cette date (lecture sans erreur à toute date).

## Appliqué
- **Service social, 6 grades** (D. 2013-304 art. 32) : indemnité et traitement de base à `null` au 2013-01-22 ; valeurs 2016-2025 retirées (66 dates × échelons) ; notes du lot 20 (2016-1) retirées de ces fichiers, remplacées par la note d'arrêt ; `documentation` des `index.yaml` complétée. Établi ; date : probable.
- **Animatrice sociale** : série complète du CSV (15 dates : 2014-04-01 406,5 ; 2015-01-01 456,5 ; … ; 2025-01-01 1 211,5), dont crans de 2018-529 (probable). Traitement de base inchangé.
- **Travailleurs sociaux, 6 grades** : 2014-04-01 (D. 2014-1780) et 2015-01-01 (+50, D. gouv. 2015-462) ajoutées, valeurs 2016-2025 relevées de 261 / 249 / 238 / 200 / 194 / 185 D (général / en chef / conseiller / principal / travailleur social / adjoint).
- **Primaire** : 4 fichiers `traitement_de_base.yaml` créés (18/20/20/18 échelons ; valeur du niveau, grille A2 ou A1, contrôlée contre `professeur_des_ecoles_primaires` / `professeur_principal_des_ecoles_primaires`) ; `order` et `documentation` des 4 `index.yaml` mis à jour ; `documentation` A1 pour les 3 grades.
- **Maître** : indemnité et traitement de base à `null` au 2015-09-01 ; ISM 2016-2025 retirées.
- Degrés : établi (montants, niveaux, intégration) ; probable (dates de publication faute de clause d'effet, « septembre 2015 » = 1er, cumuls, animatrices sous 2016-1 et 2018-529).

## Contrôles
- 4 609 couples (chemin × échelon × date) du CSV (hors jeunesse et sports et lignes sans valeur) relus dans le modèle chargé : **0 écart** (arrêts : `None`).
- Aucune formule, aucun test, aucun script du dépôt ne lit `fonction_publique` hors `sous_ensembles.py` (liste de dossiers) et `scripts/libelles_ar.py` (exclu) : rien ne lit un grade arrêté. Lecture directe testée sur les grades arrêtés (2013-01-21 : 496 ; 2020-01-01 : `None`).
- `pytest tests/test_fichiers_parametres.py tests/test_parameters.py tests/test_basics.py tests/test_parametres_lisibles.py tests/test_sous_ensembles.py` : 48 passed (127 s). Incidents de rédaction corrigés en route : deux-points dans un scalaire YAML des `documentation`.
- Construction du snapshot de l'app : non lancée ici (le site lit un snapshot, pas le modèle vif) ; à régénérer dans le dépôt repères.

## Écarté
- Jeunesse et sports : rien (indécidable).
- D. gouv. 2015-462 hors service social (consigne : lot suivant).
- Maître de l'éducation manuelle et technique : non modifié.
- Base 2011 et tranche du 1/7/2012 de D. 2012-2967 : non ajoutées (hors CSV).

## Reportés
- D. gouv. 2015-462 : application aux ~60 autres indemnités (primaire, EPS, JS, lycées) ; correction du backlog hérité (« aucune date d'effet » : la date est le 1/1/2015).
- Ajustement JS (50 + 60 + 60 + 90 = 260) : non retenu ; alerte lots 20-21 (corps du primaire : 100 D de moins si ce schéma était vrai) à instruire.
- D. 2019-209 (A3 +80 ?) à relire ; sort exact des maîtres restants après 2015-09 ; réconciliation du dispositif `service social` des repères (`dispositifs/*.yml`) avec ces dates.
- **Défaut du lot 21 repéré, non corrigé** : `label_ar` des échelons de `professeur_hors_classe_emerite_des_ecoles_primaires` (indemnité) garbled (« أستاذ فوق اللدرجة 1 من رتبة مميز ») ; à corriger dans une PR à part (autres grades à vérifier).
- Liens pist.tn : motif `Jo0NNYYYY.pdf` vérifié (HTTP 200) pour 2013 n° 7, 2014 n° 42, 2015 n° 51, 2019 n° 20 ; **JORT 50/2018 : 404** (déjà dans les lots 20-21) ; le décret 2018-529 de l'animatrice est donc sans `href`.

## Lacunes
- D. gouv. 2015-462, 2018-529, 2019-214 : arabe seul. Texte de D. 2014-1780 lu par le juriste ; page de 2015-462 (p. 1625/1626) à caler sur l'imprimé.
- Aucun texte sur les crans JS 2016-2018.

## Tableau avant / après (31/12, échelon 1 ; « — » = pas de valeur ; fichier : ind = indemnité, tra = traitement de base)
|Corps|Grade|Fichier|2013|2014|2015|2016|2017|2018|2019|2022|2025|
|---|---|---|---|---|---|---|---|---|---|---|---|
|enseignants_ecoles_primaires|maitre|ind|422|422|422 → —|517 → —|612 → —|657 → —|732 → —|952 → —|1092 → —|
|enseignants_ecoles_primaires|maitre|tra|360.25|360.25|360.25 → —|360.25 → —|360.25 → —|360.25 → —|360.25 → —|360.25 → —|360.25 → —|
|enseignants_ecoles_primaires|professeur_emerite_classe_exceptionnelle_des_ecoles_primaires|tra|—|—|—|—|—|—|— → 668.5|— → 668.5|— → 668.5|
|enseignants_ecoles_primaires|professeur_hors_classe_des_ecoles_primaires|tra|—|—|— → 566.25|— → 566.25|— → 566.25|— → 566.25|— → 566.25|— → 566.25|— → 566.25|
|enseignants_ecoles_primaires|professeur_hors_classe_emerite_classe_exceptionnelle_des_ecoles_primaires|tra|—|—|—|—|—|—|— → 584.25|— → 584.25|— → 584.25|
|enseignants_ecoles_primaires|professeur_hors_classe_emerite_des_ecoles_primaires|tra|—|—|— → 584.25|— → 584.25|— → 584.25|— → 584.25|— → 584.25|— → 584.25|— → 584.25|
|service_social_administrations_publiques|administrateur_conseiller_du_service_social|ind|438 → —|438 → —|438 → —|548 → —|658 → —|708 → —|798 → —|1078 → —|1278 → —|
|service_social_administrations_publiques|administrateur_conseiller_du_service_social|tra|611 → —|611 → —|611 → —|611 → —|611 → —|611 → —|611 → —|611 → —|611 → —|
|service_social_administrations_publiques|administrateur_du_service_social|ind|396.5 → —|396.5 → —|396.5 → —|506.5 → —|616.5 → —|666.5 → —|756.5 → —|1026.5 → —|1206.5 → —|
|service_social_administrations_publiques|administrateur_du_service_social|tra|521.25 → —|521.25 → —|521.25 → —|521.25 → —|521.25 → —|521.25 → —|521.25 → —|521.25 → —|521.25 → —|
|service_social_administrations_publiques|administrateur_en_chef_du_service_social|ind|467 → —|467 → —|467 → —|577 → —|687 → —|737 → —|827 → —|1107 → —|1307 → —|
|service_social_administrations_publiques|administrateur_en_chef_du_service_social|tra|668.5 → —|668.5 → —|668.5 → —|668.5 → —|668.5 → —|668.5 → —|668.5 → —|668.5 → —|668.5 → —|
|service_social_administrations_publiques|administrateur_general_du_service_social|ind|496 → —|496 → —|496 → —|606 → —|716 → —|766 → —|856 → —|1136 → —|1336 → —|
|service_social_administrations_publiques|administrateur_general_du_service_social|tra|714.5 → —|714.5 → —|714.5 → —|714.5 → —|714.5 → —|714.5 → —|714.5 → —|714.5 → —|714.5 → —|
|service_social_administrations_publiques|animatrice_sociale|ind|276.5|276.5 → 406.5|276.5 → 456.5|361.5 → 541.5|446.5 → 626.5|481.5 → 736.5|551.5 → 881.5|751.5 → 1081.5|881.5 → 1211.5|
|service_social_administrations_publiques|assistant_social|ind|302 → —|302 → —|302 → —|397 → —|492 → —|537 → —|612 → —|832 → —|972 → —|
|service_social_administrations_publiques|assistant_social|tra|360.25 → —|360.25 → —|360.25 → —|360.25 → —|360.25 → —|360.25 → —|360.25 → —|360.25 → —|360.25 → —|
|service_social_administrations_publiques|assistant_social_principal|ind|355.5 → —|355.5 → —|355.5 → —|455.5 → —|555.5 → —|600.5 → —|680.5 → —|918.5 → —|1065.5 → —|
|service_social_administrations_publiques|assistant_social_principal|tra|443 → —|443 → —|443 → —|443 → —|443 → —|443 → —|443 → —|443 → —|443 → —|
|travailleurs_sociaux|travailleur_social|ind|355.5|355.5 → 499.5|355.5 → 549.5|455.5 → 649.5|555.5 → 749.5|675.5 → 869.5|830.5 → 1024.5|1068.5 → 1262.5|1215.5 → 1409.5|
|travailleurs_sociaux|travailleur_social_adjoint|ind|302|302 → 437|302 → 487|397 → 582|492 → 677|612 → 797|762 → 947|982 → 1167|1122 → 1307|
|travailleurs_sociaux|travailleur_social_conseiller|ind|438|438 → 626|438 → 676|548 → 786|658 → 896|783 → 1021|948 → 1186|1228 → 1466|1428 → 1666|
|travailleurs_sociaux|travailleur_social_en_chef|ind|467|467 → 666|467 → 716|577 → 826|687 → 936|812 → 1061|977 → 1226|1257 → 1506|1457 → 1706|
|travailleurs_sociaux|travailleur_social_general|ind|496|496 → 707|496 → 757|606 → 867|716 → 977|841 → 1102|1006 → 1267|1286 → 1547|1486 → 1747|
|travailleurs_sociaux|travailleur_social_principal|ind|396.5|396.5 → 546.5|396.5 → 596.5|506.5 → 706.5|616.5 → 816.5|741.5 → 941.5|906.5 → 1106.5|1176.5 → 1376.5|1356.5 → 1556.5|
