# Lot 22 — service social (D. 2013-304), primaire (traitement de base, catégories, « maître »), jeunesse et sports (D. gouv. 2019-956/957/958) (Tier C)

Lecture seule du modèle `/tmp/oft-lot22` (0.201.46). Corpus : catalogue `jort-catalogue.sqlite`, PDF JORT, `pdftotext -layout`. Livrable chiffré : `lot22-resultats.csv` (**281 lignes**, colonnes du lot 21). Pagination : la ligne d'en-tête ou de pied termine sa page ; vérifiée page PDF par page pour JORT 7/2013 (p. 379 = PDF 27), 42/2014 (p. 1347 = PDF 43), 51/2015 (arabe, art. 1 p. 1625, tableau p. 1626), 20/2019 (p. 757-758).

## Point 1 — `service_social_administrations_publiques` et D. 2013-304

**Correspondance (art. 32, JORT 7/2013, p. 379, tableau) :** administrateur général → travailleur social général ; administrateur en chef → travailleur social en chef ; administrateur conseiller → travailleur social conseiller ; administrateur → travailleur social **principal** ; assistant social principal → travailleur social ; assistant social → travailleur social **adjoint** ; animatrice sociale : case vide (pas de correspondance). Les travailleurs reclassés gardent leur rémunération acquise (art. 32 al. final). Art. 33 : animatrices intégrables en travailleur social adjoint dans les 3 ans ; **art. 34** : celles en activité restent soumises à D. 99-2359 jusqu'à extinction du grade ; **art. 35** : D. 99-2359 abrogé sauf pour elles (p. 380).
**Date d'effet** : « dès l'entrée en vigueur » (art. 32) ; aucune clause d'effet : publication, **2013-01-22** (probable). Le modèle a déjà les 6 grades de `travailleurs_sociaux` à cette date, avec les mêmes valeurs qu'au 2013-01-01 de l'ancien dossier (vérifié sur les 6 grades).

**Décision :** pour les 6 grades (ISM et traitement de base) : arrêter les séries à 2013-01-22 (`value: null`) et **supprimer toutes les valeurs ISM de 2016-01-01 à 2025-01-01** (11 dates × 6 grades, dont les crans de 2016-1 posés au lot 20 et les relèvements) : 78 lignes au CSV. Garder `animatrice_sociale`.

