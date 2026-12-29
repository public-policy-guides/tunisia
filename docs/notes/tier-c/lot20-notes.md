# Lot 20 — D. gouv. 2016-1 du 5/1/2016 dans tout le modèle (Tier C)

Date : lecture seule du modèle `/tmp/oft-lot20` (0.201.44, lot 19 déjà fusionné : #629). Corpus : `jort_cache.db`, fascicule `Jo0022016.pdf`, `data/iort/textes/md`. Livrables : ce fichier et `lot20-resultats.csv` (3 120 lignes, colonnes du lot 19).

## 1. Texte relu et recherche de reports

**Pagination** (convention du fascicule établie : la ligne « Page NN … N° 2 » **termine** sa page) : art. 1 commence à la fin de la p. 32 ; la **liste** des indemnités est p. 33 ; **art. 2-3 (tableaux), art. 4-5** p. 34. Le lot 19 est donc exact.

- Art. 1 : augmentation générale et spécifique « intégrées aux indemnités spécifiques allouées » à la liste fermée (≈ 60 indemnités).
- Art. 2 (général) : 1/1/2016 et 1/1/2017 : A1+A2 60 ; A3 55 ; B, C, D, ouvriers 50.
- Art. 3 (spécifique) : 1/7/2016, 1/4/2017, 1/4/2018 : A1+A2 50 ; A3+B 45 ; C+D 35.
- **Art. 4** : l'augmentation de l'art. 3 « n'est pas cumulable avec la majoration de l'indemnité spécifique mensuelle » du D. gouv. **2015-1162**.
- Art. 5 : majoration de l'indemnité de gestion et d'exécution non cumulable avec celle de l'indemnité de résultat d'exploitation (ministère des technologies de la communication).

**Correction du lot 19 (art. 4).** Le lot 19 notait « sans rapport avec ces corps ». C'est inexact pour une partie des enseignants. D. gouv. 2015-1162 du 3/9/2015 (JORT 71 du 4/9/2015, p. 2108-2109, lu au PDF) complète le D. 2013-3759 (indemnité spécifique mensuelle, 90 D en 3 ans, JORT 76 du 20/9/2013, p. 2759-2760) : il étend le bénéfice aux **enseignants agrégés** (D. 2004-2438) et ajoute **+150 D (50 au 1/7/2015, 50 au 1/1/2016, 50 au 1/1/2017)** pour les enseignants régis par le D. 73-114 (écoles préparatoires et lycées) et le D. 98-2015 (enseignants de langue anglaise et d'informatique). Ces corps reçoivent donc l'**art. 2** de 2016-1 (général) mais **pas l'art. 3** (spécifique) : **lecture probable** (texte clair sur le non-cumul ; l'autre lecture, « art. 3 diminué du montant de 2015-1162 », n'a pas de support dans le texte). Conséquence : pour `enseignants_lycees` et `enseignants_de_langue_anglaise_et_d_informatique`, 2 crans seulement (1/1/2016, 1/1/2017 : cumul +120 / +110 / +100). Les EPS, jeunesse et sports du lot 19 ne sont pas régis par 73-114 : lot 19 inchangé.

**Décrets de 2016-2018 qui reportent, étendent ou complètent 2016-1** (catalogue `jort_cache.db`, requêtes plus bas) : **aucun report ni extension trouvés**. Textes voisins, hors modèle ou hors liste :
- D. gouv. 2016-742 du 10/5/2016 (JORT 50 du 21/6/2016) : même programme, pour les **magistrats** (indemnité de magistrature : hors liste, hors modèle).
- D. gouv. 2018-529 du 7/6/2018 (JORT 50) : **augmente l'indemnité de service social** (arabe seul lu au titre) : pas dans le modèle ; à instruire pour `service_social_administrations_publiques` et `travailleurs_sociaux` (cumul avec 2016-1 non tranché).
- D. gouv. 2017-1180 du 31/10/2017, art. 7 : majore l'indemnité de gestion du conseil régional « conformément à 2016-1 » (confirme que 2016-1 s'applique aux nouveaux régimes pour la gestion ; corps du modèle à 0 : hors ISM).
- D. gouv. 2017-1361/1362/1364 (magistrats), 2017-1369 (animation éducative) : indemnités hors liste.
- 227 fichiers du corpus citent 2016-1 (visas, formes françaises et arabes) ; seuls ceux lus ci-dessus ont été ouverts : aucun ne modifie ses tableaux (lecture partielle, voir Reports).

## 2. Table de rapprochement (105 corps du modèle)

Colonnes : dossier, nombre de grades, catégories, indemnité (base légale dans la liste / visas de 2016-1), décision. Catégorie du grade lue dans la documentation de chaque grille du modèle. **Aucune** valeur 2019-2025 des corps traités n'intègre déjà +235/+270 (voir § 4).

