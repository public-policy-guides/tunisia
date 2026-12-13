# Vocabulaire arabe des comptes nationaux (pages « comptes ») : proposition

État : **proposition du terminologue, 2026-12-06**. Rien n'est appliqué : ni les CSV de `site/fr/`, ni
`glossaire.yml`, ni les `.qmd`, ni le backlog n'ont été touchés. C'est un préalable à la traduction des
pages générales `compte-apu`, `compte-secteurs`, `correspondance-comptes`, `sommaire-comptes`,
`series-longues` et `vue-comptes` (voir `backlog-edition-ar.md` et le § 5 de `lot-d-titres-parties-ar.md`).
Tout reste **à relire par un arabophone**.

**Suite (2026-12-06).** Les choix à trancher (القومي/الوطني, الإجمالي/الخام, الأداءات/الضرائب)
sont soumis au relecteur : `relecture-ar-comptes.md`. Les libellés sont versés dans la table
`site/ar/libelles-comptes.csv`, qui fait désormais foi (cette note en reste la justification).
Notices `sna2008-ar` et `imfgfsm2014-ar` ajoutées à `site/ar/references.json` ; l'annuaire se
cite par la clé existante `ins-annuaire`.

## Sources arabes trouvées (à verser au catalogue : demande au bibliographe)

| Clé proposée | Document | URL | Ce qu'il apporte |
|---|---|---|---|
| `ins-annuaire-2019-2023` | INS, *Annuaire statistique de la Tunisie 2019-2023* / النشرية الإحصائية السنوية لتونس 2019-2023, **bilingue fr/ar**, chap. 17 « Les comptes de la nation / الحسابات الوطنية », p. 277-288 | https://www.ins.tn/sites/default/files-ftp3/files/publication/pdf/annuaire-2023avec%20lien.pdf (page : https://www.ins.tn/ar/publication/alnshryt-alahsayyt-alsnwyt-ltwns-2019-2023-0) | **Seule source INS en arabe où libellé français et libellé arabe se font face** : agrégats, secteurs, ressources/emplois, compte des opérations avec l'extérieur (opérations D et F). Source de premier rang. |
| `ins-portail-ar` (ou notice « page web ») | INS, site arabe, rubrique الحسابات الوطنية, tableaux 72 à 76 (consultés le 6/12/2026) | https://www.ins.tn/ar/statistiques/72 , …/73 , …/74 , …/76 | Libellés des tableaux en ligne : إجمالي تكوين رأس المال الثابت, الدخل القومي المتاح الإجمالي, secteurs. **Rédaction irrégulière** (voir les remarques). |
| `sna2008-ar` | Nations unies et al., *نظام الحسابات القومية 2008*, version arabe de travail (WC, PDF de 887 pages, 2015) | https://unstats.un.org/unsd/nationalaccount/docs/SNA2008ArabicWC.pdf (annoncée comme « Arabic Preliminary version » sur https://unstats.un.org/unsd/nationalaccount/sna2008.asp) | Annexe 1, section B (hiérarchie des classifications et des codes S, P, NP, D, F, B), **p. PDF 802-813** ; tableau 2.1 (§ 2.86, p. PDF 93) ; sommaire des chapitres 7 à 14 (p. PDF 17-31). La clé `sna2008` existante désigne l'édition anglaise. |
| `imfgfsm2014-ar` | FMI, *دليل إحصاءات مالية الحكومة 2014*, édition arabe | https://www.imf.org/external/Pubs/FT/GFS/Manual/2014/GFSM_2014_ARA.pdf | Sous-secteurs des administrations (الحكومة المركزية, صناديق الضمان الاجتماعي, الحكومات المحلية), المساهمات/المنافع الاجتماعية, التحويلات الرأسمالية. La clé `imfgfsm2014` existante désigne l'édition anglaise. |

Sources déjà au catalogue, reprises : JORT arabe, corpus OCR de `../../tunisia-data/data/raw/jort-ocr/`
(lois de finances 2012, 2012 complémentaire, 2013 ; sommaires 2010-2013 ; lois de règlement), et la
clé `lf-2013` (loi n° 2012-27, LF 2013).

**Lecture des PDF.** La couche texte de l'annuaire, du SCN arabe et du MSFP arabe inverse les ligatures
lam-alif (« االستهالك » pour « الاستهلاك », « اإلنتاج » pour « الإنتاج ») et, dans le MSFP, d'autres
ligatures (« احلكومة » pour « الحكومة »). Les termes ci-dessous sont **rétablis dans l'orthographe
normale** ; aucune lettre n'a été changée au-delà de cette correction.

**Ce qui n'existe pas.** L'INS ne publie **pas d'édition arabe des *Comptes de la nation*** : la page
arabe de la publication (https://www.ins.tn/ar/publication/alhsabat-alwtnyt-2021-2025) renvoie au même
PDF français (`Rapport_CNAT_2021_2025.pdf`, identique octet pour octet à celui de `tunisia-data`) ; les
19 éditions de `tunisia-data` n'ont aucune ligne arabe. Les comptes de secteur (séquence complète,
opérations D détaillées) **n'ont donc aucun libellé arabe officiel tunisien** : pour eux, la source de
rang le plus haut est le SCN 2008 arabe, adapté aux usages tunisiens attestés (JORT, annuaire INS).

## Règles de choix appliquées

1. **L'INS fait foi** quand il donne un libellé arabe en regard du français (annuaire, chap. 17), y
   compris contre le SCN arabe (rédigé dans un arabe du Machrek : الحكومة العامة, الأسر المعيشية,
   الاستخدامات…).
2. **Le JORT fait foi pour les impôts** (règle du 4/10/2026) : « impôts » générique = **الأداءات** ; les
   impôts nommés gardent leur nom légal (الأداء على القيمة المضافة, المعاليم الديوانية, المعلوم على
   الاستهلاك…). L'annuaire de l'INS suit la même règle (« الأداءات الصافية من الدعم » pour « impôts
   indirects nets de subventions »). Les codes D.2, D.21, D.5, D.91 du SCN arabe (ضرائب) sont donc
   rendus par الأداءات.
3. **الحسابات الوطنية, jamais القومية** (décision prise) ; par cohérence, l'adjectif « national » des
   agrégats est rendu **الوطني** alors que l'INS écrit الدخل القومي, الادخار القومي (écart signalé
   plus bas, à trancher).
