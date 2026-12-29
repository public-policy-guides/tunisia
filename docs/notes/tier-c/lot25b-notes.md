# Lot 25b — animateurs culturels (4 grades « émérite ») et indemnité spécifique mensuelle distincte (J&S)

Budget tenu (~75 min). Dépôts lus seulement. Corpus : `jort-catalogue.sqlite` (tunisia-data) ; fascicules `~/projets/PDFs-legislation-tunisie/PDFs/JORT/` : 2017 n° 5 (FR et AR), 2012 n° 97 et 98, 2014 n° 47, 2015 n° 71 et 74, 2016 n° 2, 2018 n° 65, 2019 n° 20, 68, 88, 2017 n° 78, 2007 n° 14 (grille, OCR de la p. 501). Modèle : `origin/master` 0.201.50. Livrable chiffré : `lot25b-resultats.csv` (200 lignes, mêmes colonnes que le lot 24).
**Convention de page** : dans les PDF FR de ces fascicules, la ligne « Page N … » termine sa page (vérifié par `pdftotext -f/-l` sur Jo0052017 : le titre de 2017-69 est sur la page PDF 42, qui se termine par « Page 306 »). En AR (Ja0052017, Ja0682019), chaque page PDF porte son numéro en en-tête : le contenu d'une page PDF est à la page qui porte ce numéro.

## Décisions

