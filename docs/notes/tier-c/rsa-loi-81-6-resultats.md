# Base légale de la pension RSA (salariés agricoles) — loi n° 81-6 du 12 février 1981

Sources : JORT n° 9 du 13/02/1981 (Jo00981.pdf, p. 265-273), n° 26 du 17/04/1981 (p. 844), via le catalogue local JORT (outil `jort_rechercher`/`jort_fascicule`). PDF d'images : « image » = page rendue à 250 dpi et **relue à l'œil** (recadrage) ; « OCR » = tesseract seul. Fichiers de travail : /tmp/rsa-juriste/{Jo00981,Ja00981,Jo02681}.pdf, /tmp/rsa-juriste/ocr/.
Pagination : le pied « Page NNN » termine la page ; passage de la page dont le pied le suit (convention établie sur p. 270 : pdf p.10 = JORT p. 270 ; édition française p.N = pdf p.N-260).
Texte d'entrée en vigueur : art. 88 d'origine (« 1er janvier 1981 »), **renuméroté art. 104 par la loi 89-73** (art. 2).

## 1a. Art. 50 — salaire de référence — VÉRIFIÉ (image, JORT n° 9 p. 270)
> « Art. 50. — Le salaire annuel moyen de référence est égal au salaire minimum agricole garanti rapporté à une durée de travail de 300 jours par an affecté du coefficient multiplicateur moyen ayant servi de base au calcul des cotisations au cours des trois ou cinq dernières années précédent l'âge d'ouverture du droit à pension ou allocation selon que l'une ou l'autre de ces périodes de référence est plus avantageuse pour lui. »

AR (OCR seul, bruité, p. arabe ≈ 295, pdf Ja p.11) : « الأجر السنوي المتوسط المتخذ كمرجع يساوي الأجر الأدنى الفلاحي المضمون المرتبط بمدة عمل قدرها 300 يوما في السنة مضروبة بالضارب [المتوسط الذي اعتمد كأساس لحساب الاشتراكات] خلال الثلاث أو الخمس سنوات الأخيرة التي سبقت سن استحقاق الجراية أو المنحة حسبما إذا كانت هذه أو تلك من الفترات المعتمدة أكثر نفعا للمضمون ». « coefficient multiplicateur » = **الضارب**. Les deux versions concordent.

Lectures possibles : (i) « précédent l'âge d'ouverture » = années précédant l'âge (60 ans) ; le modèle compte les années précédant l'année d'ouverture : cohérent. (ii) Le texte ne dit pas comment moyenner le coefficient (par trimestre cotisé, par année) : **indécidable** au texte ; pondération par trimestres cotisés = hypothèse raisonnable.

## 1b. Assiette et « coefficient multiplicateur » — VÉRIFIÉ (image, art. 18, JORT n° 9 p. 267) 
> « Art. 18. — Le versement des cotisations à la Caisse Nationale se fait trimestriellement. Le taux … est fixé à 6,45 % d'un salaire forfaitaire calculé sur la base du salaire minimum agricole garanti rapporté à une durée de travail de 45 jours par trimestre et affecté le cas échéant des coefficients multiplicateurs suivants, selon la spécialité du travailleur : ouvrier ordinaire : coefficient 1 ; ouvrier spécialisé : coefficient 1/5 [sic] ; ouvrier qualifié : coefficient 2. Toute période de travail égale ou supérieure à 45 jours chez le même employeur est comptée pour un trimestre. Toute période inférieure à 45 jours est négligée. »