4. **« brut »** : الإجمالي pour les agrégats et soldes (INS : الناتج المحلي الإجمالي, الدخل القومي
   المتاح الإجمالي, تكوين رأس المال الثابت الإجمالي ; SCN arabe : B1g…B8g « الإجمالي ») ; l'INS écrit
   cependant **الادخار الخام**, gardé pour l'épargne.
5. Statuts : **vérifié** = forme lue dans une source citée (page indiquée) avec le même sens ;
   **probable** = forme construite à partir de termes vérifiés, ou attestée seulement au SCN/MSFP arabe
   alors que l'usage tunisien peut différer ; **à vérifier** = proposition du terminologue sans
   attestation.

Abréviations des sources : **INS-A** annuaire 2019-2023 (page imprimée = page PDF) ; **INS-P** portail
arabe (n° de tableau) ; **SCN** SCN 2008 arabe (page PDF) ; **MSFP** GFSM 2014 arabe ; **J** corpus OCR
du JORT arabe ; **G** `glossaire.yml`.

## 1. Comptes (colonne `compte`, et libellés de compte de `libelle_scn2008`)

Douze valeurs distinctes dans les CSV, dont trois variantes d'écriture ; dix comptes à nommer.

| fr | code | ar proposé | source | statut | remarque |
|---|---|---|---|---|---|
| Compte de production | I | حساب الإنتاج | SCN p. 93 (tableau 2.1, § 2.86) ; p. 13 (chap. 6) | vérifié | |
| Compte d'exploitation | II.1.1 | حساب الاستغلال | — (équivalent SCN : « حساب توليد الدخل », p. 17, chap. 7) | à vérifier | L'INS (base 1997 et 2015) garde le compte d'exploitation de la tradition française ; « الاستغلال » est l'usage maghrébin d'« exploitation » (G : « فائض الاستغلال »). Variante sûre : « حساب توليد الدخل ». |
| Compte d'affectation des revenus primaires | II.1.2 | حساب تخصيص الدخل الأولي | SCN p. 17 (chap. 7, « حساب تخصيص الدخل الأولي ») | vérifié | Le lot D proposait « مداخيل » pour « revenus » ; le SCN garde le singulier. |
| Compte de distribution secondaire du revenu | II.2 | حساب التوزيع الثانوي للدخل | SCN p. 19 (chap. 8) | vérifié | |
| Compte d'utilisation du revenu disponible | II.4.1 | حساب استعمال الدخل المتاح | SCN p. 22 (chap. 9 : « استخدام … الدخل المتاح للتصرف به ») ; INS-A p. 277 (« الاستعمالات ») | probable | « استعمال » aligné sur l'INS (emplois = الاستعمالات) ; le SCN écrit « استخدام ». |
| Compte de revenu (base 1983) | — | حساب الدخل | — | probable | Libellé des éditions en base 1983 (`compte-couverture-controles-echec.csv`). |
| Compte de capital | III.1 | حساب رأس المال | SCN p. 23 (chap. 10) | vérifié | |
| Compte financier | III.2 | الحساب المالي | SCN p. 26 (chap. 11) ; G `compte-financier` | vérifié | G a la même forme (provisoire). |
| Compte extérieur des biens et services (variante « Compte extérieur Biens & Services ») | V.I | الحساب الخارجي للسلع والخدمات | SCN p. 31 (titre du chap. 14) ; p. 101 (§ 2.132) | vérifié | L'INS-A (p. 287-288) ne présente qu'un « compte des opérations avec l'extérieur » (« حساب العمليات مع الخارج »), voir § 7. |
| Compte extérieur des revenus primaires | V.II (partie) | الحساب الخارجي للدخل الأولي | SCN p. 521 (« الميزان الخارجي للدخل الأولي »), p. 734 (« حساب التوزيع الخارجي للدخل الأولي ») | probable | Le SCN réunit revenus primaires et transferts courants en un seul compte ; l'INS les sépare. |
| Compte extérieur des transferts courants | V.II (partie) | الحساب الخارجي للتحويلات الجارية | SCN p. 809 (« التحويلات الجارية ») | probable | Construit. |
| Production ou Compte extérieur Biens & Services | — | حساب الإنتاج أو الحساب الخارجي للسلع والخدمات | composé des lignes ci-dessus | probable | Libellé de rattachement ambigu de la source (P.1/P.7 selon le secteur) ; à rendre littéralement. |

## 2. Côtés, niveaux, colonnes récurrentes

| fr | code | ar proposé | source | statut | remarque |
|---|---|---|---|---|---|
| ressources | — | الموارد | INS-A p. 288 (« Ressources / الموارد ») ; SCN p. 93 (tableau 2.1) | vérifié | |
| emplois | — | الاستعمالات | INS-A p. 287 (« Emplois / الاستعمالات ») ; INS-A p. 277 (« مجموع الموارد والاستعمالات ») | vérifié | Le SCN écrit « الاستخدامات » (p. 93) : l'INS fait foi. |
| Total ressources – emplois | — | مجموع الموارد والاستعمالات | INS-A p. 277 | vérifié | |
| secteur (niveau) | — | القطاع | SCN p. 11 (chap. 4) | vérifié | |
| sous-secteur | — | القطاع الفرعي | SCN p. 11 (« القطاعات الفرعية ») | vérifié | |
| dont | — | منها | INS-A p. 285 (« dont logement / منها سكن ») | vérifié | |
| Total | — | المجموع | INS-A p. 287-288 (« المجموع », « مجموع الاستعمالات ») | vérifié | |
| Total financier | — | المجموع المالي | INS-A p. 287-288 | vérifié | |
| Ajustement | — | التعديلات | INS-A p. 287 | vérifié | |
| BS (colonne « biens et services » du TEE) | — | السلع والخدمات | INS-A p. 277 | vérifié | |
| consolidé (S13 consolidé) | — | الموحَّد | SCN p. 10 (« التوحيد », sommaire du chap. 3 : consolidation) | probable | « مجمَّع » serait « agrégé » : à éviter. |
| prix courants | — | الأسعار الجارية | INS-A p. 277 | vérifié | (titres de tableaux) |
| millions de dinars (MD) | — | مليون دينار | INS-A p. 277 (« الوحدة: مليون دينار ») | vérifié | |

