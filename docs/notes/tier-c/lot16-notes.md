# Lot 16 — décrets de majoration 2020 restants, chercheurs agricoles, greffes du tribunal administratif (juriste)

Modèle lu : `/tmp/oft-lot16` (0.201.40), lecture seule. Détail : `/tmp/tierc/lot16-resultats.csv` (450 lignes ; colonnes demandées + `regle_modeliste`). Généré par `lot16-gen*.py`.
Convention de page : « Page N » = pied de page de sa page (vérifiée page par page sur les JORT 2020 n° 14, 17, 18, 19 : tableau du D. 2020-79 sur la page portant le pied « Page 502 »). Exception : **JORT n° 16/2020**, la traduction française a sa propre pagination (D. 2020-100 p. 547, 2020-101 p. 548), le catalogue donne celle de l'édition arabe (579, 580).
Degrés : **établi** = tableau lu au fascicule ; **probable** ; **non trouvé**. Les montants des tableaux 2020 sont des *majorations mensuelles cumulatives* (art. 1 : quatre colonnes 1/1/2020, 1/7/2020, 1/1/2021, 1/7/2021 + « Total » ; art. 2 = exécution ; pas de clause de cumul).

## Q1 — tableaux 2020 non relus (tous établis)

| Décret | JORT, page du tableau | Corps | Tranches par grade (D/mois ; total) | Fichier du modèle |
|---|---|---|---|---|
| **2020-141** | n° 18 du 3/3/2020, art. 1, **p. 636** (dernière page) | contrôle général des domaines de l'État | contrôleur général 195/185/185/185 (750) ; en chef 170/160/160/160 (650) ; **contrôleur 145/135/135/135 (550)** ; **adjoint 114/112/112/112 (450)** | `controle_general_domaines_etat/controleur_domaines_etat`, `…/controleur_adjoint_domaines_etat` |
| **2020-142** | n° 19 du 6/3/2020, art. 1, **p. 646** | enseignants-chercheurs des universités **et** chercheurs d'EPST sous tutelle de la recherche | professeur 250×4 (1000) ; MC 200×4 (800) ; **maître-assistant 164/162/162/162 (650)** ; **assistant 114/112/112/112 (450)** ; (chercheur président = professeur, principal = MC, chercheur = MA, attaché = assistant) | `enseignants_chercheurs_universites/maitre_assistant`, `/assistant` ; les chercheurs d'EPST (D. 2013-4259) : **aucun fichier** |
| **2020-100** | n° 16 du 25/2/2020, art. 1, p. 547 (trad. fr.) / 579 (éd. arabe, catalogue) | géologues (indemnité de géologie) | général 195/185/185/185 (750) ; en chef 145/135/135/135 (550) ; principal 114/112/112/112 (450) ; géologue 75×4 (300) ; adjoint et divisionnaire **non visés** | `geologues/*` |
| **2020-101** | n° 16, art. 1, p. 548 (fr.) / 580 (ar.) | urbanistes de l'administration (indemnité d'urbanisme) | général 195/185/185/185 ; en chef 145/135/135/135 ; principal 114/112/112/112 ; urbaniste 75×4 ; divisionnaire non visé | `urbanistes_de_l_administration/*` |
| **2020-79** | n° 14 du 18/2/2020, art. 1, **p. 502** | **ingénieurs formateurs en agriculture et pêche** (indemnité d'ingénierie ; visas D. 2006-3153 statut, 2006-3155 rémunération) | général 195/185/185/185 (750) ; en chef 145/135/135/135 (550) ; principal 114/112/112/112 (450) ; des travaux 75×4 (300) | **aucun**. Mêmes montants que le D. 2020-73 (`ingenieurs_des_administrations_publiques`) mais **autre corps** ; le dossier `enseignements_secondaire_professionnel_agricoles` n'a que des ISM à 0 |
| **2020-114** | n° 17 du 28/2/2020, art. 1, **p. 565** | conseillers des services publics (indemnité spécifique), par échelon | 13e et + : 195/185/185/185 (750) ; 10e-12e : 170/160/160/160 (650) ; 6e-9e : 145/135/135/135 (550) ; 3e-5e : 114/112/112/112 (450) | `conseillers_services_publics/conseillers_services_publics` (échelons 3 à 25) |
| **2020-84** (pharmaciens) | n° 14, art. 1 p. 506-507, tableau **p. 507** | pharmaciens hospitalo-sanitaires (plein-temps ; statut D. 2019-771) | spécialiste major 250×4 (1000) ; spécialiste principal 200×4 (800) ; spécialiste 175×4 (700) ; major 150×4 (600) ; principal 145/135/135/135 (550) ; pharmacien 125×4 (500) | `pharmaciens_de_la_sante_publique/*` (6 grades ; correspondance grade↔fichier **probable** : spécialiste major = `pharmacien_biologiste_major`…) |
| **2020-85** (dentistes) | n° 14, art. 1 p. 507, tableau **p. 508** | médecins dentistes hospitalo-sanitaires (plein-temps ; statut D. 2010-3182) | mêmes montants que 2020-84 (grades « médecin dentiste spécialiste major… médecin dentiste ») | `medecins_dentistes_hospitalo_sanitaires/*` **et** `medecins_dentistes_sante_publique/*` (doublon, mêmes valeurs) |

**Enseignants du supérieur agricole : non visés (établi sur le texte).** Le titre et l'art. 1 du D. 2020-142 ne visent que « les enseignants chercheurs des universités » et « les chercheurs relevant des EPST soumis à la tutelle du ministère chargé de la recherche scientifique » ; les visas citent D. 85-1405, 93-1825 (corps des universités), 2013-4259 (chercheurs d'EPST), pas le D. 98-1334 (supérieur agricole). La liste de 2019-1133 dit aussi « allouée aux enseignants chercheurs des universités ». Aucun décret propre au supérieur agricole trouvé au catalogue 2019-2022 (titres « encadrement et de recherche » : 2020-142, 2021-149, 2021-538, ces deux derniers hospitalo-universitaires). Application par analogie : **non établie**. À trancher par la règle du chef de projet.

