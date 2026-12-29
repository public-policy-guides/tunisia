# D. 2013-1473 : technologues (juriste, lecture seule, 2007-lot)

## 1. Texte (établi, PDF lu)
- **Décret n° 2013-1473 du 6 mai 2013**, « portant augmentation de l'indemnité **spécifique** allouée au corps des enseignants technologues » ; JORT n° 38 du 10 mai 2013, **p. 1448 (début) – 1449 (art. 1 et tableau, art. 2, signature)** (convention du fascicule : la ligne « Page NNNN » termine sa page ; pdf p.16 = 1448, p.17 = 1449 ; sommaire p.1435 confirme 1448). Fichier `JORT/2013/fr/Jo0382013.pdf`.
- Art. 1 : « Les montants de l'indemnité spécifique allouée au corps des enseignants technologues **créée par le décret n° 2001-2591 du 9 novembre 2001** sont **augmentés** » : tableau « Montant mensuel de l'augmentation » (D) :

| Grade | 1/12/2012 | 1/12/2013 | 1/7/2014 |
|---|---|---|---|
| Professeur technologue | 230 | 230 | 240 |
| Maître technologue | 180 | 180 | 190 |
| Technologue | 130 | 130 | 140 |
- Visas : D. 2001-2591 (modifié notamment par D. 2011-3328), D. 2009-911 du 4/4/2009 (montants de l'indemnité spécifique), D. 93-314, D. 2012-1718, LF 2012-27.
- **Nature : majoration** (pas un barème absolu). Le constat de départ (« +230/180/130 au 1/12/2012 ») omettait deux crans : 1/12/2013 et 1/7/2014. Ambiguïté : le tableau ne porte pas de colonne « Total » (contrairement au D. 2020-143). Lecture A (probable) : tranches **cumulées** (comme D. 2020-143, même intitulé de colonne) ; lecture B : niveaux d'augmentation non cumulés (230, 230, 240, ce qui rendrait la 2e colonne sans effet, peu plausible). Je tranche A, statut probable ; à confirmer par un texte ou une doctrine ultérieure (aucun barème absolu postérieur trouvé dans le catalogue 2013-2020).

## 2. Rattachement : **une autre indemnité que l'ISM du modèle**
Le D. 2001-2591 art. 1-2 (JORT 92 du 16/11/2001, p. 3944, OCR) institue **deux** indemnités distinctes : (a) l'**indemnité spécifique** (140 / 166 / 183 D pour technologue / maître / professeur) ; (b) l'**indemnité de pédagogie et d'encadrement technologique** (IPET : 796 / 911 / 1021 D). Le modèle (`indemnite_specifique_mensuelle.yaml`) porte **1021 D** au 1/11/2001 pour le professeur : c'est l'**IPET**, malgré le nom du fichier. Ses crans 2019-2022-2025 (D. 2019-209, 2019-1133, 2020-143, 2020-767, 2022-797) visent d'ailleurs l'IPET. L'indemnité spécifique proprement dite n'existe **nulle part** dans le modèle (seul fichier du corps = ISM ; l'entrée 1993 « 415 » de D. 93-316 est l'ancienne indemnité d'affectation, remise à 0 en 2000).
- Chaîne de l'indemnité spécifique : 2001 : 140/166/183 ; **D. 2009-911** (JORT 29 du 10/4/2009, p. 1020 ; pdf p.12) : prof 209 (1/1/2009), 236 (1/1/2010), 263 (1/1/2011) ; maître 186/206/226 ; technologue 156/173/190 (reprise de `d2007-267-b-notes.md`, non relue ligne par ligne) ; puis D. 2013-1473. Chaîne 2002-2008 non lue (D. 2002-1358, 2002-2839, 2003-1221, 2004-906, 2005-3217, 2006-1800, 2007-1037, 2008-4095 modifient D. 2001-2591 : montants de l'indemnité spécifique éventuels à vérifier).

