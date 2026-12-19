// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "autonomie-budgetaire": {
  "autre": "Autonomie budgétaire",
  "definition": "قدرة الجماعة المحلية على أن تقرّر وحدها أصناف الخدمات التي تسديها لمتساكنيها وكمّيتها وجودتها؛ وهي تتعلّق بالنفقات، ومجالها الحقيقي الصلاحيات المُسندة.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 68",
  "terme": "الاستقلالية في الميزانية"
 },
 "autonomie-financiere": {
  "autre": "Autonomie financière",
  "definition": "وضع الجماعة المحلية التي تحصل بوسائلها الخاصّة على ما تحتاجه من موارد، دون أن تتبع جماعات أخرى؛ وتشمل جميع الموارد الذاتية. أمّا الاستقلالية الجبائية، وهي أضيق، فلا تشمل إلّا الأداءات والرسوم.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 68",
  "terme": "الاستقلالية المالية"
 },
 "capacite-emprunt": {
  "autre": "Capacité d'emprunt",
  "definition": "القرض الجديد الذي يستطيع حساب التصرّف لجماعة محلية تحمّله: الادّخار الصافي، مطروحا منه الكلفة المتكرّرة التي يستوجبها الاستثمار ومضافا إليه ما يدرّه من مداخيل، مقسوما على مجموع نسبة الفائدة ونسبة الاستهلاك.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 82-83",
  "terme": "طاقة التداين"
 },
 "code-fiscalite-locale": {
  "autre": "Code de la fiscalité locale",
  "definition": "مجلة صدرت بالقانون عدد 11 لسنة 1997 المؤرخ في 3 فيفري 1997 ودخلت حيّز التنفيذ ابتداء من غرّة جانفي 1997، تنظّم المعاليم المستوجبة لفائدة الجماعات المحلية. وتتضمّن ثمانية أبواب، باب لكلّ معلوم: المعلوم على العقارات المبنية، والمعلوم على الأراضي غير المبنية، والمعلوم على المؤسسات ذات الصبغة الصناعية أو التجارية أو المهنية، والمعلوم على النزل، والمعلوم على العروض، ومساهمة المالكين الأجوار، ومعلوم الإجازة الموظف على محلات بيع المشروبات، ومعاليم مختلفة.",
  "source": "Loi n° 97-11 du 3 février 1997, art. 1-3",
  "terme": "مجلة الجباية المحلية"
 },
 "collectivite-locale": {
  "autre": "Collectivité locale",
  "definition": "ذات عمومية ترابية تمارس، بواسطة هياكل منتخبة وبميزانية خاصة بها، جانبا من الشؤون العمومية لفائدة متساكنيها.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 16-18",
  "terme": "الجماعة المحلية"
 },
 "competences-partagees": {
  "autre": "Compétences partagées",
  "definition": "في مجلة الجماعات المحلية لسنة 2018، الصلاحيات التي تباشرها الجماعة المحلية مع السلطة المركزية بالتنسيق والتعاون معها، وفق شروط يضبطها القانون.",
  "source": "قانون أساسي عدد 2018-29 المؤرخ في 9 ماي 2018 يتعلق بمجلة الجماعات المحلية, art. 13 et 15",
  "terme": "الصلاحيات المشتركة"
 },
 "competences-propres": {
  "autre": "Compétences propres",
  "definition": "في مجلة الجماعات المحلية لسنة 2018، الصلاحيات التي تنفرد الجماعة المحلية بمباشرتها بصفة حصرية، مع مراعاة الحالات التي تنص عليها المجلة.",
  "source": "قانون أساسي عدد 2018-29 المؤرخ في 9 ماي 2018 يتعلق بمجلة الجماعات المحلية, art. 13-14",
  "terme": "الصلاحيات الذاتية"
 },
 "competences-transferees": {
  "autre": "Compétences transférées",
  "definition": "في مجلة الجماعات المحلية لسنة 2018، الصلاحيات التي تنقلها السلطة المركزية إلى الجماعة المحلية بمقتضى القانون، مع الاعتمادات والوسائل الملائمة للأعباء المترتبة عنها.",
  "source": "قانون أساسي عدد 2018-29 المؤرخ في 9 ماي 2018 يتعلق بمجلة الجماعات المحلية, art. 13 et 16",
  "terme": "الصلاحيات المنقولة"
 },
 "comptable-public": {
  "autre": "Comptable public",
  "definition": "عون عمومي للدولة يتولى وحده عمليات القبض والصرف للجماعة المحلية، ويراقب شرعية النفقات دون ملاءمتها.",
  "source": "قانون أساسي عدد 2018-29 المؤرخ في 9 ماي 2018 يتعلق بمجلة الجماعات المحلية, art. 129 et 186",
  "terme": "محاسب الجماعة المحلية"
 },
 "compte-financier": {
  "autre": "Compte financier",
  "definition": "وثيقة تبيّن تنفيذ ميزانية الجماعة المحلية عند ختم السنة المالية، ويختمها مجلسها.",
  "source": "Loi n° 75-35 du 14 mai 1975, art. 25",
  "terme": "الحساب المالي"
 },
 "conseil-local": {
  "autre": "Conseil local",
  "definition": "مجلس منتخب على مستوى المعتمدية، يعتبر جماعة محلية، ويتداول في مشاريع مخططات التنمية المحلية.",
  "source": "Loi organique n° 2025-4 du 12 mars 2025, art. 1 et 7",
  "terme": "المجلس المحلي"
 },
 "conseil-superieur-collectivites-locales": {
  "autre": "Conseil supérieur des collectivités locales",
  "definition": "هيئة وطنية تتكوّن من رؤساء جماعات محلية، يُستشار وجوبا في مشاريع القوانين المتعلقة بالجماعات المحلية، ولا سيما بماليتها.",
  "source": "قانون أساسي عدد 2018-29 المؤرخ في 9 ماي 2018 يتعلق بمجلة الجماعات المحلية, art. 47-60",
  "terme": "المجلس الأعلى للجماعات المحلية"
 },
 "contribution-fnah": {
  "autre": "Contribution au profit du Fonds national d'amélioration de l'habitat",
  "definition": "مساهمة يدفعها الخاضعون للمعلوم على العقارات المبنية بعنوان العقارات المعدّة للسكنى، تساوي 4 بالمائة من قاعدة هذا المعلوم وتُستخلص حسب قواعده، لفائدة الصندوق الوطني لتحسين السكن، وهو صندوق خاص للخزينة.",
  "source": "Loi n° 2004-90 du 31 décembre 2004, art. 13",
  "terme": "المساهمة لفائدة الصندوق الوطني لتحسين السكن"
 },
 "cpscl": {
  "acronyme": "CPSCL",
  "autre": "Caisse des prêts et de soutien des collectivités locales",
  "definition": "صندوق يتمتّع بالشخصية المدنية والاستقلال المالي، نشأ سنة 1976 عن تحويل صندوق القروض للبلديات المحدث سنة 1902 بمقتضى القانون عدد 37 لسنة 1975 المؤرخ في 14 ماي 1975. يسند إلى الجماعات المحلية قروض استثمار ومنحا وتخفيضات في الفوائض، من مناب من المال المشترك ومن استخلاص قروضه ومن اقتراضاته.",
  "source": "Loi n° 75-37 du 14 mai 1975, art. 1-4",
  "terme": "صندوق القروض ومساعدة الجماعات المحلية"
 },
 "decentralisation": {
  "autre": "Décentralisation",
  "definition": "نقل السلطة والمسؤوليات — من صلاحيات ومهامّ ووظائف — من الحكومة المركزية إلى حكومات وسلط من المستوى الوسيط أو المحلي، أو إلى هياكل شبه مستقلّة. وتتّخذ شكلين، التفويض والإسناد؛ أمّا عدم التركيز، الذي يُبقي الصلاحيات بيد المركز، فليس منها.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 17",
  "terme": "اللامركزية"
 },
 "deconcentration": {
  "autre": "Déconcentration",
  "definition": "تنظيم تحتفظ فيه الدولة المركزية بمسؤولياتها وصلاحياتها، وتعهد بتنفيذها إلى فروع جهوية أو محلية تخضع لها خضوعا تسلسليا، دون هامش تصرّف.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 17",
  "terme": "اللامحورية"
 },
 "delegation-competences": {
  "autre": "Délégation de compétences",
  "definition": "نقل صلاحيات إلى الجماعات المحلية مع معايير أو مقاييس يضبطها المستوى المركزي وتلتزم الجماعة باحترامها؛ ولا تختار إلّا طرق التنفيذ، وتتحمّل مبدئيا كلفة ما تقدّمه زيادة على المعيار.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 17-18",
  "terme": "تفويض الصلاحيات"
 },
 "delegation-speciale": {
  "autre": "Délégation spéciale",
  "definition": "هيئة تُعيَّن بأمر لتتولى مهام مجلس بلدي منحلّ أو مستقيل، أو مجلس بلدية محدثة، إلى حين انتخاب مجلس جديد.",
  "source": "Loi n° 75-33 du 14 mai 1975, art. 13",
  "terme": "النيابة الخصوصية"
 },
 "depenses-obligatoires": {
  "autre": "Dépenses obligatoires",
  "definition": "نفقات يفرض القانون ترسيمها بميزانية الجماعة المحلية، مثل تأجير الأعوان أو أقساط القروض، ويمكن ترسيمها وجوبا.",
  "source": "Loi n° 75-35 du 14 mai 1975, art. 10",
  "terme": "النفقات الإجبارية"
 },
 "desequilibre-vertical": {
  "autre": "Déséquilibre vertical",
  "definition": "عدم تطابق، يشمل جميع الجماعات المحلية، بين الموارد المسندة إليها والمهامّ الموكولة إليها؛ ويرجع إلى توزيع الموارد والمهامّ بين مستويات الحكم، خلافا للاختلالات الخاصّة بجماعة بعينها.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 65 et 197",
  "terme": "الاختلال العمودي"
 },
 "devolution-competences": {
  "autre": "Dévolution de compétences",
  "definition": "إسناد صلاحيات ذاتية إلى الجماعات المحلية تمارسها بكامل السلطة ودون إشراف مستوى أعلى، وهو ما يفترض أن تتوفّر لها موارد ذاتية، ولا سيما جبائية، في حدود تلك الصلاحيات.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 17",
  "terme": "إسناد الصلاحيات الذاتية"
 },
 "discipline-budgetaire": {
  "autre": "Discipline budgétaire",
  "definition": "وضع يفرض فيه القانون على الجماعات المحلية قواعد ملزمة تتعلّق بنتيجة ميزانيتها وحساباتها؛ ويتميّز عن المسؤولية في الميزانية، وهي سلوك حذر تلقائي من المنتخبين يرمي إلى التوازن دون قاعدة خارجية.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 81",
  "terme": "الانضباط في الميزانية"
 },
 "district": {
  "autre": "District",
  "definition": "جماعة محلية تجمع عدة ولايات، تتولى تحقيق الاندماج والتكامل في التنمية بين المناطق المكونة لها، وينتخب مجلسها أعضاء مجالس أخرى.",
  "source": "Décret n° 2023-589 du 21 septembre 2023, art. 1",
  "terme": "الإقليم"
 },
 "effort-fiscal": {
  "autre": "Effort fiscal",
  "definition": "النسبة التي تطبّقها جماعة محلية على أوعيتها الجبائية؛ والنسبة المتوسّطة الوطنية هي المجهود الجبائي المتوسّط. ولا يدلّ ارتفاع المحصول الجبائي بالضرورة على مجهود مرتفع.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 251-252",
  "terme": "المجهود الجبائي"
 },
 "emprunt": {
  "autre": "Emprunt",
  "definition": "وسيلة لخلاص الاستثمارات وليس دخلا بالنسبة إلى الجماعة المحلية: إذ يتعيّن تسديده من فائض في المداخيل أو من الأداءات المستقبلية.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 28 et 66",
  "terme": "الاقتراض"
 },
 "epargne-nette": {
  "autre": "Épargne nette",
  "definition": "فائض حساب التصرّف بعد دفع فوائد الدين واستهلاك الاستثمارات القائمة.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 83",
  "terme": "الادّخار الصافي"
 },
 "equilibre-reel": {
  "autre": "Équilibre réel",
  "definition": "وجوب تقديم ترخيصات النفقات وتقديرات الموارد بميزانية الجماعة المحلية والمصادقة عليها في توازن، مع اعتبار التعهدات السابقة.",
  "source": "Loi n° 75-35 du 14 mai 1975, art. 16",
  "terme": "التوازن الحقيقي للميزانية"
 },
 "faute-de-gestion": {
  "autre": "Faute de gestion",
  "definition": "إخلال آمر الصرف بقواعد تنفيذ ميزانية الجماعة المحلية، ولا سيما الالتزام بنفقات تتجاوز الموارد المحققة، ويترتب عنه قيام مسؤوليته.",
  "source": "Loi organique n° 2007-65 du 18 décembre 2007, art. 1",
  "terme": "خطأ التصرّف"
 },
 "flexibilite-fiscale": {
  "autre": "Flexibilité fiscale",
  "definition": "نظام لا تقرّر فيه الجماعة المحلية إلّا نسبة الأداء أو معامله، وتكون بقية العناصر واحدة لكلّ الجماعات؛ وتندرج فيه أنظمة الأجزاء الإضافية.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 68 et 154",
  "terme": "المرونة الجبائية"
 },
 "fonds-commun-collectivites-locales": {
  "acronyme": "FCCL",
  "autre": "Fonds commun des collectivités locales",
  "definition": "مال خاص بالخزينة أحدثه القانون عدد 36 لسنة 1975 المؤرخ في 14 ماي 1975 بداية من غرة جانفي 1976، يوزّع على مجالس الولايات ثمّ المجالس الجهوية وعلى البلديات اعتمادا سنويا جمليا وفق مقاييس يضبطها القانون، ويُرصد جزء منه مدّخرا. موّل في البداية بمناب من أداءات الدولة، ثمّ بداية من سنة 1987 بمنحة من ميزانية الدولة، وحُذف بقانون المالية لسنة 2018.",
  "source": "Loi n° 75-36 du 14 mai 1975, art. 1-3",
  "terme": "المال المشترك للجماعات المحلية"
 },
 "haute-instance-finances-locales": {
  "autre": "Haute instance des finances locales",
  "definition": "هيئة تعمل تحت إشراف المجلس الأعلى للجماعات المحلية، تقترح الموارد القابلة للتحويل إلى الجماعات المحلية ومقاييس توزيعها، وتقيّم كلفة نقل الصلاحيات وتتابع المديونية المحلية.",
  "source": "قانون أساسي عدد 2018-29 المؤرخ في 9 ماي 2018 يتعلق بمجلة الجماعات المحلية, art. 61-65",
  "terme": "الهيئة العليا للمالية المحلية"
 },
 "impot-exclusif": {
  "autre": "Impôt exclusif",
  "definition": "أداء ينفرد مستوى واحد من مستويات الحكم باستغلال وعائه وبقبض كامل محصوله.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 153",
  "terme": "الأداء الحصري"
 },
 "impot-local": {
  "autre": "Impôt local",
  "definition": "اقتطاع إجباري يُوظَّف لفائدة جماعة محلية، دون مقابل للمطالب بالأداء ودون تخصيص: إذ يدخل محصوله في الحساب العامّ للجماعة. وهو تعريف الأداء في المالية العمومية منزَّلا على الجماعة المحلية.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 152",
  "terme": "الأداء المحلي"
 },
 "impot-partage": {
  "autre": "Impôt partagé",
  "definition": "أداء تستغلّ عدّة مستويات من الحكم وعاءه نفسه، ويمكن لكلّ منها، عند الاقتضاء، أن يختار نسبته.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 153-154",
  "terme": "الأداء المشترك"
 },
 "libre-administration": {
  "autre": "Libre administration",
  "definition": "حقّ الجماعات المحلية وقدرتها الفعلية على تنظيم جانب هامّ من الشؤون العمومية وتسييره لفائدة متساكنيها، بواسطة مجالس منتخبة بالاقتراع العامّ المباشر؛ ويحدّ من إشراف الدولة المركزية.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 16 et 18",
  "terme": "التدبير الحر"
 },
 "ordonnateur": {
  "autre": "Ordonnateur",
  "definition": "السلطة التي تأذن بقبض الموارد وصرف النفقات في ميزانية ما؛ وهي بالنسبة إلى الجماعة المحلية وإلى المجالس المحلية والجهوية ومجالس الأقاليم رئيسها.",
  "source": "Loi organique n° 2025-4 du 12 mars 2025, art. 5",
  "terme": "آمر قبض وصرف"
 },
 "part-aux-recettes": {
  "autre": "Part aux recettes",
  "definition": "جزء قارّ من محصول أداء يضبط المستوى الأعلى وعاءه ونسبته ويستخلصه، يُسنَد إلى الجماعات المحلية؛ ويُوزَّع بينها حسب مصدر المحصول أو حسب مفتاح توزيع قد يرمي إلى الحدّ من الفوارق في الطاقة الجبائية.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 154",
  "terme": "المناب من محصول الأداءات"
 },
 "patrimoine-financier": {
  "autre": "Patrimoine financier",
  "definition": "رؤوس الأموال والعقارات التي تملكها جماعة محلية ملكية خاصة، والتي لا تحتاجها لإنتاج الخدمات ويمكن التفويت فيها؛ ويقابله الملك الإداري الذي يُستعمل لإنتاج الخدمات ولا قيمة سوقية له.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 64",
  "terme": "الملك المالي"
 },
 "perequation-besoins": {
  "autre": "Péréquation des besoins",
  "definition": "تعديل يعوّض الفوارق في الحاجيات أو في الكلفة مقارنة بالمعيار، حسب مقاييس ديمغرافية أو جغرافية أو طبوغرافية مرتبطة بالنفقة.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 201 et 252",
  "terme": "تعديل الحاجيات"
 },
 "perequation-financiere": {
  "autre": "Péréquation financière",
  "definition": "تحويل يعوّض الفوارق بين الجماعات المحلية التي تخرج عن سيطرتها — في الوعاء الجبائي أو الحاجيات أو الكلفة —، تطبيقا لمبدأ التضامن. ويكون عموديا إذا موّلت الحكومة المركزية وحدها الصندوق، وأفقيا إذا ساهمت فيه الجماعات التي تفوق طاقتها الجبائية المعدّل.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 20-21 et 252",
  "terme": "التعديل المالي"
 },
 "perequation-ressources": {
  "autre": "Péréquation des ressources",
  "definition": "تعديل يحدّ من الفوارق في الطاقة الجبائية، بمنح قسط أوفر للجماعات التي يقلّ وعاؤها الجبائي عن المعدّل.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 201 et 252",
  "terme": "تعديل الموارد"
 },
 "potentiel-fiscal": {
  "autre": "Potentiel fiscal",
  "definition": "المحصول الجبائي الذي تستخلصه جماعة محلية لو طبّقت على أوعيتها الجبائية النسبة المتوسّطة الوطنية.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 252",
  "terme": "الطاقة الجبائية"
 },
 "pouvoir-reglementaire-local": {
  "autre": "Pouvoir réglementaire local",
  "definition": "سلطة مجلس الجماعة المحلية في اتخاذ التراتيب في حدود ترابها وصلاحياتها، وله أن يفوّض جزءا منها إلى رئيسه.",
  "source": "قانون أساسي عدد 2018-29 المؤرخ في 9 ماي 2018 يتعلق بمجلة الجماعات المحلية, art. 25-28",
  "terme": "السلطة الترتيبية"
 },
 "prix-reference-m2": {
  "autre": "Prix de référence du mètre carré couvert",
  "definition": "ثمن للمتر المربع من المساحة المغطاة تُحتسب على أساسه قاعدة المعلوم على العقارات المبنية. ويضبط أمر حدّه الأدنى وحدّه الأقصى لكلّ صنف من أصناف المساحة المغطاة الأربعة، وتضبطه الجماعة المحلية في حدودهما بقرار معلّل حسب الخدمات المسداة.",
  "source": "Loi n° 97-11 du 3 février 1997, art. 4",
  "terme": "الثمن المرجعي للمتر المربع المبني"
 },
 "redevance-utilisation": {
  "autre": "Redevance d'utilisation",
  "definition": "ثمن خدمة مسداة، يتناسب مع المنفعة التي يجنيها المنتفع منها، ويُخصَّص للمهمّة التي يموّلها ولا يتجاوز كلفتها الجملية؛ وكلّ فائض دائم يُعدّ أداءً مقنّعا.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 152-153",
  "terme": "معلوم الاستعمال"
 },
 "regle-d-or": {
  "autre": "Règle d'or",
  "definition": "قاعدة توازن الميزانية التي تجمع، في صيغتها «المُراجَعة»، بين توازن حساب التصرّف بما في ذلك خدمة الدين، وتمويل الاستثمارات حسب استعمالها: فلا يُموَّل بالاقتراض إلّا الاستثمار، ويُسدَّد القرض على مدّة استعماله وبنسق استهلاكه.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 28 et 82",
  "terme": "القاعدة الذهبية"
 },
 "reserve-fonds-commun": {
  "autre": "Réserve du fonds commun",
  "definition": "جزء من موارد المال المشترك للجماعات المحلية لا يوزّع حسب المقاييس العامّة: 25 بالمائة إلى سنة 2006، ثمّ 18 بالمائة بداية من سنة 2007. ضبط القانون أقساطه إلى سنة 1991، ثمّ صار يُسند بأمر بين بلدية تونس والبلديات مراكز الولايات وصندوق القروض ومساعدة الجماعات المحلية وغيرها.",
  "source": "Loi n° 75-36 du 14 mai 1975, art. 3",
  "terme": "مدّخر المال المشترك"
 },
 "ressources-propres": {
  "autre": "Ressources propres",
  "definition": "الموارد التي تحصل عليها الجماعة المحلية بوسائلها الخاصّة: أداءاتها، الحصرية أو المشتركة، ومعاليم الاستعمال، ومردود أملاكها. ويقابلها ما تحيله الدولة من موارد.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 65 et 68",
  "terme": "الموارد الذاتية"
 },
 "souverainete-fiscale": {
  "autre": "Souveraineté fiscale",
  "definition": "سلطة الجماعة المحلية في ضبط دائرة الخاضعين للأداء ووعائه وطريقة احتسابه وجدول نسبه. وتكون تامّة إذا ضبطت الجماعة كلّ هذه العناصر، وجزئية إذا لم تضبط إلّا بعضها؛ أمّا الجباية الإلزامية فلا تترك لها أيّا منها.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 68 et 153-154",
  "terme": "السيادة الجبائية"
 },
 "subsidiarite": {
  "autre": "Subsidiarité",
  "definition": "مبدأ يُسند بمقتضاه ممارسة المسؤوليات العمومية، بصفة عامة، إلى السلط الأقرب إلى المواطنين والأقدر على القيام بها، مع مراعاة حجم المهمّة وطبيعتها ومقتضيات النجاعة والاقتصاد.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 16 et 19-20",
  "terme": "التفريع"
 },
 "subvention-conditionnelle": {
  "autre": "Subvention conditionnelle",
  "definition": "تحويل يتغيّر مبلغه بتغيّر النفقة المدعومة، أو بتغيّر الجزء الذي تكون الجماعة المنتفعة مستعدّة لتخصيصه لها.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 202",
  "terme": "المنحة المشروطة"
 },
 "subvention-forfaitaire": {
  "autre": "Subvention forfaitaire",
  "definition": "تحويل بمبلغ قارّ لا يرتبط بمساهمة الجماعة المنتفعة.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 202",
  "terme": "المنحة الجزافية"
 },
 "subvention-globale": {
  "autre": "Subvention globale",
  "definition": "تحويل يكون مبلغه على ذمّة الجماعة التي تتلقّاه تتصرّف فيه بحرية.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 201",
  "terme": "المنحة الشاملة"
 },
 "subvention-rationnee": {
  "autre": "Subvention rationnée",
  "definition": "تحويل يُصرَف من اعتماد محدود، ويقتضي لذلك ضبط مقاييس لانتقاء المطالب. أمّا المنحة غير المحدودة فتُستحَقّ بمجرّد توفّر شروطها، مهما كانت الوضعية المالية للجهة التي تدفعها.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 203",
  "terme": "المنحة المحدودة"
 },
 "subvention-specifique": {
  "autre": "Subvention spécifique",
  "definition": "تحويل مخصَّص لمهمّة أو لنفقة تعيّنها الجماعة التي تدفعه.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 201-202",
  "terme": "المنحة الخصوصية"
 },
 "taux-autonomie-financiere": {
  "autre": "Taux d'autonomie financière",
  "definition": "حصّة الموارد الذاتية للجماعة المحلية من مجموع الموارد التي تتصرّف فيها، باستثناء الاقتراض.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 68",
  "terme": "نسبة الاستقلالية المالية"
 },
 "taux-de-facturation": {
  "autre": "Taux de facturation",
  "definition": "النسبة بين المبلغ المُصدَر فعلا بعنوان أداء ما والمحصول الذي يدرّه وعاؤه لو استُغلّ استغلالا ناجعا.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 79",
  "terme": "نسبة الإصدار"
 },
 "taux-de-recouvrement": {
  "autre": "Taux de recouvrement",
  "definition": "النسبة بين المبلغ المستخلَص فعلا بعنوان أداء ما والمبلغ المُصدَر.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 79",
  "terme": "نسبة الاستخلاص"
 },
 "taxe-etablissements": {
  "acronyme": "TCL",
  "autre": "Taxe sur les établissements à caractère industriel, commercial ou professionnel",
  "definition": "معلوم يُستوجب لفائدة الجماعات المحلية على الأشخاص الخاضعين للضريبة على الدخل بعنوان الأرباح الصناعية والتجارية أو الأرباح غير التجارية وعلى الأشخاص المعنويين الخاضعين للضريبة على الشركات، ولو كانوا معفيين منهما. ويُوظَّف في الأصل على رقم المعاملات المحلي الخام بنسبة 0,2 بالمائة، ولا يمكن أن يقلّ عن حدّ أدنى يُحتسب على أساس المساحة المغطاة للمحلات المستغلّة.",
  "source": "Loi n° 97-11 du 3 février 1997, art. 35-38",
  "terme": "المعلوم على المؤسسات ذات الصبغة الصناعية أو التجارية أو المهنية"
 },
 "taxe-finances-publiques": {
  "autre": "Taxe (au sens des finances publiques)",
  "definition": "اقتطاع إجباري تستخلصه جماعة محلية بصفتها المزوّد الوحيد لخدمة ما؛ ولا يُستوجب إلّا على من يطلب الانتفاع بها، ويدخل في الميزانية العامّة دون تخصيص، ولا يرتبط مبلغه بحجم الخدمة ولا بكلفتها. وكثيرا ما تستعمل النصوص اللفظ في معنى آخر.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 152",
  "terme": "الرسم (بمفهوم المالية العمومية)"
 },
 "taxe-hoteliere": {
  "autre": "Taxe hôtelière",
  "definition": "معلوم يُستوجب لفائدة الجماعات المحلية على مستغلّي المؤسسات السياحية، بنسبة 2 بالمائة من رقم معاملاتهم الجملي الخام. وتُعفى هذه المؤسسات من المعلوم على المؤسسات ذات الصبغة الصناعية أو التجارية أو المهنية ومن المعلوم على العقارات المبنية.",
  "source": "Loi n° 97-11 du 3 février 1997, art. 41-43",
  "terme": "المعلوم على النزل"
 },
 "taxe-immeubles-batis": {
  "acronyme": "TIB",
  "autre": "Taxe sur les immeubles bâtis",
  "definition": "معلوم سنوي يُستوجب في غرّة جانفي على مالك العقار المبني الكائن بمنطقة راجعة بالنظر إلى جماعة محلية، ما لم يكن العقار مخصّصا لنشاط خاضع للمعلوم على المؤسسات أو للمعلوم على النزل. وتساوي قاعدته 2 بالمائة من الثمن المرجعي للمتر المربع المبني مضروبا في المساحة المغطاة، وتتراوح نسبته بين 8 و14 بالمائة حسب عدد الخدمات التي ينتفع بها العقار.",
  "source": "Loi n° 97-11 du 3 février 1997, art. 1-5",
  "terme": "المعلوم على العقارات المبنية"
 },
 "taxe-terrains-non-batis": {
  "acronyme": "TNB",
  "autre": "Taxe sur les terrains non bâtis",
  "definition": "معلوم سنوي يُستوجب على مالك الأرض غير المبنية الكائنة بمنطقة راجعة بالنظر إلى جماعة محلية، بنسبة 0,3 بالمائة من القيمة التجارية الحقيقية للأرض، أو، عند تعذّر ذلك، حسب معلوم بالمتر المربع يُضبط بأمر لكلّ منطقة من مناطق مثال التهيئة العمرانية حسب كثافتها العمرانية.",
  "source": "Loi n° 97-11 du 3 février 1997, art. 30-33",
  "terme": "المعلوم على الأراضي غير المبنية"
 },
 "transfert-financier": {
  "autre": "Transfert financier",
  "definition": "موارد يدفعها مستوى من مستويات الحكم إلى مستوى آخر. وهي، حسب الغاية منها، تموّل المهامّ المفوَّضة، أو تحفّز، أو تصلح آثار التجاوز، أو تحقّق التعديل.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 195-198",
  "terme": "التحويلات المالية"
 },
 "tutelle": {
  "autre": "Tutelle",
  "definition": "الرقابة التي يمارسها المستوى المركزي على قرارات الجماعات المحلية. وتتعلّق بشرعية القرار، أي احترام الإجراءات، أو بملاءمته، أي موضوعه ومضمونه وأولويته؛ وتُمارَس مسبقا أو لاحقا.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 18-19",
  "terme": "سلطة الإشراف"
 }
}
;
// <<< glossaire-json
(function () {
  if (document.getElementById("glossaire-infobulles")) return;
  const bloc = document.createElement("script");
  bloc.type = "application/json";
  bloc.id = "glossaire-infobulles";
  bloc.textContent = JSON.stringify(SOCLE_GLOSSAIRE);
  document.head.appendChild(bloc);
})();