**Écarts avec le modèle (voir CSV, lignes par grade, échelon 1, valeurs identiques pour tous les échelons)**
- Domaines contrôleur/adjoint, universités MA/assistant (« A » du CSV) : le modèle pose le total (550/450/650/450) au 2021-07-01. Loi : étalement. Exemple contrôleur domaines : 2020-01-01 modèle 1 401 / loi **1 546** ; 2020-07-01 1 401 / **1 681** ; 2020-08-01 1 491 / **1 771** ; 2021-01-01 1 491 / **1 906** ; 2021-07-01 2 041 = 2 041. Exemple MA : 1 577,5 / **1 741,5** ; 1 903,5 ; 1 993,5 ; 2 155,5 ; 2 317,5 (inchangé). Le total du modèle égale exactement la somme du décret (vérifié par programme pour les 4 grades). Les crans 209/1133/767 y sont déjà.
- Géologues (4 grades visés) : le modèle n'a **aucune valeur entre 2013-01-01 et 2021-07-01** et pas de crans 209/1133 : manquent +90 (2019-03-01), +90 (2020-01-01) [probable : catégorie lue au modèle, liste de 2019-1133 = établi par lot 15] et les tranches. Valeur 2021-07-01 : modèle 1 194 (géologue) / loi 1 374 ; général 2 057 / 2 237 ; la différence 180 = les deux crans, pas de 767 (géologie omise de 2020-767, lot 15).
- Urbanistes : **aucune tranche 2020 au modèle** (série : 2019-03-01, 2020-01-01, 2022…) : ajouter +195… cumulés (urbaniste en chef : +145, +280, +415, +550 dès 2021-07-01 et aux dates suivantes).
- Conseillers des services publics : aucune tranche (crans 209/1133/797 seulement ; pas de 767, juste). Ajouter les 4 tranches par bande d'échelons ; exemple 13e+ : 1 416 → 1 611, 1 796, 1 981, 2 166 ; décalage final +750 ensuite.
- Pharmaciens et dentistes hospitalo-sanitaires : **aucune tranche** (modèle : crans 209/1133/767 seulement). Exemple pharmacien major : 2 388 → 2 538 (2020-01-01), 2 688, 2 778 (2020-08-01), 2 928, 3 078 (2021-07-01) ; 2025 : +600.
- 2020-79 : corps absent ; D. 2020-73 non applicable (autre corps).

