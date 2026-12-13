# Lot D : intitulés arabes des 9 parties (proposition)

État : **appliquée le 2026-12-05** à `structure-ar.yml` (§ 1 à 3 ; choix du § 0 retenus tels que
proposés ; parties sans volume arabe : volumes listés avec un lien vers le français). Reste **à
relire par un arabophone** ; suivi dans `docs/notes/backlog-edition-ar.md`.

Sources lues :

- `structure-fr.yml` (clé `parties:`), qui fait foi pour les intitulés et les `resume:` français ;
- `structure-ar.yml` (titres arabes des 11 volumes, repris tels quels) ;
- `glossaire.yml` du dépôt (termes arabes `ar.terme`) ;
- le corpus OCR du JORT arabe de `tunisia-data/data/raw/jort-ocr/` (lois de finances 2012, 2012
  complémentaire et 2013, sommaires 2010-2013) : c'est un corpus **restreint** ; un terme absent ne
  veut pas dire qu'il n'est pas attesté ailleurs ;
- le menu arabe du site de l'INS (`https://www.ins.tn/ar/statistiques/104`, consulté le 5/12/2026) ;
- `../../precis-socio-fiscal-tunisie/docs/notes/annexe-comptes-nation.md` § 7 (formes arabes
  « pressenties » des agrégats, non vérifiées sur une édition arabe des Comptes de la nation).

Légende des sources : **G** glossaire du dépôt (avec son statut) ; **J** JORT arabe (corpus OCR) ;
**I** INS, site arabe ; **P** précis arabe (texte des volumes) ; **à vérifier** : aucune attestation
trouvée, forme proposée par le terminologue.

## 0. Deux choix de vocabulaire à trancher d'abord

1. **Partie ≠ volume.** L'accueil arabe du précis appelle les volumes **الأجزاء** (« الأجزاء
   الستة »). Pour ne pas les confondre, les parties seraient des **أقسام** (sing. قسم). Les
   intitulés eux-mêmes n'en portent pas le mot (numérotation romaine seule, comme dans
   `structure-ar.yml`) ; le choix ne compte que pour la prose (page du plan, accueil).
2. **« Comptes nationaux » : الحسابات الوطنية.** Le glossaire (entrées `entreprises-publiques`,
   `fonds-de-securite-sociale`) et l'INS (rubrique « الحسابات الوطنية », publication « الحسابات
   الوطنية 2012-2016 ») l'emploient ; le précis arabe (`remunerations_publiques`) écrit aussi
   الحسابات القومية, que l'INS garde dans « الحسابات القومية الثلاثية ». Proposé : الحسابات الوطنية
   partout, et uniformiser le précis porté.

## 1. Les 9 parties

### I. Le cadre

- FR : `I. Le cadre`
- AR proposé : **`I. الإطار`**
- `resume` FR : « Les grandeurs contre lesquelles se lisent tous les volumes : la population, les
  comptes de la nation, les finances publiques. »
- `resume` AR : « المقادير التي تُقرأ على ضوئها كلّ الأجزاء: السكان، والحسابات الوطنية، والمالية
  العمومية. »