## 3. Secteurs institutionnels (codes S et codes internes des CSV)

| fr | code | ar proposé | source | statut | remarque |
|---|---|---|---|---|---|
| Secteur institutionnel | — | القطاع المؤسسي | SCN p. 3, 11 | vérifié | G `secteur-institutionnel` identique (provisoire). |
| Économie totale | S1 | مجموع الاقتصاد | SCN p. 802 (« مجموع الاقتصاد (S1) ») | vérifié | |
| Sociétés non financières (`snf`) | S11 | الشركات غير المالية | INS-A p. 280-281 (« Sociétés non financières / شركات غير مالية ») ; SCN p. 802 ; MSFP | vérifié | |
| Sociétés financières (`sf`) | S12 | الشركات المالية | SCN p. 802 (S12) ; MSFP ; BCT dans INS-A p. 247 (« شركات … مالية ») | probable | L'INS-A écrit « Institutions financières / مؤسسات مالية » (p. 280-281) : son libellé français diffère de celui des CSV. Si l'on suit le libellé INS, « المؤسسات المالية ». |
| Administrations publiques (`apu`) | S13 | الإدارات العمومية | INS-A p. 281 (« Administration publique / الإدارات العمومية ») ; INS-A p. 280 (« الإدارة العمومية ») ; INS-P 74 | vérifié | Le SCN et le MSFP écrivent « الحكومة العامة » (usage du Machrek) : l'INS fait foi. Pluriel retenu (FR au pluriel). |
| Administration centrale (`apu_centrale`) | S1311 | الإدارة المركزية | J (« الإدارة المركزية », 4 occ., sommaires) ; INS-A p. 247 (BCT : « الحكومة المركزية ») ; SCN p. 805 (« الحكومة المركزية ») | probable | Terme administratif tunisien attesté au JORT, mais pas dans un tableau de comptes nationaux. |
| Collectivités locales (`apu_locale`) | S1313 | الجماعات المحلية | J (98 occ.) ; G `collectivite-locale` (« الجماعة المحلية ») | vérifié | Terme légal ; SCN « الحكومة المحلية », MSFP « الحكومات المحلية ». |
| Administrations de sécurité sociale (`apu_secu`) | S1314 | الصناديق الاجتماعية | J (LF 2013, art. 32, intertitre « … تجاه الصناديق الاجتماعية ») ; MSFP (« صناديق الضمان الاجتماعي ») ; SCN p. 805 (« الضمان الاجتماعي للحكومة العامة ») | probable | Variante plus explicite : « صناديق الضمان الاجتماعي » (MSFP). |
| Ménages (`menages`) | S14 | الأسر | INS-A p. 280-281 (« Ménages / الأسر ») ; INS-P 74 | vérifié | SCN et MSFP : « الأسر المعيشية ». |
| Institutions sans but lucratif au service des ménages (`isbl`) | S15 | المؤسسات غير الهادفة للربح التي تخدم الأسر | INS-A p. 283 (« Activités des organisations associatives / المؤسسات غير الهادفة للربح التي تخدم الأسر ») ; SCN p. 806 (S15) | vérifié | |
| Reste du monde (`rdm`) | S2 | بقية العالم | SCN p. 806 (« بقية العالم (S2) ») ; MSFP | vérifié | L'INS dit « الخارج » dans « حساب العمليات مع الخارج ». |

## 4. Opérations sur produits (P) et actifs non produits (NP)

| fr | code | ar proposé | source | statut | remarque |
|---|---|---|---|---|---|
| Production (des biens et services) | P.1 | الإنتاج (إنتاج السلع والخدمات) | SCN p. 806 (« الإنتاج (المخرجات) (P1) ») | vérifié | |
| Production des biens et services marchands / Production marchande | P.11 | الإنتاج المسوَّق | INS-A p. 283 (« Activités marchandes / الأنشطة المسوقة ») ; SCN p. 806 (« مخرج سوقي ») | probable | Adjectif INS « مسوّق » ; le SCN dit « سوقي ». |
| Production non marchande / des services non marchands | P.13 | الإنتاج غير المسوَّق | INS-A p. 283 (« Activités non marchandes / الأنشطة غير المسوقة ») | probable | |
| Production de SIFIM | P.1 | إنتاج خدمات الوساطة المالية المقاسة بصورة غير مباشرة | SCN p. 851 (« خدمات الوساطة المالية المقاسة بصورة غير مباشرة ») | vérifié | SIFIM = FISIM. |
| Production de services d'assurance | P.1 | إنتاج خدمات التأمين | SCN p. 22 (« خدمات التأمين وصناديق المعاشات التقاعدية ») | probable | |
| Consommation intermédiaire | P.2 | الاستهلاك الوسيط | SCN p. 806 (P2) ; SCN p. 93 | vérifié | |
| Dépense de consommation finale | P.3 | الإنفاق الاستهلاكي النهائي | SCN p. 806 (P3) | vérifié | L'INS ne donne que « الاستهلاك النهائي » / « جملة الاستهلاك النهائي » (INS-A p. 277). |
| Consommation finale (agrégat) | P.3/P.4 | الاستهلاك النهائي | INS-A p. 277, 280 | vérifié | G `consommation-finale` identique. |
| Formation brute de capital fixe | P.51g | تكوين رأس المال الثابت الإجمالي | INS-A p. 285 (titre du tableau 17.14) ; SCN p. 807 (« تكوين رأس المال الثابت الإجمالي (P51g) ») | vérifié | **L'INS varie** : « تكوين رأس المال الثابت » sans adjectif (INS-A p. 277-282), « إجمالي تكوين رأس المال الثابت » (INS-P 73 et 76), « تكوين رأس المال الإجمالي الثابت » (INS-A p. 286). La forme retenue est la seule commune à l'INS et au SCN. **Écart avec G**, voir plus bas. |
| Formation brute de capital | P.5 | تكوين رأس المال | INS-A p. 281 (« Formation brute de capital / تكوين رأس المال ») | vérifié | |
| Variation de stocks | P.52 | تغيّر المخزون | INS-A p. 277 (« Variations de stocks / تغير المخزون ») | vérifié | SCN : « تغيرات في المخزونات ». |
| Exportations de biens et services | P.6 | صادرات السلع والخدمات | INS-A p. 277, 287 ; SCN p. 807 | vérifié | |
| Exportations de biens | P.61 | صادرات السلع | INS-A p. 287 ; SCN p. 807 | vérifié | |
| Exportations de services | P.62 | صادرات الخدمات | INS-A p. 287 ; SCN p. 807 | vérifié | |
| Importations de biens et services | P.7 | واردات السلع والخدمات | INS-A p. 277, 288 ; SCN p. 807 | vérifié | |
| Importations de biens | P.71 | واردات السلع | INS-A p. 288 | vérifié | |
| Importations de services | P.72 | واردات الخدمات | INS-A p. 288 | vérifié | |
| Acquisitions moins cessions d'actifs non produits | NP | اقتناء الأصول غير المنتجة مطروحًا منه التفويت فيها | SCN p. 807 (« الاستحواذ ناقص التصرف في الأصول غير المنتجة (NP) ») ; SCN p. 24-25 | probable | « التفويت » est le terme tunisien de la cession (G `cession-participations-publiques`). Forme littérale du SCN possible. |
| Actifs non produits | NP | الأصول غير المنتجة | SCN p. 807, 24 | vérifié | |