## Q2 — chercheurs agricoles (97 échelons)

**Établi : le corps n'existe plus depuis 2015.** D. 2015-709 du 13/1/2015 (JORT n° 11 du 6/2/2015, **art. 1, p. 403**) supprime le corps des chercheurs agricoles (statut D. 2003-2102) et intègre ses agents dans le corps des enseignants chercheurs des établissements de l'enseignement supérieur agricole (D. 98-1334), concordance : directeur de recherche = professeur, maître de recherche = maître de conférences, chargé de recherche = maître assistant, attaché de recherche = assistant (art. 2 : même ancienneté, même échelon ; pas de clause d'effet : publication 6/2/2015, **probable**). Les valeurs du modèle (1 603,5 / 2 047,5 / 2 501,5 / 3 095,5 au 2021-07-01, précédées d'un 0 posé au 1999-10-08) **sont une copie de celles du supérieur agricole** (mêmes valeurs, grade pour grade) : il n'existe aucun tableau 2020 pour ce corps, et ces valeurs égalent le niveau des universités moins 270 (les 3 crans). **Règle** : ne pas faire courir cette série après le 6/2/2015 ; renvoyer au grade équivalent du supérieur agricole. Avant 2015 : aucun texte d'indemnité d'encadrement/recherche des chercheurs agricoles trouvé (0 du modèle : non étayé).
Le supérieur agricole lui-même : séries 2000-2010 empruntées aux décrets des universités (96-2007, 99-2498, 2002-2840, 2005-3219, 2008-4094) ; le saut 2010-05-01 → 2021-07-01 (+450 / +650 / +800 / +1 000) n'a **aucun décret propre** (non visé, voir Q1) : **non trouvé**.

## Q3 — greffes du tribunal administratif (indemnité de procédure)

