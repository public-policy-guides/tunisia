// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "accident-du-travail": {
  "autre": "حادث شغل",
  "definition": "Fait générateur de la branche de réparation régie par la loi n° 94-28 : soins servis dès l'information de la caisse, indemnité journalière pendant l'incapacité temporaire, puis rente ou capital en cas d'incapacité permanente.",
  "source": "Loi n° 94-28 du 21 février 1994, art. 3",
  "terme": "Accident du travail"
 },
 "caisse-centrale-prestations-sociales": {
  "autre": "الصندوق المركزي للمنح الاجتماعية",
  "definition": "Caisse unique chargée du service des allocations familiales par la loi n° 58-130 du 22 novembre 1958, à compter du 15 décembre 1958, à la place des caisses de compensation dont l'agrément est retiré (art. 1 et 9). La loi n° 60-30 abroge ce texte et maintient auprès de la CNSS les affiliations et les immatriculations faites auprès d'elle (art. 125, 126 et 131).",
  "source": "Loi n° 58-130 du 22 novembre 1958, art. 1",
  "terme": "Caisse centrale des prestations sociales"
 },
 "caisse-compensation-allocations-familiales": {
  "autre": "صندوق تعويض المنح العائلية",
  "definition": "Organisme agréé qui sert, sous le régime du décret du 8 juin 1944, les allocations familiales des salariés de ses employeurs adhérents, sur leurs cotisations. Trois caisses existaient ; la loi n° 58-130 leur retire l'agrément et leur substitue une caisse unique (art. 1 et 5).",
  "source": "Loi n° 58-130 du 22 novembre 1958, art. 1",
  "terme": "Caisse de compensation des allocations familiales"
 },
 "cavis": {
  "acronyme": "CAVIS",
  "autre": "صندوق تأمين الشيخوخة والعجز والباقين بقيد الحياة بعد وفاة المنتفع بجراية",
  "definition": "Caisse autonome créée dans le cadre de la Caisse nationale de sécurité sociale par le décret n° 76-981 du 19 novembre 1976 pour gérer le régime unique issu de la fusion du régime légal de pensions de vieillesse, d'invalidité et de survie des salariés non agricoles, institué par le décret n° 74-499, avec les régimes conventionnels du même ordre (art. 1). Seule chargée du régime légal, elle peut aussi gérer des régimes conventionnels à titre principal ou complémentaire (art. 2) ; la CNSS assure pour son compte le recouvrement, le contrôle et le service des prestations (art. 24). Le décret n° 89-107 lui délègue la gestion des pensions du régime des travailleurs tunisiens à l'étranger. Le décret n° 94-1477 abroge le décret n° 76-981 et transfère à la CNSS les régimes légaux et conventionnels qu'elle gérait (art. 1-2).",
  "source": "Décret n° 76-981 du 19 novembre 1976, art. 1-2",
  "terme": "Caisse d'assurance vieillesse, invalidité et survivants"
 },
 "cnam": {
  "acronyme": "CNAM",
  "autre": "الصندوق الوطني للتأمين على المرض",
  "definition": "Organisme gérant le régime unifié d'assurance maladie (créé en 2004) ; établissement public à caractère non administratif sous tutelle du ministère des Affaires sociales.",
  "source": "Loi n° 2004-71 du 2 août 2004, art. 7",
  "terme": "Caisse nationale d'assurance maladie"
 },
 "cnrps": {
  "acronyme": "CNRPS",
  "autre": "الصندوق الوطني للتقاعد والحيطة الاجتماعية",
  "definition": "Organisme gérant les régimes de retraite et de prévoyance du secteur public ; établissement public à caractère non administratif sous tutelle du ministère des Affaires sociales.",
  "source": "Loi n° 85-12 du 5 mars 1985",
  "terme": "Caisse nationale de retraite et de prévoyance sociale"
 },
 "cnss": {
  "acronyme": "CNSS",
  "autre": "الصندوق الوطني للضمان الاجتماعي",
  "definition": "Organisme gérant les régimes de sécurité sociale des travailleurs du secteur privé ; établissement public à caractère non administratif sous tutelle du ministère des Affaires sociales.",
  "source": "Loi n° 60-30 du 14 décembre 1960",
  "terme": "Caisse nationale de sécurité sociale"
 },
 "compte-de-compensation": {
  "autre": "حساب المقاصّة",
  "definition": "Compte que la Caisse nationale de sécurité sociale établit pour chacun des régimes qu'elle gère : il porte en recettes la quote-part des cotisations réservée au régime et la quote-part des autres recettes qui lui revient, en dépenses les charges du régime, dont une quote-part des frais de fonctionnement (loi n° 60-30, art. 22). Le décret n° 2000-1902 le maintient parmi les comptes arrêtés chaque année (art. 9).",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 22",
  "terme": "Compte de compensation"
 },
 "compte-diversification-securite-sociale": {
  "autre": "حساب تنويع مصادر الضمان الاجتماعي",
  "definition": "Compte spécial du Trésor ouvert par l'article 12 du décret-loi n° 2021-21 (loi de finances pour 2022) pour financer les caisses de sécurité sociale. Il est alimenté par le produit de la contribution sociale de solidarité, d'autres recettes pouvant lui être affectées ; le ministre chargé de la sécurité sociale en est l'ordonnateur, et ses recettes sont réparties entre les caisses selon des critères fixés par son arrêté.",
  "source": "Décret-loi n° 2021-21 du 28 décembre 2021, art. 12",
  "terme": "Compte de diversification des sources de sécurité sociale"
 },
 "contrat-programme": {
  "autre": "عقد البرنامج",
  "definition": "Convention pluriannuelle par laquelle l'État et une entreprise ou un établissement public arrêtent les objectifs d'exploitation et d'investissement de l'organisme et les concours financiers de l'État, dans le cadre du régime des participations et entreprises publiques (loi n° 89-9 du 1er février 1989) ; le ministère de tutelle et l'organisme la signent. Pour les caisses de sécurité sociale, elle est arrêtée par le conseil d'administration et approuvée par la tutelle (décret n° 2000-1902 pour la CNSS ; décret n° 2005-321 pour la CNAM) ; pour les opérateurs de transport, elle fixe objectifs, moyens et concours.",
  "source": "Loi n° 89-9 du 1er février 1989",
  "terme": "Contrat-programme"
 },
 "controleur-d-etat": {
  "autre": "مراقب الدولة",
  "definition": "Agent placé auprès d'une caisse de sécurité sociale pour le compte de l'État (décret n° 2000-1902, art. 18, pour la CNSS ; décret n° 2005-321, pour la CNAM). La loi n° 60-30 prévoyait, auprès de la CNSS, un contrôleur technique et un contrôleur financier (art. 29-33), et le décret n° 76-3 un contrôleur financier auprès de la CNRPS.",
  "source": "Décret n° 2000-1902 du 24 août 2000, art. 18",
  "terme": "Contrôleur d'État"
 },
 "css": {
  "acronyme": "CSS",
  "autre": "المساهمة الاجتماعية التضامنية",
  "definition": "Contribution instituée « au profit des caisses sociales » par la loi de finances pour 2018 (art. 53), due par les personnes physiques soumises au barème de l'impôt sur le revenu et par les entreprises soumises à l'impôt sur les sociétés, y compris celles qui en sont exonérées. Depuis 2022, son produit alimente le compte de diversification des sources de sécurité sociale.",
  "source": "Loi n° 2017-66 du 18 décembre 2017, art. 53",
  "terme": "Contribution sociale de solidarité"
 },
 "epna": {
  "acronyme": "EPNA",
  "autre": "المؤسسة العمومية التي لا تكتسي صبغة إدارية",
  "definition": "Organisme public doté de la personnalité morale et de l'autonomie de gestion, exerçant une activité technique, économique ou sociale ; certains EPNA sont, par décret, considérés comme entreprises publiques.",
  "source": "Loi n° 89-9 du 1er février 1989, art. 8",
  "terme": "Établissement public à caractère non administratif"
 },
 "fonds-de-reserve": {
  "autre": "صندوق الاحتياط",
  "definition": "Réserve propre à chaque régime d'une caisse de sécurité sociale, qui reçoit ses excédents et supporte ses déficits ; lorsqu'elle tombe sous le minimum fixé, le conseil d'administration est tenu de proposer une majoration du taux de cotisation ou toute autre mesure de nature à rétablir l'équilibre (loi n° 60-30, art. 23, pour la CNSS). La règle est reprise pour la CNRPS (décret n° 76-3, art. 13) et pour la CNAM (décret n° 2005-321, art. 11).",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 23",
  "terme": "Fonds de réserve"
 },
 "fonds-de-securite-sociale": {
  "autre": "صناديق الضمان الاجتماعي",
  "definition": "Sous-secteur des administrations publiques (comptes nationaux, SNA 2008 / GFSM 2014) regroupant les unités gérant des régimes de sécurité sociale obligatoires. En Tunisie, les caisses sociales (CNSS, CNRPS, CNAM) y sont rattachées économiquement bien qu'elles soient juridiquement des EPNA.",
  "source": "System of National Accounts 2008",
  "terme": "Fonds de sécurité sociale"
 },
 "gestion-financiere-distincte": {
  "autre": "التصرّف المالي المستقلّ",
  "definition": "Règle selon laquelle un régime géré par la Caisse nationale de sécurité sociale tient ses recettes, ses dépenses et ses réserves à part, « dans le cadre de l'organisation financière générale » de la caisse. Elle est posée pour les pensions du secteur non agricole (décret n° 74-499, art. 7), puis pour les régimes agricoles (loi n° 81-6, art. 6) et le régime agricole amélioré (loi n° 89-73).",
  "source": "Décret n° 74-499 du 27 avril 1974, art. 7",
  "terme": "Gestion financière distincte"
 },
 "regime-de-prevoyance": {
  "autre": "نظام الحيطة",
  "definition": "Régime obligatoire institué par un décret du 12 avril 1951 en faveur des personnels de l'État et des collectivités publiques, qui couvre les interventions chirurgicales, la longue maladie et le décès. Géré d'abord par la Société de prévoyance des fonctionnaires et employés tunisiens, il est confié en 1959 à la Caisse de prévoyance sociale (loi n° 59-45, art. 1).",
  "source": "Loi n° 59-45 du 15 avril 1959, art. 1",
  "terme": "Régime de prévoyance"
 },
 "reserve-technique": {
  "autre": "الاحتياطي الفنّي",
  "definition": "Réserve d'un régime de pensions de la Caisse nationale de sécurité sociale, constituée par l'excédent de ses recettes sur ses dépenses, placée à moyen ou long terme et comptabilisée à part. Le régime des salariés non agricoles la reçoit en 1974, et le régime agricole en 1981, avec une dotation initiale prélevée sur les excédents des autres régimes de la caisse (décret n° 74-499, art. 10-12 ; loi n° 81-6, art. 7).",
  "source": "Décret n° 74-499 du 27 avril 1974, art. 10-12",
  "terme": "Réserve technique"
 },
 "rsa": {
  "acronyme": "RSA",
  "autre": "نظام الأجراء الفلاحيين",
  "definition": "Régime de sécurité sociale des salariés agricoles, organisé par les titres I et II de la loi n° 81-6 du 12 février 1981, en vigueur au 1er janvier 1981, et géré par la CNSS. Sa pension repose sur un salaire de référence forfaitaire, multiple du SMAG, et elle est révisée à chaque paiement proportionnellement à la variation du SMAG. En 1981, la pension de survivant va à la veuve et au veuf invalide (art. 60) ; la loi n° 96-66, exécutoire le 4 août 1996, l'ouvre au conjoint survivant, et la loi n° 97-61 réécrit les droits des orphelins avec effet au 1er mai 1997 ; la loi n° 2007-43, exécutoire le 2 juillet 2007, révise ceux de la fille.",
  "source": "Loi n° 81-6 du 12 février 1981, titres I et II",
  "terme": "Régime des salariés agricoles"
 },
 "rsaa": {
  "acronyme": "RSAA",
  "autre": "النظام الفلاحي المحسَّن",
  "definition": "Régime ajouté à la loi n° 81-6 sous la forme d'un titre III par la loi n° 89-73 du 2 septembre 1989, en vigueur au 1er octobre 1989. Il s'applique aux coopérateurs salariés des sociétés et coopératives agricoles, aux salariés des exploitants employant au moins trente salariés permanents et à certains pêcheurs et petits armateurs. Il renvoie aux règles du régime des salariés agricoles dans la mesure où il n'y déroge pas, mais retient des salaires réels, bornés à six fois le SMAG, et fixe une pension minimale égale à la moitié du SMAG rapporté à 300 jours.",
  "source": "Loi n° 89-73 du 2 septembre 1989",
  "terme": "Régime agricole amélioré"
 },
 "spfet": {
  "autre": "الجمعية الاحتياطية للموظفين والمستخدمين التونسيين",
  "definition": "Organisme qui sert, sous le Protectorat, les pensions de retraite des fonctionnaires de l'État et des collectivités publiques et gère leur régime de prévoyance. La loi n° 59-18 du 5 février 1959 dispose qu'elle prend l'appellation de Caisse nationale de retraites (art. 1), l'une des deux caisses réunies en 1976 dans la CNRPS.",
  "source": "Loi n° 59-18 du 5 février 1959, art. 1",
  "terme": "Société de prévoyance des fonctionnaires et employés tunisiens"
 },
 "surcompensation": {
  "autre": "الزيادة في تعويض المنح العائلية",
  "definition": "Mécanisme de péréquation entre caisses d'allocations familiales organisé par le décret du 8 novembre 1956 : les employeurs des caisses dont le rapport des prestations aux salaires est inférieur à celui de l'ensemble des caisses acquittent une contribution spéciale, versée à un compte du Trésor qui subventionne les caisses dont ce rapport est supérieur.",
  "source": "Décret du 8 novembre 1956 (surcompensation des allocations familiales), art. 2",
  "terme": "Surcompensation"
 },
 "taux-global": {
  "autre": "النسبة الجملية للاشتراكات",
  "definition": "Taux unique fixé par l'article 41 de la loi n° 60-30 pour l'ensemble des régimes que cette loi institue, à la charge de l'employeur et du travailleur, et non par risque. Sa ventilation par régime est proposée par le conseil d'administration de la Caisse nationale de sécurité sociale et approuvée par l'autorité de tutelle (art. 10 et 27). Certaines branches y sont financées par prélèvement, sans relèvement du prélèvement total : l'assurance maladie, la protection sociale des travailleurs et un point transféré aux accidents du travail en 1995.",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 10 et 41",
  "terme": "Taux global de cotisation"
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
