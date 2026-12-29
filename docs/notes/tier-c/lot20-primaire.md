# Lot 20 : maîtres du primaire et D. gouv. 2016-1 (vérification ciblée)

Date : lecture seule, corpus local (catalogue `~/projets/tunisia-data/data/derived/jort-catalogue.sqlite`, PDF `~/projets/PDFs-legislation-tunisie/PDFs/JORT/`, `pdftotext -layout`). Aucun OCR nécessaire.
Modèle examiné : worktree `/tmp/oft-lot20`, `.../fonction_publique/enseignants_ecoles_primaires/maitre/indemnite_specifique_mensuelle.yaml`.

**Convention de pagination (vérifiée page par page)** : dans ces fascicules, la ligne « Page NNNN … N° X » **termine** sa page (elle est la dernière ligne de la page PDF). Un passage appartient donc à la page dont la ligne le *suit*. Les pages ci-dessous sont corrigées en ce sens.

## Conclusion nette

**Lecture (a) : les maîtres du primaire reçoivent 2016-1 en entier (art. 2 + art. 3).** Degré : **établi** pour le texte (art. 4 ne vise que le D. 2015-1162), **probable** pour le rattachement à la catégorie B et pour l'équivalence avec la promesse du communiqué.
- D. 2015-522 et D. gouv. 2019-215 **ne concernent pas les maîtres** (grades supérieurs seulement) : l'option (b) n'a aucun fondement.
- Valeurs de l'échelon 1 du grade « maître » : **celles de la PR sont justes** (422 au 2013-06-07 ; 472, 517, 567, 612, 657 aux cinq crans ; puis 732…).
- **Point à corriger** : l'objet du paramètre. Les 422 D sont l'**indemnité de sujétions pédagogiques** (D. 2013-2227 art. 3), non l'« indemnité spécifique mensuelle » du D. 2014-3774 (90 D, voir §4), qui n'est pas modélisée.

## 1. Textes complétant le D. 2013-2227 (2015-2019)

| Texte | JORT | Page | Contenu | Degré |
|---|---|---|---|---|
| D. 2013-2227 du 3/6/2013 | n° 46, 7/6/2013 | 1781-1783 ; tableau art. 3 p. 1782 | Maître : sujétions pédagogiques **422,000** D/mois, indemnité kilométrique 35 | établi |
| **D. gouv. 2015-522 du 24/6/2015** | n° 51, 26/6/2015 | **1344** (le pied « Page 1344 » clôt la page ; pas p. 1343) | Art. 1 : ajoute au tableau de l'art. 3 deux grades : *professeur hors classe émérite* des écoles primaires **693** D (sujétions) + 55 (km) ; *professeur hors classe* **623** D + 55. Art. 2 : ajoute au tableau de l'art. 6 (incorporation au traitement) 480 D/an incorporés, 240 restants, pour ces deux grades. **Aucun montant pour les maîtres** ; ce n'est pas une hausse générale. | établi |
| **D. gouv. 2019-215 du 5/3/2019** | n° 20, 8/3/2019 | 758-759 (art. 1 p. 759) | Art. 1 : ajoute à l'art. 3 deux grades (*أستاذ مميز درجة استثنائية*, *أستاذ فوق الرتبة مميز درجة استثنائية*) : « منحة التكاليف البيداغوجية » **1187** et **1083** D, indemnité kilométrique **57** D. Art. 2 : incorporation 480 / 240 pour ces grades. **Pas de maîtres.** Fascicule arabe seul (le PDF « fr » contient l'arabe). | établi (texte arabe) |
| D. 2015-521 du 24/6/2015 (complète 2226, concordance) | n° 51 | — | Créerait les grades de 2015-522 (non lu ; cité pour mémoire) | non lu |

Autres textes complétant 2013-2227 : recherche `titre/objet LIKE '%2227%'`, 2013-2025 → **seulement 2015-522 et 2019-215**. Textes voisins sans lien avec la hausse des maîtres : D. 2014-3300 (heures supplémentaires), D. 2018-51 (idem), D. 2015-308 et 2019-216 (indemnité de fonction directeurs / assistants), D. 2017-349/350 (inspecteurs).
Requêtes : FTS/LIKE sur `2227`, `ecoles primaires`, `الابتدائي`, `3774`, `3759`, `منحة شهرية خاصة`, `indemnite specifique mensuelle`, 2013-2020.

## 2. Art. 4 du D. gouv. 2016-1 (JORT n° 2, 5/1/2016, p. 34)