**Base légale.** D. 93-151 du 25/1/1993 (JORT n° 9 du 2/2/1993, p. 175, lu à l'image) institue « l'indemnité de procédure » : art. 3 taux mensuels 188,5 / 141,5 / 126,5 / 105 / 60,75 / 55,75 D (administrateur conseiller, administrateur, greffier principal, greffier, greffier adjoint, huissier) ; art. 4 exclusive de toute autre indemnité spécifique de même nature. Aucune date d'effet dans le texte. **D. 93-2306 du 10/11/1993 (JORT n° 89 du 23/11/1993, p. 1940, art. 1 : art. 3 nouveau)** remplace le tableau par des niveaux au 1/7/1993, 1/7/1994, 1/7/1995 : 218,5/248,5/283,5 ; 166,5/194,5/227,5 ; 149,5/173,5/198,5 ; 122/141/161 ; 73,75/88,75/105,75 ; 67,75/80,75/95,75 (identiques au judiciaire D. 94-194). Différence 1995 − 1993 : 95/86/72/56/45/40 D, **exactement le décalage du modèle** (qui part des taux de 1993 du D. 93-151).
**Le « vrai texte du TA » 2003-1261** : lu, JORT n° 48 du 17/6/2003, p. 1977 (art. 1, 2e tranche au 1/7/2003 : 32/28/25/20/17/15).
**Niveaux (D/mois, établi pour chaque ligne ; AC = administrateur conseiller, A = administrateur, GP, G, GA, H)** — détail daté dans le CSV, lignes `greffe_tribunal_administratif` :

| Date | AC | A | GP | G | GA | H | Texte (JORT, page) |
|---|---|---|---|---|---|---|---|
| 1993-02-02 (publication) | 188,5 | 141,5 | 126,5 | 105 | 60,75 | 55,75 | D. 93-151 art. 3 (9, p. 175) |
| 1993-07-01 | 218,5 | 166,5 | 149,5 | 122 | 73,75 | 67,75 | D. 93-2306 (89, p. 1940) |
| 1994-07-01 | 248,5 | 194,5 | 173,5 | 141 | 88,75 | 80,75 | idem |
| 1995-07-01 | 283,5 | 227,5 | 198,5 | 161 | 105,75 | 95,75 | idem |
| 1996-07-01 | 313,5 | 253,5 | 221,5 | 179 | 120,75 | 108,75 | D. 96-1908 (85, p. 2098-9) |
| 1997-07-01 | 343,5 | 279,5 | 244,5 | 197 | 135,75 | 121,75 | D. 97-887 (42, p. 941) |
| 1998-07-01 | 373,5 | 307,5 | 268,5 | 216 | 150,75 | 135,75 | D. 98-1522 (62, p. 1679) |
| 1999-07-01 | 404,5 | 335,5 | 293,5 | 236 | 166,75 | 150,75 | D. 99-2356 art. 2 (89, p. 2194) |
| 2000-07-01 | 436,5 | 363,5 | 318,5 | 256 | 183,75 | 165,75 | D. 2000-1442 (54, p. 1632) |
| 2001-07-01 | 468,5 | 392,5 | 343,5 | 276 | 200,75 | 180,75 | D. 2001-768 (28, p. 752-3) |
| 2002-07-01 | 496,5 | 418 | 366 | 294 | 215,25 | 194,25 | D. 2002-2825 (90, p. 2564) |
| 2003-07-01 | 528,5 | 446 | 391 | 314 | 232,25 | 209,25 | D. 2003-1261 (48, p. 1977) |
| 2004-07-01 | 560,5 | 475 | 416 | 334 | 249,25 | 224,25 | D. 2004-1612 (58, p. 1877) |
| 2005-07-01 | 590,5 | 502 | 440 | 353 | 265,25 | 238,75 | D. 2005-3163 art. 2 (100, p. 3531) |
| 2006-01-01 | 603,5 | 515 | 453 | 366 | 278,25 | 251,75 | D. 2006-459 (15, p. 396), +13 |
| 2006-07-01 | 634,5 | 542,5 | 477 | 385 | 294,25 | 266,25 | D. 2006-2181 (66, p. 2395) |
| 2007-07-01 | 665,5 | 570,5 | 501,5 | 405 | 310,75 | 280,75 | D. 2007-2403 (81, p. 3398) |
| 2008-07-01 | 721,5 | 611,5 | 537,5 | 434 | 334,75 | 302,75 | D. 2008-4062 art. 2 (3/2009, p. 95) |
| 2009-07-01 | 777,5 | 652,5 | 573,5 | 463 | 358,75 | 324,75 | D. 2009-2205 (60, p. 2070) |
| 2010-07-01 | 833,5 | 694,5 | 610,5 | 492 | 383,75 | 346,75 | D. 2010-1750 (59, p. 2004) |
| 2012-07-01 | 868,5 | 729,5 | 645,5 | 527 | 418,75 | 381,75 | D. 2012-2960 (97, p. 3124 ; lot 14) |
| 2013-01-01 | 903,5 | 764,5 | 680,5 | 562 | 453,75 | 416,75 | idem |
| 2014-01-01 | 923,5 | 784,5 | 700,5 | 577 | 468,75 | 431,75 | D. 2014-2597 (58, p. 1995) |
| 2015-01-01 / 2016-01-01 (lecture B) | 943,5 / 963,5 | 804,5 / 824,5 | 720,5 / 740,5 | 592 / 607 | 483,75 / 498,75 | 446,75 / 461,75 | idem |

Vérifications : sommes triennales = globaux (2002-04 : 92/82,5/72,5/58/48,5/43,5 ; 2005-07 idem ; 2008-10 : 168/124/109/87/73/66). Grades du TA avant 2004 : six (D. 93-148). **AG et AEC** : créés par le statut D. 2004-2376 du 14/10/2004 (JORT n° 85 du 15/10/2004, art. 1, p. 2908) ; le D. 2005-3163 les **omet** (tableau à 6 grades), D. 2006-459 (+13), 2006-2181 (31), 2007-2403 (31), 2008-4062 (global 226 / 197 ; 75 / 65), 2009 (75/66), 2010 (76/66) les visent. Leur niveau de base 2004-2008 : **non trouvé** ; le modèle (600,5 / 580,5 = AC + 40 / + 20 après correction, comme au judiciaire et à la CC) est cohérent : **à garder (probable)**.

**Écarts avec le modèle (échelon indifférent)**
1. **Niveau** : le modèle part de 1993 (D. 93-151) et ignore les majorations 1993-95 : sous-évaluation constante de **95 / 86 / 72 / 56 / 45 / 40 D (AC… H)** de 2004-10-22 à 2016 (établi). Vérifié : AC 465,5 modèle vs 560,5 loi ; GP 344 vs 416.
2. **Lissage** : le modèle pose 2007-01-01 et 2010-01-01 ; la loi est annuelle au 1er juillet (+ le +13 du 1/1/2006). Ex. AC : loi 634,5 au 2006-07-01, 665,5 au 2007-07-01, 833,5 au 2010-07-01 ; modèle (+95) : à 2007-01-01 570,5+95 = 665,5 ≠ 634,5 loi (+31 trop tôt de 6 mois).
3. **2012-2013** : le modèle n'a que +35 pour l'AG au 2012-11-29 ; loi : +35 au 2012-07-01 et +35 au 2013-01-01 pour les 8 grades (lot 14).
4. **2014-2016** : le modèle pose +20/+15 au 2016-01-01. D. 2014-2597 (art. 1, p. 1995) : tableau à 3 colonnes (1/1/2014, 1/1/2015, 1/1/2016), 20×5 grades / 15×3, **sans colonne « total »**. Lecture A (le montant, une fois : +20 au 2014-01-01) ou B (trois crans cumulés : 60/45). **Probable : B** — le texte n'a ni « total » ni mention d'unique majoration, trois colonnes égales n'auraient pas de sens en A, et le D. 2015-14 du même gouvernement (même tribunal) donne un tableau 70 puis 30 pour un montant mensuel de « cent (100) dinars » (cumul). Non établi : aucune pièce externe. Règle : B = 2014-01-01, 2015-01-01, 2016-01-01.
5. **Écart persistant aux dates 2022-10-01, 2024-01-01, 2025-01-01** (CSV) : lecture B : AC +205, A +196, GP +182, G +156, GA +145, H +140 ; AG +75 ; AEC +110. Lecture A : +165/156/142/126/115/110 ; AG +35, AEC +70.
6. **Avant 2004-10-22** : aucune valeur au modèle (1993-2004 à créer, six grades).
7. **Autre indemnité** : D. 2015-14 du 2/1/2015 (JORT n° 8 du 27/1/2015, art. 1-3, p. 230-231, tableau p. 231) institue une **indemnité de permanence** distincte pour les 8 grades : 70 D au 1/1/2015, 30 D au 1/1/2016 (montant mensuel fixé à 100). Absente du modèle ; hors « procédure ».

## Reports
- Lire D. 2012-2960 (p. 3124) à l'image/texte (lot 14 seul) ; D. 96-1908 art. 1 (tableau de 1996 non relu : déduit de 97-887 et de la somme 90/80/70/55/45/40).
- Pages arabes de D. 2020-100/101 (éd. arabe p. 579-580 : tableau non relu en arabe ; la traduction française a été lue).
- Date d'effet du D. 93-151 (aucune clause), du D. 2015-709 (publication) ; texte de base D. 2003-2102 (indemnité des chercheurs agricoles avant 2015).
- Décret du supérieur agricole : une recherche par numéros 2005-2020 dans les JORT « établissements de recherche et d'enseignement supérieur agricoles » n'a pas été faite au texte.
- Vérifier l'équivalence grade-à-grade pharmaciens (spécialiste = « biologiste » du modèle) au statut D. 2019-771.
- Ne pas oublier : les rectificatifs éventuels des JORT 2020 n° 14-19 n'ont pas été cherchés.

## Lacunes
- Niveau de base AG/AEC du TA 2004-2008 : non trouvé.
- Pièce externe pour la lecture A/B 2014-2016.
- Corps « ingénieurs formateurs en agriculture et pêche » et « chercheurs d'EPST » : sans fichier au modèle.
