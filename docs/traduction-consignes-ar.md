# Consignes de traduction FR → AR propres à la Tunisie

Ajoutées par `socle-traduire` aux consignes génériques du socle (`[traduction] consignes` de
`socle.toml`). Reprises de `translation_guidelines.md` du précis (copie au socle :
`docs/heritage/precis-traduction/conventions/`), sans ce qui est devenu générique (préservation
de la structure, jetons, localisateurs, identifiants : consignes du socle) ni le glossaire (la
terminologie est injectée depuis `glossaire.yml` et `site/ar/libelles-comptes.csv`).

## Langue

- Arabe standard (فصحى) adapté au vocabulaire administratif tunisien (JORT, ministère des
  Finances, INS).
- **TVA : « أداء », jamais « ضريبة ».** Le nom officiel de la taxe sur la valeur ajoutée est **الأداء على القيمة المضافة** — c'est celui du portail du ministère des Finances et celui du glossaire canonique. N'écrivez **jamais** *الضريبة على القيمة المضافة*, ni *الضريبة* pour désigner cette taxe.
  La nuance est juridique et compte dans les deux sens : **أداء** rend « taxe, redevance » — un prélèvement lié à une contrepartie ou à une formalité —, tandis que **ضريبة / ضرائب** rend « impôt », le prélèvement obligatoire sans contrepartie directe. On écrit donc **الضرائب المباشرة** et **الضرائب غير المباشرة** pour les catégories, **الضريبة على الشركات** pour l'impôt sur les sociétés, mais **الأداء على القيمة المضافة** pour la TVA. Ne corrigez pas l'un en l'autre.
  Le 15/09/2026 (précis), une passe a rendu tout le chapitre de la TVA en *الضريبة*, alors que le glossaire injecté dans cette invite portait déjà la forme correcte.
