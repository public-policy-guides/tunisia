# Lot 23 bis — échelons 21-25 et 17-25 des enseignants du secondaire (D. gouv. 2015-462)

Modèle lu : `/tmp/oft-lot23b` (0.201.48), dossier `fonction_publique/enseignants_lycees/` (paramètre `indemnite_specifique_mensuelle`). Aucune écriture dans le modèle. Livrable chiffré : `lot23b-resultats.csv` (216 lignes = 24 blocs × 9 dates).

## Les 24 blocs (chemins exacts)
`fonction_publique.enseignants_lycees.<grade>.indemnite_specifique_mensuelle.echelon_N`
- `professeur_de_l_enseignement_hors_classe`, `professeur_de_l_enseignement_principal_hors_classe`, `professeur_de_l_enseignement_secondaire_emerite` : N = 21 à 25 (15 blocs) ;
- `professeur_principal_emerite` : N = 17 à 25 (9 blocs).
Dates (valeurs du modèle) : 2015-09-04, 2016-01-01, 2017-01-01, 2019-03-01, 2020-01-01, 2020-08-01, 2022-10-01, 2024-01-01, 2025-01-01.

## (a) Quel texte crée ces échelons et leur ISM au 2015-09-04
- **Échelons** : D. gouv. 2015-1165 du 4/9/2015, art. 1 (JORT 71 du 4/9/2015, tableau p. 2117, début du texte p. 2116) : tous les grades du corps ont « de 1 à 25 » échelons, niveaux de rémunération 1 à 25. Avant : D. 2013-668 du 29/1/2013 (JORT 11, p. 511-512) donnait 16 échelons au principal émérite (niveaux 10-25) et 20 au secondaire émérite (niveaux 6-25) ; d'où échelons 17-25 (principal émérite) et 21-25 (secondaire émérite). Pour « hors classe » et « principal hors classe », le D. 2000-948 (JORT 39, p. 1061-1062) n'a pas pu être lu (fascicule à police non extractible) : le modèle donne 20 échelons avant 2015 ; **établi** par le modèle seul, à confirmer par OCR.
- **ISM** : l'indemnité de « sujétions pédagogiques » est fixée **par grade**, pas par échelon (D. 2013-667, art. 3, JORT 11, p. 509). D. gouv. 2015-1164 du 4/9/2015, art. 1 (JORT 71, **p. 2115**) remplace le tableau de l'art. 3 : hors classe 623, principal hors classe 717, secondaire émérite 693, principal émérite 807 (+ classe exceptionnelle 783 / 927). Ce sont **exactement les montants de 2013** : **aucun +50 intégré**. Aucune date d'effet particulière (publication, 4/9/2015, retenue par le modèle).
- Donc le modèle a posé aux échelons 21-25 (17-25) le montant brut de 2015-1164, sans le +50, alors que les échelons plus bas du même grade ont 623+50 = 673 depuis le 1/1/2015.

## (b) Le +50 de 2015-462 est-il déjà dans la valeur du 2015-09-04 ?
**Non.** Preuves :
1. 2015-1164 reprend à l'unité près les montants de 2013-667 (tableau ci-dessus) ; il ne cite pas 2015-462.
2. 2017-990 (JORT 73 du 12/9/2017, p. 3113) doit **relever à part** de 50 D (977 = 927+50 ; 833 = 783+50) les deux grades « classe exceptionnelle », avec effet à l'entrée en vigueur de 2015-1164 : preuve que le tableau de 1164 ne contenait pas le +50 (communiqué du ministère de l'éducation du 20/4/2017, Zoom Tunisia 21/4/2017 : +50 D « بمفعول رجعي بداية من جانفي 2015 »).
3. Dans le modèle, les valeurs 21-25 de 2016-01-01 et suivantes valent celles de l'échelon 1 **moins 50** exactement (vérifié par script, 216/216) : elles n'ont pas reçu le +50.
Une même indemnité est due à un grade, quel que soit l'échelon : à date égale, échelon 21 = échelon 1.
Autre lecture écartée : 1164 « abroge et remplace » le tableau, donc remettrait tous les échelons à 623 au 4/9/2015 (+50 perdu). Rejetée : 2017-990 et le communiqué ne se comprennent que si les autres grades ont gardé le +50 ; le texte de 1164 ne contient aucune clause supprimant 2015-462. (Corollaire : la même lecture porte les échelons 1-20 du lot 23 ; elle reste « probable ».)
Applicabilité de 2015-462 à cette indemnité : la liste de son art. 1 (JORT 51, p. 1626) contient « منحة التكاليف البيداغوجية لفائدة الأسلاك المنتفعين بهذه المنحة » ; visa du D. 2013-667 en p. 1625 ; le communiqué de 2017 emploie le même mot pour les grades du secondaire. **Établi** pour l'identité de l'indemnité, **probable** pour le cumul (identique au lot 23).

## (c) Valeurs à poser
Pour chaque bloc et chaque date : **valeur du modèle + 50** (= valeur de l'échelon 1 du même grade à la même date). Aucune date nouvelle : 2015-09-04 (début des valeurs) et dates suivantes déjà présentes. Ex. : hors classe 623 → 673 (2015-09-04), 683 → 733 (2016-01-01), 743 → 793 (2017-01-01), …, 1283 → 1333 (2025-01-01). Principal hors classe : 717 → 767 … 1407 → 1457 ; secondaire émérite : 693 → 743 … 1353 → 1403 ; principal émérite : 807 → 857 … 1497 → 1547. Détail : CSV. Pas de valeur « 2015-01-01 » à ajouter : ces échelons n'existent pas avant 2015-09-04 (2015-1165).
Note de référence à reporter : D. 2015-462 (+50, 1/1/2015), art. 1, JORT 51, p. 1625 ; cumul 2016-1 et suivants comme les autres échelons (lot 23).

## Contrôle indépendant (≤ 30 min)
Requêtes (web, arabe) : « منحة التكاليف البيداغوجية أستاذ تعليم فوق الرتبة 673 … » ; « … 767 OR 857 OR 977 … جدول » ; « أستاذ أول ممتاز … 857 … 807 ». Résultat : **rien trouvé** (aucune grille donnant l'ISM par échelon ou par grade 2015-2018). Aucune contradiction. Seul indice indirect qui **confirme** la logique : communiqué du 20/4/2017 (+50 rétroactif de janvier 2015 pour les seules classes exceptionnelles, ce qui suppose que les autres grades l'avaient déjà). Pistes : recueil Bououni (8/3/2015, avant 2015-462, p. 26, grille image), bulletins de paie 2016 de professeurs principaux émérites.

## Reports
- Lire D. 2000-948 (OCR) pour les échelons des deux « hors classe ».
- Contrôle par bulletin de paie ou grille syndicale 2016-2018.
- Date d'effet de 1164 / 1165 retenue = 4/9/2015 (publication) ; vérifier si une circulaire d'application rétroagit (rappels 2015).
- Les deux grades « classe exceptionnelle » (833/977 au 2015-09-04) sont hors de ces 24 blocs, déjà traités au lot 23.

## Lacunes
- Aucune grille indépendante ; cumul de 2015-462 avec 2016-1 toujours « probable ».
- Pagination de 1162 (art. 2, +150 D en trois tranches, p. 2109-2110) non vérifiée page à page ; indemnité distincte (D. 2013-3759), non utilisée ici.