- Le coefficient n'est **ni un choix de l'assuré ni le rapport salaire réel/SMAG** : il dépend de la **qualification (spécialité)** du travailleur : 1 / 1,5 / 2. L'assiette est **forfaitaire** (SMAG × 45 j par trimestre × coefficient), pas le salaire réel. Aucun plafond ni plancher en multiples du SMAG dans le régime ordinaire (art. 18 ; pas d'autre article sur l'assiette). [Le plafond « 6 × SMAG (300 j) » et le plancher n'existent que dans le régime amélioré, titre III ajouté par la loi 89-73.]
- « 1/5 » : imprimé ainsi sur l'image (lu à l'image) ; l'édition arabe (OCR seul, p. 291) porte « ضارب 1،5 » (lu « 145 ») → **probable : 1,5** (coquille du texte français ; le rectificatif p. 844 ne la corrige pas).
- Décret n° 81-224 du 24/02/1981 (JORT n° 13 du 27/02/1981, p. 425-426, OCR) : art. 1 répartit 6,45 % (1,20 % assurances sociales : 0,9 employeur/0,3 salarié ; 5,25 % pensions : 3,5 employeur/1,75 salarié) ; art. 2 oblige l'employeur (≥ 45 j/trimestre) à déclarer chaque trimestre les salaires effectivement versés, jours travaillés, **qualification professionnelle**, taux journalier. 
- SMAG : décret n° 81-438 du 7/04/1981 (JORT n° 25 du 14/04/1981, p. 819-820, OCR) : 2 dinars par journée (+ 0,869 d'augmentation) ; spécialisés 2,276/2,331 ; qualifiés 2,828/2,497 — ces taux de SMAG par catégorie ne sont pas les coefficients de l'art. 18 (à ne pas les confondre).

## 1c. Art. 48-49 — VÉRIFIÉ (image, JORT n° 9 p. 270)
- Art. 48 : a) « être âgé de 60 ans au moins » ; b) « stage minimum de 40 trimestres de cotisations effectives ou assimilées dans les conditions de l'article 45 » ; c) ne pas exercer d'activité assujettie. 
- Art. 49 : 40 % du salaire de référence (art. 50) si 40 trimestres ; « toute fraction de cotisation supérieure à 40 trimestres ouvre droit par période d'un trimestre … à une majoration égale à 0,5 % dudit salaire » ; maximum 80 %.
- Valeurs des paramètres : stage_requis = 10 (ans) ✔ ; age_legal = 60 ✔ ; taux_annuite_base 0,04 × 10 ans = 40 % ✔ ; taux_annuite_supplementaire 0,02/an = 0,5 %/trimestre ✔ ; plaf_taux_pension 0,8 ✔ (atteint à 120 trimestres = 30 ans) ; periode_remplacement_base = 10 ✔ (nom trompeur, déjà noté).
- **Écarts avec le modèle** : (1) `elig_age = age > age_elig` : le texte dit « 60 ans au moins » → `>=`. (2) Le texte 40 % ne vaut qu'à partir de 40 trimestres (stage) : pas de pension proportionnelle en dessous (cohérent avec le stage du modèle). (3) La condition c) (cessation d'activité assujettie) n'est pas modélisée. (4) `pension_min` = 0,4 SMAG : **indécidable**, aucun texte dans la loi 81-6 (régime ordinaire) ; art. 96 (nouveau, 89-73) = ½ SMAG (300 j) mais pour le régime amélioré seulement. 
- Art. 45 : sont assimilées (depuis l'entrée en vigueur) les périodes d'incapacité temporaire/permanente ≥ 66,66 %, indemnités journalières maladie/maternité, pension d'invalidité (45 d) — validées au stage.

## 1d. Rectificatif JORT n° 26 du 17/04/1981, p. 844 — VÉRIFIÉ (OCR, lecture du texte entier)
Corrige uniquement : art. 1 (dernier alinéa, « L'octroi de prestations… à d'autres catégories »), art. 11 (dernier alinéa : « Les décisions prises à ce sujet… »), art. 24 (alinéa « décès d'un enfant de plus de 2 ans… »), art. 43 (rétablit le dernier alinéa du carnet de soins), art. 45 d (renvoi « art. 52 avant-dernier alinéa »), art. 57 (renvoi « art. 25 »), art. 74 al. 1 et 2, art. 75 al. 1 (« pensions » au lieu de « pensions et allocations »), art. 78 al. 1. **Ne touche ni art. 18, ni 48, 49, 50.** (Les chiffres exacts de certains articles sont lus en OCR ; l'absence des art. 18/48-50 est établie.)

## 2. Modifications ultérieures — VÉRIFIÉ pour les 5 textes lus ; exhaustivité PROBABLE
Aucune ne modifie les art. 18, 45, 48, 49, 50 du régime ordinaire :
| Texte | JORT | Objet |
|---|---|---|
| Loi 89-73 du 2/09/1989 (en vigueur 1/10/1989) | n° 60, 5-8/09/1989, p. 1338-1339 (OCR) | Ajoute le **titre III** (art. 86-101) : régime agricole amélioré (cotisation 15 %, salaires réels, plafond 6 × SMAG 300 j, pension min ½ SMAG, art. 93 trimestre = salaire ≥ 50 × SMAG) ; renumérote art. 86-88 en 102-104. Autre régime. |
| Loi 95-102 du 27/11/1995 | n° 96, 1/12/1995, p. 2224 (texte) | Art. 74 al. 1 : demande de pension dans 5 ans. |
| Loi 96-66 du 22/07/1996 | n° 60, 26/07/1996, p. 1603-1604 (texte) | Art. 60, 61, 63, 69 (survivants). |
| Loi 97-61 du 28/07/1997 | n° 61, 1/08/1997, p. 1360 (texte) | Art. 41 al. 3 et 64. **Pas de modification de l'art. 50 ni de l'assiette vers 1997.** |
| Loi 2007-43 du 25/06/2007 | n° 51, 26/06/2007, p. 2198-2199 (texte) | Art. 64 d (fille orpheline), art. 64 « mineur » supprimé. |
Réforme de l'âge de 2019 : loi 2019-37 du 30/04/2019 (JORT n° 35, p. 1312-1315) modifie la loi 85-12 (secteur public, CNRPS), **pas** la loi 81-6 ; aucun texte de 2019 touchant l'art. 48 a) trouvé → **âge 60 inchangé : probable** (non prouvé par un visa de 2025). Loi 2002-32 du 12/03/2002 : régime distinct (certaines catégories, femmes rurales), non lu. Le catalogue interrogé ne remonte aucun autre modificatif (recherches : « loi n° 81-6 », « régimes de sécurité sociale dans le secteur agricole », variantes AR/FR, 1982-2025).