## 5. Opérations de répartition (D)

| fr | code | ar proposé | source | statut | remarque |
|---|---|---|---|---|---|
| Rémunération des salariés | D.1 | تأجير الأجراء | J (« الأجراء », 13 occ.) ; G (« التأجير », `remunerations-publiques`) ; SCN p. 808 (« تعويضات العاملين/المستخدمين (D1) ») ; INS-A p. 287-288 (« الأجور ») | à vérifier | L'INS-A rend D.1 du compte extérieur par « الأجور » (trop étroit) ; le SCN par « تعويضات العاملين » (usage du Machrek). |
| Salaires et traitements bruts | D.11 | الأجور والمرتبات الخام | SCN p. 18 (« الأجور والمرتبات ») ; G `salaire-brut` (« الأجر الخام ») | probable | |
| Cotisations sociales à la charge des employeurs | D.12 | المساهمات الاجتماعية المحمولة على المؤجر | J, LF 2013 (`lf-2013`), art. 32 : « المساهمات المحمولة على الأعوان وتلك المحمولة على المؤجر » | vérifié | SCN : « مساهمات أرباب العمل الاجتماعية » ; G emploie aussi « مساهمة الأعراف » (`prise-en-charge-contribution-patronale`). |
| Impôts sur la production et les importations | D.2 | الأداءات على الإنتاج والتوريد | règle JORT ; J (« عند التوريد », 18 occ.) ; SCN p. 808 (« الضرائب على الإنتاج والواردات ») | probable | « التوريد » est le terme fiscal du JORT ; l'INS dit « واردات » pour les flux de produits (P.7). |
| Impôts sur les produits | D.21 | الأداءات على المنتجات | règle JORT ; SCN p. 808 | probable | |
| TVA (non déductible) | D.211 | الأداء على القيمة المضافة (غير القابل للطرح) | J (« الأداء على القيمة المضافة », 68 occ.) ; J (« القابلة للطرح ») | vérifié (nom) / probable (qualificatif) | Nom légal. SCN : « ضريبة القيمة المضافة ». |
| Droits et impôts sur les importations (hors TVA) | D.212 | المعاليم والأداءات على التوريد (باستثناء الأداء على القيمة المضافة) | J (« المعاليم الديوانية », 33 occ. ; « المعاليم الديوانية عند التوريد ») ; SCN p. 808 | probable | |
| Impôts sur les exportations | D.213 | الأداءات على التصدير | J (« عند التصدير ») ; SCN p. 808 | probable | |
| Autres impôts sur les produits | D.214 | أداءات أخرى على المنتجات | SCN p. 808 | probable | |
| Autres impôts sur la production | D.29 | أداءات أخرى على الإنتاج | SCN p. 808 (« الضرائب الأخرى على الإنتاج (D29) ») | probable | |
| Subventions | D.3 | الدعم | INS-A p. 283 (« Impôts indirects nets de subventions / الأداءات الصافية من الدعم ») ; G `compensation-des-prix`, `subvention-directe` | vérifié | SCN : « الإعانات ». |
| Subventions sur les produits | D.31 | الدعم على المنتجات | INS-P 72 (« الضرائب صافي الإعانات على المنتجات ») ; SCN p. 808 | probable | |
| Subventions sur la production (autres subventions) | D.39 | دعم آخر على الإنتاج | SCN p. 808 (« إعانات أخرى على الإنتاج (D39) ») | probable | |
| Impôts moins subventions (sur les produits) | D.2-D.3 ; D.21-D.31 | الأداءات الصافية من الدعم (على المنتجات) | INS-A p. 283-284 | vérifié | **Écart avec G**, voir plus bas. |
| Impôts moins subventions sur la production | D.29-D.39 | الأداءات الصافية من الدعم على الإنتاج | construit sur INS-A p. 283 | probable | |
| Revenus de la propriété | D.4 | مداخيل الملكية | SCN p. 808 (« دخل الملكية (D4) ») ; INS-A p. 280 (« مداخيل العوامل ») | probable | Pluriel « مداخيل », usage de l'INS. |
| Intérêts | D.41 | الفوائض | INS-A p. 287-288 (« Intérêts reçus / الفوائض المستلمة », « Intérêts versés / الفوائض المدفوعة ») ; J (« الفوائض العادية وفوائض التأخير », LF 2013) | vérifié | Usage tunisien ; SCN : « الفائدة ». |
| Correction SIFIM | D.41 | تصحيح خدمات الوساطة المالية المقاسة بصورة غير مباشرة | SCN p. 851 | probable | |
| Revenus distribués des sociétés | D.42 | المداخيل الموزعة للشركات | INS-A p. 287 (« Dividendes & autres revenus / المرابيح ومداخيل أخرى ») ; SCN p. 808 (« دخل الشركات الموزع (D42) ») | probable | Dividendes = « المرابيح » (INS-A). |
| Revenus de la propriété attribués aux assurés | D.44 | مداخيل الملكية الراجعة للمؤمَّن لهم | SCN p. 19 (« دخل الاستثمار الذي يعزى لحاملي بوالص/وثائق التأمين ») | à vérifier | |
| Loyers (des terrains et gisements ; « loyers nets des terres et redevances ») | D.45 | الريوع (ريوع الأراضي والمكامن) | SCN p. 19 (« الريوع », « ريوع الأرض », « ريوع الأصول الجوفية ») | probable | Le SCN distingue « الريوع » (rente) de « الإيجارات » (location) : ne pas écrire « الكراء ». |
| Impôts courants sur le revenu et le patrimoine | D.5 | الأداءات الجارية على الدخل والثروة | règle JORT ; SCN p. 809 (« الضرائب الجارية على الثروة والدخل (D5) ») ; INS-A p. 287 (« Impôts directs / أداءات مباشرة ») | probable | J : « الأداءات المباشرة » (impôts directs). |
| Cotisations sociales (INS : contributions sociales) | D.61 | المساهمات الاجتماعية | G `cotisations-sociales` (valide) ; SCN p. 809 (« صافي المساهمات الاجتماعية (D61) ») ; MSFP | vérifié | |
| Prestations sociales autres que transferts sociaux en nature (INS : prestations sociales en espèces) | D.62 | المنافع الاجتماعية غير التحويلات الاجتماعية العينية (المنافع الاجتماعية النقدية) | SCN p. 809 (« المنافع الاجتماعية الأخرى بخلاف التحويلات الاجتماعية العينية (D62) ») ; MSFP ; G `prestation-monetaire` (« المنفعة النقدية ») | vérifié | Libellé court INS « en espèces » → « النقدية ». |
| Transferts sociaux en nature | D.63 | التحويلات الاجتماعية العينية | SCN p. 810 (D63) | vérifié | |
| Autres transferts courants | D.7 | التحويلات الجارية الأخرى | SCN p. 809 (D7) ; INS-A p. 287 (« تحويلات جارية ») | vérifié | |
| Primes nettes d'assurance-dommages | D.71 | صافي أقساط التأمين ضد الأضرار | INS-A p. 287-288 | vérifié | SCN : « صافي أقساط التأمين على غير الحياة ». |
| Indemnités d'assurance-dommages | D.72 | تعويضات التأمين ضد الأضرار | INS-A p. 287-288 (« منح التأمين ضد الأضرار », « منحة … ») ; SCN p. 809 (« مطالبات التأمين على غير الحياة ») | probable | L'INS écrit « منح/منحة », qui désigne ailleurs une subvention ou une indemnité de traitement : proposition « تعويضات ». À trancher. |
| Transferts courants entre administrations publiques | D.73 | التحويلات الجارية بين الإدارات العمومية | SCN p. 809 (« … بين وحدات الحكومة العامة (D73) ») + S13 ci-dessus | probable | |
| Coopération internationale courante | D.74 | التعاون الدولي الجاري | SCN p. 21, 809 | vérifié | |
| Transferts courants divers | D.75 | تحويلات جارية متنوعة | SCN p. 809 (D75) | vérifié | |
| Autres transferts courants divers | D.759 | تحويلات جارية متنوعة أخرى | SCN p. 809 (D759) | vérifié | |
| Transferts en capital | D.9 | التحويلات الرأسمالية | SCN p. 26, 811 ; MSFP | vérifié | INS-A : « تحويلات لرأس المال » (p. 281, 287-288). |
| Transferts en capital à recevoir (+) / à payer (−) | D.9r / D.9p | التحويلات الرأسمالية المستحقة القبض (+) / المستحقة الدفع (−) | SCN p. 811 (« مقبوضة/مستحقة », « مدفوعة ») ; INS-A p. 288 (« حسابات القبض أو الدفع ») | probable | |
| Impôts en capital | D.91 | الأداءات على رأس المال | règle JORT ; SCN p. 26 (« الضرائب الرأسمالية »), p. 811 | probable | |
| Aides à l'investissement (subventions d'investissement) | D.92 | منح الاستثمار | SCN p. 26 (« منح الاستثمار ») ; J (« منحة الاستثمار », 8 occ.) | vérifié | |
| Autres transferts en capital | D.99 | التحويلات الرأسمالية الأخرى | SCN p. 811 (D99p) | vérifié | |
| Transferts courants publics / privés (INS) | — | تحويلات جارية عمومية / خاصة | INS-A p. 287-288 | vérifié | |