## 3. Chaîne du modèle 2010-2025 et « crans postérieurs »
Valeurs du modèle (identiques pour tous les échelons de chaque grade) : prof 1424 (2010-01-01) → 1514 (2019-03) → 1779 → 1954 → 2044 (2020-08) → 2219 → 2394 (2021-07) → 2494 → 2594 → 2694 (2025) ; maître 1297 → 1387 → 1602 → 1727 → 1817 → 1942 → 2067 → 2167 → 2267 → 2367 ; technologue 1164 → 1254 → 1444 → 1544 → 1634 → 1734 → 1834 → 1934 → 2034 → 2134.
- **Les crans 2015-2025 n'ont pas été construits en ignorant D. 2013-1473** : ils portent sur l'IPET, que 2013-1473 ne touche pas. Il n'y a **aucun barème absolu** postérieur sur l'IPET (2019-209 et suivants sont des majorations cumulatives ajoutées à la base). Donc pas de décalage de +230/180/130 sur ces valeurs.
- **Mais autre trou, établi : D. 2011-3327 du 27/10/2011** (JORT 85 du 8/11/2011, p. 2469-2470, tableau p. 2470) : « sont augmentés à compter du **1er mai 2011** les taux de l'**IPET** » de **+80 (prof), +75 (maître), +69 (technologue)** ; art. 2 : exclusive de toute autre majoration de même nature. **Absent du modèle** (aucune date 2011 dans les 3 grades) : tout le cran 2011-05 → 2025 est donc probablement trop bas de 80/75/69 D (probable : aucune clause d'absorption trouvée ; 2019-209 ajoute +90 à la base).
- Point de date à contrôler : D. 2010-1673 (3e tranche IPET, JORT 55 du 9/7/2010, p. 1902-1903) : majoration +58/56/53 « à compter du **1er mai 2010** » (table p. 1903) ; le modèle date 1424 au 2010-01-01 : sans doute 1/1/2010 pour les tranches antérieures et 1/5/2010 pour la 3e ; non tranché (budget).

## 4. Attendu : voir `attendu.csv` (IPET : cran 2011-05-01 à ajouter ; indemnité spécifique : nouveau paramètre).

## Requêtes / sources
Catalogue JORT (outil `jort_rechercher`) : « indemnité de pédagogie et d'encadrement technologique », « enseignants technologues indemnité », « 2013-4509 », « 2001-2591 », « 2011-3328 », « corps des enseignants technologues », requêtes arabes ; PDF 2013/38, 2009/29, 2020/19, 2011/85, 2010/55, 2015/51, 2016/46, 2020/82, 2001/92 (OCR tesseract, pdftotext vide). D. 2015-523, 2016-651, 2011-3328 : art. 5 (assistants technologues), hors sujet ; D. 2020-566 : art. 4 bis (emploi fonctionnel), hors sujet ; D. 2013-4509 : statut, non lu.

## Reports
- Lire D. 2002-2008 (modifs de 2001-2591) pour la chaîne spécifique 2001-2009 ; relire la ligne « Technologue » de D. 2009-911 ; vérifier D. 2008-4093 / 2009-3217 / 2010-1673 / 2007-1039 pour dates IPET 2008-2010 et le 1424 ; lire D. 2013-4509.
- Trancher cumul vs non cumul de 2013-1473 (doctrine, fiches de paie, texte postérieur).
- Vérifier si l'indemnité spécifique est soumise aux mêmes règles (soumise à retenue pour retraite ? D. 85-980).
## Lacunes
- D. 2019-209/2019-1133/2020-767/2022-797 : arabe seul pour certains ; non relus ici.
- Aucun texte 2014-2018 sur l'IPET ou l'indemnité spécifique trouvé au catalogue (recherche négative).
## Backlog tunisia
À verser : (1) modèle : cran IPET 2011-05-01 (D. 2011-3327) manquant, +80/75/69 jusqu'à 2025 ; (2) nouveau paramètre « indemnité spécifique technologues » ; (3) renommer/documenter que le fichier ISM = IPET.
