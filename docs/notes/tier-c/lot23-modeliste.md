# Lot 23 — modeliste (D. gouv. 2015-462 : +50 D au 1/1/2015)

Worktree `/tmp/oft-lot23` (branche `tierc-lot23`, depuis origin/master 0.201.47) ; **PR openfisca-tunisia #633**, version 0.201.48, commit `7ab484d9`. Non fusionnée. Script d'outillage : `/tmp/lot23work/` (non versé).

## Appliqué
- 304 fichiers `indemnite_specifique_mensuelle.yaml`, **60 corps**, **75 591 couples** (paramètre × échelon × date). Règle : valeur +50 au 2015-01-01 (ajoutée) et +50 sur chaque valeur postérieure non nulle ; note de documentation par fichier, note ajoutée à la référence de chaque date (D. gouv. 2015-462, JORT 51 du 26/6/2015, art. 1 p. 1625, liste p. 1626-1627, arabe seul, « au titre de 2014 », lecture cumulative probable).
- 2 grades « classe exceptionnelle » du secondaire : 833 / 977 D au 2015-09-04 (D. gouv. 2017-990), valeurs suivantes +50.
- Assertions avant écriture : valeur du modèle = `valeur_modele` du CSV, nouvelle = ancienne + 50, valeur « absente » = valeur en vigueur citée.
- Les plages `echelon_N..echelon_M` du CSV (72 lignes : enseignants_lycees) étaient d'abord lues comme un seul échelon (bug de l'analyse du chemin, détecté par le contrôle) ; corrigé, refait depuis HEAD.

## Contrôle
Modèle chargé (ParameterNode) relu contre le CSV : 75 591 couples, **0 écart**. Tests (`test_fichiers_parametres`, `test_parameters`, `test_basics`, `test_parametres_lisibles`, `test_sous_ensembles`) : 48 passed (424 s). Aucune formule ni aucun test YAML ne lit ces paramètres. `uv.lock` non commité.

## Écarté (non appliqué, comme demandé)
201 lignes « à instruire » (animateurs_culturels, personnels_de_l_inspection_pedagogique, personnels_enseignants_jeunesse_sports) ; `conseillers_services_publics` (42 lignes) ; `travailleurs_sociaux` et `service_social_administrations_publiques` (lot 22).

## Reporté / lacunes
- Échelons 21-25 des grades du secondaire hors classe, principal hors classe, secondaire émérite, et 17-25 du professeur principal émérite (24 blocs) : valeurs depuis le 2015-09-04 seulement, le CSV n'a pas de ligne : non modifiés ; au juriste de dire s'ils reçoivent le +50 (lot 23 bis).
- Lecture cumulative non confirmée : contrôle contre une grille indépendante : rien trouvé (0/3, aucune contradiction).
- Reports du juriste inchangés (D. 2017-813, D. 2015-2720, corps « à instruire », guide à corriger).