## 6. Opérations financières (F)

| fr | code | ar proposé | source | statut | remarque |
|---|---|---|---|---|---|
| Or monétaire et DTS | F.1 | الذهب النقدي وحقوق السحب الخاصة | INS-A p. 288 ; SCN p. 811 | vérifié | INS-A écrit « الخاص » (coquille). |
| Numéraire et dépôts | F.2 | العملة والودائع | INS-A p. 287-288 ; SCN p. 811 | vérifié | |
| Titres de créance | F.3 | سندات الدين | SCN p. 811 ; MSFP | vérifié | |
| Crédits | F.4 | القروض | INS-A p. 287 ; SCN p. 811 | vérifié | |
| Actions et titres d'OPC | F.5 | الأسهم وصناديق الاستثمار المشترك | INS-A p. 287-288 | vérifié | SCN : « حصص وأسهم صندوق الاستثمار ». |
| Provisions techniques d'assurance | F.6 | الاحتياطيات الفنية للتأمين | MSFP (« الاحتياطيات الفنية للتأمين على غير الحياة ») ; SCN p. 812 (« مخصصات فنية للتأمين ») | probable | Le code des assurances tunisien pourrait dire « المدخرات الفنية » : non lu. |
| Autres comptes à recevoir ou à payer | F.8 | حسابات القبض أو الدفع الأخرى | INS-A p. 287-288 | vérifié | |
| Variations des créances / des dettes | — | تغيّرات المستحقات / تغيّرات الديون | INS-A p. 287 (« تغييرات الديون مع الخارج »), p. 288 (« تغييرات الدين ») | probable | L'INS rend « créances » par « الديون » (sens inversé) ; « المستحقات » (INS-A p. 247, BCT : « مستحقات على … ») est plus juste. |

## 7. Soldes (B) et agrégats