| Point | Décision | Degré |
|---|---|---|
| 1b. D. gouv. 2017-69 | JORT 5 du **17/1/2017** (catalogue : publication 2017-01-17). **FR** (le texte FR existe : le lot 24 écrivait « arabe seul ») : titre et visas p. 306, arts 1-3 et tableau p. **307**, arts 4-9 p. 308 (art. 8 abroge D. 2012-3084). **AR** : titre p. **233** (sommaire 233), arts 1-6 et tableau de l'art. 3 p. **234**, art. 8 p. 235. La réponse « 232 ou 233 » est donc : **233** (titre), 234 (tableau). Aucune date d'effet énoncée | établi |
| 1a. Quatre grades | Créés par **D. gouv. 2017-67** du 6/1/2017 (art. 2, FR p. 297 ; JORT 5 du 17/1/2017, titre p. 296) ; le statut de 2012 (D. 2012-3083 art. 2, JORT 98, p. 3210) n'en comptait que cinq. Noms FR/AR : professeur principal émérite classe exceptionnelle d'animation culturelle (أستاذ أول مميز درجة استثنائية للتنشيط الثقافي, A1, ISM 1 087) ; professeur principal émérite (أستاذ أول مميز للتنشيط الثقافي, A1, 967) ; professeur émérite classe exceptionnelle (أستاذ مميز درجة استثنائية للتنشيط الثقافي, A2, 943) ; professeur émérite (أستاذ مميز للتنشيط الثقافي, A2, 853) | établi |
| Échelons | **25 pour les 9 grades** (D. 2017-67 art. 5) ; D. gouv. 2017-68 (JORT 5, p. 305) art. 1 : échelon n = niveau de rémunération n, pour tous ; art. 2 : reclassement à l'échelon du niveau. Durée 1 an 9 mois (art. 7, grades professeur et adjoint seulement) | établi |
| `traitement_de_base` | Grille de D. 2007-268, tableau n° 1 (JORT 14 du 16/2/2007, **p. 501**, lue par OCR ; visée par 2017-67/68) : A1 611 → 887 (pas 11,5), A2 521,25 → 737,25 (pas 9) ; mêmes valeurs que les grades existants de chaque sous-catégorie. Date : publication 17/1/2017 (variante 18/1) | établi (valeurs) ; date probable |
| **Trouvaille hors périmètre** | D. 2012-3085 (p. 3217) donnait 20 échelons (niveaux 6-25) à « principal hors classe » et « hors classe » ; 2017-67/68 les portent à 25 échelons (niveaux 1-25). Le modèle garde 20 échelons : à corriger au 2017-01-17 (50 lignes au CSV) | établi |
| ISM des 4 grades | Table de 2017-69 art. 3 : 1 087 / 967 / 943 / 853. Valeurs posées = table + crans (lecture (i) du lot 24) : **A1** 2017-01-17 : +60 ; 2017-04-01 : +110 ; 2018-04-01 : +160 ; 2019-03-01 : +250 ; 2020-01-01 : +340 ; 2020-08-01 : +430 ; 2022-10-01 : +530 ; 2024-01-01 : +630 ; 2025-01-01 : +730. **A2** : idem jusqu'en 2020-08, puis +520, +610, +700. Ces cumuls reproduisent exactement les grades existants du modèle (p. ex. 783 → 843 … 1 483 ; 877 → 937 … 1 607). Exemple : professeur émérite 913, 963, 1 013, 1 103, 1 193, 1 283, 1 373, 1 463, 1 553 | table : établi ; crans : probable |
| 1c. 2e tranche de 2012 | **Aucun décret propre aux animateurs culturels** (corps créé en 12/2012 ; catalogue 2012-2014 interrogé : aucun décret « au titre de 2012 » pour ce corps). Le texte-modèle est celui des autres corps : D. 2012-2986 (secondaire J&S) et 2012-2987 (primaire J&S), JORT 97 du 7/12/2012, p. 3152-3153 : +35 au 1/5/2012 et +35 au 1/1/2013 ; D. 2012-2963 (animateurs d'application, p. 3125 : 1/7/2012 et 1/1/2013) ; D. 2012-2988 (animateurs sportifs, p. 3154). Lien : D. 2012-3084 (682/607/588/538/424,5, JORT 98, p. 3216) = valeurs J&S après la 1re tranche ; D. 2014-2438 (J&S) = ces valeurs + 35. Et l'identité 877 − 682 = 195 = 35 + 50 + 60 + 50 (2017-69) exige ce +35. Donc : l'existence du +35 est **probable**, son texte pour les animateurs **non trouvé** (à signaler en note du paramètre) | probable |

**Vérification (règle du lot 20)** : relèvement massif de valeurs pour les 4 grades. Identité : pas de contrôle possible par différence (grades inexistants avant 2017) ; seule la chaîne identique des 5 grades existants. Source indépendante cherchée (2 requêtes web, arabe) : seulement des miroirs du JORT (9anoun, jort.tn) et un article de presse sans rapport sur les lois de finances : **rien trouvé** (ni confirme, ni contredit).
**Lecture alternative** (ii) (le tableau de 2017-69 remplace tout) : valeurs = table seule, sans crans 2017-2018 ; mêmes réserves que le lot 24.

## 2. Jeunesse et sports : indemnité spécifique mensuelle **distincte** (« منحة شهرية خاصة »)

Indemnité **distincte** de l'indemnité de sujétions pédagogiques (celle des barèmes 2014-2438 / 2019-958 : sujétions + kilométrique + prime de rendement). Soumise à l'impôt et à la retenue retraite (2149 art. 3 ; 1229 art. 3).

| Texte | Contenu |
|---|---|
| D. 2014-2149 du 2/6/2014, JORT 47 du 13/6/2014, art. 1-2 p. 1555, art. 4 p. 1556 | crée l'ISM des enseignants d'éducation physique des **écoles préparatoires et lycées** (ministère de l'éducation) : 90 D = 30 D en janv. 2014, +30 en janv. 2015, +30 en janv. 2016. Art. 4 : exclusive de l'indemnité d'affectation de 2014-2150 |
| D. gouv. 2015-1229 du 11/9/2015, JORT 74 du 15/9/2015, titre + art. 1 p. 2202, arts 2-4 p. 2203 | crée l'ISM des enseignants d'éducation physique **du ministère J&S dont les postes sont fixés par arrêté** : 90 D = 60 D (janv. 2015) + 30 D (janv. 2016). Art. 4 : exclus ceux qui touchent 2149 / 2150 |
| D. gouv. 2015-2719 du 30/12/2015, JORT 2 du 5/1/2016, titre p. 44, art. 1 p. 45 | **étend** 2015-1229 aux **cadres des métiers du sport** qui enseignent et forment dans les instituts d'enseignement (postes fixés par arrêté, arrêté non trouvé). Aucune date d'effet. (Le titre arabe « سحب » = extension.) |
| D. gouv. 2015-2720 du 30/12/2015, JORT 2 du 5/1/2016, titre p. 45, art. 1 p. 46 | porte l'indemnité de 2149, 1229 et 2719 de **+150 D** : 50 D au 1/7/2015, 1/1/2016, 1/1/2017 |
| D. gouv. 2019-759 du 15/8/2019, JORT 68 du 23/8/2019, AR p. 2694 | étend l'ISM de 2149 (portée à 240 par 2720) aux enseignants d'éducation physique des **instituts supérieurs du sport** : **240 D à partir du 1/1/2018** |

**Montants cumulés** (régime « éducation », 2149) : 2014-01 : 30 ; 2015-01 : 60 ; 2015-07 : 110 ; 2016-01 : 190 ; 2017-01 : **240**. Régime « J&S » (1229) : 60, 110, 190, 240 aux mêmes dates à partir de 2015-01 (240 au total, confirmé par 2019-759). Après 2019-10 : rien (rien trouvé de fusion dans les barèmes ; l'identité de 2019-958 (260 / 240 D, lot 24) s'explique sans elle ; rien ne dit qu'elle ait été supprimée : 240 D étendus encore en 2019).
**Bénéficiaires** : par poste de travail et non par grade (montant uniforme). Corps : enseignants d'éducation physique du corps J&S (D. 2014-1808) ; cadres des métiers du sport enseignants (D. 2008-1814, puis 2017-1058).
**Cumul avec l'ISM déjà modélisée (sujétions pédagogiques)** : aucune clause d'exclusion entre elles ; les seules exclusions : 2149 ↔ 2150 ; 1229 ↔ 2149/2150 ; l'art. 4 de 2016-1 ne vise que 2015-1162. → **cumulables, probable** (indemnités distinctes de décrets distincts).
**Non-cumul du « spécifique » de 2016-1 (art. 3 : 50 D au 1/7/2016, 1/4/2017, 1/4/2018) pour ces corps** : **aucun texte ne l'énonce**. L'art. 4 de 2016-1 exclut le spécifique seulement pour la majoration de 2015-1162 (enseignants du ministère de l'éducation, art. 2 : mêmes 150 D, mêmes dates que 2015-2720). Indices : 2017-1059 (cadres des métiers du sport, JORT 78 du 29/9/2017, p. 3379, « à compter de janvier 2016 » : principal 752 = 607+35+50+60, sans les 3 × 50) et 2019-958 (lot 24) n'intègrent pas le spécifique. Décision : **indécidable par un texte** ; probable non dû par analogie avec 2015-1162. Ne pas poser les crans spécifiques 2016-2018 pour ces corps.
Texte non pertinent trouvé : 2019-209 art. 3 : non-cumul seulement pour la prime de gestion.

**Structure proposée (non écrite)** : un nouveau nœud `fonction_publique.enseignants_education_physique.indemnite_specifique_mensuelle_distincte` avec trois feuilles uniformes (sans échelon, sans grade) : `regime_education` (2149), `regime_jeunesse_sports` (1229 ; sous-sorte `cadres_metiers_du_sport` à date d'effet indécidable) et `regime_instituts_superieurs` (2019-759, 240 D au 2018-01-01). Valeurs au CSV (12 lignes). Un paramètre distinct, non fusionné à l'ISM de sujétions pédagogiques (le décret les distingue ; régimes fiscal et social identiques).

## Reports
- Arrêtés du ministre J&S fixant les postes de travail ouvrant droit à l'ISM (2015-1229 art. 1 ; 2015-2719 art. 1) : non trouvés dans le catalogue ; sans eux le périmètre des bénéficiaires est indécidable.
- Date d'effet de 2015-2719 (cadres des métiers du sport) : indécidable ; régime de ces cadres avant 2017-1058 non lu.
- Texte du +35 du 1/1/2013 pour les animateurs culturels : aucun trouvé ; à chercher dans les JO 2013 (circulaire du ministère de la culture ?).
- Reclassement des échelons des grades hors classe en 2017 (décision de modélisation), et les modifications éventuelles de D. 2007-268 depuis 2007 non revérifiées pour A1-A3 (grille de 2007 lue ; inchangée selon le lot 24).
- Sort de l'ISM distincte après 2019-10 (fusion éventuelle dans la rémunération J&S, comme 2019-345 l'a fait pour l'éducation) : rien trouvé.
- Guide : « ISM distincte J&S » et « 4 grades émérites » à noter pour l'accord loi ↔ modèle.

## Lacunes
- Aucune source indépendante pour les crans 2017-2018 et 2019+ des 4 grades, ni pour le +35 de 2013.
- Grille 2007 lue par OCR (A1/A2/A3, niveaux 1 et 25 recoupés ; autres niveaux par la formule linéaire, cohérents avec le modèle).
- Texte de 2018-703 (JORT 65 du 14/8/2018, p. 2758-2759) : seulement l'art. 28 bis d'intégration ; sans effet sur la rémunération.

## Requêtes faites
Catalogue : `numero in (2017-67, -68, -69, 2018-703, 2012-3083/3084/3085, 2012-2963/2986/2987/2988, 2014-2149, 2015-1229, 2015-2719, 2015-2720, 2016-1006, 2019-759, 2019-826, 2017-1058/1059/1060, 2007-268, 2015-1162)` ; titres `%animateurs culturels%`, `%المنشطين الثقافيين%` (2012-2019), `%منحة شهرية خاصة%`, `%مدرسي التربية البدنية%`, `%cadres des metiers du sport%`, `%au titre de l'annee 2012%`, arrêtés J&S 2015-2018. Web : 2 requêtes (arabe) : miroirs du JORT seulement.