- **« national » : الوطنية, pas القومية, dans les comptes nationaux et les institutions.** On écrit **الحسابات الوطنية** (« comptes nationaux » ; titre du chapitre 17 de l'annuaire de l'INS, *Les comptes de la nation / الحسابات الوطنية*), **المعهد الوطني للإحصاء**, **الصندوق الوطني للضمان الاجتماعي**, **الدخل الوطني**. N'écrivez **jamais** *الحسابات القومية*, *المعهد القومي*. Décision du dépôt, provisoire jusqu'à la relecture arabophone (`docs/notes/relecture-ar-comptes.md`, question A) : le SCN 2008 arabe et les tableaux de l'INS écrivent القومي pour les agrégats (الدخل القومي). Ne pas corriger القومية là où elle est légitime et attestée : **الشركات القومية**, **الاتفاقية المشتركة القومية**, titres de documents (« نظام الحسابات القومية 1993 »).
- **« technique » (assurance, comptes d'une caisse) : الفني, pas التقني.** On écrit **الأعباء الفنية**, **النتيجة الفنية**, **المداخيل الفنية**, **الرصيد الفني** (charges, résultat, produits, solde techniques d'une caisse de sécurité sociale), comme la Tunisie écrit déjà الوكالة الفنية للنقل البري ou المركز الفني للقطاع الفلاحي. N'écrivez pas *الأعباء التقنية*, *النتيجة التقنية*. **التقني** reste réservé à la filière d'enseignement (شهادة مؤهل التقني المهني, التعليم الأساسي التقني). Formes provisoires du glossaire (non attestées par un texte officiel).
- **« cotisation » : اشتراك / الاشتراكات, jamais مساهمة.** C'est le mot du JORT arabe pour les cotisations de sécurité sociale, côté salarié comme côté employeur : loi n° 60-30 (art. 41-43, « معلوم الاشتراك »), décrets n° 89-107 (art. 9) et n° 95-1166 (art. 10, « اشتراكات المضمونين »), décret n° 95-538 (« نسب اشتراكات أصحاب العمل »), loi n° 2002-104 (art. 4). On écrit donc **الاشتراكات الاجتماعية**, **قاعدة الاشتراكات**, **نسبة الاشتراك**, **اشتراكات المؤجّرين**. N'écrivez **pas** *المساهمات الاجتماعية*, *مساهمة المؤجّر* pour une cotisation. **مساهمة** reste juste pour ce que le français appelle « contribution » : contribution du secteur public au sens de la loi n° 85-12 (art. 8 : « مساهمة يتحملها العون والمشغل » ; titre III « المساهمات »), contribution de l'État, contribution sociale de solidarité (**المساهمة الاجتماعية التضامنية**), participations. Une citation suit le mot du texte cité (le décret n° 74-499, art. 5 b, dit « جملة مساهمات الأعراف والعملة » ; le décompte des trimestres dit « المساهمات الفعلية ») : ne la réécrivez pas. Décision du dépôt sur pièces, 2026-12-08 (`docs/notes/backlog-edition-ar.md`).
- **« prestation » (sociale) : منفعة / المنافع, jamais خدمة.** « prestations sociales » = **المنافع الاجتماعية** ; « prestation contributive » = **منفعة قائمة على الاشتراكات**, « non contributive » = **غير قائمة على الاشتراكات** (glossaire : المنحة العائلية غير القائمة على الاشتراكات) ; « prestations familiales » = **المنح العائلية**. **خدمة** ne rend que « service » (service public, service des prestations au sens de leur versement : صرف المنافع). Décision du 14/12, après le pilote `prestations_sociales/_matrice` (19 « خدمة » pour « prestation »).
- **Vocabulaire des comptes** : « bilan » (état financier d'entreprise) se rend **الموازنة** (loi n° 96-112 relative au système comptable des entreprises, art. 18 : « الموازنة وقائمة النتائج »), et non الميزانية, qui désigne le budget. « Emplois » d'un compte (ressources/emplois) : **الاستعمالات** (table des comptes de l'INS), non الاستخدامات.

## Formules juridiques récurrentes

La terminologie injectée couvre les **notions** du corpus. Cette section-ci couvre les
**formules de procédure** qui reviennent dans les textes cités et qui n'ont pas leur place
dans le glossaire. Elles doivent être rendues exactement comme suit, faute de quoi la
traduction décrit une procédure administrative différente de celle du texte source.

| Français | Arabe | Piège à éviter |
|---|---|---|
| sur avis de / après avis de / vu l'avis de | **على رأي** (visa) · **بعد أخذ رأي** (corps de texte) | **JAMAIS `باقتراح من`** : cette formule rend « sur proposition de », qui est une procédure distincte. L'usage du JORT est massivement `على رأي` pour l'avis. |
| sur proposition de | **باقتراح من** | réservé à ce seul cas |
| pris par décret | **يُتخذ بمقتضى أمر** | |
| après service fait | **بعد أداء الخدمة** | |

### Numéros de textes juridiques — RÈGLE CRITIQUE

Un numéro de texte tunisien s'écrit en français `n°AA-NNN`, où **AA est l'année** et
**NNN le numéro d'ordre** : « loi n°83-112 » est la loi **112** de l'année **1983**.

**Reproduisez le numéro tel quel, sans le réécrire** : `القانون عدد 83-112`,
`الأمر عدد 97-1832`. C'est la forme employée partout ailleurs dans le corpus et dans les
titres arabes de `references.json` ; elle doit rester uniforme d'un chapitre à l'autre.

**Ne convertissez pas vers la forme développée `عدد NNN لسنة AAAA`.** Cette écriture est
parfaitement correcte en soi — « texte NNN de l'année AAAA » — et plusieurs chapitres du
précis l'emploient ; il ne faut donc surtout pas la « corriger » là où elle figure déjà.
Mais elle demande une inversion, et cette inversion échoue : une passe a rendu la loi
n°83-112 par `القانون عدد 83 لسنة 1983` (numéro 83 au lieu de 112), et de même pour les
lois n°68-12, n°67-29, n°68-8, n°67-20 et n°72-40. Le résultat est plausible et cohérent
avec la date affichée : l'erreur est invisible pour qui ne recoupe pas avec le français.

**N'inversez pas non plus les deux composantes sur place.** Une passe a rendu
« décret n° 2007-1406 » par `الأمر عدد 1406-2007`, et « loi n° 60-30 » par
`القانون عدد 30-60` : 142 occurrences sur 44 numéros dans un seul chapitre. L'inversion
est sans doute suggérée par le sens d'écriture, mais un numéro de texte n'est pas une
expression arabe : c'est une référence, et son ordre est celui du français. `2007-1406`
reste `2007-1406`.

Reproduire le numéro tel quel supprime ces deux risques. le contrôle de parité (`socle-traduire parite`)
accepte les deux écritures légitimes et ne signale que ce qui est réellement fautif — il a
attrapé les 142 occurrences ci-dessus.

## Mois et ordinaux de date

Les mois s'écrivent à la tunisienne, comme au JORT : جانفي، فيفري، مارس، أفريل، ماي، جوان، جويلية، أوت،
سبتمبر، أكتوبر، نوفمبر، ديسمبر, et jamais يناير، فبراير، أبريل، مايو، يونيو، يوليو، أغسطس. « Le 1^er^ janvier
2025 » se traduit « 1 جانفي 2025 », sans exposant : un exposant arabe (`1^أول^`, `1^[ير]^`) est fautif, et
Pandoc lit `^[…]` comme une note en ligne. Le 14/12, environ 620 noms de mois égyptiens ont été harmonisés à la
machine dans l'édition arabe.