| fr | code | ar proposé | source | statut | remarque |
|---|---|---|---|---|---|
| Valeur ajoutée brute | B.1g | القيمة المضافة الإجمالية | SCN p. 813 (« القيمة المضافة الإجمالية (B1g) ») ; INS-P 72 (« إجمالي القيمة المضافة ») | vérifié | G : « القيمة المضافة (الخام) », écart. |
| Revenu d'exploitation (INS) | B.2g/B.3g | فائض الاستغلال الإجمالي / الدخل المختلط | G `revenu-exploitation-mixte` ; SCN p. 813 (« فائض التشغيل الإجمالي (B2g) », « الدخل المختلط الإجمالي (B3g) ») | probable | « الاستغلال » maghrébin pour « التشغيل » du SCN. |
| Solde des revenus primaires / Revenu national | B.5g | رصيد الدخل الأولي الإجمالي / الدخل الوطني الإجمالي | SCN p. 813 (« ميزان الدخل الأولي الإجمالي / الدخل القومي الإجمالي (B5g) ») ; INS-A p. 280 (« Revenu national / الدخل القومي الإجمالي ») | probable | « رصيد » pour « solde » (INS-A p. 279 : « Solde extérieur / الرصيد الخارجي ») ; وطني, voir règle 3. |
| Revenu disponible brut | B.6g | الدخل المتاح الإجمالي | INS-A p. 280 (« Revenu national disponible brut / الدخل القومي المتاح الإجمالي ») ; SCN p. 813 | vérifié | **Écart avec G** (« الخام »). |
| Revenu national disponible brut | B.6g (S1) | الدخل الوطني المتاح الإجمالي | INS-A p. 280 (« الدخل القومي المتاح الإجمالي ») | vérifié (forme INS : القومي) | Écart G (« الخام ») et règle 3. |
| Revenu disponible ajusté | B.7g | الدخل المتاح المعدَّل الإجمالي | SCN p. 813 (B7g) ; SCN p. 20 | vérifié | |
| Épargne brute | B.8g | الادخار الخام | INS-A p. 281 (note du tableau 17.9 : « الإدخار الخام ») ; SCN p. 813 (« الادخار الإجمالي ») | vérifié | L'INS fait foi (« الخام »). |
| Épargne nationale brute | B.8g (S1) | الادخار الوطني الخام | INS-A p. 280-281 (« Epargne nationale (brut) / الإدخار القومي (الخام) ») ; G `epargne-nationale-brute` | vérifié (forme INS : القومي) | |
| Capacité ou besoin de financement | B.9 | القدرة أو الحاجة إلى التمويل | INS-A p. 281 (« القدرة (+) أو الحاجيات (−) من التمويل »), p. 288 (« القدرة و الحاجيات على التمويل ») ; G (« القدرة على التمويل أو الحاجة إليه ») | probable | L'INS a deux rédactions ; la forme G est correcte et compatible. Le SCN dit « صافي الإقراض / صافي الاقتراض ». |
| Solde des créances et dettes | B.9f | رصيد المستحقات والديون | INS-A p. 281 (« فارق التداين والديون المطالب بها »), p. 287 (« حصيلة الديون والقروض ») | à vérifier | Les deux rédactions INS sont peu claires et se contredisent. |
| Écart statistique | B.9 − B.9f | التباين الإحصائي | SCN p. 618 (« التباين الإحصائي ») | vérifié | |
| Solde des échanges extérieurs de biens et services | B.11 | رصيد المبادلات الخارجية من السلع والخدمات | INS-A p. 279 (« Solde extérieur / الرصيد الخارجي ») ; SCN p. 813 (« الميزان الخارجي للسلع والخدمات (B11) ») | probable | Forme SCN acceptable. |
| Solde des opérations courantes avec l'extérieur | B.12 | رصيد العمليات الجارية مع الخارج | INS-A p. 287 (« حساب العمليات مع الخارج ») ; SCN p. 813 (« الميزان الخارجي الجاري (B12) ») | probable | |
| Raccord financier | — | التسوية المالية | — | à vérifier | Ligne propre aux tableaux INS ; aucune attestation arabe. |
| Produit intérieur brut | B.1*g | الناتج المحلي الإجمالي | INS-A p. 277 ; G `pib` (valide) | vérifié | |
| Revenu national (brut) | — | الدخل الوطني الإجمالي | INS-A p. 280 (« الدخل القومي الإجمالي ») ; G `revenu-national-brut` (« الدخل الوطني الخام ») | vérifié (forme INS : القومي) | |
| Compte des opérations avec l'extérieur (INS) | — | حساب العمليات مع الخارج | INS-A p. 287 | vérifié | |

## 8. Correspondance des instruments (`correspondance-instruments.csv`)

Colonnes `famille`, `categorie`, `instrument` (les colonnes `institution`, `statut`, `modificatifs`,
`application` sont de la prose ou des clés, non traitées). Les codes F, F1…F8 et B9F de
`compte-secteurs-financier.csv` sont des codes, rendus par le § 6.

