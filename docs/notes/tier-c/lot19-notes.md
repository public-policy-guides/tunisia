# Lot 19 — contrôle économique, EPS / jeunesse et sports, inspection du travail et de conciliation (juriste)

Modèle lu : `/tmp/oft-lot19` (0.201.43), lecture seule. Détail : `lot19-resultats.csv` (205 lignes : chemin `…echelon_*` (échelons identiques), date, valeur_modele, valeur_loi, source, degre, regle_modeliste).
Corpus : `PDFs-legislation-tunisie` (catalogue `jort_cache.db`, fascicules PDF avec couche texte, `data/iort/textes/md` pour les versions arabes). Aucun OCR nécessaire.
**Convention de page (vérifiée page par page avec `pdftotext -f i -l i`)** : dans les fascicules lus (2010, 2011, 2012, 2013, 2014, 2016, 2019, 2020, 2022) la ligne « Page N » **termine** sa page (elle vient en dernier dans le texte extrait). Exemple : le tableau de D. 2013-3114 art. 3 est sur la page PDF 14, qui porte « Page 2294 » ; la page « 2293 » ne porte que le titre et les visas. Degrés : **établi** (texte lu), **probable**, **non trouvé**.

## Trouvaille transversale (hors des trois questions, à traiter avant tout)

**D. gouv. 2016-1 du 5/1/2016** (JORT 2 du 5/1/2016, liste p. 33, tableaux art. 2-3 p. 34) : augmentation générale **et** spécifique intégrée à une liste d'indemnités spécifiques (art. 1), par catégorie, aux 1/1/2016, 1/7/2016, 1/1/2017, 1/4/2017, 1/4/2018. Barème (D/mois, **A1 et A2 / A3 / B**) : 1/1/2016 : 60 / 55 / 50 ; 1/7/2016 : 50 / 45 / 45 ; 1/1/2017 : 60 / 55 / 50 ; 1/4/2017 : 50 / 45 / 45 ; 1/4/2018 : 50 / 45 / 45 (C/D : 50 / 35 / 50 / 35 / 35). Cumul : +270 (A1, A2), +245 (A3), +235 (B). **Aucune date 2016-01-01, 2016-07-01, 2017-01-01, 2017-04-01, 2018-04-01 n'existe dans les ISM du modèle** (recherche dans tous les `indemnite_specifique_mensuelle.yaml`). Le décret n'est cité nulle part dans le modèle. Les listes de 2016-1, 209, 1133, 767, 797 contiennent chacune : « indemnité de recherches économiques », « indemnité d'inspection et de conciliation », « indemnité de sujétions pédagogiques allouée aux corps bénéficiaires ». Art. 4 : non cumul avec D. 2015-1162 (enseignants des collèges, sans rapport avec ces corps). **Degré : établi (texte lu) ; cumul avec les crans de 2019 : probable** (même logique que le lot 13).

## Q1 — contrôle économique : D. 2013-3114

