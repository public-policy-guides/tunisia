// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "affilie": {
  "autre": "Affilié",
  "definition": "الشخص الذي يفتح الحق في التغطية، خلافا للمنتفع الذي يضيف إلى المنخرط ذوي الحق منه.",
  "source": "Blel et Chahed, Lettre du CRES n° 5, 2014, p. 3, note 6",
  "terme": "المنخرط"
 },
 "apci": {
  "acronyme": "APCI",
  "autre": "Affections prises en charge intégralement",
  "definition": "أمراض ثقيلة أو مزمنة يتكفل النظام القاعدي للتأمين على المرض بعلاجها كليا، دون معلوم تعديلي، في حدود التعريفات التعاقدية. وتُضبط قائمتها بالقرار المشترك لوزير الشؤون الاجتماعية ووزير الصحة العمومية المؤرخ في 25 جوان 2007 المتعلق بتحديد قائمة الأمراض الثقيلة أو المزمنة المتكفل بها كليا من قبل الصندوق الوطني للتأمين على المرض.",
  "source": "Arrêté conjoint du 25 juin 2007 (affections lourdes ou chroniques)",
  "terme": "الأمراض الثقيلة أو المزمنة المتكفل بها كليا"
 },
 "ayant-droit": {
  "autre": "Ayant droit",
  "definition": "الشخص الذي يستمدّ حقّه في المنافع من صلته بمضمون اجتماعي لا من انخراط خاصّ به: القرين والأبناء المتكفَّل بهم، والأصول في بعض الحالات.",
  "source": "Loi n° 2004-71 du 2 août 2004, art. 4",
  "terme": "ذو الحقّ"
 },
 "beneficiaire": {
  "autre": "Bénéficiaire (assurance maladie)",
  "definition": "الشخص المشمول بنظام التأمين على المرض: المنخرط — أي المضمون الاجتماعي الذي يفتح الحق — وذوو الحق منه. ويحتسب الصندوق الوطني للتأمين على المرض مقدارين مختلفين: المنخرطين والمنتفعين، ويشمل هؤلاء منخرطي المنظومات الثلاث والأجراء ذوي الدخل الضعيف والطلبة، مع ذوي حقهم.",
  "source": "Blel et Chahed, Lettre du CRES n° 5, 2014, p. 3, note 6",
  "terme": "المنتفع"
 },
 "carte-sanitaire": {
  "autre": "Carte sanitaire",
  "definition": "أداة تخطيط وترخيص توزّع على التراب الوطني الهياكل الصحية والتجهيزات الثقيلة الخاضعة لتقييس وزارة الصحة وتضبط إحداثها.",
  "source": "Loi n° 91-63 du 29 juillet 1991",
  "terme": "الخريطة الصحية"
 },
 "centre-soins-sante-base": {
  "acronyme": "CSB",
  "autre": "Centre de soins de santé de base",
  "definition": "هيكل صحي عمومي قريب، يمثّل أول اتصال بمنظومة العلاج، ويسدي خدمات الصحة الأساسية (الوقاية والعلاجات العادية ومتابعة الأم والطفل والبرامج الوطنية).",
  "source": "Loi n° 91-63 du 29 juillet 1991",
  "terme": "مركز الصحة الأساسية"
 },
 "charges-techniques": {
  "autre": "Charges techniques (d'une caisse)",
  "definition": "أعباء قائمة نتائج صندوق الضمان الاجتماعي بعنوان أنظمة المنافع، خلافا للأعباء الإدارية. وتجمع في القوائم المالية للصندوق الوطني للتأمين على المرض الأنظمة الثلاثة — التأمين على المرض والتأمينات الاجتماعية النقدية وحوادث الشغل والأمراض المهنية — وتتميز عن المنافع المصروفة التي هي مقياس خزينة.",
  "source": "États financiers de la Caisse nationale d'assurance maladie, exercices 2011 à 2015, p. 3",
  "terme": "الأعباء الفنية"
 },
 "comptes-de-la-sante": {
  "autre": "Comptes de la santé",
  "definition": "إطار محاسبي يرصد مجموع نفقات الصحة في البلاد ومموليها، حسب المنهجية الدولية لحسابات الصحة لمنظمة الصحة العالمية. وتعدها في تونس مجموعة متعددة القطاعات بقطب اقتصاديات الصحة بوزارة الصحة، اعتمادا على معطيات الوزارات والصندوق الوطني للتأمين على المرض وشركات التأمين والتعاونيات ومسوح المعهد الوطني للإحصاء.",
  "source": "Le financement des soins de santé en Tunisie. État actuel des dépenses de soins et perspectives de socialisation, sur le chemin de la couverture santé universelle, p. 791-792",
  "terme": "الحسابات الوطنية للصحة"
 },
 "corps-medical-hospitalo-sanitaire": {
  "autre": "Corps médical hospitalo-sanitaire",
  "definition": "سلك أطباء الصحة العمومية (الطب العام وطب الخط الأول)، يتميز عن السلك الطبي للمستشفيات وعن السلك الطبي الاستشفائي الجامعي.",
  "source": "Décret n° 2008-3449 du 10 novembre 2008, art. 17-18",
  "terme": "السلك الطبي الاستشفائي الصحي"
 },
 "depense-catastrophique": {
  "autre": "Dépense catastrophique de santé",
  "definition": "نفقات صحية تدفعها الأسرة مباشرة وتتجاوز عتبة من قدرتها على الدفع: 40 بالمائة من نفقاتها غير الغذائية حسب تعريف منظمة الصحة العالمية، أو 10 بالمائة من نفقاتها الجملية حسب العتبة التي يعتمدها البنك الدولي.",
  "source": "Évaluation économique de la réforme de l'assurance maladie en Tunisie, p. 48, note 43, et p. 122-127",
  "terme": "الإنفاق الصحي الكارثي"
 },
 "depense-courante-de-sante": {
  "autre": "Dépense courante de santé",
  "definition": "قيمة السلع والخدمات الصحية المستهلكة في البلاد خلال السنة، دون تكوين رأس المال (البنايات والتجهيزات)، حسب إطار حسابات الصحة. وتوزعها قاعدة منظمة الصحة العالمية بين تمويل عمومي داخلي وتمويل خاص داخلي — يشمل المدفوعات المباشرة للأسر — وموارد خارجية.",
  "source": "Le financement des soins de santé en Tunisie. État actuel des dépenses de soins et perspectives de socialisation, sur le chemin de la couverture santé universelle, encadré 1, p. 792",
  "terme": "النفقات الجارية للصحة"
 },
 "depenses-totales-de-sante": {
  "acronyme": "DTS",
  "autre": "Dépenses totales de santé",
  "definition": "في حسابات الصحة التي يعدها وزارة الصحة، مجموع النفقات الجارية للصحة وتكوين رأس المال الخام — البنايات والتجهيزات. وهي لا تُوصل بسلسلة منظمة الصحة العالمية التي لا تعتمد إلا النفقات الجارية.",
  "source": "Le financement des soins de santé en Tunisie. État actuel des dépenses de soins et perspectives de socialisation, sur le chemin de la couverture santé universelle, encadré 1, p. 792",
  "terme": "النفقات الجملية للصحة"
 },
 "etablissement-public-sante": {
  "acronyme": "EPS",
  "autre": "Établissement public de santé",
  "definition": "صنف من المؤسسات العمومية أحدثه إصلاح 1990-1991، يتمتع بالشخصية المدنية والاستقلال المالي، أقل استقلالا من المؤسسة العمومية ذات الصبغة الصناعية والتجارية وأكثر من المؤسسة العمومية ذات الصبغة الإدارية.",
  "source": "Loi n° 91-63 du 29 juillet 1991",
  "terme": "المؤسسة العمومية للصحة"
 },
 "filiere-privee": {
  "autre": "Filière privée",
  "definition": "صيغة تكفل بالخدمات الصحية في النظام القاعدي للتأمين على المرض، تقوم على أساس تنسيق مختلف مراحل العلاج والخدمات الصحية عن طريق طبيب متعاقد يختاره المضمون الاجتماعي ويطلق عليه «طبيب العائلة» (الأمر عدد 1367 لسنة 2007، الفصل 2).",
  "source": "Décret n° 2007-1367 du 11 juin 2007, art. 2",
  "terme": "المنظومة العلاجية الخاصة"
 },
 "filiere-publique": {
  "autre": "Filière publique",
  "definition": "صيغة تكفل بالخدمات الصحية في النظام القاعدي للتأمين على المرض، تقوم على أساس تنسيق مختلف مراحل العلاج والخدمات المسداة بالهياكل الصحية العمومية الراجعة بالنظر لوزارة الصحة العمومية ومصحات الضمان الاجتماعي والهياكل الصحية العمومية الأخرى المتعاقدة مع الصندوق (الأمر عدد 1367 لسنة 2007، الفصل 2). ويرسم فيها وجوبا المضمون الاجتماعي الذي لم يمارس حق الاختيار وأولو الحق منه (الفصل 5).",
  "source": "Décret n° 2007-1367 du 11 juin 2007, art. 2",
  "terme": "المنظومة العلاجية العمومية"
 },
 "forfait-conventionnel": {
  "autre": "Forfait conventionnel",
  "definition": "أجر جزافي تضبطه الاتفاقية أو ملاحقها لبعض الأعمال (الولادة والمعالجة بالإشعاع والأعمال باستعمال العناصر المشعة…)، يمثّل الحد الأقصى الذي يتقاضاه الطبيب المتعاقد.",
  "source": "Arrêté du 15 août 2007 (avenant n° 1, médecins de libre pratique)",
  "terme": "المبلغ الجزافي التعاقدي"
 },
 "honoraires-conventionnels": {
  "autre": "Honoraires conventionnels",
  "definition": "الأتعاب التي يتقاضاها مسدي الخدمات الصحية مقابل خدماته، المضبوطة بالاتفاقية القطاعية بين الصندوق والنقابة؛ تُعتمد أساسا للاسترجاع أو الدفع المباشر وهي قابلة للاحتجاج بها، ويُمنع تجاوزها.",
  "source": "Arrêté du 6 février 2007 (médecins de libre pratique), p. 390",
  "terme": "الأتعاب التعاقدية"
 },
 "hopital-circonscription": {
  "autre": "Hôpital de circonscription",
  "definition": "هيكل استشفائي من الخط الأول في المستوى الأوّلي، يُحدث على مستوى الدائرة في إطار التنظيم الصحي حسب المستويات.",
  "source": "Loi n° 91-63 du 29 juillet 1991",
  "terme": "المستشفى المحلي"
 },
 "hopital-regional": {
  "autre": "Hôpital régional",
  "definition": "هيكل استشفائي من المستوى الثاني، يُحدث بمقر الولاية، ويتوسط بين المستشفى المحلي والقطب الاستشفائي الجامعي في التنظيم الصحي حسب المستويات.",
  "source": "Loi n° 91-63 du 29 juillet 1991",
  "terme": "المستشفى الجهوي"
 },
 "indemnite-non-clientele": {
  "autre": "Indemnité de non-clientèle",
  "definition": "منحة شهرية تعوّض منع مزاولة العيادة الخاصة، خاصة بالأسلاك الطبية الاستشفائية المتفرغة كليا، ويتغير مقدارها حسب الرتبة.",
  "source": "Décret n° 89-299 du 15 février 1989",
  "terme": "منحة عدم مباشرة العيادة الخاصة"
 },
 "lettre-cle": {
  "autre": "Lettre clé",
  "definition": "حرف مخصص لصنف من الأعمال المهنية بالمجموعة العامة للأعمال المهنية، تُضرب قيمته بالدينار في معامل العمل لتحديد تعريفة العمل بالهياكل الصحية العمومية (قرار 19 ديسمبر 1996، الفصل 10).",
  "source": "Arrêté du 19 décembre 1996, art. 10",
  "terme": "الحرف المصطلح عليه"
 },
 "malade-payant": {
  "autre": "Malade payant",
  "definition": "مريض بهيكل صحي عمومي لا تشمله مجانية العلاج ولا التعريفة المنخفضة ولا التعهد بمقتضى الاتفاقيات المنصوص عليها بالفصول 35 و36 و37 من القانون عدد 63 لسنة 1991 ؛ ويدفع التعريفة المقررة للفحوص ولأيام الإقامة وللأعمال بمقتضى القرار المؤرخ في 19 ديسمبر 1996 (الفصل 1).",
  "source": "Arrêté du 19 décembre 1996, art. 1",
  "terme": "المريض الخاضع لدفع مقابل"
 },
 "medecin-conventionne": {
  "autre": "Médecin conventionné",
  "definition": "طبيب انخرط في الاتفاقية القطاعية الرابطة بين نقابته والصندوق؛ ولا تُغطى أعمال الطبيب غير المتعاقد.",
  "source": "Arrêté du 6 février 2007 (médecins de libre pratique), p. 391",
  "terme": "الطبيب المتعاقد"
 },
 "medecin-de-famille": {
  "autre": "Médecin de famille",
  "definition": "طبيب متعاقد يختاره المضمون الاجتماعي بحرية، وهو محور مسار العلاج المنسّق: يؤمّن الاتصال الأول ويوجّه عند الاقتضاء نحو بقية مسدي الخدمات.",
  "source": "Arrêté du 6 février 2007 (médecins de libre pratique), p. 391",
  "terme": "طبيب العائلة"
 },
 "parcours-soins-coordonne": {
  "autre": "Parcours de soins coordonné",
  "definition": "صيغة للنفاذ إلى العلاج تقترحها الاتفاقية على المضمونين: من ينخرط فيها يختار بحرية طبيب عائلة، وهو المرجع الأول الذي يوجّهه نحو العلاجات المختصة وينسّق التدخلات. وتخصّ الاتفاقية بعض الاختصاصات بنفاذ مباشر.",
  "source": "Arrêté du 6 février 2007 (médecins de libre pratique), p. 391",
  "terme": "مسار العلاج المنسّق"
 },
 "plan-developpement-quinquennal": {
  "autre": "Plan de développement quinquennal",
  "definition": "إطار للتخطيط الاقتصادي والاجتماعي تضبطه الدولة لمدة خمس سنوات، يحدد الأولويات والاستثمارات العمومية، ومنها استثمارات قطاع الصحة (التجهيز الاستشفائي وتكوين الأعوان والتغطية الصحية).",
  "source": "République tunisienne. Étude du secteur de la santé, § 6.1, pp. 73-75",
  "terme": "المخطط الخماسي للتنمية"
 },
 "resultat-technique": {
  "autre": "Résultat technique",
  "definition": "الفارق بين المداخيل الفنية والأعباء الفنية في قائمة نتائج الصندوق، قبل الأعباء الإدارية وسائر المداخيل والأعباء؛ وتدرجها القوائم المالية للصندوق الوطني للتأمين على المرض تحت اسم «الهامش الخام».",
  "source": "États financiers de la Caisse nationale d'assurance maladie, exercices 2011 à 2015, p. 3",
  "terme": "النتيجة الفنية"
 },
 "subvention-equilibre": {
  "autre": "Subvention d'équilibre",
  "definition": "منحة تسندها الدولة للمؤسسة العمومية للصحة لتوازن ميزانيتها، إلى جانب مداخيل النشاط (ومنها تسديدات الصناديق) والهبات.",
  "source": "Décret n° 91-1844 du 2 décembre 1991, art. 12-17",
  "terme": "منحة التوازن"
 },
 "systeme-de-remboursement": {
  "autre": "Système de remboursement",
  "definition": "صيغة تكفل بالخدمات الصحية تقوم على تلقي العلاج لدى مختلف مقدمي الخدمات الصحية في القطاعين العمومي والخاص المتعاقدين وتسديد المصاريف المنجرة عنها من قبل المضمون الاجتماعي واسترجاعها لاحقا من الصندوق في حدود نسب التكفل المتعلقة بالخدمات الصحية المسداة بعنوان النظام القاعدي (الأمر عدد 1367 لسنة 2007، الفصل 2).",
  "source": "Décret n° 2007-1367 du 11 juin 2007, art. 2",
  "terme": "نظام استرجاع المصاريف"
 },
 "ticket-moderateur": {
  "autre": "Ticket modérateur",
  "definition": "جزء المصاريف المحمول على كاهل المنتفع بالخدمات الصحية في النظام القاعدي للتأمين على المرض، ويمثّل الفارق بين المبالغ المستوجبة بعنوان الخدمات الصحية المسداة حسب التعريفات التعاقدية والمبالغ التي يتكفّل بها الصندوق الوطني للتأمين على المرض (الأمر عدد 1367 لسنة 2007، الفصل 2). ويخضع في المنظومة العلاجية العمومية لسقف سنوي.",
  "source": "Décret n° 2007-1367 du 11 juin 2007, art. 2",
  "terme": "المعلوم التعديلي"
 },
 "tiers-payant": {
  "autre": "Tiers payant",
  "definition": "آلية لا يدفع فيها المريض إلا حصته (المعلوم التعديلي) ويسدّد الصندوق مباشرة البقية لمسدي الخدمات الصحية، دون تسبقة لكامل المصاريف من المضمون.",
  "source": "Arrêté du 6 février 2007 (médecins de libre pratique), p. 393",
  "terme": "نظام الدفع من قبل الغير"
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