| fr | ar proposé | source | statut | remarque |
|---|---|---|---|---|
| famille `fiscal` | الجباية | J (« الجباية », 32 occ.) | probable | |
| famille `secu` | الضمان الاجتماعي | J ; G | probable | |
| famille `assistance` | المساعدة الاجتماعية | — | à vérifier | |
| famille `enseignement` | التعليم | G | probable | |
| famille `travail` | الشغل | J (« مجلة الشغل ») | probable | |
| famille `prix` | الأسعار | INS-A | probable | |
| famille `publiques` (entreprises) | المنشآت العمومية | G `entreprises-publiques` (provisoire) | probable | |
| catégorie Impôt | أداء | règle JORT | probable | |
| catégorie Cadre | الإطار القانوني | — | à vérifier | |
| catégorie Prestation contributive / non contributive | منفعة قائمة على الاشتراك / غير قائمة على الاشتراك | — | à vérifier | Aucun terme officiel lu. |
| catégorie Cotisation ; prestation contributive | اشتراك ؛ منفعة قائمة على الاشتراك | G `cotisation-assure` (« اشتراك المضمون ») | à vérifier | |
| catégorie Prestation en nature | منفعة عينية | SCN (« عينية ») ; G `prestation-non-monetaire` | probable | |
| catégorie Droit d'inscription ; exonération | رسوم التسجيل ؛ إعفاء | G `droits-inscription` | probable | |
| catégorie Prix administré ; subvention | سعر إداري ؛ دعم | G `prix-administre-cession`, `compensation-des-prix` | probable | |
| Taxe sur la valeur ajoutée | الأداء على القيمة المضافة | J | vérifié | |
| Droits de douane | المعاليم الديوانية | J | vérifié | |
| Droits de consommation | المعلوم على الاستهلاك | J (« المعلوم على الاستهلاك », LF 2012-2013) | vérifié | |
| Droits d'enregistrement et de timbre | معاليم التسجيل والطابع | J (27 occ.) | vérifié | |
| Impôt sur le revenu des personnes physiques | الضريبة على دخل الأشخاص الطبيعيين | J (44 occ.) ; G `irpp` | vérifié | |
| Impôt sur les sociétés | الضريبة على الشركات | J (56 occ.) | vérifié | |
| Impôt sur la fortune | الضريبة على الثروة | — | à vérifier | Aucune occurrence au corpus. |
| Impôts locaux (code de la fiscalité locale) | الأداءات المحلية (مجلة الجباية المحلية) | G `code-fiscalite-locale` (valide), `impot-local` (provisoire) | probable | |
| Collectivités locales : code des collectivités locales | الجماعات المحلية : مجلة الجماعات المحلية | J ; G | probable | |
| Code du travail | مجلة الشغل | usage légal | probable | Non relevé dans le corpus OCR. |
| Statut général des agents de l'État, des collectivités locales et des établissements publics administratifs | النظام الأساسي العام لأعوان الدولة والجماعات المحلية والمؤسسات العمومية ذات الصبغة الإدارية | G `epa`, `statut-particulier` | probable | Titre de la loi n° 83-112 à relire au JORT arabe. |
| Salaire minimum interprofessionnel garanti (SMIG) et agricole garanti (SMAG) | الأجر الأدنى المضمون لمختلف المهن والأجر الأدنى الفلاحي المضمون | G `smig`, `smag` (valides) | vérifié (G) | |
| Organisation des régimes de sécurité sociale | تنظيم أنظمة الضمان الاجتماعي | — | probable | Titre de la loi n° 60-30 à relire. |
| Pensions civiles et militaires | الجرايات المدنية والعسكرية | G (provisoire) | probable | |
| Pensions du secteur privé non agricole | جرايات القطاع الخاص غير الفلاحي | G (« جراية ») | probable | |
| Pensions des salariés agricoles | جرايات الأجراء في القطاع الفلاحي | G | probable | |
| Pensions des non-salariés | جرايات غير الأجراء | G | probable | |
| Prestations familiales du secteur privé | المنح العائلية في القطاع الخاص | G `prestations-familiales` (valide) | probable | |
| Assurance maladie | التأمين على المرض | — | probable | Titre de la loi n° 2004-71 à relire. |
| Accidents du travail et maladies professionnelles | حوادث الشغل والأمراض المهنية | G `accident-du-travail` (valide), `maladie-professionnelle` | probable | |
| Assistance médicale gratuite | المساعدة الطبية المجانية | G `amg1` (« بطاقة العلاج المجاني ») | à vérifier | |
| Programme national d'aide aux familles nécessiteuses | البرنامج الوطني لمساعدة العائلات المعوزة | G `pnafn` (valide) | vérifié (G) | |
| Programme AMEN SOCIAL | برنامج الأمان الاجتماعي | G `amen-social` (valide) | vérifié (G) | |
| Prix administrés et compensation | الأسعار الإدارية والدعم | G | probable | |
| Entreprises publiques : participations et tutelle de l'État | المنشآت العمومية : المساهمات العمومية وإشراف الدولة | J (« المساهمات والمنشآت والمؤسسات العمومية », loi 89-9) ; G `tutelle` (« سلطة الإشراف ») | probable | |
| Régimes d'incitation à l'investissement | أنظمة تشجيع الاستثمار | — | probable | |
| Enseignement / Enseignement scolaire / Enseignement supérieur / Enseignement supérieur privé | التعليم / التعليم المدرسي / التعليم العالي / التعليم العالي الخاص | G | probable | |
| Bourses scolaires | المنح المدرسية | G `bourse-scolaire` (valide) | vérifié (G) | |
| Bourse nationale et prêt universitaire | المنحة الوطنية والقرض الجامعي | G `bourse-nationale`, `pret-universitaire` (valides) | vérifié (G) | |
| Prêt universitaire des caisses de sécurité sociale | القرض الجامعي للصناديق الاجتماعية | G ; J (« الصناديق الاجتماعية ») | probable | |
| Cantines et foyers scolaires | المطاعم والمبيتات المدرسية | G `cantine-scolaire`, `foyer-scolaire` (valides) | probable | Pluriels construits. |
| Droits d'inscription scolaires et exonération | رسوم التسجيل المدرسي والإعفاء منها | G `droits-inscription` | probable | |
| Formation professionnelle initiale | التكوين المهني الأساسي | G (valide) | vérifié (G) | |
| Œuvres universitaires (restauration et logement des étudiants) | الخدمات الجامعية (الإطعام والسكن الجامعي) | G `oeuvres-universitaires`, `restauration-universitaire`, `hebergement-universitaire` | probable | |

## 9. Libellés d'état récurrents (contrôles, résidus, couverture)

Notions analytiques du dépôt, sans terme officiel : toutes **à vérifier**, proposées pour que les
tableaux arabes ne gardent pas de français.

| colonne | fr | ar proposé |
|---|---|---|
| `statut` (contrôles) | égal / égal aux arrondis près / écart / non calculable | متساوٍ / متساوٍ مع فارق التقريب / فارق / غير قابل للاحتساب |
| `statut` (résidus) | établi / plausible / écarté | ثابت / مرجَّح / مستبعَد |
| `hypothese` | périmètre / moment d'enregistrement / classement / restitutions / source du budget / définition (rapport stable) | النطاق / توقيت التسجيل (SCN p. 10 : « وقت القيد ») / التصنيف / الاسترجاعات / مصدر الميزانية / التعريف (نسبة مستقرة) |
| `controle` | consolidation / équilibre / solde / total / sous-secteurs − consolidé | التوحيد / التوازن / الرصيد / المجموع / القطاعات الفرعية − الموحَّد |
| `identite` | séquence B.1g… ; emplois = ressources ; solde reporté | تسلسل B.1g… ؛ الاستعمالات = الموارد ؛ الرصيد المُرحَّل |
| `couverture` | domicile / renvoi / solde / vide | موطن / إحالة / رصيد / فارغ |
| `nature` | lu / dont / financier / opération / solde / sans libellé | مقروء / منها / مالي / عملية / رصيد / دون تسمية |
| `contrepartie_statut` | sans objet / sans montant / marges publiées / établie | لا ينطبق / دون مبلغ / هوامش منشورة / ثابتة |
| `lien` | à valider | للتثبت |