| Corps | Grades | Cat. | Indemnité (visas de 2016-1) | Décision |
|---|---|---|---|---|
| agents_affaires_culturelles | 8 | A1,A2,A3,e B,e C,e D | indemnités de gestion propres, D. 2019-433 / 2019-436 | **EXCLU** : régime de 2019 (hors liste) ; base au 1/1/2019 sans valeur antérieure |
| agents_affaires_economiques | 8 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| agents_bibliotheques_documentation | 8 | A1,A2,A3,e B,e C,e D | indemnités de gestion propres, D. 2019-433 / 2019-436 | **EXCLU** : régime de 2019 (hors liste) ; base au 1/1/2019 sans valeur antérieure |
| agents_de_conciliation | 3 | A1 | — | **EXCLU** : corps éteint (série arrêtée avant 2016 ; règlements municipaux ≠ ordures ménagères de la liste) |
| agents_services_douaniers | 25 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| analystes_techniciens_informatique | 6 | A1,A2,A3,e B | traitement automatique de l'informatique (D. 99-366, 94-193) | **APPLIQUER** (5 crans) |
| animateurs_culturels | 5 | A1,A2,A3 | sujétions pédagogiques (D. 2012-3084 puis 2017-69) | **À INSTRUIRE** : nouveau barème du 2017-01-06 (424,5 → 609,5 : +185, ne correspond à aucun cumul de 2016-1) ; crans 2016 non posés |
| animateurs_des_jardins_d_enfants | 6 | A1,A2,A3,e B | — | **EXCLU** : corps/valeurs créés après 2016 (2025, 2021, 2020, 2020) |
| animateurs_sportifs | 4 | A3,e B | — | **EXCLU** : corps/valeurs créés après 2016 (2025, 2021, 2020, 2020) |
| architectes_de_l_administration | 5 | A1,A2 | architecture (D. 96-2438) | **APPLIQUER** (5 crans) |
| assistants_application_recherche_ens_sup | 6 | A1,A2,A3,e B | soutien scientifique (D. 2014-4216) | **APPLIQUER** (5 crans) |
| cadre_commun_medecins_veterinaires | 4 | A1 | non clientèle, vétérinaires (D. 78-966, 93-2309) | **APPLIQUER** (5 crans) ; probable (l'ISM du modèle peut regrouper plusieurs indemnités) |
| cadres_communs_de_laboratoire | 6 | A1,A2,A3 | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| cadres_des_metiers_du_sport | 19 | A1,A2,A3 | sujétions pédagogiques (D. 2009-2972) | **APPLIQUER** (5 crans) ; probable (« corps bénéficiaires ») ; 4 grades « manager » à 0 : exclus |
| cadres_techniques_administration | 7 | A1,A2,A3,e B,e C | étude des projets (D. 74-1109, 99-823) ? | **EXCLU** : base du modèle périmée (231 de 1999) puis régime du 2020-01-10 ; indécidable |
| chercheurs_agricoles_et_de_peche | 4 | A1 | — | **EXCLU** : corps éteint (série arrêtée avant 2016 ; règlements municipaux ≠ ordures ménagères de la liste) |
| comite_general_inspection_travail | 4 | A1 | — | **EXCLU** : corps/valeurs créés après 2016 (2025, 2021, 2020, 2020) |
| conseillers_educatifs | 3 | A1,A2,A3 | sujétions pédagogiques (D. 2001-1763) | **APPLIQUER** (5 crans) |
| conseillers_en_information_et_en_orientation_scolaire_et_universitaire | 4 | A1 | sujétions pédagogiques (D. 2017-347 / 349 ; 2018-782) | **À INSTRUIRE** : barèmes de 2017-03-10 / 2018-09-25 postérieurs à 2016-1 (visent 2016-1 sans dire s'ils l'intègrent) |
| conseillers_praticiens_en_education_relevant | 8 | A1,A2,A3,e B | soutien scientifique (D. 2014-57) | **APPLIQUER** (5 crans) ; 2 grades sans base 2015 et avec date 2018-09-25 : exclus |
| conseillers_rapporteurs_contentieux_etat | 4 | A1 | instruction et plaidoirie (D. 91-99) | **APPLIQUER** (5 crans) |
| conseillers_services_financiers | 4 | A1 | — | **EXCLU** : corps/valeurs créés après 2016 (2025, 2021, 2020, 2020) |
| conseillers_services_publics | 1 | A1 | spécifique conseillers des services publics | **EXCLU** : base absente (0 « faux » selon le modèle) |
| conservation_de_la_propriete_fonciere | 8 | A1,A2,A3,e B,e C,e D | opérations foncières (D. 93-874) | **APPLIQUER** (5 crans) ; probable |
| controle_depenses_publiques | 8 | A1,A2,A3,e B,e C | contrôle des dépenses publiques (D. 2012-1684) | **APPLIQUER** (5 crans) |
| controle_economique | 6 | A1,A2,A3,e B | recherches économiques ; sujétions pédagogiques ; inspection et conciliation | **DÉJÀ FAIT** (lot 19, #629) ; dates relues, conformes |
| controle_etat_presidence | 4 | A1 | spécifique du contrôle d'État (D. 2013-5095) | **APPLIQUER** (5 crans) |
| controle_general_domaines_etat | 4 | A1 | contrôle (D. 90-1403, 90-1411, 91-845) | **APPLIQUER** (5 crans) |
| controle_general_finances | 4 | A1 | contrôle (D. 90-1403, 90-1411, 91-845) | **APPLIQUER** (5 crans) |
| controle_general_services_publics | 4 | A1 | contrôle (D. 90-1403, 90-1411, 91-845) | **APPLIQUER** (5 crans) |
| controleurs_reglements_municipaux | 4 | A2,A3,e B,e C | — | **EXCLU** : corps éteint (série arrêtée avant 2016 ; règlements municipaux ≠ ordures ménagères de la liste) |
| controleurs_reviseurs_commande_publique | 4 | A1 | contrôle et révision de la commande publique (D. 2013-5098) | **APPLIQUER** (5 crans) |
| corps_administratif_chambre_deputes | 8 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| corps_administratif_commun | 9 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| corps_administratif_communications | 8 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| corps_administratif_conseils_regionaux | 8 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| corps_administratif_education | 8 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| corps_administratif_enseignement_superieur | 8 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| corps_administratif_interieur | 8 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| corps_administratif_sante_publique | 8 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| corps_diplomatique | 4 | A1,A2 | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| corps_ministere_finances | 8 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| delegues_protection_enfance | 4 | A1,A2 | spécifique des délégués à la protection de l'enfance (D. 96-1136) | **APPLIQUER** (5 crans) |
| enseignants_agreges | 4 | A1 | sujétions pédagogiques ? (D. 2004-2439, 2016-114) | **EXCLU** : base du 2016-01-26 (D. 2016-114, postérieur à 2016-1) ; agrégés bénéficiaires de la majoration 2015-1162 (art. 4 : art. 3 exclu) ; art. 2 : indécidable |
| enseignants_centres_education_sociale | 6 | A1,A2,A3 | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| enseignants_chercheurs_superieur_agricole | 4 | A1 | encadrement et recherche ?? (D. 96-2007 ; visa D. 2015-709) | **APPLIQUER** (5 crans) ; probable : corps agricole non nommé à l'art. 1 |
| enseignants_chercheurs_universites | 4 | A1 | encadrement et recherche (D. 85-1405) | **APPLIQUER** (5 crans) |
| enseignants_de_langue_anglaise_et_d_informatique | 5 | A1,A2 | sujétions pédagogiques (D. 2013-667) | **ART. 2 SEUL** (2 crans : 1/1/2016, 1/1/2017) ; art. 3 exclu par l'art. 4 (D. 2015-1162, enseignants régis par D. 73-114 / 98-2015) : probable ; 3 grades de l'anglais exclus (valeur 2016-01-26) |
| enseignants_ecoles_primaires | 11 | A2,A3,e B | sujétions pédagogiques (D. 2013-2227) | **APPLIQUER** (5 crans) |
| enseignants_education_physique | 2 | A1,A2 | recherches économiques ; sujétions pédagogiques ; inspection et conciliation | **DÉJÀ FAIT** (lot 19, #629) ; dates relues, conformes |
| enseignants_lycees | 6 | A1,A2 | sujétions pédagogiques (D. 2013-667) | **ART. 2 SEUL** (2 crans : 1/1/2016, 1/1/2017) ; art. 3 exclu par l'art. 4 (D. 2015-1162, enseignants régis par D. 73-114 / 98-2015) : probable ; 3 grades de l'anglais exclus (valeur 2016-01-26) |
| enseignants_technologues | 3 | A1 | pédagogie et encadrement technologique (D. 93-316, 2001-2591) | **APPLIQUER** (5 crans) |
| enseignement_jeunesse_enfance | 7 | A2,A3,e B | sujétions pédagogiques (D. 91-1526) | **APPLIQUER** (5 crans) ; 5 grades à 0 : exclus |
| enseignement_secondaire_technique_professionnel | 5 | A2,A3,e B,e C | sujétions pédagogiques (D. 2012-2973) | **APPLIQUER** (5 crans) |
| enseignements_secondaire_professionnel_agricoles | 8 | A1,A2,A3,e B,e C | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| geologues | 6 | A1,A2,A3 | géologie (D. 2000-1440) | **APPLIQUER** (5 crans) |
| gestionnaires_documents_archives | 5 | A1,A2,A3 | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| greffe_tribunal_administratif | 8 | A1,A2,A3,e B,e C,e D | procédure (D. 93-151, 92-2125, 92-850) | **APPLIQUER** (5 crans) |
| greffes_cour_des_comptes | 8 | A1,A2,A3,e B,e C,e D | procédure (D. 93-151, 92-2125, 92-850) | **APPLIQUER** (5 crans) |
| greffes_juridictions_ordre_judiciaire | 8 | A1,A2,A3,e B,e C,e D | procédure (D. 93-151, 92-2125, 92-850) | **APPLIQUER** (5 crans) |
| huissiers_tresor | 5 | A1,A2,A3 | sujétions spéciales huissiers du trésor (D. 2013-3801) | **APPLIQUER** (5 crans) |
| infirmiers_de_la_sante_publique | 6 | A1,A2,A3,e B,e C | non relue (D. 96-1910 : risque de contagion ?) | **APPLIQUER** (5 crans) ; probable ; **nature à vérifier** ; 1 grade à échelons non identiques |
| ingenieurs_des_administrations_publiques | 4 | A1 | ingénieur (D. 88-1013) | **APPLIQUER** (5 crans) |
| inspecteurs_medicaux | 3 | A1 | non clientèle (D. 74-874, 94-1493, 91-233, 91-237) | **APPLIQUER** (5 crans) ; probable (ISM peut regrouper plusieurs indemnités) |
| inspection_du_travail_et_de_conciliation | 4 | A1,A2 | recherches économiques ; sujétions pédagogiques ; inspection et conciliation | **DÉJÀ FAIT** (lot 19, #629) ; dates relues, conformes |
| inspection_medicale_du_travail | 4 | A1 | non clientèle (D. 74-874, 94-1493, 91-233, 91-237) | **APPLIQUER** (5 crans) ; probable (ISM peut regrouper plusieurs indemnités) |
| inspection_pedagogique_education_sociale | 3 | A1 | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| inspection_pedagogique_enseignants_musique | 6 | A1,A2,A3,e B | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| inspection_pedagogique_jeunesse_sports | 6 | A1 | sujétions pédagogiques (D. 2002-107 ; 2019-922) | **EXCLU** : régime 2019-922 (inclut déjà T1 2019) ; 0 avant |
| inspection_pedagogique_sante_publique | 3 | A1 | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| maitres_auxiliaires_education | 4 | A2,A3,e B,e C | sujétions pédagogiques ? (D. 99-2189) | **APPLIQUER** (5 crans) ; probable |
| maitres_principaux_eps | 1 | A3 | sujétions pédagogiques (D. 2014-2438, 2016-153) | **APPLIQUER** (5 crans) ; base 459,5 à dater du 2014-07-11 (même montant dans 2014-2438) |
| medecins_dentistes_hospitalo_sanitaires | 6 | A1 | non clientèle (D. 74-874, 94-1493, 91-233, 91-237) | **APPLIQUER** (5 crans) ; probable (ISM peut regrouper plusieurs indemnités) |
| medecins_dentistes_hospitalo_universitaires | 3 | A1 | non clientèle / plein-temps HU (D. 77-734, 81-977, 81-979) | **APPLIQUER** (5 crans) ; probable (la prime de rendement et de recherche HU n'est pas dans la liste) |
| medecins_dentistes_sante_publique | 6 | A1 | non clientèle (D. 74-874, 94-1493, 91-233, 91-237) | **APPLIQUER** (5 crans) ; probable (ISM peut regrouper plusieurs indemnités) |
| medecins_hospitalo_universitaires | 3 | A1 | non clientèle / plein-temps HU (D. 77-734, 81-977, 81-979) | **APPLIQUER** (5 crans) ; probable (la prime de rendement et de recherche HU n'est pas dans la liste) |
| medecins_veterinaires_hospitalo_universitaires | 3 | A1 | non clientèle / plein-temps HU (D. 77-734, 81-977, 81-979) | **APPLIQUER** (5 crans) ; probable (la prime de rendement et de recherche HU n'est pas dans la liste) |
| medecins_veterinaires_inspecteurs | 3 | A1 | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| medical_hospitalo_sanitaire | 6 | A1 | non clientèle (D. 74-874, 94-1493, 91-233, 91-237) | **APPLIQUER** (5 crans) ; probable (ISM peut regrouper plusieurs indemnités) |
| ouvriers_etat | 10 | II,III,IV,IX,VI,VII,e I,e V,e X | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| personnel_admin_technique_affaires_etrangeres | 13 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| personnel_domaines_etat | 8 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| personnel_institutions_formation_sante | 6 | A1,A2,A3,e B | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| personnels_civils_enseignement_superieur_militaire | 3 | A1 | encadrement et recherche (D. 89-112) | **APPLIQUER** (5 crans) |
| personnels_de_l_inspection_pedagogique | 6 | A1 | sujétions pédagogiques (D. 2017-347 / 349 ; 2018-782) | **À INSTRUIRE** : barèmes de 2017-03-10 / 2018-09-25 postérieurs à 2016-1 (visent 2016-1 sans dire s'ils l'intègrent) |
| personnels_du_ministere_de_la_culture | 8 | A1,A2,A3,e B,e C,e D | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| personnels_education_specialisee | 4 | A1,A2,A3 | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| personnels_enseignants_jeunesse_sports | 27 | A1,A2,A3 | sujétions pédagogiques (D. 2014-2438) | **À INSTRUIRE** : base absente avant 2019-11-01 (même cause que le lot 19) ; 27 grades à étendre avec 2014-2438 |
| personnels_specialises_marine_marchande | 7 | A1,A2,A3,e B | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| pharmaciens_de_la_sante_publique | 6 | A1 | non clientèle (D. 74-874, 94-1493, 91-233, 91-237) | **APPLIQUER** (5 crans) ; probable (ISM peut regrouper plusieurs indemnités) |
| pharmaciens_hospitalo_universitaires | 3 | A1 | non clientèle / plein-temps HU (D. 77-734, 81-977, 81-979) | **APPLIQUER** (5 crans) ; probable (la prime de rendement et de recherche HU n'est pas dans la liste) |
| pilotes_professionnels_civils_aeronefs | 6 | A1,A2,A3 | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| predicateurs_initiateurs_affaires_religieuses | 7 | A1,A2,A3,e B | sujétions pédagogiques (D. 2014-3943) | **APPLIQUER** (5 crans) |
| professeur_hors_classe_jeunesse_sports | 2 | A1,A2 | recherches économiques ; sujétions pédagogiques ; inspection et conciliation | **DÉJÀ FAIT** (lot 19, #629) ; dates relues, conformes |
| professeur_principal_jeunesse_sports | 1 | A1 | recherches économiques ; sujétions pédagogiques ; inspection et conciliation | **DÉJÀ FAIT** (lot 19, #629) ; dates relues, conformes |
| professeurs_enseignement_paramedical | 5 | A1,A2,A3 | gestion et exécution (D. 82-505) ou autre, hors ISM | **EXCLU** : valeur 0 nominale, aucune ISM au modèle (indemnité de gestion et d'exécution, etc. : hors paramètre) |
| psychologues_administrations_publiques | 4 | A1,A2 | psychologie (D. 99-205) | **APPLIQUER** (5 crans) |
| redacteurs_actes_conservation_fonciere | 5 | A1,A2 | rédaction (D. 92-2086) | **APPLIQUER** (5 crans) |
| service_social_administrations_publiques | 7 | A1,A2,A3,e B,e C | service social (D. 91-1128) | **APPLIQUER** (5 crans) |
| surveillance_etablissements_socio_educatifs | 4 | A3,e B | sujétions pédagogiques (D. 2013-2527, 2013-2524) | **APPLIQUER** (5 crans) ; grades sans base ou à date 2021 exclus |
| surveillants_ecoles_preparatoires_lycees | 5 | A1,A2,A3 | sujétions pédagogiques (D. 2013-2527, 2013-2524) | **APPLIQUER** (5 crans) ; grades sans base ou à date 2021 exclus |
| surveillants_generaux_education | 8 | A1,A2 | sujétions pédagogiques (D. 2013-2527, 2013-2524) | **APPLIQUER** (5 crans) ; grades sans base ou à date 2021 exclus |
| techniciens_superieurs_de_la_sante_publique | 5 | A1,A2,A3 | non relue (D. 96-1910) | **APPLIQUER** (5 crans) ; probable ; **nature à vérifier** |
| travailleurs_sociaux | 6 | A1,A2,A3,e B | service social (D. 2012-2967) | **APPLIQUER** (5 crans) |
| urbanistes_de_l_administration | 5 | A1,A2 | urbanisme (D. 98-204) | **APPLIQUER** (5 crans) |

Critères d'exclusion, par nombre de corps : valeur 0 nominale (29) ; corps éteints (3) ; autres exclusions : régimes ou valeurs postérieurs à 2016-1, base périmée ou absente, grades créés après 2016 (10) ; à instruire (4) ; déjà fait (5). Un régime **postérieur** à 2016-1 fixe un nouveau montant de base : on ne peut pas dire s'il intègre les crans (aucune clause d'effet ; 2016-1 seulement visé), donc « à instruire ». Un corps de valeur 0 n'a pas de ligne ISM sur laquelle poser un cran (l'indemnité de gestion et d'exécution n'est pas un paramètre du modèle : **lacune de modélisation**, pas de droit absent).

## 3. Paramètres à toucher : crans et relèvement

Règle, valable pour chaque grade appliqué (valeur de base B = valeur en vigueur au 31/12/2015, échelons identiques → chemin `…echelon_*`, sinon une ligne par groupe d'échelons identiques) :
- poser 5 dates : 1/1/2016 = B + c1 ; 1/7/2016 = B + c1 + c2 ; 1/1/2017 = … + c3 ; 1/4/2017 = … + c4 ; 1/4/2018 = … + c5 (c = 60/50/60/50/50 pour A1, A2 ; 55/45/55/45/45 pour A3 ; 50/45/50/45/45 pour B ; 50/35/50/35/35 pour C, D) ;
- relever **toutes** les valeurs postérieures déjà présentes (2019-03-01 … 2025-01-01) de +270 (A1, A2), +245 (A3), +235 (B), +205 (C, D) ;
- sauf `enseignants_lycees` et `enseignants_de_langue_anglaise_et_d_informatique` : 2 dates (1/1/2016, 1/1/2017), relèvement +120 / +110 / +100.
- `maitres_principaux_eps` : supprimer la valeur 459,5 du 2016-01-26 et dater 459,5 du **2014-07-11** (D. 2014-2438, même montant : lu ; probable pour la date, publication), puis poser les crans A3.

Le détail (3 120 lignes : chemin, date, valeur du modèle, valeur de la loi, source, degré, règle) est dans `lot20-resultats.csv`. Degrés : le montant du cran est **établi** (texte lu) ; l'applicabilité au corps et le cumul avec les crans de 2019-2025 sont **probables** (comme au lot 19).

## 4. Vérification : les valeurs 2019-2025 n'intègrent pas déjà 2016-1

Contrôle fait sur **tous** les grades appliqués qui ont une valeur en 2018 et au 1/3/2019 : l'écart est exactement le cran 2019-209 (A1, A2 +90 ; A3 +80 ; B +75). Exceptions : aucune. Exemples : ingénieurs 838 (2013) → 928 (1/3/2019) ; greffes 923,5 → 1 013,5 ; psychologues 787 → 877. Donc rien à « dater seulement » : les crans de 2016-1 manquent bien partout, et le relèvement est celui de la règle du § 3.

## 5. Avant / après par corps et par année (valeur au 31/12, échelon 1 du grade représentatif)

« avant » = modèle actuel ; « après » = avec 2016-1 ; (écart en %). Les corps du lot 19 sont reconstitués (avant = actuel − cumul) et marqués « déjà fait ». Les grades sans valeur au 31/12 de l'année sont marqués —. Cumul ajouté en 2018 : +270 (A1, A2), +245 (A3), +235 (B), +205 (C, D).

| Corps | Grade représentatif | Cat. | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| analystes_techniciens_informatique | analyste | A2 | 894 → 1004 (+12.3 %) | 894 → 1114 (+24.6 %) | 894 → 1164 (+30.2 %) | 984 → 1254 (+27.4 %) | 1074 → 1344 (+25.1 %) | 1074 → 1344 (+25.1 %) | 1164 → 1434 (+23.2 %) | 1164 → 1434 (+23.2 %) | 1254 → 1524 (+21.5 %) | 1344 → 1614 (+20.1 %) |
| architectes_de_l_administration | architecte | A2 | 838 → 948 (+13.1 %) | 838 → 1058 (+26.3 %) | 838 → 1108 (+32.2 %) | 928 → 1198 (+29.1 %) | 1018 → 1288 (+26.5 %) | 1018 → 1288 (+26.5 %) | 1108 → 1378 (+24.4 %) | 1108 → 1378 (+24.4 %) | 1198 → 1468 (+22.5 %) | 1288 → 1558 (+21.0 %) |
| assistants_application_recherche_ens_sup | assistant_application_recherche | A3 | 456 → 556 (+21.9 %) | 456 → 656 (+43.9 %) | 456 → 701 (+53.7 %) | 536 → 781 (+45.7 %) | 701 → 946 (+35.0 %) | 701 → 946 (+35.0 %) | 774 → 1019 (+31.7 %) | 774 → 1019 (+31.7 %) | 847 → 1092 (+28.9 %) | 921 → 1166 (+26.6 %) |
| cadre_commun_medecins_veterinaires | medecin_veterinaire | A1 | 1254 → 1364 (+8.8 %) | 1254 → 1474 (+17.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) | 1254 → 1524 (+21.5 %) |
| cadres_des_metiers_du_sport | animateur_d_application_en_sport_p | A3 | 326.5 → 426.5 (+30.6 %) | 326.5 → 526.5 (+61.3 %) | 326.5 → 571.5 (+75.0 %) | 406.5 → 651.5 (+60.3 %) | 571.5 → 816.5 (+42.9 %) | 571.5 → 816.5 (+42.9 %) | 644.5 → 889.5 (+38.0 %) | 644.5 → 889.5 (+38.0 %) | 717.5 → 962.5 (+34.1 %) | 791.5 → 1036.5 (+31.0 %) |
| conseillers_educatifs | conseiller_educatif | A2 | 826 → 936 (+13.3 %) | 826 → 1046 (+26.6 %) | 826 → 1096 (+32.7 %) | 916 → 1186 (+29.5 %) | 1096 → 1366 (+24.6 %) | 1096 → 1366 (+24.6 %) | 1186 → 1456 (+22.8 %) | 1186 → 1456 (+22.8 %) | 1276 → 1546 (+21.2 %) | 1366 → 1636 (+19.8 %) |
| conseillers_praticiens_en_education_relevant | conseiller_praticien_adjoint_en_ed | B | 407 → 502 (+23.3 %) | 407 → 597 (+46.7 %) | 407 → 642 (+57.7 %) | 482 → 717 (+48.8 %) | 632 → 867 (+37.2 %) | 632 → 867 (+37.2 %) | 702 → 937 (+33.5 %) | 702 → 937 (+33.5 %) | 772 → 1007 (+30.4 %) | 842 → 1077 (+27.9 %) |
| conseillers_rapporteurs_contentieux_etat | conseiller_rapporteur | A1 | 1471 → 1581 (+7.5 %) | 1471 → 1691 (+15.0 %) | 1471 → 1741 (+18.4 %) | 1561 → 1831 (+17.3 %) | 1741 → 2011 (+15.5 %) | 1741 → 2011 (+15.5 %) | 1841 → 2111 (+14.7 %) | 1841 → 2111 (+14.7 %) | 1941 → 2211 (+13.9 %) | 2041 → 2311 (+13.2 %) |
| conservation_de_la_propriete_fonciere | agent_de_constatation_de_la_propri | C | 470.75 → 555.75 (+18.1 %) | 470.75 → 640.75 (+36.1 %) | 470.75 → 675.75 (+43.5 %) | 540.75 → 745.75 (+37.9 %) | 675.75 → 880.75 (+30.3 %) | 675.75 → 880.75 (+30.3 %) | 675.75 → 880.75 (+30.3 %) | 675.75 → 880.75 (+30.3 %) | 675.75 → 880.75 (+30.3 %) | 675.75 → 880.75 (+30.3 %) |
| controle_depenses_publiques | attache_controle_depenses_publique | A3 | 431.5 → 531.5 (+23.2 %) | 431.5 → 631.5 (+46.3 %) | 431.5 → 676.5 (+56.8 %) | 511.5 → 756.5 (+47.9 %) | 676.5 → 921.5 (+36.2 %) | 676.5 → 921.5 (+36.2 %) | 749.5 → 994.5 (+32.7 %) | 749.5 → 994.5 (+32.7 %) | 822.5 → 1067.5 (+29.8 %) | 896.5 → 1141.5 (+27.3 %) |
| controle_economique | agent_controle_economique | B | 322 → 417 (+29.5 %) | 322 → 512 (+59.0 %) | 322 → 557 (+73.0 %) | 397 → 632 (+59.2 %) | 547 → 782 (+43.0 %) | 547 → 782 (+43.0 %) | 617 → 852 (+38.1 %) | 617 → 852 (+38.1 %) | 687 → 922 (+34.2 %) | 757 → 992 (+31.0 %) |
| controle_etat_presidence | controleur_adjoint_etat | A1 | 731 → 841 (+15.0 %) | 731 → 951 (+30.1 %) | 731 → 1001 (+36.9 %) | 821 → 1091 (+32.9 %) | 1227 → 1497 (+22.0 %) | 1451 → 1721 (+18.6 %) | 1551 → 1821 (+17.4 %) | 1551 → 1821 (+17.4 %) | 1651 → 1921 (+16.4 %) | 1751 → 2021 (+15.4 %) |
| controle_general_domaines_etat | controleur_adjoint_domaines_etat | A1 | 1080 → 1190 (+10.2 %) | 1080 → 1300 (+20.4 %) | 1080 → 1350 (+25.0 %) | 1170 → 1440 (+23.1 %) | 1576 → 1846 (+17.1 %) | 1800 → 2070 (+15.0 %) | 1900 → 2170 (+14.2 %) | 1900 → 2170 (+14.2 %) | 2000 → 2270 (+13.5 %) | 2100 → 2370 (+12.9 %) |
| controle_general_finances | controleur_finances_deuxieme_class | A1 | 1221 → 1331 (+9.0 %) | 1221 → 1441 (+18.0 %) | 1221 → 1491 (+22.1 %) | 1311 → 1581 (+20.6 %) | 1491 → 1761 (+18.1 %) | 1491 → 1761 (+18.1 %) | 1591 → 1861 (+17.0 %) | 1591 → 1861 (+17.0 %) | 1691 → 1961 (+16.0 %) | 1791 → 2061 (+15.1 %) |
| controle_general_services_publics | controleur_adjoint_services_public | A1 | 1080 → 1190 (+10.2 %) | 1080 → 1300 (+20.4 %) | 1080 → 1350 (+25.0 %) | 1170 → 1440 (+23.1 %) | 1576 → 1846 (+17.1 %) | 1800 → 2070 (+15.0 %) | 1900 → 2170 (+14.2 %) | 1900 → 2170 (+14.2 %) | 2000 → 2270 (+13.5 %) | 2100 → 2370 (+12.9 %) |
| controleurs_reviseurs_commande_publique | controleur_adjoint_commande_publiq | A1 | 731 → 841 (+15.0 %) | 731 → 951 (+30.1 %) | 731 → 1001 (+36.9 %) | 821 → 1091 (+32.9 %) | 1227 → 1497 (+22.0 %) | 1451 → 1721 (+18.6 %) | 1551 → 1821 (+17.4 %) | 1551 → 1821 (+17.4 %) | 1651 → 1921 (+16.4 %) | 1751 → 2021 (+15.4 %) |
| delegues_protection_enfance | delegue_adjoint_protection_enfance | A2 | 721.5 → 831.5 (+15.2 %) | 721.5 → 941.5 (+30.5 %) | 721.5 → 991.5 (+37.4 %) | 811.5 → 1081.5 (+33.3 %) | 991.5 → 1261.5 (+27.2 %) | 991.5 → 1261.5 (+27.2 %) | 1081.5 → 1351.5 (+25.0 %) | 1081.5 → 1351.5 (+25.0 %) | 1171.5 → 1441.5 (+23.0 %) | 1261.5 → 1531.5 (+21.4 %) |
| enseignants_chercheurs_superieur_agricole | assistant_de_l_enseignement_superi | A1 | 1153.5 → 1263.5 (+9.5 %) | 1153.5 → 1373.5 (+19.1 %) | 1153.5 → 1423.5 (+23.4 %) | 1153.5 → 1423.5 (+23.4 %) | 1153.5 → 1423.5 (+23.4 %) | 1603.5 → 1873.5 (+16.8 %) | 1703.5 → 1973.5 (+15.8 %) | 1703.5 → 1973.5 (+15.8 %) | 1803.5 → 2073.5 (+15.0 %) | 1903.5 → 2173.5 (+14.2 %) |
| enseignants_chercheurs_universites | assistant | A1 | 1153.5 → 1263.5 (+9.5 %) | 1153.5 → 1373.5 (+19.1 %) | 1153.5 → 1423.5 (+23.4 %) | 1243.5 → 1513.5 (+21.7 %) | 1649.5 → 1919.5 (+16.4 %) | 1873.5 → 2143.5 (+14.4 %) | 1973.5 → 2243.5 (+13.7 %) | 1973.5 → 2243.5 (+13.7 %) | 2073.5 → 2343.5 (+13.0 %) | 2173.5 → 2443.5 (+12.4 %) |
| enseignants_de_langue_anglaise_et_d_informatique | professeur | A2 | 573 → 633 (+10.5 %) | 573 → 693 (+20.9 %) | 573 → 693 (+20.9 %) | 663 → 783 (+18.1 %) | 843 → 963 (+14.2 %) | 843 → 963 (+14.2 %) | 933 → 1053 (+12.9 %) | 933 → 1053 (+12.9 %) | 1023 → 1143 (+11.7 %) | 1113 → 1233 (+10.8 %) |
| enseignants_ecoles_primaires | maitre | B | 422 → 517 (+22.5 %) | 422 → 612 (+45.0 %) | 422 → 657 (+55.7 %) | 497 → 732 (+47.3 %) | 647 → 882 (+36.3 %) | 647 → 882 (+36.3 %) | 717 → 952 (+32.8 %) | 717 → 952 (+32.8 %) | 787 → 1022 (+29.9 %) | 857 → 1092 (+27.4 %) |
| enseignants_education_physique | professeur_education_physique | A2 | 573 → 683 (+19.2 %) | 573 → 793 (+38.4 %) | 573 → 843 (+47.1 %) | 663 → 933 (+40.7 %) | 843 → 1113 (+32.0 %) | 843 → 1113 (+32.0 %) | 933 → 1203 (+28.9 %) | 933 → 1203 (+28.9 %) | 1023 → 1293 (+26.4 %) | 1113 → 1383 (+24.3 %) |
| enseignants_lycees | professeur_de_l_enseignement_hors_ | A2 | 623 → 683 (+9.6 %) | 623 → 743 (+19.3 %) | 623 → 743 (+19.3 %) | 713 → 833 (+16.8 %) | 893 → 1013 (+13.4 %) | 893 → 1013 (+13.4 %) | 983 → 1103 (+12.2 %) | 983 → 1103 (+12.2 %) | 1073 → 1193 (+11.2 %) | 1163 → 1283 (+10.3 %) |
| enseignants_technologues | maitre_technologue | A1 | 1297 → 1407 (+8.5 %) | 1297 → 1517 (+17.0 %) | 1297 → 1567 (+20.8 %) | 1387 → 1657 (+19.5 %) | 1817 → 2087 (+14.9 %) | 2067 → 2337 (+13.1 %) | 2167 → 2437 (+12.5 %) | 2167 → 2437 (+12.5 %) | 2267 → 2537 (+11.9 %) | 2367 → 2637 (+11.4 %) |
| enseignement_jeunesse_enfance | animateur | B | 584 → 679 (+16.3 %) | 584 → 774 (+32.5 %) | 584 → 819 (+40.2 %) | 659 → 894 (+35.7 %) | 809 → 1044 (+29.0 %) | 809 → 1044 (+29.0 %) | 879 → 1114 (+26.7 %) | 879 → 1114 (+26.7 %) | 949 → 1184 (+24.8 %) | 1019 → 1254 (+23.1 %) |
| enseignement_secondaire_technique_professionnel | chef_travaux_enseignement_techniqu | A3 | 530.5 → 630.5 (+18.9 %) | 530.5 → 730.5 (+37.7 %) | 530.5 → 775.5 (+46.2 %) | 610.5 → 855.5 (+40.1 %) | 775.5 → 1020.5 (+31.6 %) | 775.5 → 1020.5 (+31.6 %) | 848.5 → 1093.5 (+28.9 %) | 848.5 → 1093.5 (+28.9 %) | 921.5 → 1166.5 (+26.6 %) | 995.5 → 1240.5 (+24.6 %) |
| geologues | geologue | A2 | 894 → 1004 (+12.3 %) | 894 → 1114 (+24.6 %) | 894 → 1164 (+30.2 %) | 984 → 1254 (+27.4 %) | 1224 → 1494 (+22.1 %) | 1374 → 1644 (+19.7 %) | 1464 → 1734 (+18.4 %) | 1464 → 1734 (+18.4 %) | 1554 → 1824 (+17.4 %) | 1644 → 1914 (+16.4 %) |
| greffe_tribunal_administratif | administrateur_conseiller_du_greff | A1 | 923.5 → 1033.5 (+11.9 %) | 923.5 → 1143.5 (+23.8 %) | 923.5 → 1193.5 (+29.2 %) | 1013.5 → 1283.5 (+26.6 %) | 1193.5 → 1463.5 (+22.6 %) | 1193.5 → 1463.5 (+22.6 %) | 1293.5 → 1563.5 (+20.9 %) | 1293.5 → 1563.5 (+20.9 %) | 1393.5 → 1663.5 (+19.4 %) | 1493.5 → 1763.5 (+18.1 %) |
| greffes_cour_des_comptes | administrateur_conseiller_greffe_c | A1 | 923.5 → 1033.5 (+11.9 %) | 923.5 → 1143.5 (+23.8 %) | 923.5 → 1193.5 (+29.2 %) | 1013.5 → 1283.5 (+26.6 %) | 1193.5 → 1463.5 (+22.6 %) | 1193.5 → 1463.5 (+22.6 %) | 1293.5 → 1563.5 (+20.9 %) | 1293.5 → 1563.5 (+20.9 %) | 1393.5 → 1663.5 (+19.4 %) | 1493.5 → 1763.5 (+18.1 %) |
| greffes_juridictions_ordre_judiciaire | administrateur_conseiller_greffe_j | A1 | 923.5 → 1033.5 (+11.9 %) | 923.5 → 1143.5 (+23.8 %) | 923.5 → 1193.5 (+29.2 %) | 1013.5 → 1283.5 (+26.6 %) | 1193.5 → 1463.5 (+22.6 %) | 1193.5 → 1463.5 (+22.6 %) | 1293.5 → 1563.5 (+20.9 %) | 1293.5 → 1563.5 (+20.9 %) | 1393.5 → 1663.5 (+19.4 %) | 1493.5 → 1763.5 (+18.1 %) |
| huissiers_tresor | huissier_central_tresor | A1 | 540 → 650 (+20.4 %) | 540 → 760 (+40.7 %) | 540 → 810 (+50.0 %) | 630 → 900 (+42.9 %) | 810 → 1080 (+33.3 %) | 810 → 1080 (+33.3 %) | 910 → 1180 (+29.7 %) | 910 → 1180 (+29.7 %) | 1010 → 1280 (+26.7 %) | 1110 → 1380 (+24.3 %) |
| infirmiers_de_la_sante_publique | auxiliaire_de_la_sante_publique | C | 462 → 547 (+18.4 %) | 462 → 632 (+36.8 %) | 462 → 667 (+44.4 %) | 532 → 737 (+38.5 %) | 667 → 872 (+30.7 %) | 667 → 872 (+30.7 %) | 732 → 937 (+28.0 %) | 732 → 937 (+28.0 %) | 797 → 1002 (+25.7 %) | 862 → 1067 (+23.8 %) |
| ingenieurs_des_administrations_publiques | ingenieur_des_travaux | A1 | 838 → 948 (+13.1 %) | 838 → 1058 (+26.3 %) | 838 → 1108 (+32.2 %) | 928 → 1198 (+29.1 %) | 1258 → 1528 (+21.5 %) | 1408 → 1678 (+19.2 %) | 1508 → 1778 (+17.9 %) | 1508 → 1778 (+17.9 %) | 1608 → 1878 (+16.8 %) | 1708 → 1978 (+15.8 %) |
| inspecteurs_medicaux | inspecteur_divisionnaire_de_la_san | A1 | 2618 → 2728 (+4.2 %) | 2618 → 2838 (+8.4 %) | 2618 → 2888 (+10.3 %) | 2708 → 2978 (+10.0 %) | 2888 → 3158 (+9.3 %) | 2888 → 3158 (+9.3 %) | 2988 → 3258 (+9.0 %) | 2988 → 3258 (+9.0 %) | 3088 → 3358 (+8.7 %) | 3188 → 3458 (+8.5 %) |
| inspection_du_travail_et_de_conciliation | inspecteur_central_du_travail_et_d | A1 | 682 → 792 (+16.1 %) | 682 → 902 (+32.3 %) | 682 → 952 (+39.6 %) | 772 → 1042 (+35.0 %) | 952 → 1222 (+28.4 %) | 952 → 1222 (+28.4 %) | 1052 → 1322 (+25.7 %) | 1052 → 1322 (+25.7 %) | 1152 → 1422 (+23.4 %) | 1252 → 1522 (+21.6 %) |
| inspection_medicale_du_travail | medecin_inspecteur_divisionnaire_d | A1 | 2212 → 2322 (+5.0 %) | 2212 → 2432 (+9.9 %) | 2212 → 2482 (+12.2 %) | 2212 → 2482 (+12.2 %) | 2212 → 2482 (+12.2 %) | 2212 → 2482 (+12.2 %) | 2312 → 2582 (+11.7 %) | 2312 → 2582 (+11.7 %) | 2412 → 2682 (+11.2 %) | 2512 → 2782 (+10.7 %) |
| maitres_auxiliaires_education | maitre_auxiliaire_de_la_categorie_ | A2 | 636 → 746 (+17.3 %) | 636 → 856 (+34.6 %) | 636 → 906 (+42.5 %) | 726 → 996 (+37.2 %) | 906 → 1176 (+29.8 %) | 906 → 1176 (+29.8 %) | 996 → 1266 (+27.1 %) | 996 → 1266 (+27.1 %) | 1086 → 1356 (+24.9 %) | 1176 → 1446 (+23.0 %) |
| maitres_principaux_eps | maitre_principal_education_physiqu | A3 | — | — | — | 539.5 → 784.5 (+45.4 %) | 704.5 → 949.5 (+34.8 %) | 704.5 → 949.5 (+34.8 %) | 777.5 → 1022.5 (+31.5 %) | 777.5 → 1022.5 (+31.5 %) | 850.5 → 1095.5 (+28.8 %) | 924.5 → 1169.5 (+26.5 %) |
| medecins_dentistes_hospitalo_sanitaires | medecin_dentiste_de_la_sante_publi | A1 | 1449 → 1559 (+7.6 %) | 1449 → 1669 (+15.2 %) | 1449 → 1719 (+18.6 %) | 1539 → 1809 (+17.5 %) | 1969 → 2239 (+13.7 %) | 2219 → 2489 (+12.2 %) | 2319 → 2589 (+11.6 %) | 2319 → 2589 (+11.6 %) | 2419 → 2689 (+11.2 %) | 2519 → 2789 (+10.7 %) |
| medecins_dentistes_hospitalo_universitaires | assistant_hospitalo_universitaire_ | A1 | 1284 → 1394 (+8.6 %) | 1284 → 1504 (+17.1 %) | 1284 → 1554 (+21.0 %) | 1374 → 1644 (+19.7 %) | 1904 → 2174 (+14.2 %) | 2254 → 2524 (+12.0 %) | 2354 → 2624 (+11.5 %) | 2354 → 2624 (+11.5 %) | 2454 → 2724 (+11.0 %) | 2554 → 2824 (+10.6 %) |
| medecins_dentistes_sante_publique | medecin_dentiste_major_sante_publi | A1 | 2569 → 2679 (+4.3 %) | 2569 → 2789 (+8.6 %) | 2569 → 2839 (+10.5 %) | 2659 → 2929 (+10.2 %) | 3139 → 3409 (+8.6 %) | 3439 → 3709 (+7.9 %) | 3539 → 3809 (+7.6 %) | 3539 → 3809 (+7.6 %) | 3639 → 3909 (+7.4 %) | 3739 → 4009 (+7.2 %) |
| medecins_hospitalo_universitaires | assistant_hospitalo_universitaire_ | A1 | 1505.25 → 1615.25 (+7.3 %) | 1505.25 → 1725.25 (+14.6 %) | 1505.25 → 1775.25 (+17.9 %) | 1595.25 → 1865.25 (+16.9 %) | 2125.25 → 2395.25 (+12.7 %) | 2475.25 → 2745.25 (+10.9 %) | 2575.25 → 2845.25 (+10.5 %) | 2575.25 → 2845.25 (+10.5 %) | 2675.25 → 2945.25 (+10.1 %) | 2775.25 → 3045.25 (+9.7 %) |
| medecins_veterinaires_hospitalo_universitaires | assistant_hospitalo_universitaire_ | A1 | 1284 → 1394 (+8.6 %) | 1284 → 1504 (+17.1 %) | 1284 → 1554 (+21.0 %) | 1284 → 1554 (+21.0 %) | 1284 → 1554 (+21.0 %) | 1984 → 2254 (+13.6 %) | 2084 → 2354 (+13.0 %) | 2084 → 2354 (+13.0 %) | 2184 → 2454 (+12.4 %) | 2284 → 2554 (+11.8 %) |
| medical_hospitalo_sanitaire | medecin_de_la_sante_publique | A1 | 1845 → 1955 (+6.0 %) | 1845 → 2065 (+11.9 %) | 1845 → 2115 (+14.6 %) | 1935 → 2205 (+14.0 %) | 2365 → 2635 (+11.4 %) | 2615 → 2885 (+10.3 %) | 2715 → 2985 (+9.9 %) | 2715 → 2985 (+9.9 %) | 2815 → 3085 (+9.6 %) | 2915 → 3185 (+9.3 %) |
| personnels_civils_enseignement_superieur_militaire | maitre_assistant_enseignement_supe | A1 | 1397.5 → 1507.5 (+7.9 %) | 1397.5 → 1617.5 (+15.7 %) | 1397.5 → 1667.5 (+19.3 %) | 1487.5 → 1757.5 (+18.2 %) | 1667.5 → 1937.5 (+16.2 %) | 1667.5 → 1937.5 (+16.2 %) | 1767.5 → 2037.5 (+15.3 %) | 1767.5 → 2037.5 (+15.3 %) | 1867.5 → 2137.5 (+14.5 %) | 1967.5 → 2237.5 (+13.7 %) |
| pharmaciens_de_la_sante_publique | pharmacien_biologiste_de_la_sante_ | A1 | 1775 → 1885 (+6.2 %) | 1775 → 1995 (+12.4 %) | 1775 → 2045 (+15.2 %) | 1865 → 2135 (+14.5 %) | 2045 → 2315 (+13.2 %) | 2045 → 2315 (+13.2 %) | 2145 → 2415 (+12.6 %) | 2145 → 2415 (+12.6 %) | 2245 → 2515 (+12.0 %) | 2345 → 2615 (+11.5 %) |
| pharmaciens_hospitalo_universitaires | assistant_hospitalo_universitaire_ | A1 | 1284 → 1394 (+8.6 %) | 1284 → 1504 (+17.1 %) | 1284 → 1554 (+21.0 %) | 1374 → 1644 (+19.7 %) | 1904 → 2174 (+14.2 %) | 2254 → 2524 (+12.0 %) | 2354 → 2624 (+11.5 %) | 2354 → 2624 (+11.5 %) | 2454 → 2724 (+11.0 %) | 2554 → 2824 (+10.6 %) |
| predicateurs_initiateurs_affaires_religieuses | initiateur | B | 422 → 517 (+22.5 %) | 422 → 612 (+45.0 %) | 422 → 657 (+55.7 %) | 497 → 732 (+47.3 %) | 647 → 882 (+36.3 %) | 647 → 882 (+36.3 %) | 717 → 952 (+32.8 %) | 717 → 952 (+32.8 %) | 787 → 1022 (+29.9 %) | 857 → 1092 (+27.4 %) |
| professeur_hors_classe_jeunesse_sports | professeur_hors_classe_jeunesse_sp | A2 | 623 → 733 (+17.7 %) | 623 → 843 (+35.3 %) | 623 → 893 (+43.3 %) | 713 → 983 (+37.9 %) | 893 → 1163 (+30.2 %) | 893 → 1163 (+30.2 %) | 983 → 1253 (+27.5 %) | 983 → 1253 (+27.5 %) | 1073 → 1343 (+25.2 %) | 1163 → 1433 (+23.2 %) |
| professeur_principal_jeunesse_sports | professeur_principal_jeunesse_spor | A1 | 642 → 752 (+17.1 %) | 642 → 862 (+34.3 %) | 642 → 912 (+42.1 %) | 732 → 1002 (+36.9 %) | 912 → 1182 (+29.6 %) | 912 → 1182 (+29.6 %) | 1012 → 1282 (+26.7 %) | 1012 → 1282 (+26.7 %) | 1112 → 1382 (+24.3 %) | 1212 → 1482 (+22.3 %) |
| psychologues_administrations_publiques | psychologue | A2 | 787 → 897 (+14.0 %) | 787 → 1007 (+28.0 %) | 787 → 1057 (+34.3 %) | 877 → 1147 (+30.8 %) | 1057 → 1327 (+25.5 %) | 1057 → 1327 (+25.5 %) | 1147 → 1417 (+23.5 %) | 1147 → 1417 (+23.5 %) | 1237 → 1507 (+21.8 %) | 1327 → 1597 (+20.3 %) |
| redacteurs_actes_conservation_fonciere | redacteur_actes_cpf | A1 | 813 → 923 (+13.5 %) | 813 → 1033 (+27.1 %) | 813 → 1083 (+33.2 %) | 903 → 1173 (+29.9 %) | 1083 → 1353 (+24.9 %) | 1083 → 1353 (+24.9 %) | 1083 → 1353 (+24.9 %) | 1083 → 1353 (+24.9 %) | 1083 → 1353 (+24.9 %) | 1083 → 1353 (+24.9 %) |
| service_social_administrations_publiques | administrateur_conseiller_du_servi | A1 | 438 → 548 (+25.1 %) | 438 → 658 (+50.2 %) | 438 → 708 (+61.6 %) | 528 → 798 (+51.1 %) | 708 → 978 (+38.1 %) | 708 → 978 (+38.1 %) | 808 → 1078 (+33.4 %) | 808 → 1078 (+33.4 %) | 908 → 1178 (+29.7 %) | 1008 → 1278 (+26.8 %) |
| surveillance_etablissements_socio_educatifs | surveillant | B | 459.5 → 554.5 (+20.7 %) | 459.5 → 649.5 (+41.3 %) | 459.5 → 694.5 (+51.1 %) | 534.5 → 769.5 (+44.0 %) | 684.5 → 919.5 (+34.3 %) | 684.5 → 919.5 (+34.3 %) | 754.5 → 989.5 (+31.1 %) | 754.5 → 989.5 (+31.1 %) | 824.5 → 1059.5 (+28.5 %) | 894.5 → 1129.5 (+26.3 %) |
| surveillants_ecoles_preparatoires_lycees | surveillant | A3 | 459.5 → 559.5 (+21.8 %) | 459.5 → 659.5 (+43.5 %) | 459.5 → 704.5 (+53.3 %) | 539.5 → 784.5 (+45.4 %) | 704.5 → 949.5 (+34.8 %) | 704.5 → 949.5 (+34.8 %) | 777.5 → 1022.5 (+31.5 %) | 777.5 → 1022.5 (+31.5 %) | 850.5 → 1095.5 (+28.8 %) | 924.5 → 1169.5 (+26.5 %) |
| surveillants_generaux_education | surveillant_general | A2 | 623 → 733 (+17.7 %) | 623 → 843 (+35.3 %) | 623 → 893 (+43.3 %) | 713 → 983 (+37.9 %) | 893 → 1163 (+30.2 %) | 893 → 1163 (+30.2 %) | 983 → 1253 (+27.5 %) | 983 → 1253 (+27.5 %) | 1073 → 1343 (+25.2 %) | 1163 → 1433 (+23.2 %) |
| techniciens_superieurs_de_la_sante_publique | technicien_superieur_de_la_sante_p | A3 | 651.5 → 751.5 (+15.3 %) | 651.5 → 851.5 (+30.7 %) | 651.5 → 896.5 (+37.6 %) | 731.5 → 976.5 (+33.5 %) | 896.5 → 1141.5 (+27.3 %) | 896.5 → 1141.5 (+27.3 %) | 969.5 → 1214.5 (+25.3 %) | 969.5 → 1214.5 (+25.3 %) | 1042.5 → 1287.5 (+23.5 %) | 1116.5 → 1361.5 (+21.9 %) |
| travailleurs_sociaux | travailleur_social | A3 | 355.5 → 455.5 (+28.1 %) | 355.5 → 555.5 (+56.3 %) | 355.5 → 600.5 (+68.9 %) | 435.5 → 680.5 (+56.3 %) | 600.5 → 845.5 (+40.8 %) | 600.5 → 845.5 (+40.8 %) | 673.5 → 918.5 (+36.4 %) | 673.5 → 918.5 (+36.4 %) | 746.5 → 991.5 (+32.8 %) | 820.5 → 1065.5 (+29.9 %) |
| urbanistes_de_l_administration | urbaniste | A2 | 838 → 948 (+13.1 %) | 838 → 1058 (+26.3 %) | 838 → 1108 (+32.2 %) | 928 → 1198 (+29.1 %) | 1168 → 1438 (+23.1 %) | 1318 → 1588 (+20.5 %) | 1408 → 1678 (+19.2 %) | 1408 → 1678 (+19.2 %) | 1498 → 1768 (+18.0 %) | 1588 → 1858 (+17.0 %) |

### Mouvements de plus de 10 %

Dès qu'un cran de 2016-1 est posé, **presque tout montant** bouge de plus de 10 % (le cumul 235-270 D pèse 10-60 % des bases de 450-1 400 D). Résumé par corps (tous grades, 31/12 de 2016 à 2025 ; « grades×années > 10 % » / total comparé) :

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
| controle_economique | 6 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +15.7 % à +73.0 % | 60 / 60 |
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
| enseignants_education_physique | 2 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +17.1 % à +47.1 % | 20 / 20 |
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
| inspection_du_travail_et_de_conciliation | 4 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +14.0 % à +46.8 % | 40 / 40 |
| inspection_medicale_du_travail | 4 | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +4.4 % à +17.8 % | 33 / 40 |
| maitres_auxiliaires_education | 4 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +17.3 % à +57.6 % | 40 / 40 |
| maitres_principaux_eps | 1 | 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +26.5 % à +45.4 % | 7 / 7 |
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
| professeur_hors_classe_jeunesse_sports | 2 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +15.3 % à +43.3 % | 20 / 20 |
| professeur_principal_jeunesse_sports | 1 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +17.1 % à +42.1 % | 10 / 10 |
| psychologues_administrations_publiques | 4 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +10.7 % à +34.3 % | 40 / 40 |
| redacteurs_actes_conservation_fonciere | 5 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +12.6 % à +37.5 % | 50 / 50 |
| service_social_administrations_publiques | 7 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +22.2 % à +77.8 % | 70 / 70 |
| surveillance_etablissements_socio_educatifs | 2 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +17.5 % à +51.1 % | 20 / 20 |
| surveillants_ecoles_preparatoires_lycees | 5 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +15.3 % à +53.3 % | 50 / 50 |
| surveillants_generaux_education | 6 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +13.6 % à +43.3 % | 60 / 60 |
| techniciens_superieurs_de_la_sante_publique | 5 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +12.1 % à +37.6 % | 50 / 50 |
| travailleurs_sociaux | 6 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +22.2 % à +77.8 % | 60 / 60 |
| urbanistes_de_l_administration | 5 | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | +9.0 % à +33.5 % | 49 / 50 |

Exceptions (jamais > 10 % sur la période) : aucun corps. Les corps à base élevée (HU, médecins, inspecteurs médicaux, contrôle général : 1 100-3 700 D) restent entre +3,5 % et +25 % et ne dépassent 10 % qu'à partir de 2017-2018 (plus tard pour les médecins de la santé publique). La liste grade par année est reconstructible à partir du CSV (valeur_modele, valeur_loi).

## 6. Requêtes faites

Catalogue `jort_cache.db` : `numero='2016-1'`, `date_publication='2016-01-05'` ; titres `%الزيادة%`, `%majoration%`, `%augmentation%`, `%الترفيع%`, `%المنحة الخصوصية%`, `%تأجيل%`, `%report%`, `%2016-1 du%` entre 2016-01-06 et 2019-03-31 ; `numero in (2015-1162, 2013-3759, 98-2015, 73-114, 2004-2438)`. Texte : grep « 2016-1 du 5 janvier 2016 » dans `data/iort/textes/md` (227 fichiers) ; `pdftotext -layout` de `Jo0022016.pdf` (art. 1-5) et `Jo0712015.pdf` (2015-1162, p. 2108-2109). Lecture des décrets 2017-347, 2017-69, 2018-730, 2017-1180, 2019-433, 2014-2438, 2016-153, 2013-3759.

## Reports

- **Nature de l'indemnité non relue** pour : infirmiers/techniciens supérieurs de la santé (D. 96-1910, absent du md local), médecins/pharmaciens (l'ISM du modèle regroupe peut-être non clientèle, plein-temps, prime de recherche HU : seules les deux premières sont listées), `maitres_auxiliaires_education`, `conservation_de_la_propriete_fonciere`, `enseignants_chercheurs_superieur_agricole`. Lire le D. de base du modèle pour chacun avant intégration.
- **À instruire** : nouveaux barèmes post-2016 (animateurs culturels 2017-69, inspection pédagogique 2017-347/349, CIOSU 2018-782, agrégés 2016-114/2018-730, enseignants jeunesse et sports 2019-11-01) : intègrent-ils 2016-1 ? Indice : animateurs culturels 424,5 → 609,5 (+185) au 2017-01-06 ≠ cumul A3 (155 à cette date, 200 au 1/4/2017).
- `personnels_enseignants_jeunesse_sports` (27 grades) : poser les valeurs 2014-2438 (2014-07-11 ou 2016-01-26) puis les crans.
- D. 2018-529 (service social) : lire le texte ; l'ajouter au modèle.
- Agrégés : art. 2 de 2016-1 applicable ? (non tranché).
- Page de D. 2016-1 pour l'art. 5 (gestion et exécution / MTCEN) : p. 34 ; sans effet sur les ISM (corps à 0).
- Dernière vérification des chemins : le CSV a été généré par script depuis l'arbre YAML ; relire quelques lignes avant d'appliquer ; les corps à échelons non identiques (`enseignants_lycees`, `infirmiers_de_la_sante_publique`) sortent en groupes d'échelons.

- Les 227 textes citant 2016-1 n'ont pas tous été lus (seuls les décrets de 2016-2018 relatifs à la rémunération l'ont été) : un report éventuel y serait visible dans un titre, et aucun titre du catalogue n'en annonce.

## Lacunes

- Le D. 2016-1 n'a pas de titre français dans le catalogue (titre arabe seul) ; pas de page recensée au catalogue.
- Valeurs de base périmées (corps avec une seule valeur de 1999-2000 jusqu'en 2020 : `cadres_techniques_administration`) : les crans ne peuvent pas être appliqués utilement.
- Indemnité de gestion et d'exécution (corps administratifs, 29 corps à 0) : aucun paramètre ; 2016-1 s'applique pourtant (liste, art. 1 ; 2017-1180 art. 7).
- Rapprochement indemnité ↔ ISM du modèle établi à partir des visas de 2016-1 et des références du modèle, pas d'un relevé article par article des décrets de base.
