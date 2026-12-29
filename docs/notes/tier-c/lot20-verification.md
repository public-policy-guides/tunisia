# Lot 20 — vérification indépendante des montants « après » (D. gouv. 2016-1)

Passe du 2026-12-29 (≈ 25 min, lecture seule). Question : une source postérieure à 2018, indépendante, confirme-t-elle ou contredit-elle l'indemnité spécifique mensuelle (ISM) « après » (cumul des crans de 2016-1 avec ceux de 2019-209, 2019-1133, 2020-767, 2022-797) ?

## Verdict d'ensemble

**0 point sur 3 confronté à une source : aucune confirmation, aucune contradiction directe.** Aucune source accessible ne publie l'ISM seule d'un maître, d'un corps de catégorie B ou d'un corps C/D après 2018 ; les montants publiés sont des totaux (bruts ou nets) non décomposables. Un indice **antérieur à 2018** (§ 4) appelle toutefois une vérification avant fusion pour les enseignants du primaire.

## Points confrontés

| # | Point (CSV) | Valeur modèle avant → après | Source | Montant lu | Verdict | Degré |
|---|---|---|---|---|---|---|
| 1 | `enseignants_ecoles_primaires` / `maitre`, 2020 (647 → 882) et 2025 (857 → 1 092) ; cat. B, cumul 2016-1 = +235 | voir CSV | Aucune source d'ISM seule trouvée. Seuls totaux : culture-money.com (nov. 2025, auteur « Elyes Valder », site non officiel) donne un **net** de 1 300 D pour un « معلم مترسم, début » ; Leaders (7/5/2017, antérieur) un brut de 1 450,056 D pour un « معلّم » (échelon inconnu) | totaux seulement, composition inconnue | **pas de source** (ISM) | — |
| 2 | Un corps de catégorie B | — | Aucun corps B n'a de source spécifique (techniciens supérieurs de la santé, travailleurs sociaux, greffiers…) : recherches arabe et français sans résultat | — | **pas de source** | — |
| 3 | Un corps C ou D (ex. agent de constatation de la propriété foncière, greffier adjoint) | — | Idem : aucune grille ni fiche de paie publiée trouvée | — | **pas de source** | — |

Pour 2 et 3, le CSV n'a pas été exploité plus loin : sans source de niveau d'ISM, le choix de la ligne est sans effet. Corps retenus si une source apparaît : B = `service_social_administrations_publiques` ou `travailleurs_sociaux` ; C/D = `greffes_juridictions_ordre_judiciaire` (greffier adjoint) ou `conservation_de_la_propriete_fonciere` (agent de constatation), pour lesquels le D. 93-151 / 93-874 relève d'une indemnité de procédure ou foncière, souvent citée dans la presse syndicale.

## 1. Test de plausibilité sur un total (indice faible, non retenu comme confirmation)