Texte (art. 1 : liste p. 33 ; art. 2-6 : p. 34) :
- Art. 1 liste « l'indemnité de sujétions pédagogiques allouée aux corps bénéficiaires de cette indemnité » parmi les indemnités qui reçoivent l'augmentation. Le primaire en bénéficie (2013-2227 art. 2-3). Les visas citent 2013-2227 et 2015-1162.
- Art. 2 (augmentation générale : A1+A2 60 / A3 55 / B-C-D 50, au 1/1/2016 et au 1/1/2017) ; art. 3 (augmentation spécifique : A1+A2 50 ; A3+B 45 ; C+D 35, aux 1/7/2016, 1/4/2017, 1/4/2018).
- **Art. 4** : « L'augmentation spécifique allouée en vertu de l'article 3 n'est pas cumulable avec la majoration de l'indemnité spécifique mensuelle du décret gouvernemental n° 2015-1162 du 3 septembre 2015 susvisé. » **Seul le D. 2015-1162 est visé**, et seulement l'art. 3 (le général de l'art. 2 reste dû). Le D. 2015-522 n'est pas cité dans le texte ni dans les visas. L'arabe ne cite lui aussi que 1162 (aucune autre mention).
- D. 2015-1162 (JORT n° 71, 4/9/2015, p. 2109-2110) : ajoute **150 D** à l'ISM du secondaire (D. 2013-3759) : 50 D au 1/7/2015, 1/1/2016, 1/1/2017. Il ne vise que les enseignants des écoles préparatoires et lycées. Le non-cumul de l'art. 4 évite donc un double paiement aux enseignants du secondaire ; il ne touche pas le primaire. **Degré : établi.**

## 3. Calcul et lecture (a)

Pour la catégorie B (retenue par la PR ; non revérifiée dans 2013-2225 / D. 99-12) : +50 (1/1/2016), +45 (1/7/2016), +50 (1/1/2017), +45 (1/4/2017), +45 (1/4/2018) = +235. Valeurs : 422 → 472 → 517 → 567 → 612 → **657**. Conforme au modèle.
Total art. 3 seul : A1+A2 = 3 × 50 = **150 D** ; A3 et B = 3 × 45 = 135. Le chiffre de 150 D du communiqué du 18/9/2015 (non relu ici) correspond à l'art. 3 pour A1+A2. **Probable** : l'art. 3 est le véhicule de la promesse. Il n'existe pas de texte primaire analogue au D. 2015-1162.
Les valeurs de 2019 à 2025 (732 … 1092) reprennent 657 + les hausses des D. 2019-209, 2019-1133, 2020-767, 2022-797 : **non revérifiées ici** (hors périmètre).

## 4. Trouvaille : le D. 2014-3774, hors modèle

**D. 2014-3774 du 9/10/2014** (JORT n° 85, 21/10/2014, **p. 2795**) crée une « indemnité mensuelle spécifique » pour les enseignants du primaire du statut 2013-2225 : **90 D**, par tranches de **30 D en janvier 2015, janvier 2016, janvier 2017** (art. 2) ; soumise à l'IR et aux retenues retraite (art. 3). Aucun texte modificatif trouvé au catalogue. **Établi** (texte lu).
- Absent du modèle : aucune occurrence de 2014-3774 dans `enseignants_ecoles_primaires`. Le fichier `indemnite_specifique_mensuelle.yaml` y porte les valeurs de l'indemnité de sujétions pédagogiques, avec le libellé arabe de la « منحة الخصوصية الشهرية » (celui du D. 2014-3774) : **risque de confusion**.
- À trancher (non établi) : l'ISM de 2014-3774 est-elle une indemnité distincte à ajouter (90 D, hors base 422), ou déjà prise en compte ailleurs ? Le D. 2013-2227 (2013) ne la contient pas ; elle est postérieure.
- D. 2015-522 et 2019-215 : **absents du modèle** (grep 2015-522, 2019-215 : zéro). Ils concernent des grades aujourd'hui non modélisés (693/623 ; 1187/1083), pas les maîtres ; à verser si on étend aux grades *professeur hors classe (émérite)* et *professeur (mumayyiz) exceptionnel*.

## Reports
- Vérifier la catégorie du grade « maître » dans 2013-2225 / D. 99-12 (la PR dit B).
- Relire le communiqué du 18/9/2015 (non retrouvé ici) pour confirmer 150 D = art. 3.
- Décider du traitement de l'ISM 2014-3774 (90 D) et renommer le paramètre ou ajouter un paramètre distinct.
- Lire D. 2015-521 (grades de 2015-522).

## Lacunes
- D. 2019-215 : seul le fascicule arabe (OCR non nécessaire) ; pages 758-759 non cadrées à la ligne près pour l'art. 2.
- Aucun texte primaire sur un éventuel cumul entre 2014-3774 et 2016-1.