**Animatrice sociale — trouvaille majeure :** **D. 2014-1780 du 19/5/2014** (JORT 42 du 27/5/2014, **p. 1347**, art. 1 ; titre p. 1346) fixe **à compter du 1/4/2014** les montants de l'indemnité de service social « allouée au corps des travailleurs sociaux du MAS » **y compris les « animatrices sociales »** : général 707 ; en chef 666 ; conseiller 626 ; principal 546,5 ; travailleur social 499,5 ; adjoint 437 ; **animatrices 406,5** (montants uniformes par grade, comme au modèle). Le texte rattache donc les animatrices à la population de l'indemnité malgré l'art. 34 de D. 2013-304. Conséquences :
- 2016-1 (liste art. 1 : « travailleurs sociaux du MAS ») et 2018-529 (« سلك الأخصائيين الاجتماعيين ») utilisent la même formule que 2014-1780 : **applicables aux animatrices, probable** (deux lectures : stricte — pas de « travailleurs sociaux » — ou par la population de l'indemnité ; je retiens la seconde, parce que le seul texte qui énumère les bénéficiaires les inclut). D. 2018-529 touche donc l'animatrice sociale : +75 (1/1/2018), +75 (1/1/2019).
- **Le modèle n'a pas D. 2014-1780** : sa base 2013 (276,5 pour l'animatrice ; 302 pour l'adjoint…) est celle de D. 2012-2967 (+35 au 1/7/2012 et +35 au 1/1/2013, JORT 97/2012, tableau p. 3133 (page à reconfirmer)). L'écart au 1/4/2014 est de 130 (animatrices), 135, 144, 150, 188, 199, 211 D selon le grade.
- **D. gouv. 2015-462 du 24/6/2015** (JORT 51 du 26/6/2015, art. 1 p. 1625, tableau p. 1626, arabe) : **+50 D « à compter du 1er janvier 2015 »** (date explicite ; le backlog écrit « aucune date d'effet énoncée » : à corriger) sur les indemnités d'un tableau d'une soixantaine de lignes, dont la **« منحة الخدمة الاجتماعية »** et la **« منحة التكاليف البيداغوجية »**. Non-cumul (art. 2) limité à deux indemnités sans rapport. Absente du modèle (seuls les dossiers santé portent une valeur au 2015-01-01, d'après D. 2014-1798).
- Série corrigée de l'animatrice (15 lignes CSV) : 406,5 (2014-04-01) ; 456,5 (2015-01-01) ; 506,5 ; 541,5 ; 591,5 ; 626,5 (2016-2017) ; 701,5 (2018-01-01) ; 736,5 (2018-04-01) ; 811,5 (2019-01-01) ; 881,5 ; 946,5 ; 1 016,5 ; 1 081,5 ; 1 146,5 ; 1 211,5 (2025-01-01). Règle : valeur du modèle + 180 (130 + 50) avant 2018, +330 ensuite (avec 2018-529). Traitement de base inchangé.
- **Même correctif pour `travailleurs_sociaux`** (78 + 12 lignes) : ajouter 2014-04-01 (valeur de 2014-1780) et 2015-01-01 (+50), puis relever les valeurs de 2016 à 2025 de k = valeur 2014 + 50 − base 2013 (261 général ; 249 en chef ; 238 conseiller ; 200 principal ; 194 travailleur social ; 185 adjoint). Les crans de 2016-1 s'ajoutent « à la valeur de base du 31/12/2015 » : celle-ci est 2014-1780 + 2015-462. Exemple, adjoint : 437 ; 487 ; 537 ; 582 ; 632 ; 677 ; 752 ; 797 ; 872 ; 947 ; 1 027 ; 1 097 ; 1 167 ; 1 237 ; 1 307. Degré : montants établis ; cumul 2014-1780 + 2015-462 : probable.

## Point 2 — traitement de base des 4 grades du primaire

Le modèle n'a, dans ces 4 dossiers, que l'ISM (pas de `traitement_de_base`). Grille utilisée par le modèle pour les autres grades : **niveau de la grille de D. 97-1832 modifié par D. 2007-268** (colonnes A1/A2/A3/B, 25 niveaux), valeur **constante** (une seule date, 2013-06-07, date de D. 2013-2226) ; échelon n = niveau de la concordance. Ici : A2 = valeurs de `professeur_des_ecoles_primaires` (niveau 1 = 521,25 … 25 = 737,25) ; A1 = valeurs de `professeur_principal_des_ecoles_primaires` (611 … 887).
- **Professeur hors classe émérite** (A2, 18 éch.) : échelons 1-18 = niveaux **8-25** (D. gouv. 2015-521 art. 1, JORT 51/2015, p. 1343) : 584,25 … 737,25. **Professeur hors classe** (A2, 20 éch.) : niveaux **6-25** : 566,25 … 737,25. Date : publication **2015-06-26** (aucune clause d'effet : probable).
- **Professeur émérite classe exceptionnelle** (A1, 20 éch.) : niveaux **6-25** (D. gouv. 2019-214 art. 1, JORT 20/2019, p. 757, arabe) : 668,5 … 887. **Professeur hors classe émérite classe exceptionnelle** (A2, 18 éch.) : niveaux **8-25** (p. 758) : 584,25 … 737,25. Date : **2019-03-08** (publication, probable).
- 76 lignes au CSV (échelon par échelon). Établi pour les niveaux ; probable pour les dates. Seule inférence : les valeurs de la grille sont supposées inchangées depuis 2007 (comme pour les autres grades du modèle).

## Point 3 — catégories A1 / A2 et sort du « maître »

**Statut : A1 pour les trois grades**, textes concordants : D. 2013-2225 art. 2 (JORT 46/2013, **p. 1767**) : professeur émérite, professeur principal hors classe, professeur principal = **A1** ; D. 2013-2226 art. 1 (p. 1777-1778) : « A1 » (échelons 1-20 niveaux 6-25 ; PP 1-25) ; D. gouv. 2015-520 art. 2 nouveau (p. 1338-1339) : A1 ; D. gouv. 2019-213 art. 2 nouveau (p. 753, arabe) : أستاذ مميز, أستاذ أول فوق الرتبة, أستاذ أول = **أ1**. (Le professeur des écoles reste A2.)
**Fichiers à corriger :** seulement le texte `documentation` des `index.yaml` des 3 dossiers (« Grille de catégorie A2 » → A1). **Contrairement à ce que dit la consigne, les `traitement_de_base` ne sont pas en A2** : leurs valeurs (668,5 / 611 …) et leurs notes (« colonne A1 ») sont déjà A1 ; rien à changer (3 lignes CSV).
**Sort du « maître » (B) :** D. gouv. 2019-213 ne le « met » pas en extinction : il le **retire de la liste** (art. 1 nouveau : 13 grades, plus ni « maître » ni « maître de l'éducation manuelle et technique »). Le vidage vient de **D. gouv. 2015-520 art. 4** (JORT 51/2015, p. 1341) : art. 41 bis (maîtres sans licence → maître d'application, « septembre 2015 »), 41 ter (titulaires d'une licence → maître principal en septembre 2014 puis professeur des écoles primaires en septembre 2015), 41 quater (bac+3, licence appliquée hors LMD, DUT → professeur des écoles à partir de janvier 2015 après formation). Décision : **arrêter ISM et traitement de base du « maître » à 2015-09-01** et **supprimer ses 11 valeurs ISM de 2016 à 2025** (13 lignes CSV) : établi (intégration) ; jour exact : probable. **« Maître de l'éducation manuelle et technique » : indécidable** (les art. 41 bis-quater ne visent que « les maîtres ») : ne rien changer, reporter.
Vérifié aussi : le maître principal reste A3 dans la liste de 2019 (« معلم أول »), comme le modèle.

## Point 4 — jeunesse et sports (D. gouv. 2019-956, 957, 958)

Lus : 956 (statut ; art. 1-2 nouveaux : 3 sous-corps, catégories A1/A2/A3, p. 3560-3561) et 957 (concordance, tableau remplacé, p. 3568-3572) : **aucun montant d'indemnité**, aucune clause sur les augmentations de 2016-2018. D. 2019-958 art. 2 (p. 3574-3575) ne fixe que les montants « à compter du 1/3/2019 ». **Les crans 2016-2018 restent indécidables** (confirmé). Observation numérique nouvelle (documentaire) : les totaux de 2019-958 valent exactement **D. 2016-153 + 260 (A1/A2) ou + 240 (A3)** (927 + 260 = 1 187 ; 783 + 260 = 1 043), c'est-à-dire que les grades « classe exceptionnelle » reçoivent le même supplément que les autres avant la correction rétroactive de 2018-842. Un ajustement « 50 (D. 2015-462) + 60 + 60 (art. 2 de 2016-1) + 90 (2019-209) = 260 ; 50 + 55 + 55 + 80 = 240 » existe, mais il n'est pas unique (6 crans, 64 sous-ensembles) et ne donne pas les dates : **non retenu**. Alerte pour les lots 20-21 : si ce schéma était le vrai, les corps du primaire (MEN) auraient aussi 100 D (A1/A2) de moins que le cumul des 5 crans ; les grades MEN ont l'indemnité de D. 2014-3774 en plus, donc la comparaison directe est impossible : à instruire (report).

## Table de décisions

| Point | Décision | Degré |
|---|---|---|
| 1 | Arrêter les séries des 6 grades à 2013-01-22 ; supprimer 66 valeurs ISM 2016-2025 ; garder l'animatrice | établi / probable (date) |
| 1 | D. 2014-1780 (1/4/2014) et D. gouv. 2015-462 (+50 au 1/1/2015) manquent : corriger animatrice et 6 grades de `travailleurs_sociaux` | établi (montants, dates) ; cumul probable |
| 1 | 2016-1 et 2018-529 applicables aux animatrices | probable |
| 2 | 76 valeurs de traitement de base (niveaux 8-25 / 6-25, grilles A2 et A1) | établi (niveaux) ; probable (dates) |
| 3 | A1 pour PE, PPHC, PP ; corriger les 3 `index.yaml` seulement ; « maître » intégré en 2015-09 | établi ; jour : probable |
| 4 | Crans 2016-2018 : indécidable (confirmé) | indécidable |

## Reports

- **D. gouv. 2015-462 : application à ses ~60 indemnités** (en particulier sujétions pédagogiques : primaire MEN, EPS, JS, lycées ; service social) : à vérifier corps par corps ; portée transversale, probablement absente du modèle. Corriger le backlog hérité (« aucune date d'effet » : la date est explicite, 1/1/2015).
- Base 2011 (D. 2011-2097) et tranche du 1/7/2012 de D. 2012-2967 absentes du modèle pour le service social (valeurs intermédiaires 2011-2013) ; D. 2010-2743 non relu.
- Maître de l'éducation manuelle et technique ; sort exact des maîtres restants après septembre 2015.
- Relire D. 2019-209 (A3 +80 ?) : l'écart de 5 D de l'ajustement JS pour A3 le suggère.
- Lien pist.tn de 2018-529, 2015-462 (arabe) et 2019-213/214 ; calage de la page de 2015-462 (art. 1 p. 1625, tableau p. 1626-1627) sur l'imprimé.

## Lacunes

- Textes arabes seuls : D. gouv. 2015-462, 2018-529, 2019-213, 2019-214 (tableaux extraits par `pdftotext` ; la correspondance des niveaux de 2019-214 est lue ligne à ligne sur la mise en page).
- Aucun texte sur les crans de la jeunesse et des sports en 2016-2018 (circulaire du ministère, fiches de paie).
- Requêtes : catalogue (`titre like` « service social », « الخدمة الاجتماعية », `numero` 2014-1780, 2015-462, 91-1128, 2018-529) ; fascicules JORT 7/2013 (fr), 42/2014 (fr, ar), 51/2015 (fr, ar), 2/2016, 50/2018 (ar), 20/2019 (ar), 88/2019 (fr), 97/2012 (fr), 46/2013 (fr). `jort_cache.db` non interrogée.
