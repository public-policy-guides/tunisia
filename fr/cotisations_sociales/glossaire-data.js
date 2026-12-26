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
 "assiette-cotisations": {
  "autre": "قاعدة الاشتراك",
  "definition": "Base sur laquelle les cotisations sont calculées. Dans le régime général de sécurité sociale, elle comprend, depuis la loi n° 95-101, l'ensemble des éléments des salaires, émoluments, indemnités et tous autres avantages, en espèces ou en nature, liés à la qualité de salarié, accordés directement ou indirectement ; en sont exclus, en tout ou en partie, les avantages revêtant un caractère de remboursement de frais, d'indemnisation ou d'action sociale, culturelle et sportive, dont un décret fixe la liste. Le régime de réparation des accidents du travail et des maladies professionnelles n'a pas d'assiette propre : la loi n° 94-28 (art. 17) et le décret n° 95-538 (art. 3) renvoient à celle de l'article 42 de la loi n° 60-30. Des décrets peuvent lui substituer une évaluation forfaitaire des salaires dans certaines professions.",
  "source": "Loi n° 95-101 du 27 novembre 1995, art. 1er (art. 42 nouveau de la loi n° 60-30)",
  "terme": "Assiette des cotisations"
 },
 "assure-social": {
  "autre": "المضمون الاجتماعي",
  "definition": "Personne affiliée à l'un des régimes de sécurité sociale à raison de son activité, et qui ouvre de ce fait des droits pour elle-même et pour ses ayants droit.",
  "source": "Loi n° 2004-71 du 2 août 2004, art. 4",
  "terme": "Assuré social"
 },
 "avance-tfp": {
  "autre": "التسبقة على الأداء على التكوين المهني",
  "definition": "Crédit d'impôt ouvert depuis 2009 aux entreprises qui forment leur personnel, imputable sur la taxe de formation professionnelle dans la limite de 60 % de la taxe due au titre de l'année précédente, lorsque celle-ci atteint au moins 1 000 dinars.",
  "source": "Loi n° 2007-69 du 27 décembre 2007, art. 27",
  "terme": "Avance sur la taxe de formation professionnelle"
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
 "cotisation-assure": {
  "autre": "اشتراك المضمون",
  "definition": "Cotisation due par l'assuré social lui-même, dans les régimes qui ne connaissent pas d'employeur : travailleurs non salariés (décret n° 95-1166, art. 10), Tunisiens à l'étranger (décret n° 89-107, art. 9), artistes, créateurs et intellectuels (loi n° 2002-104, art. 4). Le texte de chacun de ces régimes range les « cotisations des assurés » en tête de ses ressources, sans part patronale : l'assuré en supporte seul la totalité.",
  "source": "Décret n° 95-1166 du 3 juillet 1995, art. 10",
  "terme": "Cotisation de l'assuré"
 },
 "cotisation-supplementaire": {
  "autre": "الاشتراك الإضافي",
  "definition": "Majoration que la caisse peut imposer à l'employeur qui n'a pas remédié, dans le délai qu'elle lui a notifié, aux manquements constatés aux règles d'hygiène, de sécurité et de prévention des risques professionnels. Elle s'ajoute aux cotisations principales d'accidents du travail et de maladies professionnelles et s'exprime en proportion de celles-ci : 50 %, taux qui peut être doublé (art. 17), les cotisations supplémentaires étant portées à 100 % si le refus ou la négligence persistent (art. 18). Elle s'applique à compter du trimestre qui suit celui où la mise en demeure a expiré, et elle est supprimée, en tout ou en partie, quand l'employeur prouve qu'il s'est conformé aux mesures prescrites.",
  "source": "Décret n° 95-538 du 1er avril 1995, art. 13 et 16 à 20",
  "terme": "Cotisation supplémentaire"
 },
 "cotisations-sociales": {
  "autre": "الاشتراكات الاجتماعية",
  "definition": "Prélèvements obligatoires assis sur les salaires, finançant les régimes de sécurité sociale (retraite, maladie, prestations familiales).",
  "source": "Loi n° 60-30 du 14 décembre 1960",
  "terme": "Cotisations sociales"
 },
 "employes-de-maison": {
  "autre": "عمال المنازل",
  "definition": "Catégorie de travailleurs dont le décret n° 95-538 fixe directement la cotisation d'accidents du travail, en pourcentage du SMAG rapporté à 300 jours par an. Il en distingue trois groupes : les aides de ménage, les autres employés de maison sauf les chauffeurs, et les conducteurs de voitures ; les réparations sont calculées sur la même base. Leurs cotisations peuvent être payées annuellement ou au moment de la demande d'affiliation provisoire (art. 8, qui les nomme « gens de maison »). Le décret ne définit pas la catégorie.",
  "source": "Décret n° 95-538 du 1er avril 1995, art. 6",
  "terme": "Employés de maison"
 },
 "fonds-protection-sociale-travailleuses-agricoles": {
  "autre": "صندوق الحماية الاجتماعية للعاملات الفلاحيات",
  "definition": "Fonds sur lequel sont imputées les dépenses des programmes du régime de protection sociale des travailleuses agricoles (décret-loi n° 2024-4, art. 3), créé par l'article 15 de la loi de finances pour 2025 et géré par la CNSS. La travailleuse agricole est exemptée des cotisations à son financement. Ses ressources comprennent une subvention budgétaire, des recettes affectées et des dons.",
  "source": "Décret-loi n° 2024-4 du 22 octobre 2024, art. 3",
  "terme": "Fonds de protection sociale des travailleuses agricoles"
 },
 "foprolos": {
  "acronyme": "FOPROLOS",
  "autre": "المساهمة الراجعة لصندوق النهوض بالمسكن لفائدة الأجراء",
  "definition": "Prélèvement dû par tout employeur, public ou privé, à l'exception des exploitants agricoles privés, institué en 1977 au taux de 2 % des salaires soumis à cotisation sociale, ramené en 1989 à 1 % des salaires et rétributions. Il alimente un fonds qui finance l'accès des salariés au logement.",
  "source": "Loi n° 77-54 du 3 août 1977, art. 1-2",
  "terme": "Contribution au fonds de promotion du logement pour les salariés"
 },
 "inclusion-economique": {
  "autre": "الإدماج الاقتصادي",
  "definition": "Dans le décret-loi n° 2024-4, accès de la travailleuse agricole au travail salarié ou indépendant par des mécanismes de qualification, de formation, d'accompagnement et de financement de petites entreprises agricoles (art. 4 à 10). Traduction officielle ; le texte arabe, qui fait foi, dit « intégration » (الإدماج).",
  "source": "Décret-loi n° 2024-4 du 22 octobre 2024, art. 2 et 4 à 10",
  "terme": "Inclusion économique"
 },
 "louage": {
  "autre": "اللواج",
  "definition": "Mode de transport public des personnes que le décret n° 2000-1439 range avec le taxi et le transport rural. Les cotisations de ses travailleurs, aux régimes de sécurité sociale comme au régime des accidents du travail et des maladies professionnelles, sont calculées sur un salaire forfaitaire : le SMIG du régime de 48 heures rapporté à 2 400 heures par an, depuis le 1er juillet 2000. Le décret n° 95-538 (art. 5) soumet à un salaire forfaitaire les « chauffeurs de louage et de taxis » dans son édition française ; son édition arabe ne nomme pas le louage. Aucun de ces deux textes ne définit le louage.",
  "source": "Décret n° 2000-1439 du 27 juin 2000",
  "terme": "Louage"
 },
 "maladie-professionnelle": {
  "autre": "مرض مهني",
  "definition": "Toute manifestation morbide, infection microbienne ou affection dont l'origine est imputable par présomption à l'activité professionnelle de la victime. La liste des maladies présumées d'origine professionnelle et des principaux travaux susceptibles d'en être à l'origine est fixée par arrêté conjoint des ministres de la santé publique et des affaires sociales ; elle fixe aussi le délai de prise en charge pendant lequel le travailleur qui n'est plus exposé aux causes de la maladie conserve son droit à réparation, et elle est révisée au moins une fois tous les trois ans.",
  "source": "Loi n° 94-28 du 21 février 1994, art. 3",
  "terme": "Maladie professionnelle"
 },
 "regime-protection-sociale-travailleuses-agricoles": {
  "autre": "نظام الحماية الاجتماعية للعاملات الفلاحيات",
  "definition": "Ensemble institué par le décret-loi n° 2024-4 au profit des travailleuses agricoles, qui vise l'inclusion économique et garantit les prestations de l'assurance maladie, les pensions de vieillesse, d'invalidité et de survivants, la couverture des risques professionnels et les prestations du programme « Amen Social » (art. 1). Plus large que le régime de sécurité sociale, qui n'en est qu'un volet.",
  "source": "Décret-loi n° 2024-4 du 22 octobre 2024, art. 1",
  "terme": "Régime de protection sociale des travailleuses agricoles"
 },
 "remuneration-a-la-part": {
  "autre": "الخلاص بالحصة",
  "definition": "Mode de paiement des pêcheurs que le décret n° 95-538 retient comme critère : les cotisations d'accidents du travail des pêcheurs « payés à la part » et employés sur des bateaux de moins de trente tonneaux de jauge sont calculées sur un salaire forfaitaire, comme celles du secteur agricole, pour les travailleurs dont le salaire n'excède pas deux fois le SMAG. Le décret emploie l'expression sans la définir.",
  "source": "Décret n° 95-538 du 1er avril 1995, art. 4",
  "terme": "Rémunération à la part"
 },
 "salaire-forfaitaire": {
  "autre": "الأجر التقديري",
  "definition": "Salaire fixé par décret, qui tient lieu des salaires réels pour le calcul des cotisations de certaines catégories ou branches d'activité (loi n° 94-28, art. 17, al. 2). Le décret n° 95-538 en institue quatre pour le régime des accidents du travail et des maladies professionnelles — secteur agricole et pêche à la part, chauffeurs de louage et de taxis et « masseurs » des bains maures, employés de maison, travailleurs employés temporairement auprès des individus —, exprimés en multiples du SMAG ou du SMIG rapportés à une durée de travail et affectés, selon le cas, d'un coefficient. Le décret n° 2000-1439 fixe celui des travailleurs du transport par taxi, louage et transport rural.",
  "source": "Décret n° 95-538 du 1er avril 1995, art. 4 à 7",
  "terme": "Salaire forfaitaire"
 },
 "smag": {
  "acronyme": "SMAG",
  "autre": "الأجر الأدنى الفلاحي المضمون",
  "definition": "Salaire minimum légal applicable aux salariés du secteur agricole, exprimé par journée de travail. Il sert de référence aux régimes agricoles de sécurité sociale : le salaire de référence du régime des salariés agricoles en est un multiple (loi n° 81-6, art. 18 et 50), et la pension minimale, la limite de calcul et la revalorisation du régime agricole amélioré s'expriment par rapport à lui.",
  "source": "Loi n° 81-6 du 12 février 1981, art. 18 et 50",
  "terme": "Salaire minimum agricole garanti"
 },
 "smig": {
  "acronyme": "SMIG",
  "autre": "الأجر الأدنى المضمون لمختلف المهن",
  "definition": "Rémunération horaire ou mensuelle minimale légale applicable aux salariés des secteurs non agricoles régis par le code du travail. L'État le fixe par décret depuis le 1er janvier 1974. Il est fixé à l'heure et au mois, pour deux régimes de durée du travail : 48 heures et 40 heures par semaine.",
  "source": "Décret gouvernemental n° 2017-668 du 5 juin 2017",
  "terme": "Salaire minimum interprofessionnel garanti"
 },
 "tfp": {
  "acronyme": "TFP",
  "autre": "الأداء على التكوين المهني",
  "definition": "Prélèvement à la charge de l'employeur, institué en 1956, assis depuis 1989 sur les salaires et rétributions versés, au taux de 1 % dans les industries manufacturières et de 2 % dans les autres secteurs. Son produit alimente depuis 2000 un fonds spécial du Trésor consacré à la formation professionnelle.",
  "source": "Loi n° 88-145 du 29 décembre 1988 (loi de finances pour 1989), art. 29-30",
  "terme": "Taxe de formation professionnelle"
 },
 "travailleuse-agricole": {
  "autre": "العاملة الفلاحية",
  "definition": "Femme travaillant dans le secteur agricole au sens de l'article 3 du code du travail : soit non salariée, exerçant à titre principal une activité professionnelle agricole pour son propre compte, soit salariée, travaillant chez un ou plusieurs employeurs (décret-loi n° 2024-4, art. 2).",
  "source": "Décret-loi n° 2024-4 du 22 octobre 2024, art. 2",
  "terme": "Travailleuse agricole"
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