- **Nom de l'indemnité** : en français D. 2013-3114 (art. 2-3) dit « indemnité des **enquêtes** économiques » ; la version arabe (art. 2, 3) dit « **منحة الأبحاث الاقتصادية** » ; les décrets généraux (2016-1, 1133, 767, 797 en français ; 209, 1133, 767, 797 en arabe) disent « indemnité de **recherches** économiques » avec le même mot arabe. **Même indemnité** (établi) : le terme officiel à retenir est « recherches économiques » (traduction française de 2013-3114 divergente). C'est elle qui ouvre droit aux crans généraux.
- **Montants de base** : D. 2013-3114 du 22/7/2013, art. 3, JORT 61 du 30/7/2013, **p. 2294** (titre p. 2293) : IG 699,5 ; IEC 619 ; IC 540 ; inspecteur 431,5 ; attaché 384,5 ; agent 322. **Identiques au modèle** (établi). Pas de clause d'effet (art. 5 = exécution ; D. 2013-3112 art. 41 abroge les dispositions contraires) : date = publication 2013-07-30, **probable** (le modèle a déjà cette date).
- **Catégories** (D. 2013-3112 art. 15, JORT 61 p. 2290-2291 : à confirmer à la page) : IG, IEC, IC = A1 ; inspecteur = A2 ; attaché = A3 ; agent = B. Les crans de 2022-797 du modèle (100 / 90 / 73-73-74 / 70) y sont **conformes** (établi).
- **Manque** (136 paramètres = 6 grades × 16-25 échelons × valeurs) : les 5 crans de 2016-1, et les 3 crans généraux 209 (1/3/2019 : 90/90/80/75), 1133 (versé au 1/1/2020 : 90/90/90/80), 767 (1/8/2020 : 90/90/75/70). Les décrets 209/1133/767/797 sont **applicables** : l'indemnité figure à leur art. 1 (établi pour 1133 p. 4283, 767 p. 2079, 797 p. 2965, 2016-1 p. 33 ; 209 lu dans la version arabe, JORT 20/2019 p. 732-733 d'après lot13, non revérifié par page).
- **Valeurs de la loi** (cumul probable), 2013 → 2025 : IG 699,5 → 759,5 (2016-01) → 809,5 → 869,5 → 919,5 → 969,5 (2018-04) → 1 059,5 (2019-03) → 1 149,5 (2020-01) → 1 239,5 (2020-08) → 1 339,5 (2022-10) → 1 439,5 → 1 539,5 (modèle 2025 : 999,5). Autres grades : voir le CSV. Cumul 2016-2025 (2016-1 + 209 + 1133 + 767 + 797) : A1 +840, A2 +810, A3 +710 (245+80+90+75+220), B +670 (235+75+80+70+210).
- Traitement de base : non touché (grille de D. 2007-268, mêmes valeurs que l'inspection du travail ; pas de lecture nouvelle).

## Q2 — EPS et jeunesse et sports (114 paramètres)

Les 114 = 5 grades : professeur EPS (25 échelons), professeur principal EPS (25), professeur hors classe JS (20), professeur principal hors classe JS (20), professeur principal JS (24).
- **D. 2014-2438** du 3/7/2014 (JORT 55 du 11/7/2014, p. 1825-1828 ; tableau art. 3 p. 1826-1827) : indemnité de sujétions pédagogiques : professeur secondaire EPS 573 ; hors classe 623 ; principal 642 ; principal hors classe 717 ; principal émérite 807 ; émérite 693 ; mêmes montants pour la jeunesse et l'enfance. **Aucune clause d'effet** dans 2014-2438 ni dans le statut D. 2014-1808 (JORT 42 du 27/5/2014) : date = publication **2014-07-11** (probable). Catégories (D. 2014-1808, JORT 42 p. 1371) : principal / principal hors classe / principal émérite = A1 ; professeur, hors classe, émérite = A2 ; maîtres d'application, éducateur = A3 (établi).
- **D. gouv. 2016-153** du 25/1/2016 (JORT 8 du 26/1/2016, p. 321-323) : remplace le tableau ; **mêmes montants** pour ces cinq grades, ajoute « classe exceptionnelle » (927 ; 783). La date 2016-01-26 du modèle est donc **la bonne pour les grades « classe exceptionnelle » seulement** ; pour les 5 grades, la valeur 573/642/623/717 date de 2014-07-11. **Écart** : modèle 756/886/806/961 (2010-05-01) jusqu'au 2016-01-25 ; loi 573… dès 2014-07-11.
- **Baisse non expliquée** 2010 → 2014 (756 → 573) : D. 2012-2986/2987 (JORT 97 du 7/12/2012, p. 3152-3153) donnent +35 au 1/5/2012 et +35 au 1/1/2013 (secondaire et primaire, même montant pour tous les grades, établi) mais le modèle n'a pas ces tranches ; la baisse n'est pas expliquée par un texte lu (décret 2014-2438 abroge « toute disposition contraire », art. 9). **Indécidable** ; les 2012 et 2013 sont à poser selon le même modèle (0 → +35 → +35) si on veut une série continue 2010-2014.
- **Crans généraux** : le modèle a 209 (au 2019-03-01, +90 : établi pour A1/A2) puis s'arrête. Applicables à ces grades (liste « sujétions pédagogiques » dans les cinq décrets) : 1133 (+90 au 1/1/2020), 767 (+90 au 1/8/2020), 797 (+100 pour A1, +90 pour A2 aux 1/10/2022, 1/1/2024, 1/1/2025), plus 2016-1 (+270). **Valeur loi 2025 : A2 professeur : 573+270+90+90+90+270 = 1 383 ; A1 principal : 642+270+270+300 = 1 482 ; calcul détaillé au CSV.**
- Attention au corps voisin `personnels_enseignants_jeunesse_sports` : ses ISM démarrent au 2019-11-01 (« Décret 2019-209 ») : la date de 209 est **2019-03-01** (JORT 20 du 8/3/2019) ; la valeur 2014-2438 y manque aussi.

## Q3 — inspection du travail et de conciliation après le 1/7/2010

- **Nom** : « indemnité de l'inspection et de conciliation » (D. 2010-2770 art. 1) ; arabe « منحة التفقد والمصالحة ».
- **Base** : D. 2010-2770 du 25/10/2010, art. 2, JORT 87 du 29/10/2010, **p. 2989** : « à compter du 1er juillet 2010 » : IG 502 ; IEC 463 ; IC 424 ; inspecteur 357 (établi).
- **Chaîne propre** (établi, tous lus) : D. 2011-3314 du 27/10/2011, JORT 85 du 8/11/2011, p. 2464-2465 : majoration au 1/7/2011 : 91/79/68/50 ; D. 2012-2968 du 29/11/2012, JORT 97 du 7/12/2012, p. 3134 : +35 au 1/7/2012 puis +35 au 1/1/2013 (les 4 grades) ; D. 2014-1779 du 19/5/2014, JORT 42 du 27/5/2014, p. 1345-1346 : +120/120/120/100 au 1/4/2014. Pas de décret de 2013 ni 2015-2016 trouvé (catalogue interrogé, requêtes ci-dessous). Chaque texte dit « majoration ... exclusive de toute autre majoration similaire couvrant les mêmes charges » : lecture cumulative **probable** (lot 14 : même lecture).
- **Modèle** : seulement 0,0 au 2010-10-29 pour les quatre grades (la valeur positive du lot 13 n'y est plus). **Écart total** : toute la série 2010-2025 manque. Chaîne complète en CSV ; exemple IG : 502 → 593 → 628 → 663 → 783 (2014-04) → 843 → 893 → 953 → 1 003 → 1 053 → 1 143 → 1 233 → 1 323 → 1 423 → 1 523 → 1 623 (2025-01) ; inspecteur (A2) : 357 → 407 → 442 → 477 → 577 → … → 1 387.
- **Correspondance des grades** (D. 2010-2768 art. 20, p. 2985 ; D. 2010-2769 art. 1, p. 2986-2987 ; classement art. 2 du statut, p. 2983) : IG (A1, 16 échelons, niveaux 10-25), IEC (A1, 20, niveaux 6-25), IC (A1, 25, niveaux 1-25), inspecteur (A2, 25, niveaux 1-25). **Modèle conforme** (16/20/25/25 échelons ; valeurs de base IG ech. 1 = 714,5 = IEC ech. 5 ; IEC ech. 20 = IG ech. 16 = 887). Le grade d'attaché d'inspection est éteint (art. 22) : pas de série.
- **Traitement de base** : valeurs conformes à la concordance, mais la date du modèle (2010-10-29) est celle de la publication ; l'effet du statut (art. 24) est le **1/7/2010** : avancer (probable pour le 2769, qui n'a pas de clause propre ; établi pour le 2768).

## Requêtes faites (catalogue `jort_cache.db`, texte : fascicules PDF et `data/iort/textes/md`)

- `numero` 2013-3112/3113/3114, 2010-2768/9/70, 2011-3314, 2012-2968, 2014-1779, 2014-1808/2438, 2016-153, 2012-2986/7 ; `titre like` « inspection et de conciliation », « التفقد والمصالحة », « contrôle économique » ; augmentations 2013-2023 (« augmentation / majoration ») ; grep de « الأبحاث الاقتصادية » / « recherches économiques » dans tous les `md`.
- Rien trouvé : décret spécifique « recherches économiques » entre 2013 et 2019 ; décret propre de l'inspection du travail en 2013, 2015, 2016-2025 (hors décrets généraux) ; décret EPS propre 2017-2021.

## Reports

- Page de D. 2019-209 (art. 1-2) non revérifiée (PDF arabe sans couche texte exploitable : chiffres en police décalée) ; lecture sur le `md` arabe.
- D. 2013-3112 art. 15 : page non établie (catégories lues dans le `md` français).
- D. gouv. 2016-1 : **tous les corps** ayant une des indemnités listées n'ont pas les crans 2016-2018 (vérifier avec le modeliste : ISM sans date 2016-01-01…2018-04-01 = tous) ; le décret ne figure pas dans le catalogue sous un titre français (titre arabe seul) ; vérifier d'éventuels reports de tranches (décrets de 2017-2018 reportant les crans) : non cherchés.
- Chute 756 → 573 des 5 grades EPS/JS entre 2010 et 2014 ; tranches 2012-2013 (35+35) à poser ; moment exact d'application de 2014-2438 (publication retenue).
- `personnels_enseignants_jeunesse_sports` : 2014-2438/2016-153/2016-1 absents ; date 2019-11-01 à vérifier (209 = 2019-03-01).
- 1133 pour A3/B : 90/80 lus dans le tableau (2e + 3e tranches, art. 3 : versées au 1/1/2020) : à ne pas confondre avec 1/7/2019.

## Lacunes

- Aucun texte d'effet pour D. 2013-3114 ni 2014-2438 (publication retenue, probable) ; D. 2012-2968 et 2014-1779 : texte arabe lu seulement dans le `md` pour les visas (tableaux lus au PDF français).
- Catalogue : D. 2011-3314 (pages vides), D. 2014-1779, D. 2016-1 sans pages, sans titre français.

## Mise à jour du backlog (à coller dans « Reports du lot 19 »)

Contrôle économique, EPS/JS, inspection du travail : reports ci-dessus ; **2016-1 non appliqué dans tout le modèle**.