## Tableau avant / après résumé par corps (grade représentatif, échelon 1 ; « avant → après »)
| Corps | Grades | 2015-01-01 (avant → après) | fin 2016 | 2025 |
|---|---|---|---|---|
| analystes_techniciens_informatique | 6 (analyste) | 894 → 944 | 1004 → 1054 | 1614 → 1664 |
| animateurs_culturels | 5 (professeur_adjoint_d_animation_culturelle) | 424.5 → 474.5 | 424.5 → 474.5 | 424.5 → 474.5 |
| architectes_de_l_administration | 5 (architecte) | 838 → 888 | 948 → 998 | 1558 → 1608 |
| assistants_application_recherche_ens_sup | 6 (assistant_application_recherche) | 456 → 506 | 556 → 606 | 1166 → 1216 |
| cadre_commun_medecins_veterinaires | 4 (medecin_veterinaire) | 1254 → 1304 | 1364 → 1414 | 1524 → 1574 |
| cadres_des_metiers_du_sport | 15 (animateur_d_application_en_sport_pour_tous) | 326.5 → 376.5 | 426.5 → 476.5 | 1036.5 → 1086.5 |
| conseillers_educatifs | 3 (conseiller_educatif) | 826 → 876 | 936 → 986 | 1636 → 1686 |
| conseillers_praticiens_en_education_relevant | 6 (conseiller_praticien_adjoint_en_education) | 407 → 457 | 502 → 552 | 1077 → 1127 |
| conseillers_rapporteurs_contentieux_etat | 4 (conseiller_rapporteur) | 1471 → 1521 | 1581 → 1631 | 2311 → 2361 |
| conservation_de_la_propriete_fonciere | 8 (agent_de_constatation_de_la_propriete_fonciere) | 470.75 → 520.75 | 555.75 → 605.75 | 880.75 → 930.75 |
| controle_depenses_publiques | 8 (attache_controle_depenses_publiques) | 431.5 → 481.5 | 531.5 → 581.5 | 1141.5 → 1191.5 |
| controle_economique | 6 (agent_controle_economique) | 322 → 372 | 417 → 467 | 992 → 1042 |
| controle_etat_presidence | 4 (controleur_adjoint_etat) | 731 → 781 | 841 → 891 | 2021 → 2071 |
| controle_general_domaines_etat | 4 (controleur_adjoint_domaines_etat) | 1080 → 1130 | 1190 → 1240 | 2370 → 2420 |
| controle_general_finances | 4 (controleur_finances_deuxieme_classe) | 1221 → 1271 | 1331 → 1381 | 2061 → 2111 |
| controle_general_services_publics | 4 (controleur_adjoint_services_publics) | 1080 → 1130 | 1190 → 1240 | 2370 → 2420 |
| controleurs_reviseurs_commande_publique | 4 (controleur_adjoint_commande_publique) | 731 → 781 | 841 → 891 | 2021 → 2071 |
| delegues_protection_enfance | 4 (delegue_adjoint_protection_enfance) | 721.5 → 771.5 | 831.5 → 881.5 | 1531.5 → 1581.5 |
| enseignants_chercheurs_superieur_agricole | 4 (assistant_de_l_enseignement_superieur_agricole) | 1153.5 → 1203.5 | 1263.5 → 1313.5 | 2173.5 → 2223.5 |
| enseignants_chercheurs_universites | 4 (assistant) | 1153.5 → 1203.5 | 1263.5 → 1313.5 | 2443.5 → 2493.5 |
| enseignants_de_langue_anglaise_et_d_informatique | 2 (professeur) | 573 → 623 | 633 → 683 | 1233 → 1283 |
| enseignants_ecoles_primaires | 11 (maitre) | 422 → 472 | 422 → 472 | 422 → 472 |
| enseignants_education_physique | 2 (professeur_education_physique) | 573 → 623 | 683 → 733 | 1383 → 1433 |
| enseignants_lycees | 6 (professeur_de_l_enseignement_hors_classe) | 623 → 673 | 683 → 733 | 1283 → 1333 |
| enseignants_technologues | 3 (maitre_technologue) | 1297 → 1347 | 1407 → 1457 | 2637 → 2687 |
| enseignement_jeunesse_enfance | 2 (animateur) | 584 → 634 | 679 → 729 | 1254 → 1304 |
| enseignement_secondaire_technique_professionnel | 5 (chef_travaux_enseignement_technique_1er_cycle) | 530.5 → 580.5 | 630.5 → 680.5 | 1240.5 → 1290.5 |
| geologues | 6 (geologue) | 894 → 944 | 1004 → 1054 | 1914 → 1964 |
| greffe_tribunal_administratif | 8 (administrateur_conseiller_du_greffe) | 923.5 → 973.5 | 1033.5 → 1083.5 | 1763.5 → 1813.5 |
| greffes_cour_des_comptes | 8 (administrateur_conseiller_greffe_cour_comptes) | 923.5 → 973.5 | 1033.5 → 1083.5 | 1763.5 → 1813.5 |
| greffes_juridictions_ordre_judiciaire | 8 (administrateur_conseiller_greffe_juridiction) | 923.5 → 973.5 | 1033.5 → 1083.5 | 1763.5 → 1813.5 |
| huissiers_tresor | 5 (huissier_central_tresor) | 540 → 590 | 650 → 700 | 1380 → 1430 |
| infirmiers_de_la_sante_publique | 4 (auxiliaire_de_la_sante_publique) | 462 → 512 | 547 → 597 | 1067 → 1117 |
| ingenieurs_des_administrations_publiques | 4 (ingenieur_des_travaux) | 838 → 888 | 948 → 998 | 1978 → 2028 |
| inspecteurs_medicaux | 3 (inspecteur_divisionnaire_de_la_sante_publique) | 2618 → 2668 | 2728 → 2778 | 3458 → 3508 |
| inspection_du_travail_et_de_conciliation | 4 (inspecteur_central_du_travail_et_de_conciliation) | 682 → 732 | 792 → 842 | 1522 → 1572 |
| inspection_medicale_du_travail | 4 (medecin_inspecteur_divisionnaire_du_travail) | 2212 → 2262 | 2322 → 2372 | 2782 → 2832 |
| maitres_auxiliaires_education | 4 (maitre_auxiliaire_de_la_categorie_a) | 636 → 686 | 746 → 796 | 1446 → 1496 |
| maitres_principaux_eps | 1 (maitre_principal_education_physique_sportive) | 459.5 → 509.5 | 559.5 → 609.5 | 1169.5 → 1219.5 |
| medecins_dentistes_hospitalo_sanitaires | 6 (medecin_dentiste_de_la_sante_publique) | 1449 → 1499 | 1559 → 1609 | 2789 → 2839 |
| medecins_dentistes_hospitalo_universitaires | 3 (assistant_hospitalo_universitaire_en_medecine_dentaire) | 1284 → 1334 | 1394 → 1444 | 2824 → 2874 |
| medecins_dentistes_sante_publique | 6 (medecin_dentiste_major_sante_publique) | 2569 → 2619 | 2679 → 2729 | 4009 → 4059 |
| medecins_hospitalo_universitaires | 3 (assistant_hospitalo_universitaire_en_medecine) | 1505.25 → 1555.25 | 1615.25 → 1665.25 | 3045.25 → 3095.25 |
| medecins_veterinaires_hospitalo_universitaires | 3 (assistant_hospitalo_universitaire_en_medecine_veterinaire) | 1284 → 1334 | 1394 → 1444 | 2554 → 2604 |
| medical_hospitalo_sanitaire | 6 (medecin_de_la_sante_publique) | 1845 → 1895 | 1955 → 2005 | 3185 → 3235 |
| personnels_civils_enseignement_superieur_militaire | 3 (maitre_assistant_enseignement_superieur_militaire) | 1397.5 → 1447.5 | 1507.5 → 1557.5 | 2237.5 → 2287.5 |
| personnels_de_l_inspection_pedagogique | 6 (inspecteur_des_ecoles_preparatoires_et_des_lycees_secondaires) | 670 → 720 | 670 → 720 | 670 → 720 |
| personnels_enseignants_jeunesse_sports | 21 (educateur_je) | 459.5 → 509.5 | 459.5 → 509.5 | 459.5 → 509.5 |
| pharmaciens_de_la_sante_publique | 6 (pharmacien_biologiste_de_la_sante_publique) | 1775 → 1825 | 1885 → 1935 | 2615 → 2665 |
| pharmaciens_hospitalo_universitaires | 3 (assistant_hospitalo_universitaire_en_pharmacie) | 1284 → 1334 | 1394 → 1444 | 2824 → 2874 |
| predicateurs_initiateurs_affaires_religieuses | 7 (initiateur) | 422 → 472 | 517 → 567 | 1092 → 1142 |
| professeur_hors_classe_jeunesse_sports | 2 (professeur_hors_classe_jeunesse_sports) | 623 → 673 | 733 → 783 | 1433 → 1483 |
| professeur_principal_jeunesse_sports | 1 (professeur_principal_jeunesse_sports) | 642 → 692 | 752 → 802 | 1482 → 1532 |
| psychologues_administrations_publiques | 4 (psychologue) | 787 → 837 | 897 → 947 | 1597 → 1647 |
| redacteurs_actes_conservation_fonciere | 5 (redacteur_actes_cpf) | 813 → 863 | 923 → 973 | 1353 → 1403 |
| surveillance_etablissements_socio_educatifs | 2 (surveillant) | 459.5 → 509.5 | 554.5 → 604.5 | 1129.5 → 1179.5 |
| surveillants_ecoles_preparatoires_lycees | 5 (surveillant) | 459.5 → 509.5 | 559.5 → 609.5 | 1169.5 → 1219.5 |
| surveillants_generaux_education | 6 (surveillant_general) | 623 → 673 | 733 → 783 | 1433 → 1483 |
| techniciens_superieurs_de_la_sante_publique | 3 (technicien_superieur_de_la_sante_publique) | 651.5 → 701.5 | 751.5 → 801.5 | 1361.5 → 1411.5 |
| urbanistes_de_l_administration | 5 (urbaniste) | 838 → 888 | 948 → 998 | 1858 → 1908 |