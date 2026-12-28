# Lot 18 — arrêt de deux corps éteints, greffes judiciaires 1993-2001, règlements municipaux 2004-2010 (juriste)

Modèle lu : `/tmp/oft-lot18` (0.201.42), lecture seule. Détail : `lot18-resultats.csv` (86 lignes : chemin, date, valeur_modele, valeur_loi, source, degre, regle_modeliste ; échelons identiques, noté `echelon_*`).
Corpus : `PDFs-legislation-tunisie` (catalogue `jort_cache.db`, fascicules en PDF). Les fascicules JORT 1999-2001 et 2004 (n° 87/1999, 54/2000, 43/2001, 86/2000, 48/2004, 68/2004) n'ont pas de couche texte exploitable (police décalée, chiffres absents) : lus par OCR (tesseract, une page à la fois, 1 thread).
**Convention de page** : le numéro imprimé « Page N » est celui de la page PDF où il figure ; il termine sa page (vérifié par `\f` sur JORT 87/2010 : art. 20-24 du D. 2010-2768 sur la page portant « Page 2986 »). Degrés : **établi** (texte lu), **probable**, **non trouvé**.

## Q1 — D. 2010-2768 (conciliation) et D. 2012-518 (règlements municipaux)

| Texte | JORT, page | Clause d'entrée en vigueur | Date d'arrêt à poser | Degré |
|---|---|---|---|---|
| **D. 2010-2768** du 25/10/2010 (statut de l'inspection du travail **et de conciliation**) | n° 87 du 29/10/2010 ; art. 20-21 et **art. 24 p. 2986** | **Art. 24 : « prend effet à compter du 1er juillet 2010 »** ; art. 20 : conciliateurs général / en chef / simple intégrés « en date d'entrée en vigueur » dans inspecteur général / en chef / central du travail et de conciliation ; art. 21 : ancienneté, échelon et niveau conservés | **2010-07-01** (pas la publication 2010-10-29) | établi |
| D. 2010-2769 (concordance, grille 97-1832) | même n°, art. 1 p. 2986 (tableau 2986-2987) | échelons de la grille conservés | idem pour `traitement_de_base` | établi |
| D. 2010-2770 (indemnité de l'inspection et de conciliation) | même n°, **art. 2 p. 2989** | « à compter du 1er juillet 2010 » : 502 / 463 / 424 / 357 D (général / en chef / central / inspecteur) | remplace l'indemnité de conciliation dès le 1/7/2010 | établi |
| **D. 2012-518** du 2/6/2012 | n° 45 du 8/6/2012 ; titre p. 1375, **art. 1-3 p. 1376** | **aucune** : art. 1 « Est supprimé le corps… », art. 2 abrogation des D. 2000-1121/1122, art. 3 = exécution (pas une clause d'effet) | **2012-06-08** (publication) | probable (aucun texte d'effet ; règle de la publication) |
| **D. 2013-3829** du 19/9/2013 | n° 80 du 4/10/2013 ; art. 1 bis-ter **p. 2877**, art. 2 p. 2878 | aucune ; complète seulement : recrutement des stagiaires 2011-2012 au grade de brigadier-chef (titularisation au 1/8/2012), reclassement des promus aux examens 2011, maintien d'un an des agents ≥ 55 ans | **ne modifie pas** la date ; des agents restent à reclasser après 2012-06-08, sans effet sur le modèle (pas de série de remplacement) | établi (texte lu) |

Intégration municipale (art. 1, p. 1376) : inspecteur → lieutenant (A2), attaché d'inspection → sous-lieutenant (A2), contrôleur → brigadier-chef (B), surveillant → brigadier (B) ; reclassement dans la grille **97-130** (sûreté), à un échelon au moins égal au niveau d'origine.

**Conséquences pour le modèle**
- Conciliation : l'arrêt de l'indemnité spécifique mensuelle est à ramener de 2010-10-29 à **2010-07-01** (la valeur 683/693 du 2010-07-01 y est de plus fausse : voir ci-dessous). `traitement_de_base` : poser `null` à **2010-07-01**.
- **Valeur du 2010-07-01 (683 / 693) fausse** : elle ajoute les 139 D de l'augmentation globale 2008-2010 en bloc. D. 2008-4069 (JORT 3/2009 p. 101-102 ; art. 2 : +46 au 1/7/2008), D. 2009-2377 (JORT 69 du 28/8/2009 p. 2539-2540 : +46 au 1/7/2009) donnent 590 (2008-07-01) et 636 (2009-07-01) pour conciliateur / en chef (général 600 / 646) ; la 3e tranche (2010) ne joue pas : intégration le 1/7/2010 (établi).
- Règlements municipaux : ISM déjà arrêtée au 2012-06-08 (probable) : **inchangé** ; `traitement_de_base` : poser `null` au 2012-06-08 (probable).
- Fichiers `traitement_de_base.yaml` concernés (7) sous `fonction_publique/` :
  - `agents_de_conciliation/conciliateur` (25 échelons), `/conciliateur_en_chef` (20), `/conciliateur_general` (16) ;
  - `controleurs_reglements_municipaux/inspecteur_reglements_municipaux`, `/attache_inspection_reglements_municipaux`, `/controleur_reglements_municipaux`, `/surveillant_reglements_municipaux` (échelons : voir CSV).
  Dernière valeur au modèle : 2007-04-01 (D. 2007-268), jamais arrêtée.
- Pour les conciliateurs, les nouveaux grades relèvent de `inspection_du_travail_et_de_conciliation` (correspondance du tableau de l'art. 20 lue ; vérification de ses valeurs hors lot).

## Q2 — greffes des juridictions judiciaires avant 2002-07-01 (indemnité de procédure)

**Base légale** : D. 92-850 du 11/5/1992 ; **D. 94-194** du 24/1/1994 (JORT 9 du 1/2/1994, **art. 3 nouveau, p. 190** — la page est 190, tranchant le doute p. 189/190 du lot 14 : le texte entier est sur la page PDF portant « 190 ») fixe le taux aux 1/7/1993, 1/7/1994, 1/7/1995. Chaque tranche ci-dessous est une **majoration mensuelle cumulative**.

| Décret | JORT, page | Date d'effet | Majorations (D/mois) AC / A / GP / G / GA / H | Degré |
|---|---|---|---|---|
| 94-194 art. 3 | 9 du 1/2/1994, p. 190 | 1/7/1993, 1/7/1994, **1/7/1995** | niveaux : 218,5/166,5/149,5/122/73,75/67,75 → 248,5/194,5/173,5/141/88,75/80,75 → **283,5/227,5/198,5/161/105,75/95,75** | établi |
| **96-1912** art. 1 | 85 du 22/10/1996, art. 1 p. 2101, tableau **p. 2102** | 1/7/1996 | +30 / 26 / 23 / 18 / 15 / 13 (global 1996-98 : 90/80/70/55/45/40, art. 2) | établi |
| **97-900** art. 1 | 42 du 27/5/1997, **p. 942** (catalogue « 942-947 » : étendue du lot) | 1/7/1997 | +30 / 26 / 23 / 18 / 15 / 13 | établi |
| **98-1425** (non catalogué, absent de la liste demandée mais requis) | 59 du 24/7/1998, **p. 1620** | 1/7/1998 | +30 / 28 / 24 / 19 / 15 / 14 (somme 1996-98 = globaux ✓) | établi |
| **99-2311** art. 1-2 | 87 du 29/10/1999, **p. 2122** (titre p. 2121) | 1/7/1999 | global 1999-2001 : 95/85/75/60/50/45 ; 1re tranche **+31/28/25/20/16/15** | établi |
| **2000-1452** art. 1 | 54 du 7/7/2000, titre p. 1639, tableau **p. 1640** | 1/7/2000 | +32 / 28 / 25 / 20 / 17 / 15 | établi |
| **2001-1149** art. 1 | 43 du 29/5/2001, **p. 1244** | 1/7/2001 | +32 / **29** / 25 / 20 / 17 / 15 (somme 1999-2001 = globaux ✓) ; AG et AEC : +32 | établi |
| **2000-2452** (en plus) | 86 du 27/10/2000, titre p. 2581, art. 1-2 p. 2582 (probable) | art. 1 : **26/7/1999** ; tranches 1/7/2000 et 1/7/2001 | crée l'indemnité de l'**administrateur général** (444,5 D) et de l'**administrateur en chef** (424,5 D) ; global 2000-2001 : 64 (32 + 32) | établi |

**Niveaux de loi (D/mois, échelon indifférent)** — modèle entre parenthèses :

| Date | AC | A | GP | G | GA | H | AG / AEC |
|---|---|---|---|---|---|---|---|
| 1995-07-01 | 283,5 | 227,5 | 198,5 | 161 | 105,75 | 95,75 | — |
| 1996-07-01 | 313,5 | 253,5 | 221,5 | 179 | 120,75 | 108,75 | — |
| 1997-07-01 | 343,5 | 279,5 | 244,5 | 197 | 135,75 | 121,75 | — |
| 1998-07-01 | 373,5 | 307,5 | 268,5 | 216 | 150,75 | 135,75 | — |
| **1999-07-01** (valable au 1999-08-06) | 404,5 (**278,5**) | 335,5 (**221,5**) | 293,5 (**196,5**) | 236 (**160**) | 166,75 (**105,75**) | 150,75 (**95,75**) | 444,5 / 424,5 au 1999-07-26 (= modèle) |
| 2000-07-01 | 436,5 (absent) | 363,5 | 318,5 | 256 | 183,75 | 165,75 | 476,5 / 456,5 (absent) |
| 2001-07-01 | 468,5 (modèle : 373,5 au 2001-01-01) | 392,5 (306,5) | 343,5 (271,5) | 276 (220) | 200,75 (155,75) | 180,75 (140,75) | 508,5 / 488,5 (modèle : au 2001-01-01) |
| 2002-07-01 | 496,5 | 418 | 366 | 294 | 215,25 | 194,25 | 536,5 / 516,5 (= modèle) |

Les niveaux de 2000-2001 égalent ceux du tribunal administratif (lot 16), et ceux de 2002 (modèle) sont déjà justes.

**Écarts avec le modèle** (valeur à poser, date, degré : établi) :
1. **Niveau de 1999-08-06** : le modèle est trop bas de 126 / 114 / 97 / 76 / 61 / 55 D (AC… H) ; poser 404,5 / 335,5 / 293,5 / 236 / 166,75 / 150,75. (L'origine des 278,5… est celle du niveau 1998 moins la globale 1999-2001 : 373,5 − 95 ; construction du modèle, sans texte.)
2. **Tranche du 2000-07-01 absente** ; ajouter 436,5 / 363,5 / 318,5 / 256 / 183,75 / 165,75 et AG 476,5 / AEC 456,5.
3. **Date 2001-01-01 fausse** : la 3e tranche est au **2001-07-01** (D. 2001-1149) ; poser 468,5 … 180,75 au 2001-07-01 et retirer la clé 2001-01-01 (les 373,5 … du 2001-01-01 n'ont aucune base). Pour AG / AEC : 508,5 / 488,5 sont justes, **à dater 2001-07-01** (solde le report « AG/AEC à dater » du lot 14).
4. Avant 1999-08-06 (statut D. 99-1623) : hors champ du modèle ; niveaux 1993-1998 établis ci-dessus, utilisables si l'on étend le corps vers l'amont (le D. 92-848 définissait des grades sans AG/AEC).

## Q3 — règlements municipaux : 2004 (−29 D), 2007-2008 et suite

**Origine du −29 D de l'inspecteur : omission du modèle, pas un texte.** D. 2004-1327 du 7/6/2004 (JORT 48 du 15/6/2004, art. 1 p. 1561 ; titre et visas p. 1560) complète le tableau de l'art. 2 du D. 92-1730 : inspecteur **451,000 D** (sans clause d'effet : publication 2004-06-15 probable ; le modèle a la signature 2004-06-07). Puis **D. 2004-1934** du 11/8/2004 (JORT 68 du 24/8/2004, art. 1 p. 2397) alloue au 1/7/2004 la 3e tranche 2002-2004 : **inspecteur +29**, attaché +25, contrôleur +20, surveillant +17. Le modèle l'a posée pour les trois grades (attaché 391 → 416 ✓) mais **pas pour l'inspecteur** (il reste à 451 jusqu'en 2007). Établi (tableau lu à l'image).

**Tranches 2005-2010** (majorations au 1er juillet, I = inspecteur / A = attaché / C = contrôleur / S = surveillant) :

| Décret | JORT, page | Date | I / A / C / S | Modèle |
|---|---|---|---|---|
| 2005-3165 art. 2 | 100 du 16/12/2005, p. 3532-3533 | 1/7/2005 | 27 / 24 / 19 / 16 (global 2005-2007 : 82,5/72,5/58/48,5) | A, C, S : ✓ ; I : absent |
| 2006-2104 art. 1 | 63 du 8/8/2006, p. 2126-2127 | 1/7/2006 | 27,5 / 24 / 19 / 16 | A, C, S ✓ ; I absent |
| **2007-1942** art. 1 | 62 du 3/8/2007, **p. 2684** | **1/7/2007** | **28 / 24,5 / 20 / 16,5** | montants ✓, **date posée au 2007-01-01 : fausse** (6 mois trop tôt) |
| **2008-4066** art. 1-2 | 3 du 9/1/2009, p. 98-99 (art. 2 p. 99 probable) | **1/7/2008** | global 2008-2010 : 124/109/87/73 ; 1re tranche **41 / 36 / 29 / 24** | **absente** : le modèle pose 2008-2010 en bloc au 2009-07-01 (A 488,5 → 560,5) |
| 2009-2276 art. 1 | 63 du 7/8/2009, p. 2175-2176 | 1/7/2009 | 41 / 36 / 29 / 24 | A, C, S ✓ (560,5 / 445 / 365,75) |
| 2010-1824 art. 1 | 62 du 3/8/2010, p. 2086-2087 | 1/7/2010 | 42 / 37 / 29 / 25 | A, C, S ✓ ; I : posé au 2010-01-01 (lump) : faux |

Note de texte : l'art. 2 du D. 2008-4066 vise par erreur « l'indemnité municipale de l'hygiène et de l'enlèvement des ordures ménagères » ; titre, art. 1 et visas portent sur l'indemnité de contrôle des règlements municipaux : **lecture retenue : indemnité de contrôle** (probable). Art. 3 : l'avance du D. 2008-229 est résorbée sur les montants mensuels ; art. 4 : majoration exclusive.

**Correction proposée** : (a) inspecteur : 451 (2004-06-15), **480** (2004-07-01), 507, 534,5, 562,5 (2007-07-01), 603,5, 644,5, 686,5 (2010-07-01), puis +76 du modèle (2011-02-01 : 733,5 → **762,5**, cran non relu, probable) ; (b) A / C / S : déplacer la valeur du 2007-01-01 au 2007-07-01 et ajouter la valeur du 2008-07-01 (A 524,5, C 416, S 341,75) ; (c) retirer les clés 2007-01-01 et 2010-01-01. Détail dans le CSV.

## Reports
- D. 2011-1262 (charges spéciales) et le cran +76 du 2011-02-01 des quatre grades non relus (hors question).
- D. 2002-2837 et 2003-1219 (règlements municipaux) non relus : niveaux 2002-2004 acceptés d'après les sommes (A 72,5 ✓ au global) ; page exacte de l'art. 2 du D. 2008-4066 et de l'art. 2 du D. 2008-4069 à confirmer à l'image.
- Niveau d'inspecteur avant 2004-06 (0 au modèle) : l'absence d'indemnité est déduite du tableau « complété » par D. 2004-1327 ; probable.
- Niveaux des corps de la sûreté (grille 97-130) après intégration : non étudiés.
- Pages de D. 2000-2452 art. 1 (p. 2582 supposée, p. 2581 titre).

## Lacunes
- Valeurs d'avant le 1/7/1993 de l'indemnité judiciaire (D. 92-850 art. 3 d'origine, JORT 30 du 15/5/1992, p. 576) non relues.
- Aucune note de la DGI ni pièce externe pour la date d'effet du D. 2012-518 : la date repose sur la règle de la publication.
- Le D. 98-1425 est absent du catalogue `jort_cache.db` (présent dans le fascicule 59/1998 p. 1620) : lacune de collecte du catalogue.