| Terme | AR | Source |
|---|---|---|
| population | السكان | I (rubrique « السكان », « التعداد العام للسكان والسكنى ») |
| comptes de la nation | الحسابات الوطنية | I ; G (dans des définitions, pas d'entrée propre) |
| finances publiques | المالية العمومية | J (1 occurrence) ; G (`taxe-finances-publiques`, provisoire) |
| grandeurs | المقادير | à vérifier |

### II. Les activités productives

- FR : `II. Les activités productives`
- AR proposé : **`II. الأنشطة المنتجة`**
- `resume` FR : « *Le compte de production.* La valeur ajoutée des branches d'activité, et ce que
  l'État y verse, y finance ou y tarifie. »
- `resume` AR : « *حساب الإنتاج.* القيمة المضافة لفروع النشاط، وما تدفعه الدولة فيها أو تموّله
  أو تضبط تعريفاته. »

| Terme | AR | Source |
|---|---|---|
| activités productives | الأنشطة المنتجة | à vérifier (« الأنشطة الاقتصادية » : J, 2 occ.) |
| compte de production | حساب الإنتاج | à vérifier (SCN 2008 arabe à consulter) |
| valeur ajoutée | القيمة المضافة | G `valeur-ajoutee-brute` (provisoire) ; I (« القيم المضافة ») ; J (dans « الأداء على القيمة المضافة ») |
| branches d'activité | فروع النشاط | à vérifier |
| tarifer | ضبط التعريفات | à vérifier |

### III. Les revenus du travail et de l'activité

- FR : `III. Les revenus du travail et de l'activité`
- AR proposé : **`III. مداخيل العمل والنشاط`**
- `resume` FR : « *La formation des revenus : compte d'exploitation, puis revenus de la
  propriété.* Les salaires et les rémunérations publiques, le revenu des entreprises individuelles
  et de l'informel, et les subventions sur les produits (la compensation). »
- `resume` AR : « *تكوين المداخيل: حساب الاستغلال، ثم مداخيل الملكية.* الأجور والتأجير في القطاع
  العمومي، ودخل المؤسسات الفردية والقطاع غير المنظّم، والدعم على المنتجات (منظومة الدعم). »

| Terme | AR | Source |
|---|---|---|
| revenus (pluriel) | المداخيل | J (60 occ. de « مداخيل ») ; le singulier الدخل : G (`revenu-disponible-brut`…, provisoire) |
| compte d'exploitation | حساب الاستغلال | à vérifier ; G `revenu-exploitation-mixte` (« فائض الاستغلال », provisoire) |
| revenus de la propriété | مداخيل الملكية | à vérifier (SCN arabe : « دخل الملكية » ?) |
| salaires | الأجور | J ; I (rubrique « الاجور ») |
| rémunérations publiques | التأجير في القطاع العمومي | G `remunerations-publiques` (« التأجير العمومي », provisoire) ; titre du volume : « الأجور في القطاع العام » |
| entreprise individuelle | المؤسسة الفردية | G `entreprise-individuelle-menage` (provisoire) |
| informel | القطاع غير المنظّم | G `secteur-informel` (valide) |
| subventions sur les produits | الدعم على المنتجات | G `impots-produits-nets-subventions` (« صافية من الدعم », provisoire) |
| la compensation | الدعم | G `compensation-des-prix` (valide) ; titre du volume |

Remarque : « compensation » et « subvention » se rendent tous deux par الدعم au glossaire ; d'où
la glose « منظومة الدعم » pour la parenthèse.

### IV. Impôts, cotisations et prestations

- FR : `IV. Impôts, cotisations et prestations`
- AR proposé : **`IV. الأداءات والمساهمات والمنافع`**
- `resume` FR : « *La distribution secondaire du revenu.* Ce que l'État, les collectivités et les
  caisses prélèvent sur les revenus, et ce qu'ils servent aux ménages en espèces : les impôts sur le
  revenu et le patrimoine, les impôts et les budgets locaux, les cotisations et les caisses de
  sécurité sociale qui les gèrent, les retraites et les prestations sociales. »
- `resume` AR : « *التوزيع الثانوي للدخل.* ما تقتطعه الدولة والجماعات المحلية والصناديق من
  المداخيل، وما تسديه للأسر نقدًا: الأداءات على الدخل وعلى الممتلكات، والجباية المحلية
  والميزانيات المحلية، والمساهمات وصناديق الضمان الاجتماعي التي تتصرّف فيها، وجرايات التقاعد
  والمنافع الاجتماعية. »

| Terme | AR | Source |
|---|---|---|
| impôts (générique) | الأداءات | J (règle du 4/10/2026 ; 40 occ. dans le corpus) |
| cotisations | المساهمات (الاجتماعية) | G `cotisations-sociales` (valide) ; titre du volume |
| prestations | المنافع (الاجتماعية) | G `prestation-monetaire` (provisoire) ; titre du volume ; P |
| distribution secondaire du revenu | التوزيع الثانوي للدخل | à vérifier (SCN arabe) |
| collectivités (locales) | الجماعات المحلية | G `collectivite-locale` (provisoire) ; J (98 occ.) |
| caisses de sécurité sociale | صناديق الضمان الاجتماعي | G `fonds-de-securite-sociale` (provisoire) ; titre du volume |
| prélever | اقتطع | P (« الاقتطاعات » dans le résumé de `remunerations_publiques`) ; à vérifier au JORT |
| ménages | الأسر | I (« الأسر و ظروف العيش ») ; G (`enquete-mixte`, provisoire) |
| en espèces | نقدًا | G `prestation-monetaire` (« المنفعة النقدية ») |
| patrimoine | الممتلكات | à vérifier (J : « الممتلكات العقارية والمنقولة », hors fiscalité) ; G `patrimoine-financier` = « الملك المالي », sens financier seulement |
| impôts locaux | الجباية المحلية | J (« مجلة الجباية المحلية ») |
| retraites (pensions) | جرايات التقاعد | G (`pension-anciennete` « جراية التقاعد بالأقدمية », valide) ; titre du volume « التقاعد » |

### V. Santé et éducation

- FR : `V. Santé et éducation`
- AR proposé : **`V. الصحة والتربية`**
- `resume` FR : « *La redistribution du revenu en nature.* Les transferts sociaux en nature : les
  soins et l'enseignement que l'État fournit ou rembourse. »
- `resume` AR : « *إعادة توزيع الدخل عينيًا.* التحويلات الاجتماعية العينية: العلاج والتعليم
  اللذان توفّرهما الدولة أو تتكفّل بمصاريفهما. »

| Terme | AR | Source |
|---|---|---|
| santé | الصحة | J ; I |
| éducation | التربية | J (ministère, 575 occ.) ; G `conseil-superieur-education` ; l'INS écrit « التعليم » |
| redistribution | إعادة التوزيع | à vérifier |
| transferts sociaux en nature | التحويلات الاجتماعية العينية | à vérifier ; « العيني » : G (`regime-prestations-en-nature`, `avantage-en-nature`, valides) |
| soins | العلاج | I (« التغطية الصحية والعلاج ») |
| rembourser (soins) | التكفّل بالمصاريف | à vérifier (formule de la CNAM, « استرجاع المصاريف », non relevée) |

### VI. Consommer et épargner

- FR : `VI. Consommer et épargner`
- AR proposé : **`VI. الاستهلاك والادّخار`**
- `resume` FR : « *L'utilisation du revenu.* Ce que les ménages consomment et épargnent. »
- `resume` AR : « *استعمال الدخل.* ما تستهلكه الأسر وما تدّخره. »

| Terme | AR | Source |
|---|---|---|
| consommation | الاستهلاك | I (rubrique « الإستهلاك و الإدخار ») ; G `consommation-finale` (provisoire) |
| épargne | الادّخار | I (même rubrique) ; G `epargne-nationale-brute` (provisoire) |
| utilisation du revenu | استعمال الدخل | à vérifier (SCN arabe) |

Remarque : le FR emploie des verbes (« Consommer et épargner ») ; l'arabe rend mieux par les
noms d'action, attestés tels quels par l'INS.

### VII. L'investissement et les entreprises publiques

- FR : `VII. L'investissement et les entreprises publiques`
- AR proposé : **`VII. الاستثمار والمنشآت العمومية`**
- `resume` FR : « *L'accumulation : compte de capital et compte financier.* L'investissement, et les
  entités publiques qui détiennent le capital. »
- `resume` AR : « *التراكم: حساب رأس المال والحساب المالي.* الاستثمار، والهياكل العمومية التي
  تمتلك رأس المال. »

| Terme | AR | Source |
|---|---|---|
| investissement | الاستثمار | J (165 occ.) ; G (`apia`, `prime-investissement-agricole`, valides) |
| entreprises publiques | المنشآت العمومية | G `entreprises-publiques` (provisoire) ; J (38 occ. ; la formule légale de la loi 89-9 est « المؤسسات والمنشآت العمومية », 16 occ.) |
| accumulation | التراكم | à vérifier (P : 8 occ., hors comptes) |
| compte de capital | حساب رأس المال | à vérifier |
| compte financier | الحساب المالي | G `compte-financier` (provisoire) |
| entités publiques | الهياكل العمومية | à vérifier (usage administratif tunisien courant) |
| formation brute de capital fixe (volume) | التكوين الخام لرأس المال الثابت | G `formation-brute-capital-fixe` (provisoire) ; l'INS écrit « إجمالي تكوين رأس المال الثابت » : **divergence à trancher** |

### VIII. Les échanges avec l'étranger

- FR : `VIII. Les échanges avec l'étranger`
- AR proposé : **`VIII. المبادلات مع الخارج`**
- `resume` FR : « *Le reste du monde.* Ce que le pays échange avec l'extérieur. »
- `resume` AR : « *بقية العالم.* ما تتبادله البلاد مع الخارج. »

| Terme | AR | Source |
|---|---|---|
| échanges | المبادلات | J (« المبادلات التجارية », 1 occ.) ; l'INS dit « التجارة الخارجية », « التبادل » |
| l'étranger / l'extérieur | الخارج | J (382 occ.) |
| reste du monde | بقية العالم | à vérifier (SCN arabe ; variante « باقي العالم ») |

### IX. La vue d'ensemble

- FR : `IX. La vue d'ensemble`
- AR proposé : **`IX. النظرة الشاملة`**
- `resume` FR : « *La synthèse.* Où les instruments se rencontrent : la redistribution d'ensemble
  et l'état de l'art. »
- `resume` AR : « *الحوصلة.* حيث تلتقي الأدوات: إعادة التوزيع في مجملها وحالة المعارف. »

| Terme | AR | Source |
|---|---|---|
| vue d'ensemble | النظرة الشاملة | à vérifier |
| synthèse | الحوصلة | à vérifier (usage administratif tunisien ; variante « التأليف ») |
| redistribution | إعادة التوزيع | à vérifier |
| état de l'art | حالة المعارف | à vérifier (variante « حصيلة الدراسات ») |

## 2. Les 11 volumes arabes dans les nouvelles parties

Titres repris **tels quels** de `structure-ar.yml`. L'ordre est celui de `structure-fr.yml`.

| Nouvelle partie | Slug | Titre AR (inchangé) | Ancienne partie AR |
|---|---|---|---|
| II. الأنشطة المنتجة | `agriculture` | الفلاحة | IV. السياسات القطاعية |
| III. مداخيل العمل والنشاط | `marche_travail` | سوق الشغل | I. الدخل الأولي |
| III. | `remunerations_publiques` | الأجور في القطاع العام | I. الدخل الأولي |
| III. | `compensation` | الدعم | IV. السياسات القطاعية |
| IV. الأداءات والمساهمات والمنافع | `fiscalite` | الجباية | II. الاقتطاعات |
| IV. | `finances_locales` | المالية المحلية | II. الاقتطاعات |
| IV. | `cotisations_sociales` | المساهمات الاجتماعية | II. الاقتطاعات |
| IV. | `caisses` | صناديق الضمان الاجتماعي | V. المؤسسات |
| IV. | `retraites` | التقاعد | III. التحويلات الاجتماعية |
| IV. | `prestations_sociales` | المنافع الاجتماعية | III. التحويلات الاجتماعية |
| V. الصحة والتربية | `sante` | الصحة | IV. السياسات القطاعية |

Parties **I, VI, VII, VIII, IX** : aucun volume arabe. Si l'édition arabe ne montre que les
volumes traduits, ces parties sont vides ; deux options pour le lot D : les omettre (numérotation
I-IX conservée pour rester alignée sur le FR, avec des trous), ou les afficher avec les volumes FR
en lien « النسخة الفرنسية » (d'où l'utilité des titres du § 3).

## 3. Titres arabes des volumes sans édition arabe (proposition)

Toutes les lignes sont des **propositions**.

| Partie | Slug | Titre FR | Titre AR proposé | Source / remarque |
|---|---|---|---|---|
| I | `cadre` | Le cadre | الإطار | à vérifier ; même mot que la partie I (comme en FR) |
| II | `transport` | Le transport | النقل | J (ministère « وزارة النقل ») ; I |
| II | `environnement` | L'environnement | البيئة | J (« وزارة البيئة والتنمية المستديمة ») ; I ; le glossaire garde « المحيط » dans les noms propres (`anpe-environnement`) |
| II | `industrie` | L'industrie et les mines | الصناعة والمناجم | J (« الصناعة », « مجلة المناجم ») ; association à vérifier |
| II | `energie` | L'énergie | الطاقة | J (« وزارة الصناعة والطاقة… ») ; I |
| II | `logement` | Le logement et la construction | السكن والبناء | à vérifier ; G `logement-social` (« السكن الاجتماعي », provisoire) ; le JORT nomme le ministère « التجهيز والإسكان » (variante « الإسكان والبناء ») |
| III | `informel` | L'informel : définitions et mesures | الاقتصاد غير المنظّم: التعريفات والقياسات | G `economie-informelle` (provisoire), `secteur-informel` (valide) |
| V | `education` | L'éducation et la formation | التربية والتكوين | J (« التربية », « التكوين المهني ») |
| VI | `consommation` | La consommation et les niveaux de vie | الاستهلاك ومستوى العيش | I (« الإنفاق والاستهلاك ومستوى عيش الأسر ») |
| VII | `entreprises_publiques` | Les entreprises publiques | المنشآت العمومية | G (provisoire) ; J ; variante légale « المؤسسات والمنشآت العمومية » |
| VII | `investissement` | L'investissement | الاستثمار | J ; G |
| VIII | `echanges` | Les échanges extérieurs | المبادلات الخارجية | à vérifier ; l'INS dit « التجارة الخارجية », trop étroit (le volume couvre aussi la balance des paiements) |
| IX | `synthese` | La synthèse | الحوصلة | à vérifier |

## 4. Page « L'ouvrage par les comptes »

Source : `../../precis-socio-fiscal-tunisie/precis/fr/parties.yml`, plan `plan-comptes`.

| Champ | FR | AR proposé |
|---|---|---|
| `titre` | L'ouvrage par les comptes | المؤلَّف حسب الحسابات |
| `sous_titre` | La séquence des comptes nationaux, structure de l'ouvrage | تسلسل الحسابات الوطنية، هيكل المؤلَّف |
| `onglet` (vue) | Par les comptes (structure de l'ouvrage) | حسب الحسابات (هيكل المؤلَّف) |

Remarques :

- « ouvrage » : le FR des repères dit désormais « recueil » ; le titre arabe du site reste
  « الملخّص » (héritage du précis). « المؤلَّف » est neutre ; si le titre du site arabe change, en
  reprendre le nom ici.
- « séquence des comptes » → تسلسل الحسابات : à vérifier sur l'édition arabe du SCN 2008
  (Nations unies).
- L'`intro` du plan n'est pas traduite ici (hors demande).

## 5. Reports et lacunes

- **Aucune source arabe des comptes nationaux** dans le dépôt de données : l'INS n'est consulté
  que par son menu en ligne, et l'édition arabe du SCN 2008 n'est pas au catalogue. Les termes de la
  séquence des comptes (حساب الإنتاج، حساب الاستغلال، مداخيل الملكية، التوزيع الثانوي للدخل،
  استعمال الدخل، حساب رأس المال، بقية العالم، التحويلات الاجتماعية العينية) sont « à vérifier ».
  Demander au bibliographe : une édition arabe des Comptes de la nation (INS) et le SCN 2008 en
  arabe.
- **FBCF** : glossaire « التكوين الخام لرأس المال الثابت » contre INS « إجمالي تكوين رأس المال
  الثابت ». À trancher (l'INS fait foi pour un terme statistique).
- **Corpus JORT OCR restreint** (LF 2012-2013, sommaires 2010-2013) : « impôts sur le patrimoine »,
  « prélèvements », « rembourser » n'y sont pas attestés en contexte fiscal.
- Les entrées du glossaire citées n'ont **aucune `source_traduction`** ; celles des comptes
  nationaux sont toutes `provisoire`.
- **Partie vs volume** (أقسام / أجزاء) : à décider avant d'écrire la prose arabe des pages de plan.