## 3. « Base de 180 jours » — TEXTE TROUVÉ (par déduction, art. 18 et 50)
Art. 18 : assiette = SMAG × **45 j par trimestre = 180 j par an** ; art. 50 : salaire de référence = SMAG × **300 j** × coefficient moyen. Les 180 j sont donc la durée **forfaitaire des cotisations** (4 × 45), les 300 j celle du **salaire de référence**. Aucun texte ne parle de « 180 jours » en tant que tel ni d'un rapport 300/180 appliqué à des salaires déclarés : un tel rapport n'a **pas de base légale** ; le modèle ne doit pas gonfler des salaires de base de 300/180.

## Règle de calcul proposée (pseudo-formule)
```
trimestre cotisé  = période ≥ 45 j chez un même employeur (art. 18)
coef(q)           = 1 (ordinaire) | 1,5 (spécialisé, probable) | 2 (qualifié)   # selon qualification déclarée
cotisation(q)     = 6,45 % × SMAG_jour × 45 × coef(q)           # forfaitaire, sans plafond/plancher
coef_moyen        = moyenne des coef sur les 3 ou 5 années précédant l'ouverture (pondération par trimestres : hypothèse)
sal_ref           = SMAG_jour × 300 × max(coef_moyen_3ans, coef_moyen_5ans)   # la plus avantageuse
N                 = trimestres cotisés ou assimilés (art. 45)
éligible          = age >= 60 ET N >= 40 ET cessation d'activité assujettie
taux              = min(0,80 ; 0,40 + 0,005 × (N − 40))
pension_annuelle  = taux × sal_ref        # pas de plancher textuel pour le régime ordinaire
```
(Le « max » ne porte que sur le coefficient moyen, le SMAG étant celui de la date de liquidation — le texte ne précise pas la date du SMAG : **indécidable**, hypothèse : SMAG en vigueur.) Le modèle actuel moyenne des **salaires** de base : écart de nature (la loi raisonne en SMAG × coefficient, pas en salaires réels).

## Reports
- Arabe : art. 18 et 49-50 lus en OCR seulement ; relecture à l'image si citation publiée.
- 2007-43, 95-102, 96-66, 97-61 lus au texte (pas d'image) ; 89-73 en OCR ; 2002-32 et décrets d'application ultérieurs (revalorisation, SMAG) non lus.
- Vérifier qu'aucun texte 2008-2025 modifie la loi 81-6 (visas de textes récents de la CNSS).
## Lacunes
- Pondération du coefficient moyen (par trimestre ou par an) et date du SMAG appliqué : non précisées par la loi ; pratique CNSS à documenter (circulaire).
- Pension minimale 0,4 SMAG du modèle : sans texte (ordinaire).
- Coefficient « 1/5 » : confirmer 1,5 (corrigendum éventuel, décret ou pratique CNSS).
- Le catalogue JORT ne retourne aucun texte à la requête plein texte « salariés agricoles » ; recherche par titre seulement.
