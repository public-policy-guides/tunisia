# Lot 20 — modeliste (D. gouv. 2016-1 appliqué à 54 corps)

Worktree `/tmp/oft-lot20` (branche `tierc-lot20`, depuis origin/master 0.201.44) ; **PR openfisca-tunisia #630**, version 0.201.45. Non fusionnée. Commit `6a2c26f7`.
Méthode du lot 19 (édition au niveau texte par script, assertions sur les anciennes valeurs, note d'en-tête par paramètre, référence au décret par date, degré « probable » pour la lecture cumulative). Script d'outillage non versé au modèle.

## Appliqué
- 274 fichiers `indemnite_specifique_mensuelle.yaml`, **54 corps** (52 « APPLIQUER » + 2 « art. 2 seul » de la table du juriste ; la demande parlait de 55 : un seul de moins trouvé dans la table et dans le CSV, **à confirmer**).
- 30 420 valeurs ajoutées (5 crans, ou 2 pour les lycées et l'anglais/informatique), ~39 000 références complétées (note de relèvement ajoutée à la référence existante : 36 489 notes prolongées, 2 588 créées, aucune référence détruite).
- Relèvement des valeurs 2019-03-01 à 2025-01-01 : +270 (A1, A2), +245 (A3), +235 (B), +205 (C, D) ; +120 pour `enseignants_lycees` et `enseignants_de_langue_anglaise_et_d_informatique` (art. 2 seul).
- `maitres_principaux_eps` : 459,5 daté du 2014-07-11 (clé 2016-01-26 supprimée, référence réécrite : D. 2014-2438, publication, probable) puis crans A3.
- Aucun corps exclu ou « à instruire » touché.

## Contrôles
- **Avant écriture** : 69 497 couples (paramètre × échelon × date) du CSV (3 120 lignes) comparés au YAML : valeur du modèle attendue partout (0 écart) ; tout nœud couvert a une valeur de base au 31/12/2015 ; aucun nœud du fichier non couvert ; seule date hors CSV : 2016-01-26 des maîtres principaux EPS (traitée par la règle).
- **Après écriture** : les mêmes 69 497 couples relus dans le modèle chargé (ParameterNode sur `fonction_publique/`) : valeur de la loi du CSV, **0 écart**.
- Tableau recalculé par script sur le modèle chargé (avant = HEAD, après = branche) : identique à celui du juriste, sauf `maitres_principaux_eps` (le juriste a « — » en 2016-2018 pour l'avant ; le modèle avait déjà 459,5 dès le 26/1/2016 ; cas >10 % : 10/10 au lieu de 7/7).
- Tests : `pytest tests/test_fichiers_parametres.py tests/test_parameters.py tests/test_basics.py tests/test_parametres_lisibles.py tests/test_sous_ensembles.py` : 48 passed (111 s). Aucune formule ni test YAML ne lit ces ISM (grep) : rien ne bouge. `uv.lock` restauré.

## Tableau avant / après (31/12, échelon 1 du grade représentatif ; « avant → après (écart) »)

Grade représentatif = celui du tableau du juriste (nom complet du dossier de grade).

| Corps | Grade | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| analystes_techniciens_informatique | analyste | 894 → 1004 (+12.3 %) | 894 → 1114 (+24.6 %) | 894 → 1164 (+30.2 %) | 984 → 1254 (+27.4 %) | 1074 → 1344 (+25.1 %) | 1074 → 1344 (+25.1 %) | 1164 → 1434 (+23.2 %) | 1164 → 1434 (+23.2 %) | 1254 → 1524 (+21.5 %) | 1344 → 1614 (+20.1 %) |
| architectes_de_l_administration | architecte | 838 → 948 (+13.1 %) | 838 → 1058 (+26.3 %) | 838 → 1108 (+32.2 %) | 928 → 1198 (+29.1 %) | 1018 → 1288 (+26.5 %) | 1018 → 1288 (+26.5 %) | 1108 → 1378 (+24.4 %) | 1108 → 1378 (+24.4 %) | 1198 → 1468 (+22.5 %) | 1288 → 1558 (+21.0 %) |
| assistants_application_recherche_ens_sup | assistant_application_recherche | 456 → 556 (+21.9 %) | 456 → 656 (+43.9 %) | 456 → 701 (+53.7 %) | 536 → 781 (+45.7 %) | 701 → 946 (+35.0 %) | 701 → 946 (+35.0 %) | 774 → 1019 (+31.7 %) | 774 → 1019 (+31.7 %) | 847 → 1092 (+28.9 %) | 921 → 1166 (+26.6 %) |
| cadre_commun_medecins_veterinaires | medecin_veterinaire | 1254 → 1364 (+8.8 %) | 1254 → 1474 (+17.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) |
| cadres_des_metiers_du_sport | animateur_d_application_en_sport_pour_tous | 326.5 → 426.5 (+30.6 %) | 326.5 → 526.5 (+61.3 %) | 326.5 → 571.5 (+75.0 %) | 406.5 → 651.5 (+60.3 %) | 571.5 → 816.5 (+42.9 %) | 571.5 → 816.5 (+42.9 %) | 644.5 → 889.5 (+38.0 %) | 644.5 → 889.5 (+38.0 %) | 717.5 → 962.5 (+34.1 %) | 791.5 → 1036.5 (+31.0 %) |
| conseillers_educatifs | conseiller_educatif | 826 → 936 (+13.3 %) | 826 → 1046 (+26.6 %) | 826 → 1096 (+32.7 %) | 916 → 1186 (+29.5 %) | 1096 → 1366 (+24.6 %) | 1096 → 1366 (+24.6 %) | 1186 → 1456 (+22.8 %) | 1186 → 1456 (+22.8 %) | 1276 → 1546 (+21.2 %) | 1366 → 1636 (+19.8 %) |
| conseillers_praticiens_en_education_relevant | conseiller_praticien_adjoint_en_education | 407 → 502 (+23.3 %) | 407 → 597 (+46.7 %) | 407 → 642 (+57.7 %) | 482 → 717 (+48.8 %) | 632 → 867 (+37.2 %) | 632 → 867 (+37.2 %) | 702 → 937 (+33.5 %) | 702 → 937 (+33.5 %) | 772 → 1007 (+30.4 %) | 842 → 1077 (+27.9 %) |
| conseillers_rapporteurs_contentieux_etat | conseiller_rapporteur | 1471 → 1581 (+7.5 %) | 1471 → 1691 (+15.0 %) | 1471 → 1741 (+18.4 %) | 1561 → 1831 (+17.3 %) | 1741 → 2011 (+15.5 %) | 1741 → 2011 (+15.5 %) | 1841 → 2111 (+14.7 %) | 1841 → 2111 (+14.7 %) | 1941 → 2211 (+13.9 %) | 2041 → 2311 (+13.2 %) |
| conservation_de_la_propriete_fonciere | agent_de_constatation_de_la_propriete_fonciere | 470.75 → 555.75 (+18.1 %) | 470.75 → 640.75 (+36.1 %) | 470.75 → 675.75 (+43.5 %) | 540.75 → 745.75 (+37.9 %) | 675.75 → 880.75 (+30.3 %) | 675.75 → 880.75 (+30.3 %) | 675.75 → 880.75 (+30.3 %) | 675.75 → 880.75 (+30.3 %) | 675.75 → 880.75 (+30.3 %) | 675.75 → 880.75 (+30.3 %) |
| controle_depenses_publiques | attache_controle_depenses_publiques | 431.5 → 531.5 (+23.2 %) | 431.5 → 631.5 (+46.3 %) | 431.5 → 676.5 (+56.8 %) | 511.5 → 756.5 (+47.9 %) | 676.5 → 921.5 (+36.2 %) | 676.5 → 921.5 (+36.2 %) | 749.5 → 994.5 (+32.7 %) | 749.5 → 994.5 (+32.7 %) | 822.5 → 1067.5 (+29.8 %) | 896.5 → 1141.5 (+27.3 %) |
| controle_etat_presidence | controleur_adjoint_etat | 731 → 841 (+15.0 %) | 731 → 951 (+30.1 %) | 731 → 1001 (+36.9 %) | 821 → 1091 (+32.9 %) | 1227 → 1497 (+22.0 %) | 1451 → 1721 (+18.6 %) | 1551 → 1821 (+17.4 %) | 1551 → 1821 (+17.4 %) | 1651 → 1921 (+16.4 %) | 1751 → 2021 (+15.4 %) |
| controle_general_domaines_etat | controleur_adjoint_domaines_etat | 1080 → 1190 (+10.2 %) | 1080 → 1300 (+20.4 %) | 1080 → 1350 (+25.0 %) | 1170 → 1440 (+23.1 %) | 1576 → 1846 (+17.1 %) | 1800 → 2070 (+15.0 %) | 1900 → 2170 (+14.2 %) | 1900 → 2170 (+14.2 %) | 2000 → 2270 (+13.5 %) | 2100 → 2370 (+12.9 %) |
| controle_general_finances | controleur_finances_deuxieme_classe | 1221 → 1331 (+9.0 %) | 1221 → 1441 (+18.0 %) | 1221 → 1491 (+22.1 %) | 1311 → 1581 (+20.6 %) | 1491 → 1761 (+18.1 %) | 1491 → 1761 (+18.1 %) | 1591 → 1861 (+17.0 %) | 1591 → 1861 (+17.0 %) | 1691 → 1961 (+16.0 %) | 1791 → 2061 (+15.1 %) |
| controle_general_services_publics | controleur_adjoint_services_publics | 1080 → 1190 (+10.2 %) | 1080 → 1300 (+20.4 %) | 1080 → 1350 (+25.0 %) | 1170 → 1440 (+23.1 %) | 1576 → 1846 (+17.1 %) | 1800 → 2070 (+15.0 %) | 1900 → 2170 (+14.2 %) | 1900 → 2170 (+14.2 %) | 2000 → 2270 (+13.5 %) | 2100 → 2370 (+12.9 %) |
| controleurs_reviseurs_commande_publique | controleur_adjoint_commande_publique | 731 → 841 (+15.0 %) | 731 → 951 (+30.1 %) | 731 → 1001 (+36.9 %) | 821 → 1091 (+32.9 %) | 1227 → 1497 (+22.0 %) | 1451 → 1721 (+18.6 %) | 1551 → 1821 (+17.4 %) | 1551 → 1821 (+17.4 %) | 1651 → 1921 (+16.4 %) | 1751 → 2021 (+15.4 %) |
| delegues_protection_enfance | delegue_adjoint_protection_enfance | 721.5 → 831.5 (+15.2 %) | 721.5 → 941.5 (+30.5 %) | 721.5 → 991.5 (+37.4 %) | 811.5 → 1081.5 (+33.3 %) | 991.5 → 1261.5 (+27.2 %) | 991.5 → 1261.5 (+27.2 %) | 1081.5 → 1351.5 (+25.0 %) | 1081.5 → 1351.5 (+25.0 %) | 1171.5 → 1441.5 (+23.0 %) | 1261.5 → 1531.5 (+21.4 %) |
| enseignants_chercheurs_superieur_agricole | assistant_de_l_enseignement_superieur_agricole | 1153.5 → 1263.5 (+9.5 %) | 1153.5 → 1373.5 (+19.1 %) | 1153.5 → 1423.5 (+23.4 %) | 1153.5 → 1423.5 (+23.4 %) | 1153.5 → 1423.5 (+23.4 %) | 1603.5 → 1873.5 (+16.8 %) | 1703.5 → 1973.5 (+15.8 %) | 1703.5 → 1973.5 (+15.8 %) | 1803.5 → 2073.5 (+15.0 %) | 1903.5 → 2173.5 (+14.2 %) |
| enseignants_chercheurs_universites | assistant | 1153.5 → 1263.5 (+9.5 %) | 1153.5 → 1373.5 (+19.1 %) | 1153.5 → 1423.5 (+23.4 %) | 1243.5 → 1513.5 (+21.7 %) | 1649.5 → 1919.5 (+16.4 %) | 1873.5 → 2143.5 (+14.4 %) | 1973.5 → 2243.5 (+13.7 %) | 1973.5 → 2243.5 (+13.7 %) | 2073.5 → 2343.5 (+13.0 %) | 2173.5 → 2443.5 (+12.4 %) |
| enseignants_de_langue_anglaise_et_d_informatique | professeur | 573 → 633 (+10.5 %) | 573 → 693 (+20.9 %) | 573 → 693 (+20.9 %) | 663 → 783 (+18.1 %) | 843 → 963 (+14.2 %) | 843 → 963 (+14.2 %) | 933 → 1053 (+12.9 %) | 933 → 1053 (+12.9 %) | 1023 → 1143 (+11.7 %) | 1113 → 1233 (+10.8 %) |
| enseignants_ecoles_primaires | maitre | 422 → 517 (+22.5 %) | 422 → 612 (+45.0 %) | 422 → 657 (+55.7 %) | 497 → 732 (+47.3 %) | 647 → 882 (+36.3 %) | 647 → 882 (+36.3 %) | 717 → 952 (+32.8 %) | 717 → 952 (+32.8 %) | 787 → 1022 (+29.9 %) | 857 → 1092 (+27.4 %) |
| enseignants_lycees | professeur_de_l_enseignement_hors_classe | 623 → 683 (+9.6 %) | 623 → 743 (+19.3 %) | 623 → 743 (+19.3 %) | 713 → 833 (+16.8 %) | 893 → 1013 (+13.4 %) | 893 → 1013 (+13.4 %) | 983 → 1103 (+12.2 %) | 983 → 1103 (+12.2 %) | 1073 → 1193 (+11.2 %) | 1163 → 1283 (+10.3 %) |
| enseignants_technologues | maitre_technologue | 1297 → 1407 (+8.5 %) | 1297 → 1517 (+17.0 %) | 1297 → 1567 (+20.8 %) | 1387 → 1657 (+19.5 %) | 1817 → 2087 (+14.9 %) | 2067 → 2337 (+13.1 %) | 2167 → 2437 (+12.5 %) | 2167 → 2437 (+12.5 %) | 2267 → 2537 (+11.9 %) | 2367 → 2637 (+11.4 %) |
| enseignement_jeunesse_enfance | animateur | 584 → 679 (+16.3 %) | 584 → 774 (+32.5 %) | 584 → 819 (+40.2 %) | 659 → 894 (+35.7 %) | 809 → 1044 (+29.0 %) | 809 → 1044 (+29.0 %) | 879 → 1114 (+26.7 %) | 879 → 1114 (+26.7 %) | 949 → 1184 (+24.8 %) | 1019 → 1254 (+23.1 %) |
| enseignement_secondaire_technique_professionnel | chef_travaux_enseignement_technique_1er_cycle | 530.5 → 630.5 (+18.9 %) | 530.5 → 730.5 (+37.7 %) | 530.5 → 775.5 (+46.2 %) | 610.5 → 855.5 (+40.1 %) | 775.5 → 1020.5 (+31.6 %) | 775.5 → 1020.5 (+31.6 %) | 848.5 → 1093.5 (+28.9 %) | 848.5 → 1093.5 (+28.9 %) | 921.5 → 1166.5 (+26.6 %) | 995.5 → 1240.5 (+24.6 %) |
| geologues | geologue | 894 → 1004 (+12.3 %) | 894 → 1114 (+24.6 %) | 894 → 1164 (+30.2 %) | 984 → 1254 (+27.4 %) | 1224 → 1494 (+22.1 %) | 1374 → 1644 (+19.7 %) | 1464 → 1734 (+18.4 %) | 1464 → 1734 (+18.4 %) | 1554 → 1824 (+17.4 %) | 1644 → 1914 (+16.4 %) |
| greffe_tribunal_administratif | administrateur_conseiller_du_greffe | 923.5 → 1033.5 (+11.9 %) | 923.5 → 1143.5 (+23.8 %) | 923.5 → 1193.5 (+29.2 %) | 1013.5 → 1283.5 (+26.6 %) | 1193.5 → 1463.5 (+22.6 %) | 1193.5 → 1463.5 (+22.6 %) | 1293.5 → 1563.5 (+20.9 %) | 1293.5 → 1563.5 (+20.9 %) | 1393.5 → 1663.5 (+19.4 %) | 1493.5 → 1763.5 (+18.1 %) |
| greffes_cour_des_comptes | administrateur_conseiller_greffe_cour_comptes | 923.5 → 1033.5 (+11.9 %) | 923.5 → 1143.5 (+23.8 %) | 923.5 → 1193.5 (+29.2 %) | 1013.5 → 1283.5 (+26.6 %) | 1193.5 → 1463.5 (+22.6 %) | 1193.5 → 1463.5 (+22.6 %) | 1293.5 → 1563.5 (+20.9 %) | 1293.5 → 1563.5 (+20.9 %) | 1393.5 → 1663.5 (+19.4 %) | 1493.5 → 1763.5 (+18.1 %) |
| greffes_juridictions_ordre_judiciaire | administrateur_conseiller_greffe_juridiction | 923.5 → 1033.5 (+11.9 %) | 923.5 → 1143.5 (+23.8 %) | 923.5 → 1193.5 (+29.2 %) | 1013.5 → 1283.5 (+26.6 %) | 1193.5 → 1463.5 (+22.6 %) | 1193.5 → 1463.5 (+22.6 %) | 1293.5 → 1563.5 (+20.9 %) | 1293.5 → 1563.5 (+20.9 %) | 1393.5 → 1663.5 (+19.4 %) | 1493.5 → 1763.5 (+18.1 %) |
| huissiers_tresor | huissier_central_tresor | 540 → 650 (+20.4 %) | 540 → 760 (+40.7 %) | 540 → 810 (+50.0 %) | 630 → 900 (+42.9 %) | 810 → 1080 (+33.3 %) | 810 → 1080 (+33.3 %) | 910 → 1180 (+29.7 %) | 910 → 1180 (+29.7 %) | 1010 → 1280 (+26.7 %) | 1110 → 1380 (+24.3 %) |
| infirmiers_de_la_sante_publique | auxiliaire_de_la_sante_publique | 462 → 547 (+18.4 %) | 462 → 632 (+36.8 %) | 462 → 667 (+44.4 %) | 532 → 737 (+38.5 %) | 667 → 872 (+30.7 %) | 667 → 872 (+30.7 %) | 732 → 937 (+28.0 %) | 732 → 937 (+28.0 %) | 797 → 1002 (+25.7 %) | 862 → 1067 (+23.8 %) |
| ingenieurs_des_administrations_publiques | ingenieur_des_travaux | 838 → 948 (+13.1 %) | 838 → 1058 (+26.3 %) | 838 → 1108 (+32.2 %) | 928 → 1198 (+29.1 %) | 1258 → 1528 (+21.5 %) | 1408 → 1678 (+19.2 %) | 1508 → 1778 (+17.9 %) | 1508 → 1778 (+17.9 %) | 1608 → 1878 (+16.8 %) | 1708 → 1978 (+15.8 %) |
| inspecteurs_medicaux | inspecteur_divisionnaire_de_la_sante_publique | 2618 → 2728 (+4.2 %) | 2618 → 2838 (+8.4 %) | 2618 → 2888 (+10.3 %) | 2708 → 2978 (+10.0 %) | 2888 → 3158 (+9.3 %) | 2888 → 3158 (+9.3 %) | 2988 → 3258 (+9.0 %) | 2988 → 3258 (+9.0 %) | 3088 → 3358 (+8.7 %) | 3188 → 3458 (+8.5 %) |
| inspection_medicale_du_travail | medecin_inspecteur_divisionnaire_du_travail | 2212 → 2322 (+5.0 %) | 2212 → 2432 (+9.9 %) | 2212 → 2482 (+12.2 %) | 2212 → 2482 (+12.2 %) | 2212 → 2482 (+12.2 %) | 2212 → 2482 (+12.2 %) | 2312 → 2582 (+11.7 %) | 2312 → 2582 (+11.7 %) | 2412 → 2682 (+11.2 %) | 2512 → 2782 (+10.7 %) |
| maitres_auxiliaires_education | maitre_auxiliaire_de_la_categorie_a | 636 → 746 (+17.3 %) | 636 → 856 (+34.6 %) | 636 → 906 (+42.5 %) | 726 → 996 (+37.2 %) | 906 → 1176 (+29.8 %) | 906 → 1176 (+29.8 %) | 996 → 1266 (+27.1 %) | 996 → 1266 (+27.1 %) | 1086 → 1356 (+24.9 %) | 1176 → 1446 (+23.0 %) |
| maitres_principaux_eps | maitre_principal_education_physique_sportive | 459.5 → 559.5 (+21.8 %) | 459.5 → 659.5 (+43.5 %) | 459.5 → 704.5 (+53.3 %) | 539.5 → 784.5 (+45.4 %) | 704.5 → 949.5 (+34.8 %) | 704.5 → 949.5 (+34.8 %) | 777.5 → 1022.5 (+31.5 %) | 777.5 → 1022.5 (+31.5 %) | 850.5 → 1095.5 (+28.8 %) | 924.5 → 1169.5 (+26.5 %) |
| medecins_dentistes_hospitalo_sanitaires | medecin_dentiste_de_la_sante_publique | 1449 → 1559 (+7.6 %) | 1449 → 1669 (+15.2 %) | 1449 → 1719 (+18.6 %) | 1539 → 1809 (+17.5 %) | 1969 → 2239 (+13.7 %) | 2219 → 2489 (+12.2 %) | 2319 → 2589 (+11.6 %) | 2319 → 2589 (+11.6 %) | 2419 → 2689 (+11.2 %) | 2519 → 2789 (+10.7 %) |
| medecins_dentistes_hospitalo_universitaires | assistant_hospitalo_universitaire_en_medecine_dentaire | 1284 → 1394 (+8.6 %) | 1284 → 1504 (+17.1 %) | 1284 → 1554 (+21.0 %) | 1374 → 1644 (+19.7 %) | 1904 → 2174 (+14.2 %) | 2254 → 2524 (+12.0 %) | 2354 → 2624 (+11.5 %) | 2354 → 2624 (+11.5 %) | 2454 → 2724 (+11.0 %) | 2554 → 2824 (+10.6 %) |
| medecins_dentistes_sante_publique | medecin_dentiste_major_sante_publique | 2569 → 2679 (+4.3 %) | 2569 → 2789 (+8.6 %) | 2569 → 2839 (+10.5 %) | 2659 → 2929 (+10.2 %) | 3139 → 3409 (+8.6 %) | 3439 → 3709 (+7.9 %) | 3539 → 3809 (+7.6 %) | 3539 → 3809 (+7.6 %) | 3639 → 3909 (+7.4 %) | 3739 → 4009 (+7.2 %) |
| medecins_hospitalo_universitaires | assistant_hospitalo_universitaire_en_medecine | 1505.25 → 1615.25 (+7.3 %) | 1505.25 → 1725.25 (+14.6 %) | 1505.25 → 1775.25 (+17.9 %) | 1595.25 → 1865.25 (+16.9 %) | 2125.25 → 2395.25 (+12.7 %) | 2475.25 → 2745.25 (+10.9 %) | 2575.25 → 2845.25 (+10.5 %) | 2575.25 → 2845.25 (+10.5 %) | 2675.25 → 2945.25 (+10.1 %) | 2775.25 → 3045.25 (+9.7 %) |
| medecins_veterinaires_hospitalo_universitaires | assistant_hospitalo_universitaire_en_medecine_veterinaire | 1284 → 1394 (+8.6 %) | 1284 → 1504 (+17.1 %) | 1284 → 1554 (+21.0 %) | 1284 → 1554 (+21.0 %) | 1284 → 1554 (+21.0 %) | 1984 → 2254 (+13.6 %) | 2084 → 2354 (+13.0 %) | 2084 → 2354 (+13.0 %) | 2184 → 2454 (+12.4 %) | 2284 → 2554 (+11.8 %) |
| medical_hospitalo_sanitaire | medecin_de_la_sante_publique | 1845 → 1955 (+6.0 %) | 1845 → 2065 (+11.9 %) | 1845 → 2115 (+14.6 %) | 1935 → 2205 (+14.0 %) | 2365 → 2635 (+11.4 %) | 2615 → 2885 (+10.3 %) | 2715 → 2985 (+9.9 %) | 2715 → 2985 (+9.9 %) | 2815 → 3085 (+9.6 %) | 2915 → 3185 (+9.3 %) |
| personnels_civils_enseignement_superieur_militaire | maitre_assistant_enseignement_superieur_militaire | 1397.5 → 1507.5 (+7.9 %) | 1397.5 → 1617.5 (+15.7 %) | 1397.5 → 1667.5 (+19.3 %) | 1487.5 → 1757.5 (+18.2 %) | 1667.5 → 1937.5 (+16.2 %) | 1667.5 → 1937.5 (+16.2 %) | 1767.5 → 2037.5 (+15.3 %) | 1767.5 → 2037.5 (+15.3 %) | 1867.5 → 2137.5 (+14.5 %) | 1967.5 → 2237.5 (+13.7 %) |
| pharmaciens_de_la_sante_publique | pharmacien_biologiste_de_la_sante_publique | 1775 → 1885 (+6.2 %) | 1775 → 1995 (+12.4 %) | 1775 → 2045 (+15.2 %) | 1865 → 2135 (+14.5 %) | 2045 → 2315 (+13.2 %) | 2045 → 2315 (+13.2 %) | 2145 → 2415 (+12.6 %) | 2145 → 2415 (+12.6 %) | 2245 → 2515 (+12.0 %) | 2345 → 2615 (+11.5 %) |
| pharmaciens_hospitalo_universitaires | assistant_hospitalo_universitaire_en_pharmacie | 1284 → 1394 (+8.6 %) | 1284 → 1504 (+17.1 %) | 1284 → 1554 (+21.0 %) | 1374 → 1644 (+19.7 %) | 1904 → 2174 (+14.2 %) | 2254 → 2524 (+12.0 %) | 2354 → 2624 (+11.5 %) | 2354 → 2624 (+11.5 %) | 2454 → 2724 (+11.0 %) | 2554 → 2824 (+10.6 %) |
| predicateurs_initiateurs_affaires_religieuses | initiateur | 422 → 517 (+22.5 %) | 422 → 612 (+45.0 %) | 422 → 657 (+55.7 %) | 497 → 732 (+47.3 %) | 647 → 882 (+36.3 %) | 647 → 882 (+36.3 %) | 717 → 952 (+32.8 %) | 717 → 952 (+32.8 %) | 787 → 1022 (+29.9 %) | 857 → 1092 (+27.4 %) |
| psychologues_administrations_publiques | psychologue | 787 → 897 (+14.0 %) | 787 → 1007 (+28.0 %) | 787 → 1057 (+34.3 %) | 877 → 1147 (+30.8 %) | 1057 → 1327 (+25.5 %) | 1057 → 1327 (+25.5 %) | 1147 → 1417 (+23.5 %) | 1147 → 1417 (+23.5 %) | 1237 → 1507 (+21.8 %) | 1327 → 1597 (+20.3 %) |
| redacteurs_actes_conservation_fonciere | redacteur_actes_cpf | 813 → 923 (+13.5 %) | 813 → 1033 (+27.1 %) | 813 → 1083 (+33.2 %) | 903 → 1173 (+29.9 %) | 1083 → 1353 (+24.9 %) | 1083 → 1353 (+24.9 %) | 1083 → 1353 (+24.9 %) | 1083 → 1353 (+24.9 %) | 1083 → 1353 (+24.9 %) | 1083 → 1353 (+24.9 %) |
| service_social_administrations_publiques | administrateur_conseiller_du_service_social | 438 → 548 (+25.1 %) | 438 → 658 (+50.2 %) | 438 → 708 (+61.6 %) | 528 → 798 (+51.1 %) | 708 → 978 (+38.1 %) | 708 → 978 (+38.1 %) | 808 → 1078 (+33.4 %) | 808 → 1078 (+33.4 %) | 908 → 1178 (+29.7 %) | 1008 → 1278 (+26.8 %) |
| surveillance_etablissements_socio_educatifs | surveillant | 459.5 → 554.5 (+20.7 %) | 459.5 → 649.5 (+41.3 %) | 459.5 → 694.5 (+51.1 %) | 534.5 → 769.5 (+44.0 %) | 684.5 → 919.5 (+34.3 %) | 684.5 → 919.5 (+34.3 %) | 754.5 → 989.5 (+31.1 %) | 754.5 → 989.5 (+31.1 %) | 824.5 → 1059.5 (+28.5 %) | 894.5 → 1129.5 (+26.3 %) |
| surveillants_ecoles_preparatoires_lycees | surveillant | 459.5 → 559.5 (+21.8 %) | 459.5 → 659.5 (+43.5 %) | 459.5 → 704.5 (+53.3 %) | 539.5 → 784.5 (+45.4 %) | 704.5 → 949.5 (+34.8 %) | 704.5 → 949.5 (+34.8 %) | 777.5 → 1022.5 (+31.5 %) | 777.5 → 1022.5 (+31.5 %) | 850.5 → 1095.5 (+28.8 %) | 924.5 → 1169.5 (+26.5 %) |
| surveillants_generaux_education | surveillant_general | 623 → 733 (+17.7 %) | 623 → 843 (+35.3 %) | 623 → 893 (+43.3 %) | 713 → 983 (+37.9 %) | 893 → 1163 (+30.2 %) | 893 → 1163 (+30.2 %) | 983 → 1253 (+27.5 %) | 983 → 1253 (+27.5 %) | 1073 → 1343 (+25.2 %) | 1163 → 1433 (+23.2 %) |
| techniciens_superieurs_de_la_sante_publique | technicien_superieur_de_la_sante_publique | 651.5 → 751.5 (+15.3 %) | 651.5 → 851.5 (+30.7 %) | 651.5 → 896.5 (+37.6 %) | 731.5 → 976.5 (+33.5 %) | 896.5 → 1141.5 (+27.3 %) | 896.5 → 1141.5 (+27.3 %) | 969.5 → 1214.5 (+25.3 %) | 969.5 → 1214.5 (+25.3 %) | 1042.5 → 1287.5 (+23.5 %) | 1116.5 → 1361.5 (+21.9 %) |
| travailleurs_sociaux | travailleur_social | 355.5 → 455.5 (+28.1 %) | 355.5 → 555.5 (+56.3 %) | 355.5 → 600.5 (+68.9 %) | 435.5 → 680.5 (+56.3 %) | 600.5 → 845.5 (+40.8 %) | 600.5 → 845.5 (+40.8 %) | 673.5 → 918.5 (+36.4 %) | 673.5 → 918.5 (+36.4 %) | 746.5 → 991.5 (+32.8 %) | 820.5 → 1065.5 (+29.9 %) |
| urbanistes_de_l_administration | urbaniste | 838 → 948 (+13.1 %) | 838 → 1058 (+26.3 %) | 838 → 1108 (+32.2 %) | 928 → 1198 (+29.1 %) | 1168 → 1438 (+23.1 %) | 1318 → 1588 (+20.5 %) | 1408 → 1678 (+19.2 %) | 1408 → 1678 (+19.2 %) | 1498 → 1768 (+18.0 %) | 1588 → 1858 (+17.0 %) |

## Montants qui bougent de plus de 10 % (31/12, échelon 1 de chaque grade, 2016-2025)

**2 424 des 2 740** couples (grade × année) dépassent 10 % ; tous les corps en ont. Détail grade par grade et année par année : `lot20-modeliste-tableau.csv` (corps ; grade ; année ; avant ; après ; écart %).

| Corps | Grades | Années où au moins un grade dépasse 10 % | Plage des écarts | Cas > 10 % / cas |
|---|---|---|---|---|
| analystes_techniciens_informatique | 6 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +8.4 % à +39.2 % | 58 / 60 |
| architectes_de_l_administration | 5 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +9.0 % à +33.5 % | 49 / 50 |
| assistants_application_recherche_ens_sup | 6 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +15.7 % à +57.7 % | 60 / 60 |
| cadre_commun_medecins_veterinaires | 4 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +5.9 % à +21.5 % | 36 / 40 |
| cadres_des_metiers_du_sport | 15 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +20.2 % à +77.9 % | 150 / 150 |
| conseillers_educatifs | 3 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +11.5 % à +33.3 % | 30 / 30 |
| conseillers_praticiens_en_education_relevant | 6 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +15.7 % à +57.7 % | 60 / 60 |
| conseillers_rapporteurs_contentieux_etat | 4 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +6.1 % à +20.4 % | 36 / 40 |
| conservation_de_la_propriete_fonciere | 8 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +11.7 % à +47.8 % | 80 / 80 |
| controle_depenses_publiques | 8 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +8.9 % à +63.7 % | 79 / 80 |
| controle_etat_presidence | 4 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +8.9 % à +36.9 % | 39 / 40 |
| controle_general_domaines_etat | 4 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +7.1 % à +25.0 % | 35 / 40 |
| controle_general_finances | 4 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +7.1 % à +25.0 % | 37 / 40 |
| controle_general_services_publics | 4 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +7.1 % à +25.0 % | 35 / 40 |
| controleurs_reviseurs_commande_publique | 4 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +8.9 % à +36.9 % | 39 / 40 |
| delegues_protection_enfance | 4 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +12.2 % à +37.4 % | 40 / 40 |
| enseignants_chercheurs_superieur_agricole | 4 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +5.2 % à +23.4 % | 29 / 40 |
| enseignants_chercheurs_universites | 4 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +5.2 % à +23.4 % | 25 / 40 |
| enseignants_de_langue_anglaise_et_d_informatique | 2 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +9.3 % à +20.9 % | 18 / 20 |
| enseignants_ecoles_primaires | 11 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +13.9 % à +58.8 % | 110 / 110 |
| enseignants_lycees | 6 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +6.5 % à +19.3 % | 44 / 60 |
| enseignants_technologues | 3 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +7.7 % à +23.2 % | 27 / 30 |
| enseignement_jeunesse_enfance | 2 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +14.6 % à +40.2 % | 20 / 20 |
| enseignement_secondaire_technique_professionnel | 5 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +17.3 % à +57.6 % | 50 / 50 |
| geologues | 6 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +8.4 % à +33.3 % | 58 / 60 |
| greffe_tribunal_administratif | 8 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +10.8 % à +47.5 % | 80 / 80 |
| greffes_cour_des_comptes | 8 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +10.8 % à +47.5 % | 80 / 80 |
| greffes_juridictions_ordre_judiciaire | 8 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +10.8 % à +47.5 % | 80 / 80 |
| huissiers_tresor | 5 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +15.7 % à +63.7 % | 50 / 50 |
| infirmiers_de_la_sante_publique | 6 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +12.5 % à +44.4 % | 60 / 60 |
| ingenieurs_des_administrations_publiques | 4 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +8.1 % à +32.2 % | 38 / 40 |
| inspecteurs_medicaux | 3 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024 | +3.7 % à +12.5 % | 9 / 30 |
| inspection_medicale_du_travail | 4 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +4.4 % à +17.8 % | 33 / 40 |
| maitres_auxiliaires_education | 4 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +17.3 % à +57.6 % | 40 / 40 |
| maitres_principaux_eps | 1 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +21.8 % à +53.3 % | 10 / 10 |
| medecins_dentistes_hospitalo_sanitaires | 6 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +3.8 % à +18.6 % | 22 / 60 |
| medecins_dentistes_hospitalo_universitaires | 3 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +4.9 % à +21.0 % | 15 / 30 |
| medecins_dentistes_sante_publique | 6 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +3.8 % à +18.6 % | 22 / 60 |
| medecins_hospitalo_universitaires | 3 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024 | +4.3 % à +17.9 % | 12 / 30 |
| medecins_veterinaires_hospitalo_universitaires | 3 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +4.9 % à +21.0 % | 16 / 30 |
| medical_hospitalo_sanitaire | 6 | 2017, 2018, 2019, 2020, 2021 | +3.5 % à +14.6 % | 9 / 60 |
| personnels_civils_enseignement_superieur_militaire | 3 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +5.2 % à +19.3 % | 27 / 30 |
| pharmaciens_de_la_sante_publique | 6 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +4.1 % à +18.4 % | 43 / 60 |
| pharmaciens_hospitalo_universitaires | 3 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +4.9 % à +21.0 % | 15 / 30 |
| predicateurs_initiateurs_affaires_religieuses | 7 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +13.6 % à +55.7 % | 70 / 70 |
| psychologues_administrations_publiques | 4 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +10.7 % à +34.3 % | 40 / 40 |
| redacteurs_actes_conservation_fonciere | 5 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +12.6 % à +37.5 % | 50 / 50 |
| service_social_administrations_publiques | 7 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +22.2 % à +77.8 % | 70 / 70 |
| surveillance_etablissements_socio_educatifs | 2 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +17.5 % à +51.1 % | 20 / 20 |
| surveillants_ecoles_preparatoires_lycees | 5 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +15.3 % à +53.3 % | 50 / 50 |
| surveillants_generaux_education | 6 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +13.6 % à +43.3 % | 60 / 60 |
| techniciens_superieurs_de_la_sante_publique | 5 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +12.1 % à +37.6 % | 50 / 50 |
| travailleurs_sociaux | 6 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +22.2 % à +77.8 % | 60 / 60 |
| urbanistes_de_l_administration | 5 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +9.0 % à +33.5 % | 49 / 50 |

Lecture : les corps de base 330-1 000 D (enseignement, greffes, service social…) gagnent +25 à +78 % ; les corps à base élevée (médecins, pharmaciens, HU, inspecteurs médicaux, contrôle général : 1 100-3 700 D) restent entre +3,5 % et +25 %.

## Reports
- Lecture cumulative (probable), applicabilité à certains corps et non-cumul de l'art. 4 pour lycées et anglais/informatique (probable) : à confirmer, comme au lot 19.
- Nature de l'ISM non relue : infirmiers et techniciens supérieurs de la santé (D. 96-1910), médecins/pharmaciens (ISM possiblement regroupée) : noté dans la référence de chaque valeur ajoutée (« nature à vérifier »).
- Corps exclus ou à instruire de la note du juriste : non touchés (animateurs culturels, CIOSU, inspection pédagogique, agrégés, enseignants jeunesse et sports, valeurs nulles). `personnels_enseignants_jeunesse_sports` : base à poser d'abord.
- Écart de décompte : 54 corps trouvés pour 55 attendus ; à demander au juriste lequel manque.
- `official_journal_date` non renseignée (convention du modèle inchangée) ; pas de lien `pist.tn` pour le fascicule 2016 n° 2 (non cité dans le modèle).
- Le jeu de tests ne couvre pas les ISM : aucune simulation de fonction publique n'a été lancée (il n'y en a pas).

## Lacunes
- D. 2016-1 : titre arabe seul au catalogue, page 33-34 par la pagination du juriste (non revérifiée ici) ; D. 2014-2438 pour les maîtres principaux EPS : date de publication retenue sans clause d'effet.
- Indemnité de gestion et d'exécution (29 corps à 0) : aucun paramètre au modèle.
