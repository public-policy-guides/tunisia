# Lot 21 — modeliste (primaire, travailleurs sociaux, jeunesse et sports)

Worktree `/tmp/oft-lot21` (branche `tierc-lot21`, depuis origin/master 0.201.45) ; **PR openfisca-tunisia #631**, version 0.201.46, CI verte au premier passage (build 3.10-3.12, dbnomics). Non fusionnée. Script d'outillage non versé au modèle (édition au niveau texte, aller-retour vérifié sur les 44 fichiers avant modification).

## Appliqué
- **D. 2014-3774** : nouveau paramètre `enseignants_ecoles_primaires/indemnite_mensuelle_specifique_2014_3774.yaml` (30/60/90 D au 2015-01-01 / 2016-01-01 / 2017-01-01). **Non branché** : aucune formule ne lit les indemnités de grade (grep), il n'y a donc pas de somme à compléter.
- **Libellé tranché au texte arabe** (JORT 85/2014, p. 2920 du fascicule arabe, extraction propre) : titre du décret « إحداث **منحة شهرية خاصة** … » ; art. 2 « **المنحة الشهرية الخاصة** » → nouveau paramètre. Le libellé générique du modèle « المنحة الخصوصية الشهرية » n'est celui d'aucun texte ; les 11 grades portent l'indemnité de sujétions pédagogiques (D. 2013-2227 art. 3) → « **منحة التكاليف البيداغوجية** » (libellé du CSV et des notes ; non relu dans l'arabe de 2013-2227 dont l'extraction est illisible). Le résumé du juriste et le CSV disent la même chose ; la divergence apparente venait de la lecture du libellé générique actuel. Fichiers non renommés.
- **Primaire** (11 grades : libellés, descriptions, notes) ; maître principal 459,5 + catégorie A3 (index : « Grille de catégorie A3 », 12 dates, références recopiées du maître d'application A3) ; maître d'application principal +0,5 (12 dates) ; A1 PE/PP/PPHC +10/+20/+30 en 2022/2024/2025 (références : « catégorie A1 +100 D »).
- **4 nouveaux grades** (dossiers créés, ISM seule, 18/20/20/18 échelons) : HC émérite 693, HC 623 (2015-06-26, crans A2, relèvements 2019-2025) ; PECE 1 187 (A1) et HCECE 1 083 (A2) au 2019-03-08, valeurs finales puis relèvements.
- **Travailleurs sociaux** (6 grades) : 2018-01-01 (+75 sur la valeur au 31/12/2017), 2018-04-01 +75, 2019-01-01 (+150 sur la valeur de 2018-04-01 d'avant), 2019-03-01 → 2025 +150.
- **Jeunesse et sports** (27 grades) : 2019-11-01 → 2019-03-01 ; base D. 2014-2438 au 2014-07-11 ; classes exceptionnelles 977/833 au 2016-01-26 ; relèvements décalés de +170 / +160 ; EPS primaire HC émérite 953 et HC 883 ; aucun cran 2016-1.
- Degrés : établi (montants lus), probable (dates de publication, « janvier » = 1er, cumuls, valeurs finales 1 187/1 083, chaîne A3 du maître principal, décalage JS), indécidable non posé (crans 2016-2018 JS). Dit dans `documentation`/notes et dans la PR.

## Écarté
- `service_social_administrations_publiques` (7 grades) : non touché, conformément à la consigne.
- Lignes du CSV « 2016-01-26 = 927/783 » : remplacées par 977/833 (la ligne suivante, rétroactive) ; une seule valeur posée.

## Contrôles
- Les 7 140 couples (chemin × échelon × date) du CSV hors service social relus dans le modèle chargé (ParameterNode) : 0 écart.
- Valeurs anciennes assertées avant écriture (valeur_modele du CSV) sur chaque échelon : 0 écart ; tous les échelons sont uniformes dans les 44 fichiers modifiés.
- `pytest tests/test_fichiers_parametres.py tests/test_parameters.py tests/test_basics.py tests/test_parametres_lisibles.py tests/test_sous_ensembles.py` : 48 passed (103 s). Un premier essai avait échoué sur `test_aucune_mention_du_modele` (mot « modèle » dans la documentation) : reformulé.

## Reports
- **Traitement de base des 4 nouveaux grades** (niveaux D. gouv. 2015-521 : HC émérite éch. 1-18 = niveaux 8-25, HC éch. 1-20 = niveaux 6-25 ; 2019-214) : grades sans `traitement_de_base` (`order` de l'index ne liste que l'ISM). Faisable en reprenant la grille A2 par niveau, mais avec dates et références à reconstituer.
- Crans 2016-2018 des 27 grades JS ; statut D. gouv. 2019-956/957 non lu ; grade « maître » après D. gouv. 2019-213 ; relecture de 2019-1133 et 2020-767 pour l'A3 du maître principal.
- **Doublon `service_social_administrations_publiques`** après 2013-01-22 (D. 2013-304) et révision du cran 2016-1 du lot 20 sur ce dossier ; sort de l'animatrice sociale.
- Catégorie A1 vs A2 des grades PE / PP / PPHC / émérite : l'index et le `traitement_de_base` disent « Grille de catégorie A2 » (non modifié) ; les références de l'ISM disent maintenant A1.
- Brancher D. 2014-3774 dans une formule de rémunération quand il en existera une pour le primaire.
- `official_journal_date` non renseigné (convention des lots 19-20) : les dates de JO sont dans les références ; à poser si la règle est étendue aux fichiers `fonction_publique`.

## Lacunes
- D. gouv. 2018-842 et 2019-215 : arabe seul ; D. 2013-2227 : arabe illisible à l'extraction ; D. 2014-3774 : jour d'effet de « janvier » non écrit.
- Liens pist.tn construits par motif (`Jo0852014.pdf`, `Jo0882019.pdf`, `Jo0842018.pdf`, `Jo0082016.pdf`, `Jo0552014.pdf`, `Jo0502018.pdf`) : non rouverts un à un.

## Tableau avant / après (31/12, échelon 1 ; « avant → après (écart) » ; « — » = pas de valeur)
| Corps |Grade|2014|2015|2016|2017|2018|2019|2020|2022|2025|
|---|---|---|---|---|---|---|---|---|---|---|
|enseignants_ecoles_primaires|maitre|422|422|517|612|657|732|882|952|1092|
|enseignants_ecoles_primaires|maitre_dapplication|471.5|471.5|571.5|671.5|716.5|796.5|961.5|1034.5|1181.5|
|enseignants_ecoles_primaires|maitre_dapplication_de_l_education_manuelle_et_technique|471.5|471.5|571.5|671.5|716.5|796.5|961.5|1034.5|1181.5|
|enseignants_ecoles_primaires|maitre_dapplication_principal|541 → 541.5 (+0.1 %)|541 → 541.5 (+0.1 %)|651 → 651.5 (+0.1 %)|761 → 761.5 (+0.1 %)|811 → 811.5 (+0.1 %)|901 → 901.5 (+0.1 %)|1081 → 1081.5 (+0.0 %)|1171 → 1171.5 (+0.0 %)|1351 → 1351.5 (+0.0 %)|
|enseignants_ecoles_primaires|maitre_dapplication_principal_hors_classe|558|558|668|778|828|918|1098|1188|1368|
|enseignants_ecoles_primaires|maitre_de_l_education_manuelle_et_technique|422|422|517|612|657|732|882|952|1092|
|enseignants_ecoles_primaires|maitre_principal|459 → 459.5 (+0.1 %)|459 → 459.5 (+0.1 %)|569 → 559.5 (-1.7 %)|679 → 659.5 (-2.9 %)|729 → 704.5 (-3.4 %)|819 → 784.5 (-4.2 %)|999 → 949.5 (-5.0 %)|1089 → 1022.5 (-6.1 %)|1269 → 1169.5 (-7.8 %)|
|enseignants_ecoles_primaires|professeur_des_ecoles_primaires|573|573|683|793|843|933|1113|1203|1383|
|enseignants_ecoles_primaires|professeur_emerite_classe_exceptionnelle_des_ecoles_primaires|—|—|—|—|—|— → 1187|— → 1367|— → 1467|— → 1667|
|enseignants_ecoles_primaires|professeur_emerite_des_ecoles_primaires|792|792|902|1012|1062|1152|1332|1422 → 1432 (+0.7 %)|1602 → 1632 (+1.9 %)|
|enseignants_ecoles_primaires|professeur_hors_classe_des_ecoles_primaires|—|— → 623|— → 733|— → 843|— → 893|— → 983|— → 1163|— → 1253|— → 1433|
|enseignants_ecoles_primaires|professeur_hors_classe_emerite_classe_exceptionnelle_des_ecoles_primaires|—|—|—|—|—|— → 1083|— → 1263|— → 1353|— → 1533|
|enseignants_ecoles_primaires|professeur_hors_classe_emerite_des_ecoles_primaires|—|— → 693|— → 803|— → 913|— → 963|— → 1053|— → 1233|— → 1323|— → 1503|
|enseignants_ecoles_primaires|professeur_principal_des_ecoles_primaires|642|642|752|862|912|1002|1182|1272 → 1282 (+0.8 %)|1452 → 1482 (+2.1 %)|
|enseignants_ecoles_primaires|professeur_principal_hors_classe_des_ecoles_primaires|717|717|827|937|987|1077|1257|1347 → 1357 (+0.7 %)|1527 → 1557 (+2.0 %)|
|travailleurs_sociaux|travailleur_social|355.5|355.5|455.5|555.5|600.5 → 675.5 (+12.5 %)|680.5 → 830.5 (+22.0 %)|845.5 → 995.5 (+17.7 %)|918.5 → 1068.5 (+16.3 %)|1065.5 → 1215.5 (+14.1 %)|
|travailleurs_sociaux|travailleur_social_adjoint|302|302|397|492|537 → 612 (+14.0 %)|612 → 762 (+24.5 %)|762 → 912 (+19.7 %)|832 → 982 (+18.0 %)|972 → 1122 (+15.4 %)|
|travailleurs_sociaux|travailleur_social_conseiller|438|438|548|658|708 → 783 (+10.6 %)|798 → 948 (+18.8 %)|978 → 1128 (+15.3 %)|1078 → 1228 (+13.9 %)|1278 → 1428 (+11.7 %)|
|travailleurs_sociaux|travailleur_social_en_chef|467|467|577|687|737 → 812 (+10.2 %)|827 → 977 (+18.1 %)|1007 → 1157 (+14.9 %)|1107 → 1257 (+13.6 %)|1307 → 1457 (+11.5 %)|
|travailleurs_sociaux|travailleur_social_general|496|496|606|716|766 → 841 (+9.8 %)|856 → 1006 (+17.5 %)|1036 → 1186 (+14.5 %)|1136 → 1286 (+13.2 %)|1336 → 1486 (+11.2 %)|
|travailleurs_sociaux|travailleur_social_principal|396.5|396.5|506.5|616.5|666.5 → 741.5 (+11.3 %)|756.5 → 906.5 (+19.8 %)|936.5 → 1086.5 (+16.0 %)|1026.5 → 1176.5 (+14.6 %)|1206.5 → 1356.5 (+12.4 %)|
|personnels_enseignants_jeunesse_sports|educateur_je|— → 459.5|— → 459.5|— → 459.5|— → 459.5|— → 459.5|539.5 → 699.5 (+29.7 %)|704.5 → 864.5 (+22.7 %)|777.5 → 937.5 (+20.6 %)|924.5 → 1084.5 (+17.3 %)|
|personnels_enseignants_jeunesse_sports|maitre_application_ep|— → 471.5|— → 471.5|— → 471.5|— → 471.5|— → 471.5|551.5 → 711.5 (+29.0 %)|716.5 → 876.5 (+22.3 %)|789.5 → 949.5 (+20.3 %)|936.5 → 1096.5 (+17.1 %)|
|personnels_enseignants_jeunesse_sports|maitre_application_principal_ep|— → 541.5|— → 541.5|— → 541.5|— → 541.5|— → 541.5|631.5 → 801.5 (+26.9 %)|811.5 → 981.5 (+20.9 %)|901.5 → 1071.5 (+18.9 %)|1081.5 → 1251.5 (+15.7 %)|
|personnels_enseignants_jeunesse_sports|maitre_application_principal_hors_classe_ep|— → 558|— → 558|— → 558|— → 558|— → 558|648 → 818 (+26.2 %)|828 → 998 (+20.5 %)|918 → 1088 (+18.5 %)|1098 → 1268 (+15.5 %)|
|personnels_enseignants_jeunesse_sports|maitre_principal_ep|— → 459.5|— → 459.5|— → 459.5|— → 459.5|— → 459.5|539.5 → 699.5 (+29.7 %)|704.5 → 864.5 (+22.7 %)|777.5 → 937.5 (+20.6 %)|924.5 → 1084.5 (+17.3 %)|
|personnels_enseignants_jeunesse_sports|professeur_emerite_classe_exceptionnelle_ep|—|—|— → 833|— → 833|— → 833|873 → 1043 (+19.5 %)|1053 → 1223 (+16.1 %)|1143 → 1313 (+14.9 %)|1323 → 1493 (+12.8 %)|
|personnels_enseignants_jeunesse_sports|professeur_emerite_classe_exceptionnelle_je|—|—|— → 833|— → 833|— → 833|873 → 1043 (+19.5 %)|1053 → 1223 (+16.1 %)|1143 → 1313 (+14.9 %)|1323 → 1493 (+12.8 %)|
|personnels_enseignants_jeunesse_sports|professeur_emerite_ep|— → 693|— → 693|— → 693|— → 693|— → 693|783 → 953 (+21.7 %)|963 → 1133 (+17.7 %)|1053 → 1223 (+16.1 %)|1233 → 1403 (+13.8 %)|
|personnels_enseignants_jeunesse_sports|professeur_emerite_ep_ecoles_primaires|— → 792|— → 792|— → 792|— → 792|— → 792|882 → 1052 (+19.3 %)|1062 → 1232 (+16.0 %)|1162 → 1332 (+14.6 %)|1362 → 1532 (+12.5 %)|
|personnels_enseignants_jeunesse_sports|professeur_emerite_je|— → 693|— → 693|— → 693|— → 693|— → 693|783 → 953 (+21.7 %)|963 → 1133 (+17.7 %)|1053 → 1223 (+16.1 %)|1233 → 1403 (+13.8 %)|
|personnels_enseignants_jeunesse_sports|professeur_enseignement_secondaire_ep|— → 573|— → 573|— → 573|— → 573|— → 573|663 → 833 (+25.6 %)|843 → 1013 (+20.2 %)|933 → 1103 (+18.2 %)|1113 → 1283 (+15.3 %)|
|personnels_enseignants_jeunesse_sports|professeur_ep_ecoles_primaires|— → 573|— → 573|— → 573|— → 573|— → 573|663 → 833 (+25.6 %)|843 → 1013 (+20.2 %)|933 → 1103 (+18.2 %)|1113 → 1283 (+15.3 %)|
|personnels_enseignants_jeunesse_sports|professeur_hors_classe_emerite_ep_ecoles_primaires|—|—|—|—|—|713 → 953 (+33.7 %)|893 → 1133 (+26.9 %)|983 → 1223 (+24.4 %)|1163 → 1403 (+20.6 %)|
|personnels_enseignants_jeunesse_sports|professeur_hors_classe_ep|— → 623|— → 623|— → 623|— → 623|— → 623|713 → 883 (+23.8 %)|893 → 1063 (+19.0 %)|983 → 1153 (+17.3 %)|1163 → 1333 (+14.6 %)|
|personnels_enseignants_jeunesse_sports|professeur_hors_classe_ep_ecoles_primaires|—|—|—|—|—|713 → 883 (+23.8 %)|893 → 1063 (+19.0 %)|983 → 1153 (+17.3 %)|1163 → 1333 (+14.6 %)|
|personnels_enseignants_jeunesse_sports|professeur_hors_classe_je|— → 623|— → 623|— → 623|— → 623|— → 623|713 → 883 (+23.8 %)|893 → 1063 (+19.0 %)|983 → 1153 (+17.3 %)|1163 → 1333 (+14.6 %)|
|personnels_enseignants_jeunesse_sports|professeur_je|— → 573|— → 573|— → 573|— → 573|— → 573|663 → 833 (+25.6 %)|843 → 1013 (+20.2 %)|933 → 1103 (+18.2 %)|1113 → 1283 (+15.3 %)|
|personnels_enseignants_jeunesse_sports|professeur_principal_emerite_classe_exceptionnelle_ep|—|—|— → 977|— → 977|— → 977|1017 → 1187 (+16.7 %)|1197 → 1367 (+14.2 %)|1297 → 1467 (+13.1 %)|1497 → 1667 (+11.4 %)|
|personnels_enseignants_jeunesse_sports|professeur_principal_emerite_classe_exceptionnelle_je|—|—|— → 977|— → 977|— → 977|1017 → 1187 (+16.7 %)|1197 → 1367 (+14.2 %)|1297 → 1467 (+13.1 %)|1497 → 1667 (+11.4 %)|
|personnels_enseignants_jeunesse_sports|professeur_principal_emerite_ep|— → 807|— → 807|— → 807|— → 807|— → 807|897 → 1067 (+19.0 %)|1077 → 1247 (+15.8 %)|1177 → 1347 (+14.4 %)|1377 → 1547 (+12.3 %)|
|personnels_enseignants_jeunesse_sports|professeur_principal_emerite_je|— → 807|— → 807|— → 807|— → 807|— → 807|897 → 1067 (+19.0 %)|1077 → 1247 (+15.8 %)|1177 → 1347 (+14.4 %)|1377 → 1547 (+12.3 %)|
|personnels_enseignants_jeunesse_sports|professeur_principal_ep|— → 642|— → 642|— → 642|— → 642|— → 642|732 → 902 (+23.2 %)|912 → 1082 (+18.6 %)|1012 → 1182 (+16.8 %)|1212 → 1382 (+14.0 %)|
|personnels_enseignants_jeunesse_sports|professeur_principal_ep_ecoles_primaires|— → 642|— → 642|— → 642|— → 642|— → 642|732 → 902 (+23.2 %)|912 → 1082 (+18.6 %)|1012 → 1182 (+16.8 %)|1212 → 1382 (+14.0 %)|
|personnels_enseignants_jeunesse_sports|professeur_principal_hors_classe_ep|— → 717|— → 717|— → 717|— → 717|— → 717|807 → 977 (+21.1 %)|987 → 1157 (+17.2 %)|1087 → 1257 (+15.6 %)|1287 → 1457 (+13.2 %)|
|personnels_enseignants_jeunesse_sports|professeur_principal_hors_classe_ep_ecoles_primaires|— → 717|— → 717|— → 717|— → 717|— → 717|807 → 977 (+21.1 %)|987 → 1157 (+17.2 %)|1087 → 1257 (+15.6 %)|1287 → 1457 (+13.2 %)|
|personnels_enseignants_jeunesse_sports|professeur_principal_hors_classe_je|— → 717|— → 717|— → 717|— → 717|— → 717|807 → 977 (+21.1 %)|987 → 1157 (+17.2 %)|1087 → 1257 (+15.6 %)|1287 → 1457 (+13.2 %)|
|personnels_enseignants_jeunesse_sports|professeur_principal_je|— → 642|— → 642|— → 642|— → 642|— → 642|732 → 902 (+23.2 %)|912 → 1082 (+18.6 %)|1012 → 1182 (+16.8 %)|1212 → 1382 (+14.0 %)|

Sur 402 couples (grade × année) du tableau, 278 bougent de plus de 10 % ou passent de « sans valeur » à une valeur.