Source utile mais partielle : grille du **salaire de base** 2025 (secu.tn, « Date de mise à jour : 1/04/2025 », d'après le D. 2007-267 ; site privé, indice) : catégorie B échelon 1 = **360,25 D**, C = 300,75, D = 270,75. Ce n'est pas l'ISM ; elle sert à décomposer un total.

Calcul (hypothèse : maître au 1er échelon de la cat. B en 2025, modèle ISM 857 « avant » / 1 092 « après ») :
- brut hors autres primes : 360,25 + 857 = **1 217** (avant) ou 360,25 + 1 092 = **1 452** (après) ;
- net approximatif après cotisation CNRPS (≈ 9,2 % + CNAM + capital-décès, soit ≈ 13 %), CSS 0,5 % et IRPP : ≈ 1 030 (avant) ou ≈ 1 230 (après).
Le net de 1 300 D de culture-money (maître « au début ») est **plus proche de « après »**. Ce rapprochement est **fragile** : site à contenu générique, qui ne cite aucun texte précis, échelon et primes annexes (rentrée scolaire, rural, famille) inconnus. **Non compté.**

## 2. Recherches lancées (à rejouer, pour le backlog)

Fiche proposée : **lot20-verif-ism-sources-postérieures** — objet : niveau de l'ISM d'un corps après 2018, source indépendante des décrets de cumul.
Requêtes lancées (web_search) :
- ar : « منحة خصوصية معلم مدرسة ابتدائية جدول الأجور 2020 » ; « منحة التكاليف البيداغوجية معلم 2022 … » ; « سلم الأجور معلم … بطاقة أجر 2021 » ; « "منحة خصوصية" معلم "882" OR "1092" OR "647" OR "857" » ; « أجر معلم مبتدئ تونس 2024 … المنح الخصوصية » ; « كاتب إدارة OR عون فني … أجر خام المنحة الخصوصية 2021 » ; « أمر حكومي عدد 1 لسنة 2016 … منحة المعلمين … 2018 ».
- fr : « grille des salaires instituteur Tunisie 2023 indemnité spécifique mensuelle … » ; « fiche de paie instituteur Tunisie "indemnité spécifique" … » ; « bulletin de paie fonctionnaire tunisien … catégorie B échelon 1 ».
Pages lues : secu.tn calculateur CNRPS (grille de base) ; Leaders ar 2017 ; culture-money 2025 ; La Presse 8/5/2025 (OTE : salaire moyen de l'enseignement 778 D en 2022, sans détail) ; jawharafm 18/9/2015. Bloquées : tunisia-sat.com (HTTP 403, fil « الاجر الاساسي في الوظيفة العمومية », 2020).
Non explorés (couverture) : fascicules de grilles de l'UGTT et des syndicats de l'enseignement de base (SGEB) ; bulletins de paie en image ; `tunisia-data` (grep : seules des grilles de conventions collectives du privé : hors sujet) ; simulateurs officiels de la CNRPS (non trouvés ; secu.tn est privé). Le simulateur `parameters.tn.tax-benefit.org` n'est **pas indépendant** (c'est le modèle).

## 3. Pistes qui pourraient trancher (non suivies)

1. Bulletins de paie réels de maîtres (syndicats, forums, groupes d'enseignants) : décomposition par ligne « منحة خصوصية » ; demander à un enseignant ou à la CNRPS un exemple 2020 et 2025.
2. Arrêtés ou notes de la direction générale des ressources humaines du ministère de l'Éducation (« جدول المنح الخصوصية »).
3. Décrets d'application ultérieurs qui refont le tableau de l'indemnité (par exemple D. 2013-2227 modifié) : à chercher dans `jort_cache.db` pour 2019-2023.
4. Rapports du MF/Cour des comptes sur la masse salariale de l'éducation (par corps), pour un test agrégé (dépense « après » vs « avant »).

## 4. Indice contradictoire à instruire (avant 2018, donc hors critère, mais important)

Communiqué de la présidence du gouvernement du 18/9/2015, repris par Jawhara FM (https://www.jawharafm.net/ar/article/رئاسة-الحكومة-تنشر-تفاصيل-الزيادات-في-أجور-المعلمين-/105/37790) : pour les **enseignants du primaire**, « منحة خاصة قدرها 90 دينار » sur 2015-2016-2017, hausse générale de **110 à 120 D** en 2016-2017, « إضافة إلى المنحة الخصوصية ومقدارها **150 دينار** ستسند على امتداد 2016-2017-2018 » ; hausse totale du brut 2015-2019 : **320 à 775 D**.
Lecture : cet engagement (150 D étalés 2016-2018) vise les enseignants du primaire, alors que le lot 20 traite le primaire par l'art. 3 de 2016-1 (3 × 45 = 135 D pour la cat. B, plus 2 × 50 = 100 pour l'art. 2, soit 235). Si un texte distinct (jamais cité par le lot) accordait aux maîtres 150 D en remplacement de l'art. 3, et si l'art. 4 de 2016-1 (non-cumul) s'y appliquait, le cumul exact du primaire serait **différent de +235**. Écart possible : jusqu'à 135 D (art. 3 supprimé) ou 15 D (150 contre 135). **À tester** : chercher dans `jort_cache.db` un décret de 2015-2016 modifiant le D. 2013-2227 (« منحة التكاليف البيداغوجية » / « المنحة الخصوصية » des مدرّسي التعليم الابتدائي) ; non fait dans le temps imparti. Non établi : seul le communiqué (source secondaire de presse) le dit.

## Conclusion

- **Concordent avec « après » : 0/3.** Concordent avec « avant » : 0/3. Contradictions établies : aucune. Pas de source : 3/3.
- Un indice faible (§ 1, total net) penche vers « après » ; un indice antérieur (§ 4) invite à vérifier le primaire avant de fusionner le lot 20, au moins pour `enseignants_ecoles_primaires`.
- Recommandation : fusionner avec l'étiquette « lecture probable » maintenue pour tous les corps ; pour le primaire, soit tenir la fusion jusqu'au test du § 4, soit la faire avec mention explicite de la réserve.

## Reports
- Test § 4 (décret 2015-2016 sur le primaire) ; bulletins de paie réels ; sources syndicales.

## Lacunes
- Aucune source publique trouvée donnant une ISM isolée après 2018 ; grilles UGTT / SGEB non localisées ; tunisia-sat.com inaccessible (403).
