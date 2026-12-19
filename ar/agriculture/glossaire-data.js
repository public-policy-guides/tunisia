// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "abandon-creances-agricoles": {
  "autre": "Abandon de créances agricoles",
  "definition": "التخلّي، لفائدة صغير المستغلّ، عن أصل وفوائد القروض الفلاحية غير المسدَّدة دون سقف لكلّ منتفع. نُظّم من 2013 إلى 2016 للقروض المتحصَّل عليها إلى غاية آخر 2012 التي لا يتجاوز أصلها 5000 دينار، باعتمادات مرصودة ونظر من اللجان الجهوية.",
  "source": "Loi n° 2013-54 du 30 décembre 2013 (LF 2014), art. 79",
  "terme": "التخلّي عن الديون الفلاحية"
 },
 "agence-fonciere-agricole": {
  "acronyme": "AFA",
  "autre": "Agence foncière agricole",
  "definition": "مؤسسة عمومية أُحدثت سنة 1977 تحت اسم وكالة الإصلاح الزراعي في المناطق السقوية العمومية، وأُعيدت تسميتها سنة 1999. تتولّى العمليات العقارية للإصلاح الزراعي: اقتناء القطع الزائدة والمعاوضات وإعادة الهيكلة وإحالة الأراضي إلى الفلاحين.",
  "source": "Loi n° 77-17 du 16 mars 1977",
  "terme": "الوكالة العقارية للفلاحة"
 },
 "ammonitrate": {
  "autre": "Ammonitrate",
  "definition": "سماد آزوتي (نترات النشادر) ينتجه ويورّده المجمع الكيميائي التونسي ويفوّته للفلاحين بسعر إداري. ويمثّل الفارق بين الكلفة التي يتحمّلها المجمع وهذا السعر دعمَ الأسمدة.",
  "source": "Le prix de la tonne de l'ammonitrate destiné aux agriculteurs fixé à 500 dinars la tonne (ministère du Commerce)",
  "terme": "الأمونيتر"
 },
 "apia": {
  "acronyme": "APIA",
  "autre": "Agence de promotion des investissements agricoles",
  "definition": "مؤسسة عمومية أُحدثت سنة 1982 تحت إشراف وزير الفلاحة، وهي شبّاك الاستثمار الفلاحي والصيد البحري: تنهض بالاستثمار وتدرس إسناد المشاريع وتقرّر لاحقًا المنح والمساهمات والقروض العقارية المسنَدة للمنتج.",
  "source": "Loi n° 82-67 du 6 août 1982, art. 16",
  "terme": "وكالة النهوض بالاستثمارات الفلاحية"
 },
 "calamite-naturelle-agricole": {
  "autre": "Calamité naturelle agricole",
  "definition": "عارض مناخي — جفاف أو فيضان أو عاصفة أو برَد — يُتلف المحصول أو الماشية. تُقَرّ كلّ جائحة تخوّل الحقّ في التعويض بنصّ مؤرّخ يُثبت وقوعها ويُلحِق قائمة الولايات والزراعات والفترة المعنيّة.",
  "source": "Loi n° 86-106 du 31 décembre 1986 (LF 1987), art. 52-56",
  "terme": "الجائحة الطبيعية الفلاحية"
 },
 "centre-technique-agricole": {
  "autre": "Centre technique agricole",
  "definition": "ذات معنوية ذات مصلحة اقتصادية عمومية تُحدَث بقرار من وزير الفلاحة بمبادرة من المنظمات المهنية لشعبة أو قطاع. يُحدَث دون رأس مال، يكيّف نتائج البحث مع المستغلّات ويتولّى إرشاد التقدّم الفني.",
  "source": "Loi n° 96-4 du 19 janvier 1996",
  "terme": "المركز الفني للقطاع الفلاحي"
 },
 "comptes-speciaux-agricoles": {
  "autre": "Comptes spéciaux agricoles",
  "definition": "حسابات تمدّ بها الدولة البنك الوطني الفلاحي بموارد مخصّصة للقرض الفلاحي. تُميَّز عن حسابات الادّخار الخاصة بالأفراد؛ وهي من حسابات البنك وتُعرَض في كتاب المنشآت العمومية.",
  "terme": "الحسابات الخاصة الفلاحية"
 },
 "crda": {
  "acronyme": "CRDA",
  "autre": "Commissariat régional au développement agricole",
  "definition": "الإدارة الفلاحية للدولة على مستوى الولاية. أُحدثت سنة 1974 ثم أصبحت سنة 1989 مؤسسات عمومية ذات صبغة إدارية تتمتّع بالاستقلال المالي، مندوبية في كلّ ولاية، تحت إشراف وزير الفلاحة؛ تنفّذ السياسة الفلاحية وتتصرّف في الملك العمومي للمياه وفي منشآت المناطق السقوية العمومية وتتولّى الإرشاد الفلاحي.",
  "source": "Loi n° 89-44 du 8 mars 1989, art. 1",
  "terme": "المندوبية الجهوية للتنمية الفلاحية"
 },
 "credit-agricole-bonifie": {
  "autre": "Crédit agricole bonifié",
  "definition": "قرض يُسنَد إلى صغار الفلاحين وصغار الصيّادين بنسبة فائدة أدنى من نسبة السوق، تتحمّل الدولة جزءًا من كلفته (تدعيم نسبة الفائدة). ضُبط سنة 1995، ويُميَّز عن التنفيل في التقاعد. موجَّه إلى صغار المستغلّين مقابل مساهمة ذاتية دنيا.",
  "source": "Décret n° 95-793 du 2 mai 1995",
  "terme": "القرض الفلاحي المدعّم"
 },
 "credit-saisonnier-campagne": {
  "autre": "Crédit saisonnier de campagne",
  "definition": "قرض قصير الأجل يموّل موسمًا فلاحيًا — بالنسبة لزراعة الحبوب، مستلزمات وأشغال موسم واحد. تتكفّل الدولة بجزء من فائدته منذ 2023، للقروض التي لا يتجاوز أصلها 50 ألف دينار المسنَدة لصغار منتجي الحبوب.",
  "source": "Décret n° 2023-545 du 20 juillet 2023",
  "terme": "القرض الموسمي"
 },
 "credits-de-paiement": {
  "autre": "Crédits de paiement",
  "definition": "اعتمادات تمكّن من الأمر بصرف النفقات خلال السنة، وتُلغى الاعتمادات غير المستعملة في نهاية السنة.",
  "source": "قانون أساسي عدد 15 لسنة 2019, art. 22",
  "terme": "اعتمادات الدفع"
 },
 "ctama": {
  "acronyme": "CTAMA",
  "autre": "Caisse tunisienne d'assurances mutuelles agricoles",
  "definition": "شركة تأمين ذات صبغة تعاونية تخضع لمجلّة التأمين، وهي الفاعل الرئيسي في التأمين التعاوني الفلاحي. تعيد تأمين وتضمن شبكة من الصناديق الجهوية للتأمين التعاوني الفلاحي وتحتلّ موقعًا مهيمنًا على الخطر الفلاحي المُغطّى تعاقديًا وبالقانون الخاص.",
  "source": "Loi n° 92-24 du 9 mars 1992 (code des assurances)",
  "terme": "الصندوق التونسي للتأمين التعاوني الفلاحي"
 },
 "encouragement-developpement-agriculture": {
  "autre": "Encouragement de l'État au développement de l'agriculture",
  "definition": "نظام مساعدة مؤسِّس أُحدث سنة 1963 للمحافظة على المياه والتربة والرفع من مردودية الأراضي المزروعة والبناءات الريفية. المساعدة فنّية (دراسات أوّلية) ومالية، عبر منح وقروض مدعّمة؛ أُعيدت كتابة تعريفتها سنة 1990 (منحة، قرض، تدعيم، منحة تعويضية).",
  "source": "Loi n° 63-17 du 27 mai 1963",
  "terme": "تشجيع الدولة على تنمية الفلاحة"
 },
 "epa": {
  "acronyme": "EPA",
  "autre": "Établissement public à caractère administratif",
  "definition": "هيكل عمومي يتمتّع بالشخصية المعنوية والاستقلال المالي، يمارس مهمّة إدارية؛ ويخضع أعوانه للنظام الأساسي العام للوظيفة العمومية، الذي يشمل فصله الأول جميع هذه المؤسسات (القانون عدد 83-112).",
  "source": "القانون عدد 83-112 المؤرخ في 12 ديسمبر 1983 المتعلق بضبط النظام الأساسي العام لأعوان الدولة والجماعات المحلية والمؤسسات العمومية ذات الصبغة الإدارية",
  "terme": "المؤسسة العمومية ذات الصبغة الإدارية"
 },
 "fonds-indemnisation-calamites": {
  "autre": "Fonds d'indemnisation des dommages agricoles dus aux calamités naturelles",
  "definition": "صندوق أُحدث سنة 1987 باسم صندوق التعاون، وأُعيدت تسميته سنة 2018. يعوّض فلاح المناطق المُقَرّة بنسبة من الأضرار المتكبَّدة، تُقدَّر على ضوء خبرة. يُموَّل بمنحة من الدولة وبمساهمات الفلاحين المنخرطين فيه.",
  "source": "Loi n° 2017-66 du 18 décembre 2017 (LF 2018), art. 17",
  "terme": "صندوق التعويض عن الأضرار الفلاحية الناتجة عن الجوائح الطبيعية"
 },
 "fonds-national-garantie": {
  "acronyme": "FNG",
  "autre": "Fonds national de garantie",
  "definition": "صندوق يتكفّل، لفائدة الفلاحين المتضرّرين من جائحة مُقَرّة، بفوائد إعادة جدولة قروضهم الموسمية. وهو مستقلّ عن صندوق التعويض عن الأضرار الفلاحية الناتجة عن الجوائح الطبيعية: يتدخّل في القرض لا في التعويض عن الضرر.",
  "source": "Arrêté du 7 mai 2026 (calamité de sécheresse), pp. 861-863",
  "terme": "الصندوق الوطني للضمان"
 },
 "fosda": {
  "acronyme": "FOSDA",
  "autre": "Fonds spécial de développement agricole",
  "definition": "صندوق خاص للخزينة، يُسمّى الحساب المركزي لتنمية الفلاحة، يموّل امتيازات مجلّة تشجيع الاستثمارات ومنح نصوص أخرى، للمشاريع الفلاحية الأكبر. يرتبط بسياسة التشجيع لسنة 1963، ويتولّى تصرّفه البنك الوطني الفلاحي.",
  "source": "Rapport sur l'activité des fonds spéciaux — annexe 10 au projet de loi de finances 2020",
  "terme": "الصندوق الخاص لتنمية الفلاحة"
 },
 "fosdap": {
  "acronyme": "FOSDAP",
  "autre": "Fonds spécial de développement agricole et de la pêche",
  "definition": "صندوق خاص للخزينة يحمل منح وقروض استثمار المشاريع الصغرى للفلاحة والصيد البحري وتربية الأحياء المائية التي تسنِدها الوكالة، إضافة إلى القروض العقارية الفلاحية. يغطّي الفلاحة والصيد البحري معًا، وليس صندوقًا مستقلًّا للصيد البحري. يتولّى تصرّفه البنك الوطني الفلاحي مع البنك التونسي للتضامن.",
  "source": "Rapport sur l'activité des fonds spéciaux — annexe 10 au projet de loi de finances 2020",
  "terme": "الصندوق الخاص لتنمية الفلاحة والصيد البحري"
 },
 "fspa": {
  "acronyme": "FSPA",
  "autre": "Fonds spécial de promotion agricole",
  "definition": "صندوق خاص للخزينة ملحق بوزارة الفلاحة، أُحدث بقانون المالية لسنة 1973. يساعد خاصّة المنتفعين بمقاسم دولية ويمثّل السلف الميزاني لدعم الاستثمار الفلاحي.",
  "source": "Loi n° 72-87 du 27 décembre 1972 (LF 1973), art. 28-30",
  "terme": "الصندوق الخاص للنهوض بالفلاحة"
 },
 "groupement-developpement-agricole": {
  "acronyme": "GDA",
  "autre": "Groupement de développement agricole",
  "definition": "جمعية منتفعين تتولّى التصرّف المحلّي في ماء الري، وريثة جمعيات المصلحة المشتركة. تحيل مجلّة المياه على هذه المجامع في خصوص جمعيات المنتفعين؛ ولم يُحدَّد هنا نصّها الإطاري الحديث.",
  "source": "Loi n° 75-16 du 31 mars 1975 (code des eaux)",
  "terme": "مجمع التنمية الفلاحية"
 },
 "groupement-interprofessionnel": {
  "autre": "Groupement interprofessionnel",
  "definition": "ذات معنوية ذات مصلحة اقتصادية عمومية تتمتّع بالشخصية المدنية والاستقلال المالي، تجمع حول منتَج ما المنتجين والمحوّلين والمصدّرين في شعبة فلاحية. يُحدَث دون رأس مال ودون توزيع أرباح، يربط مراحل الشعبة وينظّم الأسواق ويستخلص معاليم مهنية مشتركة.",
  "source": "Loi n° 93-84 du 26 juillet 1993",
  "terme": "المجمع المهني المشترك"
 },
 "mise-en-valeur-agricole": {
  "autre": "Mise en valeur agricole",
  "definition": "واجب يُفرَض على مالك أرض بمنطقة سقوية عمومية في تجهيزها للريّ وحمايتها من ركود المياه وممارسة زراعات مسقية فيها. تُعدّ الأرض محياةً متى سُقِي 90 % على الأقلّ من مساحتها في غضون خمس سنوات من توفير الماء؛ ويترتّب عن الإخلال سقوط الحقّ في الماء.",
  "source": "Loi n° 63-18 du 27 mai 1963",
  "terme": "الإحياء الفلاحي"
 },
 "mission-budgetaire": {
  "autre": "Mission budgétaire",
  "definition": "مجموعة من البرامج تساهم في تنفيذ سياسات عمومية محددة، والاعتمادات الموضوعة على ذمّة كل رئيس مهمة.",
  "source": "قانون أساسي عدد 15 لسنة 2019, art. 1er",
  "terme": "المهمة"
 },
 "nomenclature-budgetaire": {
  "autre": "Nomenclature budgétaire",
  "definition": "تصنيف مداخيل الميزانية ونفقاتها إلى عناوين وأجزاء وأقسام وفصول وفقرات ؛ وبالنسبة إلى البلديات، نموذج يُصادَق عليه بأمر حكومي.",
  "source": "Décret gouvernemental n° 2020-52 du 23 janvier 2020, annexe",
  "terme": "تبويب الميزانية"
 },
 "office-mise-en-valeur": {
  "autre": "Office de mise en valeur des périmètres irrigués",
  "definition": "مؤسسة عمومية تهيّئ المنطقة السقوية وتنظّم فيها الإنتاج. أحدثتها الدولة على دفعات ابتداءً من 1958 (وادي مجردة)؛ وأُدمجت الدواوين ذات الصبغة الجهوية سنة 1989 في المندوبيات الجهوية للتنمية الفلاحية.",
  "source": "Loi n° 80-32 du 26 mai 1980",
  "terme": "ديوان تهيئة المناطق السقوية"
 },
 "orge-fourragere": {
  "autre": "Orge fourragère",
  "definition": "شعير موجَّه لتغذية الماشية، يتولّى ديوان الحبوب تمركز بيعه لمصنّعي أعلاف الماشية وفق حصص تسندها وزارة الفلاحة. ويمثّل الفارق بين سعر التفويت للصناعيين وسعر الشراء من المنتجين دعمًا ضمنيًا.",
  "source": "Vente — Office des céréales",
  "terme": "الشعير العلفي"
 },
 "perimetre-prive-irrigue": {
  "autre": "Périmètre privé irrigué",
  "definition": "منطقة سقوية يُحدثها ويهيّئها المستغلّ نفسه، خلافًا للمنطقة السقوية العمومية التي تهيّئها الدولة. وتدعم الدولة إحداثها — نقاط الماء والتهيئات — في إطار مساعدة الري الخاصّ المنظَّمة منذ 1972.",
  "source": "Décret n° 72-171 du 10 mai 1972",
  "terme": "المنطقة السقوية الخاصة"
 },
 "perimetre-public-irrigue": {
  "acronyme": "PPI",
  "autre": "Périmètre public irrigué",
  "definition": "منطقة تؤطّر فيها الدولة، مقابل التهيئة المائية التي تنجزها، مساحة الملكيات الفلاحية واستغلالها، وتربط الانتفاع بماء الري بواجب الإحياء. ويضبط نظامها العقاري قانون الإصلاح الزراعي في المناطق السقوية العمومية لسنة 1963.",
  "source": "Loi n° 63-18 du 27 mai 1963",
  "terme": "المنطقة السقوية العمومية"
 },
 "phosphate-diammonique": {
  "acronyme": "DAP",
  "autre": "Phosphate diammonique",
  "definition": "سماد فسفاطي ينتجه ويورّده المجمع الكيميائي التونسي ويفوّته للفلاحين بسعر إداري، شأنه شأن الأمونيتر.",
  "terme": "الفسفاط ثنائي الأمونيوم"
 },
 "pret-foncier-agricole": {
  "autre": "Prêt foncier agricole",
  "definition": "قرض يُسنَد للفلاح أو الصيّاد الشابّ لاقتناء أراضٍ فلاحية، بعنوان تشجيع الاستثمار. تدرسه الوكالة ويُحمَّل على موارد الصندوق الخاص لتنمية الفلاحة والصيد البحري.",
  "source": "Loi n° 82-67 du 6 août 1982",
  "terme": "القرض العقاري الفلاحي"
 },
 "prime-investissement-agricole": {
  "autre": "Prime d'investissement agricole",
  "definition": "امتياز مالي يُسنَد للمنتج بعنوان الاستثمار الفلاحي، يُميَّز عن الامتياز الجبائي. وتُميَّز المنحة المصادَق عليها (المتعهَّد بها بعنوان مشروع مسنَد) عن المنحة المصروفة. تدرسها الوكالة وتصرفها الصناديق الخاصة للخزينة.",
  "source": "Loi n° 82-67 du 6 août 1982",
  "terme": "منحة الاستثمار الفلاحي"
 },
 "prise-en-charge-interet": {
  "autre": "Prise en charge d'intérêt",
  "definition": "الصيغة الحديثة للتدعيم: بدل إسناد قرض بنسبة مخفّضة، تتكفّل الدولة بجزء من الفارق بين نسبة فائدة القرض ونسبة مرجعية. أُحدثت سنة 2023 للقروض الموسمية لزراعة الحبوب، في حدود ثلاث نقاط فوق نسبة الفائدة المتوسطة لسوق النقد.",
  "source": "Décret n° 2023-545 du 20 juillet 2023",
  "terme": "تكفّل الدولة بفارق نسبة الفائدة"
 },
 "prix-administre-cession": {
  "autre": "Prix administré de cession",
  "definition": "سعر بيع مُدخَل تضبطه الإدارة — بالنسبة للأسمدة، وزارة التجارة — دون الكلفة التي يتحمّلها المتعامل. والفارق بين هذه الكلفة والسعر الإداري هو الدعم الضمني للمُدخَل.",
  "terme": "سعر التفويت الإداري"
 },
 "recouvrement-des-couts": {
  "autre": "Recouvrement des coûts",
  "definition": "نسبة كلفة خدمة ما — هنا توفير ماء الري — التي يغطّيها السعر المفوتر للمنتفع. بالنسبة لماء الري، تغطّي التعريفة في أحسن الأحوال كلفة الاستغلال والصيانة، ولا تغطّي الاستثمار أبدًا.",
  "terme": "استرجاع التكاليف"
 },
 "redevance-domaine-public-hydraulique": {
  "autre": "Redevance du domaine public hydraulique",
  "definition": "معلوم يُستوجَب مقابل استعمال مياه الملك العمومي، يُميَّز عن تعريفة تسليم الماء داخل منطقة: يطال أخذ المورد، في مرحلة سابقة للتوزيع. ويُضبَط مقداره بقرار من الوزير المكلّف بالمالية.",
  "source": "Loi n° 75-16 du 31 mars 1975 (code des eaux)",
  "terme": "معلوم استعمال الملك العمومي للمياه"
 },
 "smsa": {
  "acronyme": "SMSA",
  "autre": "Société mutuelle de services agricoles",
  "definition": "هيكل خدمات للعالم الريفي يخضع لقانون 2005، يختلف عن التأمين: لا يحمل الخطر المناخي لكنّه ينتمي إلى الاقتصاد التعاوني ذاته للقطاع الفلاحي.",
  "source": "Loi n° 2005-94 du 18 octobre 2005",
  "terme": "الشركة التعاونية للخدمات الفلاحية"
 },
 "societe-mise-en-valeur-agricole": {
  "autre": "Société de mise en valeur et de développement agricole",
  "definition": "شركة تتولّى إحياء وتنمية أراضٍ فلاحية، خاصّة الأراضي الدولية. وهي المعنيّة بموجة سابقة للتخلّي عن الديون (مُدّدت سنتي 2001 و2002)، تختلف عن التخلّي عن ديون صغار المستغلّين لسنة 2013.",
  "terme": "شركة إحياء وتنمية الأراضي الفلاحية"
 },
 "souscription-annuelle-fonds": {
  "autre": "Souscription annuelle au fonds",
  "definition": "انخراط الفلاح في صندوق التعويض عن الجوائح، موسمًا بموسم، في أجل يُضبَط ببلاغ مشترك بين وزيرَي الفلاحة والمالية. ويشترط هذا الانخراط الحقّ في التعويض عند جائحة مُقَرّة.",
  "source": "Décret n° 2025-213 du 24 avril 2025",
  "terme": "الانخراط السنوي في الصندوق"
 },
 "subvention-implicite-irrigation": {
  "autre": "Subvention implicite à l'irrigation",
  "definition": "الفارق بين كلفة خدمة ماء الري — التعبئة والنقل والتوزيع والصيانة — والسعر المفوتر للمستغلّ. يتحمّله المتصرّفون الجهويون، وبعدهم ميزانية الدولة؛ ولا يظهر في شكل بند نفقة مُسمّى.",
  "terme": "الدعم الضمني للري"
 },
 "subvention-multiplication-semences": {
  "autre": "Subvention à la multiplication des semences",
  "definition": "دعم الدولة لإنتاج تعاونيات الفلاحين بذورًا مُراقَبة للزراعات الكبرى. يمنح ديوان الحبوب التعاونيات الضمان المالي للنفاذ إلى القرض؛ ووُسّع الدعم، الذي كان مقصورًا على الأصناف المحلية، إلى الأصناف المورّدة سنة 2020.",
  "terme": "دعم إكثار البذور"
 },
 "tarif-eau-irrigation": {
  "autre": "Tarif de l'eau d'irrigation",
  "definition": "سعر إداري يدفعه مستغلّ المنطقة السقوية العمومية مقابل الماء المُسلَّم، بالمتر المكعّب المستهلَك، مقرونًا غالبًا بجزء قارّ للهكتار. كان يُضبَط إلى 1966 بقرار منشور، وأصبح منذئذٍ يُضبَط من كلّ متصرّف جهوي خارج الرائد الرسمي؛ ولا توجد سلسلة وطنية متجانسة.",
  "source": "Arrêté du 30 octobre 1974 (distribution des eaux d'irrigation)",
  "terme": "تعريفة مياه الري"
 },
 "vulgarisation-agricole": {
  "autre": "Vulgarisation agricole",
  "definition": "نقل التقدّم الفني إلى المستغلّات الفلاحية. تضبطه وتنفّذه وكالة الإرشاد والتكوين الفلاحي المُحدَثة سنة 1990؛ وتتولّى تبليغه ميدانيًا المندوبيات الجهوية للتنمية الفلاحية والمراكز الفنية.",
  "source": "Loi n° 90-73 du 30 juillet 1990",
  "terme": "الإرشاد الفلاحي"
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
