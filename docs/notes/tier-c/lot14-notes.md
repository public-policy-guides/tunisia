# Tier C — lot 14 (notes) — greffes (CC, judiciaire, TA) et règlements municipaux

Modèle lu : worktree `/tmp/oft-lot13` (master 0.201.37), lecture seule. Résultats : `/tmp/tierc/lot14-resultats.csv`
(403 lignes : une ligne par grade × date de la loi ; « valeur_modele » = valeur en vigueur dans le modèle à cette date,
échelon 1 — l'indemnité de procédure / de contrôle ne dépend pas de l'échelon). Degrés : établi (texte lu), probable, non trouvé.
Corpus : catalogue `jort_cache.db` + fascicules `PDFs-legislation-tunisie`. Les fascicules 2002-2004 ont une couche texte
**codée par un décalage de +29 sur chaque code de caractère** (« 75$'8&7,21 » = « TRADUCTION ») : décodables sans OCR
(`/tmp/tierc/lot14-dec.py`) ; les tableaux 2012 et 2014 ont été lus à l'image ; 93-2582 lu à l'image. Aucun OCR parallèle.
**Convention de page** (vérifiée sur images JORT 97/2012 p.3124, 58/2014 p.1995-1996) : « Page NNNN » est le **pied** de sa page ;
en extraction texte, le pied apparaît au milieu quand la 2e colonne suit — la page d'un passage = la page de la *colonne* où il est.

## 0. Constat d'ensemble (ce qui change par rapport au lot 11)
1. **Le modèle CC (master) a déjà les corrections du lot 11 jusqu'en 2001-07-01 et le décalage de niveau de 2004 à 2010** : ses
   valeurs « fin de période » (2004-01-01 : 560,5 ; 2007-01-01 : 665,5 ; 2010-01-01 : 833,5 pour l'AC) égalent exactement la loi
   **à la fin de chaque période triennale**. Restent **deux défauts** : (a) *lissage* : le modèle pose le cumul triennal
   (92 D, 105 D, 168 D) au 1er janvier de la dernière année, alors que la loi donne **trois tranches annuelles au 1er juillet**
   (+ une majoration « spécifique » du 1/1/2006) ; (b) **2012-2016 faux** (§1.4).
2. **Greffes judiciaires et TA : le modèle n'est PAS corrigé** : sous-évalués de 95 / 86 / 72 / 56 / 45 / 40 D (AC, A, GP, G, GA, H)
   à toutes les dates 2001-2016+ (écart constaté en CSV, p. ex. AC JUD 2010-07-01 : modèle 738,5 / loi 833,5). Les AG / AEC y
   sont justes en niveau (508,5 / 488,5 à 2001-07-01) mais pas en dates.
3. D. **94-194** (JORT n° 9 du 1/2/1994, p. 190 selon le catalogue ; le lot 11 disait p. 189) art. 3 nouveau, greffes judiciaires :
   taux mensuels à 1/7/1993, 1/7/1994, **1/7/1995** : AC 218,5/248,5/**283,5** ; A 166,5/194,5/**227,5** ; GP 149,5/173,5/**198,5** ;
   G 122/141/**161** ; GA 73,75/88,75/**105,75** ; huissier 67,75/80,75/**95,75**. **Identiques à D. 93-2582** (CC, lu à l'image,
   JORT n° 3 du 11/1/1994, p. 28, art. 3 nouveau) : lacune « taux 1995 GA et huissier CC » **close** : 105,75 / 95,75. (établi)
   → le modèle judiciaire part des taux de **1992** (D. 92-850 art. 3, non retranscrit ici) : d'où −95/−86/−72/−56/−45/−40.

## 1. Cour des comptes 2002-2025, décret par décret (indemnité de procédure ; D. 92-2125 art. 3 modifié)
Grades : AG = administrateur général, AEC = en chef, AC = conseiller, A = administrateur, GP, G, GA, H (huissier). Taux **mensuels, en dinars,
cumulables** (art. « exclusive de toute autre majoration de même nature »). Ordre des colonnes : AG / AEC / AC / A / GP / G / GA / H.

| Décret (JORT, page) | Objet | Effet | Montants |
|---|---|---|---|
| **2002-2824** du 29/10/2002 (n° 90, 5/11/2002, p. 2563, art. 1-2) | global 2002-04 ; 1re tranche | art.1 global : 92/92/92/82,5/72,5/58/48,5/43,5 ; **1/7/2002** | 28/28/28/25,5/22,5/18/14,5/13,5 |
| **2003-1757** du 18/8/2003 (n° 68, 26/8/2003, p. 2612-2613, art. 1 sur p. 2613) | 2e tranche | **1/7/2003** | 32/32/32/28/25/20/17/15 |
| **2004-1613** du 12/7/2004 (n° 58, 20/7/2004, p. 1877, art. 1) | 3e tranche | **1/7/2004** | 32/32/32/29/25/20/17/15 (somme 2002-04 = 92 ✓) |
| **2005-3164** du 12/12/2005 (n° 100, 16/12/2005, p. 3531-3532, art. 1-2 sur p. 3532) | global 2005-07 ; 1re tranche | global 92/92/92/82,5/72,5/58/48,5/43,5 ; **1/7/2005** | 30/30/30/27/24/19/16/14,5 |
| **2006-460** du 15/2/2006 (n° 15, 21/2/2006, p. 396-397, art. 1) | augmentation « spécifique » | **1/1/2006** | 13 pour les 8 grades |
| **2006-2103** du 31/7/2006 (n° 63, 8/8/2006, p. 2126, art. 1) | 2e tranche | **1/7/2006** | 31/31/31/27,5/24/19/16/14,5 |
| **2007-1792** du 17/7/2007 (n° 59, 24/7/2007, p. 2558-2559, art. 1) — *absent de la liste du lot 11, trouvé* | 3e tranche | **1/7/2007** | 31/31/31/28/24,5/20/16,5/14,5 (somme = 92… ✓) |
| **2008-4064** du 30/12/2008 (n° 3, 2009, p. 96-97, art. 1-2) | global 2008-10 ; 1re tranche | global 226/197/168/124/109/87/73/66 ; **1/7/2008** | 75/65/56/41/36/29/24/22 (art. 3 : l'avance du D. 2008-229 du 29/8/2008 est résorbée dans ces montants) |
| **2009-2144** du 14/7/2009 (n° 58, 21/7/2009, p. 1975-1976, art. 1 p. 1976) | 2e tranche | **1/7/2009** | 75/66/56/41/36/29/24/22 |
| **2010-1752** du 19/7/2010 (n° 59, 23/7/2010, p. 2005-2006 ; tableau p. 2006) | 3e tranche | **1/7/2010** | 76/66/56/42/37/29/25/22 (sommes = global ✓) |
| **2012-2961** du 29/11/2012 (n° 97, 7/12/2012, p. 3124-3125, art. 1 sur p. 3125 ; **image**) | augmentation 2012, deux tranches | **1/7/2012** puis **1/1/2013** | **35 + 35 pour les 8 grades** |
| **2014-2598** du 15/7/2014 (n° 58, 22/7/2014, p. 1995-1996, art. 1 sur p. 1996 ; **image**) | augmentation spécifique | tableau à 3 colonnes **1/1/2014, 1/1/2015, 1/1/2016** : 20/20/20/20/20/15/15/15 dans chacune | voir §1.5 |

### Écarts modèle ↔ loi (CC) — fichiers `greffes_cour_des_comptes/<grade>/indemnite_specifique_mensuelle.yaml`, tous échelons
- **1.1 Lissage 2002-2010** (établi). Supprimer les clés `2004-01-01`, `2007-01-01`, `2010-01-01` ; poser les 11 dates
  `2002-07-01, 2003-07-01, 2004-07-01, 2005-07-01, 2006-01-01, 2006-07-01, 2007-07-01, 2008-07-01, 2009-07-01, 2010-07-01` avec les
  **incréments cumulés** du tableau (valeur = précédente + incrément). Exemple AC : 468,5 (2001-07-01) → **496,5** → 528,5 → 560,5 → 590,5 →
  603,5 → 634,5 → 665,5 → 721,5 → 777,5 → **833,5** (égale la valeur finale du modèle). Série complète par grade : CSV.
  Ex. écart d'effet : à 2006-12-31 l’AC perçoit 634,5 (loi) / 560,5 (modèle), à 2009-12-31 777,5 / 665,5.
- **1.2 Cohérence du niveau** : à 2007-07-01, 2010-07-01 les valeurs du modèle sont exactes (aucun décalage de niveau 95/86/72/56/45/40 côté CC dans master).
- **1.3 AG et AEC** : les décrets CC 2002-2824 … 2010-1752 donnent les **incréments** (identiques à l'AC pour 2002-2007 ; 75/65 puis
  75/66 puis 76/66 pour 2008-2010), pas le niveau. Le niveau 508,5 / 488,5 (2001-07-01) reste **non prouvé pour la CC** (le texte de base AG/AEC CC reste introuvable)
  mais **correspond exactement au judiciaire** (D. 2000-2452 : AG 444,5 / AEC 424,5 au 26/7/1999 + tranches 32 + 32 de 2000-2001 = 508,5 / 488,5 **au 1/7/2001**, probable) :
  garder, mais **dater du 2001-07-01** (le modèle les pose au 2001-01-01, six mois trop tôt) et suivre ensuite les incréments ci-dessus.
- **1.4 2012-2013 : erreur de fond (établi)**. Le modèle ne pose que « +35 administrateur général » au 2012-11-29 (D. 2012-2961). La loi : **+35 pour les 8 grades
  au 2012-07-01 et +35 au 2013-01-01** (tableau lu à l'image, JORT 97/2012 p. 3125). Règle : supprimer la clé `2012-11-29` (AG) ;
  ajouter `2012-07-01` et `2013-01-01`, +35 chacune, **pour les 8 grades** ; **toutes les valeurs postérieures (2016-01-01, 2022-10-01, 2024-01-01, 2025-01-01)
  montent de +70 (AG : +35, car il a déjà +35)**.
- **1.5 2014-2016 : date fausse (établi), cumul non tranché**. Le modèle pose +20 (AG-GP) / +15 (G-GA-H) au 2016-01-01 (« flat »). Le tableau est sous
  l'intitulé « Montant mensuel de l'augmentation à compter du » 1/1/2014, 1/1/2015, 1/1/2016 (20 / 20 / 20 ; 15 / 15 / 15). **Lecture A** (montant total de l'augmentation, inchangé)
  → +20/+15 au **2014-01-01**, rien après. **Lecture B** (trois crans cumulés, comme D. 2022-797) → +20/+15 au 2014-01-01, 2015-01-01 et 2016-01-01 (total 60/45).
  Le texte (2 articles, pas de mot « tranche », contrairement à 2012-2961) plaide pour A ; la forme à trois colonnes identiques plaide pour B ; **non tranché au texte**.
  Règle mécanique minimale (vraie dans les deux lectures) : déplacer le +20/+15 du 2016-01-01 au **2014-01-01** ; B ajoute deux crans (lignes marquées « LECTURE B » du CSV). À trancher par une pièce
  externe (note CNRPS / fiches de paie 2015-2016 / version arabe) : **non trouvée**.
- **1.6 2019-2022** (hors liste, signalé) : D. 2019-1133 et 2020-767 visent la procédure CC/TA/judiciaire (vérifié aux visas du fascicule) ; les montants par catégorie
  (lot 11 §4 : 2019-07-01 / 2020-01-01 / 2020-08-01) **n'existent pas dans le modèle des greffes** (aucune clé entre 2016-01-01 et 2022-10-01). Lacune à traiter
  (nécessite la catégorie A1/A2/A3/B/C-D de chaque grade ; pages de ces décrets à ±1, cf. lot 11).

## 2. Greffes judiciaires et greffe du tribunal administratif
**Judiciaire** (`greffes_juridictions_ordre_judiciaire/<grade>/…`). Décrets lus : 94-194 (§0), 2002-3023 art.1-2 (JORT 98, p. 2808-2809 : global 92/92/92/82,5/72,5/58/48,5/43,5 ; 1/7/2002 : 28…13,5),
2003-1868 (n° 71, p. 2701, 1/7/2003 : 32/32/32/28/25/…, tableau partiellement lu), 2004-1939 (n° 68, p. 2398-2399 : 32/32/32/29/25/20/17/15 au 1/7/2004), 2005-3169 (n° 100, p. 3536),
2006-463 (n° 15, p. 397 : +13 au 1/1/2006), 2006-2109 (n° 63, p. 2128), 2007-1193 (n° 40, p. 1649), 2008-4085 (n° 3/2009, p. 117-118), 2009-2160 (n° 58, p. 1981-1982), 2010-1312 (n° 45, p. 1571-1572),
2012-2964 (n° 97, p. 3126 : 35+35, 8 grades), 2014-1715 (n° 41 du 23/5/2014, p. 1281, **lu à l'image** : 20/15 aux 1/1/2014-2015-2016).
**Tous les montants sont identiques à ceux de la CC** (mêmes grades, mêmes tranches, mêmes dates). Donc :
- **Règle** : appliquer au judiciaire **la même série que la CC** (CSV, lignes `greffes_juridictions…`), en corrigeant en plus le **niveau** : AC, A, GP, G, GA, H **+95/+86/+72/+56/+45/+40 D à toutes les dates**
  (modèle 2001-01-01 : 373,5 ; loi 468,5 à 2001-07-01). (Établi pour 1995 (94-194) et pour tout ≥ 2002 ; **probable** pour 1996-2001 : les décrets judiciaires 96-1912, 99-2311, 2000-1452, 2001-1149 n'ont pas été relus, mais leurs
  sommes globales et celles de la CC coïncident par le D. 2000-2452 (444,5/424,5 ; cf. lot 11) et l'équivalence de la base 1995.)
- **Dates 1999-2001 du modèle** : `1999-07-26` (AG 444,5, AEC 424,5) ✓ correct ; `1999-08-06` pour AC… = 278,5 etc. est la **base 1992 + 90** : loi probable **404,5 / 335,5 / 293,5 / 236 / 166,75 / 150,75** (comme CC au 2000-03-14 en ajoutant la tranche 1/7/1999) ; puis tranches 2000-07-01 et **2001-07-01** (non 2001-01-01).
- AG / AEC : 508,5 / 488,5 au **2001-07-01** (probable, §1.3) ; puis incréments ; correct pour 2012 (modèle n'a +35 que pour AG : même erreur qu'en CC, §1.4).
**TA** (`greffe_tribunal_administratif/<grade>/…`). Décrets lus : 96-1908 (n° 85, p. 2098-2099 : +30/26/23/18/15/13 au 1/7/1996), 97-887 (n° 42, p. 941 : mêmes montants au 1/7/1997),
98-1522 (n° 62, p. 1679 : 30/28/24/19/15/14 au 1/7/1998 ; global 96-98 = 90/80/70/55/45/40 ✓), 99-2356 (n° 89, p. 2194 : global 1999-2001 95/85/75/60/50/45 ; 1re tranche 1/7/1999 : 31/28/…),
2000-1442 (n° 54, p. 1631-1632 : 32/28/25/20/17/15 au 1/7/2000), 2001-768 (n° 28 du 6/4/2001, p. 753 : 32/29/25/20/17/15 au **1/7/2001**), 2002-2825 (n° 90, p. 2564 : global 2002-04 ; 28/25,5/22,5/18/14,5/13,5 au 1/7/2002),
2003-1261 **(l'extraction a donné un autre décret du même numéro — non lu)**, 2004-1612 (n° 58, p. 1877 : 32/29/25/20/17/15 au 1/7/2004), 2005-3163 (n° 100, p. 3531 ; 1re tranche 30/27/24/19/16/14,5),
2007-2403 (n° 81, p. 3397-3398 : 31/31/31/28/24,5/20/16,5/14,5), 2008-4062 (n° 3/2009, p. 95 : global 226/197/168/124/109/87/73/66, 1re tranche 75/65/56/41/36/29/24/22),
2009-2205, 2010-1750 (n° 59, p. 2004 : 76/66/56/42/37/29/25/22), 2012-2960 (n° 97, p. 3124 + image p. 3124 : 35+35 pour 8 grades), 2014-2597 (n° 58, p. 1994-1995, **image** : 20/15 aux 1/1/2014-15-16).
Mêmes incréments que CC et judiciaire. **Particularités** : (i) le modèle TA commence au **2004-10-22** (statut D. 2004-2376) et copie le judiciaire (même sous-évaluation −95…−40) ; l'indemnité existe dès **1993** (D. 93-151 du 25/1/1993, D. 93-2306 : textes **non lus, introuvables par ma lecture automatique**) : avant 2004-10-22 le modèle n'a rien (à reconstituer à partir du D. 93-148/93-151 et des tranches 1996-2004 ci-dessus). (ii) **AG et AEC du TA** : ces grades n'apparaissent dans la procédure TA qu'avec 2008-4062 (8 grades) ; leur niveau de base 2004-2008 : **non trouvé** (le modèle 600,5 / 580,5 au 2004-10-22 n'a pas de support lu).
**Base TA 1995 non lue** : par analogie avec CC et judiciaire (même structure, mêmes montants 1996-2014), la loi probable est la même série ; marquer « probable ».

## 3. Règlements municipaux (contrôleurs) après 2001 — `controleurs_reglements_municipaux/<grade>/…`
Décrets (indemnité « de contrôle des règlements municipaux », D. 92-1730) — ordre : inspecteur / attaché / contrôleur / surveillant (le modèle suit les 3 grades à partir de 2001-07-01, déjà corrigé au lot 11) :
- 2002-2837 (n° 90, 5/11/2002, p. 2574, art. 1-2) : global 2002-04 = —/72,5/58/48,5 ; **1/7/2002** : —/22,5/18/14,5.
- 2003-1219 du 2/6/2003 (n° 46, p. 1838, art. 1) : **1/7/2003** : —/25/20/17.
- **2004-1327** du 7/6/2004 (n° 48, p. 1560-1561, art. 1) : complète le tableau de l'art. 2 du D. 92-1730 : **inspecteur 451,000 D** (taux absolu, **pas de date d'effet dans l'article**).
- 2004-1934 du 11/8/2004 (n° 68, p. 2396-2397, art. 1) : **1/7/2004** : 29/25/20/17 (l'inspecteur reçoit une tranche : 451 + 29 = 480 probable ; le modèle ne l'a pas).
- 2005-3165 (n° 100, p. 3532-3533, art. 1-2) : global 2005-07 = 82,5/72,5/58/48,5 ; **1/7/2005** : 27/24/19/16.
- 2006-2104 (n° 63, 8/8/2006, p. 2126, art. 1) : **1/7/2006** : 27,5/24/19/16.
- 2007-1942 (n° 62, p. 2684) : 3e tranche **1/7/2007** — tableau non lu ; valeur déduite 28/24,5/20/16,5 (probable).
- 2008-4066 (n° 3/2009, p. 98-99) : global 2008-10 = 124/109/87/73 ; 1re tranche **1/7/2008** non lue (déduite 41/36/29/24, probable) ; 2009-2276 (n° 63, p. 2175, art. 1) : **1/7/2009** : 41/36/29/24 ; 2010-1824 (n° 62, 3/8/2010, p. 2086-2087, art. 1) : **1/7/2010** : 42/37/29/25.
- **2011-1262** du 5/9/2011 (n° 68, 9/9/2011, p. 1762, art. 2-3) : indemnité des charges spéciales, **76 D bruts pour tout le corps, en vigueur au 1/2/2011** → modèle (2011-02-01, +76) **correct**.
**Écarts** (établi sauf mention) : même lissage qu'en CC. Le modèle pose 2004-06-07 (date de 2004-1327 !), 2007-01-01, 2010-01-01 le cumul triennal. À remplacer par les dates `2002-07-01, 2003-07-01, 2004-07-01, 2005-07-01, 2006-07-01, 2007-07-01 (probable), 2008-07-01 (probable), 2009-07-01, 2010-07-01` avec les incréments ci-dessus.
Valeurs attaché : 343,5 → 366 → 391 → 416 (= modèle 2004) → 440 → 464 → 488,5 (= modèle 2007) → 524,5 → 560,5 → 597,5 (= modèle 2010) → 673,5 (2011-02-01). Contrôleur : 271 → 289 → 309 → 329 → 348 → 367 → 387 → 416 → 445 → 474 → 550. Surveillant : 220,75 → 235,25 → 252,25 → 269,25 → 285,25 → 301,25 → 317,75 → 341,75 → 365,75 → 390,75 → 466,75.
**Inspecteur** : 451 est un taux absolu, date d'effet non établie (D. 2004-1327 sans date : entrée en vigueur par défaut le lendemain de la publication, JORT n° 48 du 15/6/2004 à vérifier), puis +29 (2004-07-01) +27 +27,5 +28 (= 82,5 global) +41 +41 +42 : 451 → 480 → 507 → 534,5 → 562,5 → 603,5 → 644,5 → 686,5 → 762,5 (2011). Le modèle (451 ; 533,5 ; 657,5 ; 733,5) omet les 29 D de 2004-07-01 : **écart −29 D** à partir de 2004-07-01 (probable ; si 451 intégrait déjà la tranche, la valeur serait 451 + 0 : indécidable sans le texte du D. 92-1730 art. 2 modifié).

## Reports
1. Trancher la **lecture A/B de 2014-2598 / 2014-1715 / 2014-2597** (cumul des trois colonnes 2014-2016).
2. Greffes 2019-1133, 2020-767 (dates, catégories) à poser dans le modèle ; lire 2022-797 art. 2 par grade (lot 11).
3. Lire les décrets non relus : judiciaire 96-1912, 97-900, 99-2311, 2000-1452, 2000-2452 (art. AG/AEC), 2001-1149 ; TA 93-151, 93-2306, 2003-1261 (vrai TA : JORT 48 du 2003, p. 1977), 2006-2181, 2009-2205, 2006-459 ; municipal 2007-1942, 2008-4066 art. 2, et D. 92-1730 art. 2 (taux de base), pour passer les « probable » en « établi ». Vérifier le jour de parution du JORT n° 48/2004 (entrée en vigueur de 2004-1327).
4. Version arabe des fascicules 2002-2004 (ce sont des « traductions françaises pour information » ; le texte faisant foi est l'arabe).
5. Pages : 94-194 p. 190 (catalogue) / 189 (lot 11) à départager sur image.

## Lacunes
- Texte du taux de base AG/AEC de la CC (2000-2002) : toujours introuvable ; niveau AG/AEC TA 2004-2008 : non trouvé.
- Base TA 1993-1995 (D. 93-151, 93-2306) non lue.
- Pièce externe pour la lecture A/B 2014.

## Règle de correction (pour le modeliste) — mécanique
Pour chaque grade des trois corps de greffes, remplacer la série `indemnite_specifique_mensuelle` (tous échelons de ce grade, mêmes valeurs) par la colonne `valeur_loi` du CSV (clés de date = colonne `date`) ; supprimer les anciennes dates non listées (2004-01-01, 2007-01-01, 2010-01-01, 2012-11-29, 2016-01-01 sauf si lecture B) ; ajouter +70 (AG : +35) aux valeurs 2022-10-01, 2024-01-01, 2025-01-01 (ces valeurs ne sont pas dans le CSV). Pour le corps municipal : idem avec les lignes `controleurs_reglements_municipaux`. Les références `reference:` de chaque date : décret + JORT n° + page + article de la colonne `decret` / `jort_n_page_article`.