## Écarts avec glossaire.yml

| entrée G (statut) | terme G | proposé ici | raison |
|---|---|---|---|
| `formation-brute-capital-fixe` (provisoire) | التكوين الخام لرأس المال الثابت | **تكوين رأس المال الثابت الإجمالي** | Forme G attestée nulle part (ni INS, ni SCN, ni MSFP). INS-A p. 285 et SCN p. 807 donnent la forme proposée ; l'INS emploie aussi « إجمالي تكوين رأس المال الثابت » (portail). Pas « الخام ». |
| `valeur-ajoutee-brute` (provisoire) | القيمة المضافة (الخام) | القيمة المضافة الإجمالية | SCN p. 813 ; INS-P 72 « إجمالي القيمة المضافة ». |
| `revenu-disponible-brut` (provisoire) | الدخل المتاح الخام | الدخل المتاح الإجمالي | INS-A p. 280. |
| `revenu-national-disponible-brut` (provisoire) | الدخل الوطني المتاح الخام | الدخل الوطني المتاح الإجمالي | INS-A p. 280 (avec « القومي »). |
| `revenu-national-brut` (provisoire) | الدخل الوطني الخام | الدخل الوطني الإجمالي | INS-A p. 280 (« الدخل القومي الإجمالي »). |
| `impots-produits-nets-subventions` (provisoire) | الضرائب على المنتجات صافية من الدعم | الأداءات الصافية من الدعم (على المنتجات) | INS-A p. 283 et règle JORT (الأداءات). |
| `capacite-besoin-financement` (provisoire) | القدرة على التمويل أو الحاجة إليه | compatible ; variante INS « القدرة أو الحاجيات من التمويل » | Pas de correction nécessaire ; `source_traduction` possible : `ins-annuaire-2019-2023`. |
| `epargne-nationale-brute` (provisoire) | الادّخار الوطني الخام | identique | Attesté par INS-A p. 280 (avec « القومي ») : peut recevoir `source_traduction`. |
| `consommation-finale`, `secteur-institutionnel`, `compte-financier`, `revenu-exploitation-mixte` (provisoires) | — | identiques | Attestés (INS-A ou SCN) : passage en `valide` possible après relecture, avec la clé de la source arabe une fois versée. |
| « national » : toutes les entrées ci-dessus | الوطني | الوطني | **L'INS écrit القومي** (الدخل القومي, الادخار القومي, INS-A p. 280-282 ; INS-P 74). La décision « الحسابات الوطنية » ne vise que l'intitulé des comptes : étendre « الوطني » aux agrégats est une **décision à confirmer**. |

Aucune entrée G n'existe pour : les noms des comptes (sauf `compte-financier`), les côtés, les secteurs
autres que la notion générique, les opérations D et F, les soldes B.5g, B.7g, B.9f, B.11, B.12, l'écart
statistique, les SIFIM.

## Reports et lacunes

- **Pas d'édition arabe des *Comptes de la nation*** (vérifié : PDF de la page arabe identique au
  français ; 19 éditions sans arabe). Les opérations de la séquence des comptes de secteur (D.4 à D.9
  détaillées, B.5g à B.9f) n'ont **aucun libellé arabe tunisien officiel** : elles reposent sur le SCN
  2008 arabe, version de travail (« preliminary »), traduction de qualité inégale (Machrek, coquilles,
  doublons : « مخرج سوقي », « تعويضات العاملين/المستخدمين »).
- **Annuaires antérieurs non lus** : les éditions précédentes de l'annuaire bilingue (1995-2001 à
  2018-2022, slugs `alnshryt-alahsayyt-alsnwyt-ltwns-*`) pourraient trancher les variantes INS (FBCF,
  B.9f, D.72) ; *Tunisie en chiffres* a une couche arabe non extractible (police HacenSaudiArabia en
  WinAnsi) et la page des comptes de l'édition 2022 lue est française.
- **INS incohérent** : FBCF (quatre rédactions), créances (« الديون »), D.72 (« منح/منحة »), B.9f (deux
  rédactions), « Administration publique » au singulier ou au pluriel, « Institutions financières »
  contre « Sociétés financières ». Les choix ci-dessus sont des arbitrages, à faire confirmer.
- **Corpus JORT restreint** (LF 2012-2013, sommaires 2010-2013, lois de règlement) : aucune occurrence
  de « الضريبة على الثروة », « المنافع الاجتماعية », « التحويلات », « مداخيل الملكية » ; la loi n° 60-30,
  la loi n° 83-112, la loi n° 2004-71 et le code des assurances (pour « provisions techniques ») n'ont pas
  été lus en arabe. Pistes : édition arabe de ces textes (pist.tn, legislation-securite.tn).
- **ESCWA non consultée** : son glossaire statistique arabe (et ses publications de comptes nationaux)
  pourrait départager « الاستغلال » / « التشغيل » et « رصيد » / « ميزان ». Non suivi faute de temps.
- **Paragraphes du SCN arabe** : la numérotation extraite est brouillée (« أ-33,3 » pour A1.xx) ; les
  citations donnent la **page PDF**, à convertir en paragraphes sur l'imprimé.
- **Termes restant « à vérifier »** : compte d'exploitation, D.1, D.44, B.9f, raccord financier, famille
  `assistance`, catégories `Cadre` et prestations (non) contributives, impôt sur la fortune, assistance
  médicale gratuite, et tout le § 9.
- **À transmettre au bibliographe** : verser `sna2008-ar`, `imfgfsm2014-ar`, `ins-annuaire-2019-2023`
  (et éventuellement une notice pour le portail arabe de l'INS) dans les `references.json` ; sans ces
  clés, aucune `source_traduction` ne peut être posée au glossaire.
- **Pour le rédacteur** : les libellés arabes devront entrer dans les registres (colonnes `*_ar` de
  `postes-comptables.csv`, `correspondance-comptes.csv`, `sommaire-comptes.csv`…) ou dans une table de
  correspondance code → libellé ; la clé naturelle est le code SCN (`code_scn`) et, pour les secteurs,
  le code interne (`snf`, `sf`, `apu_*`, `menages`, `isbl`, `rdm`).
