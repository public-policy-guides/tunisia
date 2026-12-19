// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "agent-temporaire": {
  "autre": "العون الوقتي",
  "definition": "Catégorie d'agents publics distincte des fonctionnaires titulaires et des ouvriers, dotée avant 1998 de sa propre chaîne de textes de classement et de rémunération (décret n°73-316), et faisant l'objet d'une grille distincte dans les barèmes postérieurs.",
  "terme": "Agent temporaire"
 },
 "agents-des-douanes": {
  "autre": "أعوان الديوانة",
  "definition": "Agents des divers corps des douanes, régis par un statut général propre (loi n° 95-46 du 15 mai 1995), distinct du statut général de la fonction publique, et par des statuts particuliers pris par décret. Ils portent des grades de type militaire, mais sont payés sur la grille des salaires des agents de l'État ; leurs indemnités propres comprennent une prime de risque et une part du produit des amendes et confiscations.",
  "source": "Loi n° 95-46 du 15 mai 1995, art. 1er",
  "terme": "Agents des douanes"
 },
 "augmentation-generale-des-salaires": {
  "autre": "الزيادة العامة في الأجور",
  "definition": "Relèvement de la rémunération des agents publics, négocié par cycles entre l'Union générale tunisienne du travail (UGTT) et le gouvernement et fixé par décret, en dinars par mois et non en pourcentage ; un accord salarial n'a d'effet qu'une fois repris par décret. Dans la fonction publique, de 1993 à 2013, la majoration porte sur l'indemnité propre à chaque corps ; à compter du 1er janvier 2016, l'augmentation est fixée par catégorie, de A1 à D, et pour les ouvriers (décret gouvernemental n°2016-1) ; le programme de 2026 à 2028 est fixé par le décret n°2026-63. Pour les agents des entreprises publiques, un décret approuve, de 1991 à 2013, des augmentations dont il ne publie pas le montant ; le décret n°2026-64 en fixe lui-même le programme et les montants, par corps.",
  "source": "Décret gouvernemental n° 2016-1 du 5 janvier 2016",
  "terme": "Augmentation générale des salaires"
 },
 "avancement-echelon": {
  "autre": "الترقّي في الدرجة",
  "definition": "Progression d'un agent à l'échelon immédiatement supérieur de son grade. Dans le régime indiciaire, l'avancement d'échelon est automatique : il s'opère selon les cadences fixées par les statuts particuliers de chaque corps (loi n°83-112 portant statut général, art. 23 et 24).",
  "source": "Loi n° 83-112 du 12 décembre 1983, art. 23-24",
  "terme": "Avancement d'échelon"
 },
 "categorie-de-grade": {
  "autre": "صنف الرتبة",
  "definition": "Classement hiérarchique des grades de la fonction publique fixé par le décret n°99-12 du 4 janvier 1999 (modifié), qui répartit les grades en quatre catégories A, B, C et D selon le niveau de diplôme exigé au recrutement par concours externe ; ce classement sert de support à la grille de traitement de base. La catégorie A étant subdivisée en trois sous-catégories, les grades se rangent en six catégories, de A1 à D ; les augmentations générales des salaires sont fixées selon elles depuis le 1er janvier 2016. La catégorie A (art. 2) comprend trois sous-catégories : A1, recrutement au niveau du mastère au moins, ou du diplôme national d'ingénieur, ou équivalent (les anciens diplômes de troisième cycle — DEA/DESS — antérieurs à la réforme LMD restent admis ; sous-catégorie réécrite par le décret n°2003-2338 du 11 novembre 2003) (usuellement conception, cadres supérieurs) ; A2, niveau de la maîtrise au moins ou équivalent ; A3, niveau du premier cycle de l'enseignement supérieur au moins ou équivalent (A2 et A3 usuellement encadrement). La catégorie B (art. 3) correspond au baccalauréat au moins ou équivalent (usuellement maîtrise). La catégorie C (art. 4) correspond au cycle primaire achevé et à la 6ᵉ année secondaire au moins, ou au diplôme de fin d'études de l'enseignement de base et à la 3ᵉ année secondaire. La catégorie D (art. 5) correspond au cycle primaire achevé et à la 3ᵉ année secondaire au moins, ou au diplôme de fin d'études de l'enseignement de base (C et D usuellement exécution). Les diplômes de formation homologués au niveau requis sont admis dans chaque catégorie.",
  "source": "Décret n° 99-12 du 4 janvier 1999",
  "terme": "Catégorie de grade"
 },
 "categorie-entreprise-publique": {
  "autre": "صنف المؤسسة",
  "definition": "Classement d'une entreprise ou d'un établissement public, ou d'une société à majorité publique, dans l'une des six catégories — exceptionnelle, G, M, A, B, C — dont dépendent les éléments de rémunération de son chef. Le chef du gouvernement fixe le classement par arrêté, après avis d'une commission de classement ; un décret gouvernemental fixe la liste des entreprises de la catégorie exceptionnelle.",
  "source": "Décret gouvernemental n° 2015-2217 du 11 décembre 2015, art. 2",
  "terme": "Catégorie de classement de l'entreprise publique"
 },
 "chiffre-indiciaire": {
  "autre": "الرقم القياسي",
  "definition": "Nombre affecté à chaque emploi ou grade dans le système de rémunération en vigueur jusqu'au 31 décembre 1997, et à partir duquel le traitement était calculé. Les décrets de « classement hiérarchique et échelonnement indiciaire » attribuaient l'indice, tandis que des décrets « fixant le traitement global annuel » lui donnaient sa valeur en dinars. Ce mécanisme de conversion disparaît au 1er janvier 1998, avec la grille en dinars du décret n°97-1832, sans que le régime cesse d'être appelé « indiciaire ».",
  "terme": "Chiffre indiciaire"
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
 "comite-de-remuneration": {
  "autre": "لجنة التأجير",
  "definition": "Comité que le conseil d'administration d'une banque publique constitue obligatoirement en son sein. Il fixe les éléments de la rémunération du directeur général, que le conseil approuve, et les indicateurs de la part variable. Il compte trois membres, dont au moins un représente les participants publics et le préside.",
  "source": "Décret gouvernemental n° 2015-968 du 6 août 2015, art. 2",
  "terme": "Comité de rémunération"
 },
 "concours-externe-sur-dossiers": {
  "autre": "مناظرة خارجية بالملفات",
  "definition": "Concours de recrutement dans le secteur public où les candidats sont classés sur dossier, selon des critères que fixe le texte. Le décret-loi n° 2011-32 en fait, à titre dérogatoire, la voie des recrutements autorisés pour 2011 (art. 1er et 2) : un jury classe les candidats sur la base de l'année d'obtention du diplôme, de l'âge, de la situation familiale, de la mention du diplôme et des stages de formation (art. 3). La loi n° 2012-4 lui substitue le concours externe sur dossiers et sur épreuves.",
  "source": "Décret-loi n° 2011-32 du 27 avril 2011, art. 2",
  "terme": "Concours externe sur dossiers"
 },
 "conge-creation-entreprise": {
  "autre": "عطلة لبعث مؤسسة",
  "definition": "Congé qui peut être accordé au fonctionnaire titulaire pour créer une entreprise, pour trois ans au plus, renouvelable une fois, par arrêté du chef de l'administration ou décision du chef de l'établissement (statut général de la fonction publique, art. 50 bis, dans sa rédaction issue de la loi de finances pour 2022, art. 15). Pendant les trois premières années, le fonctionnaire garde sa couverture sociale, sans droit à l'avancement ni à la promotion : il verse ses cotisations de retraite, d'assurance maladie et de capital décès, et l'administration la part de l'employeur. Il perçoit la moitié de son traitement la première année, ou les deux premières années si l'entreprise est créée dans une zone de développement régional.",
  "source": "Décret-loi n° 2021-21 du 28 décembre 2021, art. 15",
  "terme": "Congé pour création d'entreprise"
 },
 "conseil-superieur-magistrature": {
  "autre": "المجلس الأعلى للقضاء",
  "definition": "Institution constitutionnelle garante, dans le cadre de ses attributions, du bon fonctionnement de la justice et de l'indépendance de l'autorité judiciaire (loi organique n° 2016-34, art. 1er). Il se compose de quatre organes : les conseils de la magistrature judiciaire, administrative et financière, et l'assemblée plénière des trois conseils (art. 8). Chaque conseil statue sur la carrière des magistrats qui relèvent de lui — nomination, promotion, mutation — et sur leur détachement ou leur mise à la retraite anticipée (art. 45) ; il ne fixe pas leur barème de rémunération. En 2022, un Conseil supérieur provisoire de la magistrature le remplace (décret-loi n° 2022-11).",
  "source": "Loi organique n° 2016-34 du 28 avril 2016, art. 1er",
  "terme": "Conseil supérieur de la magistrature"
 },
 "convention-collective-assurances": {
  "autre": "الاتفاقية المشتركة القطاعية للتأمين",
  "definition": "Convention collective de branche qui régit la classification et la rémunération des agents des sociétés d'assurance, publiques et privées confondues. Agréée par arrêté du 24 décembre 1975, elle prend effet au 1er janvier 1975 et vaut pour « l'ensemble du secteur des Assurances exerçant en Tunisie » ; sa révision est agréée le 23 août 1983, et quinze avenants suivent, de 1989 à 2022. D'abord dite « nationale », elle est dite « sectorielle » depuis l'avenant n° 7, agréé le 24 mai 2007. Sa grille donne un salaire mensuel pour 40 heures par semaine, sur 21 échelles — en 7 catégories, puis en 5 depuis 1983 — et 12 échelons d'ancienneté, 14 depuis le 1er juin 1999.",
  "source": "Convention collective nationale du secteur « Assurance » du 24 juillet 1975",
  "terme": "Convention collective sectorielle des assurances"
 },
 "convention-collective-banques": {
  "autre": "الاتفاقية المشتركة القطاعية لأعوان البنوك والمؤسسات المالية",
  "definition": "Convention collective de droit commun du travail régissant la classification des emplois et la rémunération des agents des banques et établissements financiers, publics comme privés, agréée par arrêté du ministre des Affaires sociales en application du Code du travail. Sa lignée remonte à un agrément de 1975 ; la convention révisée est agréée par arrêté du 17 février 2014, puis complétée par des avenants jusqu'à l'avenant n°5, de 2022. Son champ commun aux banques publiques et privées établit l'unité du cadre conventionnel, sans permettre à lui seul de comparer leurs niveaux effectifs de rémunération.",
  "source": "Arrêté du ministre des affaires sociales du 17 février 2014",
  "terme": "Convention collective sectorielle des banques et établissements financiers"
 },
 "convention-collective-sectorielle": {
  "autre": "الاتفاقية المشتركة القطاعية",
  "definition": "Accord négocié entre organisations d'employeurs et de salariés, fixant les conditions d'emploi et de rémunération (classification des emplois, grilles de salaires, indemnités) pour une branche d'activité donnée. Agréée par arrêté, elle s'impose à tous les employeurs et à tous les travailleurs de la branche. De 1969 à 2025, d'après les intitulés des arrêtés publiés au Journal officiel, 61 conventions sectorielles sont agréées dans 56 branches, et une cinquante-septième branche n'est connue que par ses avenants ; ce décompte est une borne basse. L'article 2 de la loi n° 85-78 permettait, à titre transitoire, à certaines sociétés à capital partiellement public de choisir entre le régime statutaire et les conventions collectives du secteur.",
  "terme": "Convention collective sectorielle"
 },
 "corps-diplomatique": {
  "autre": "السلك الدبلوماسي",
  "definition": "Corps des agents diplomatiques du ministère des affaires étrangères, régi par un statut particulier (décret n° 91-1077 du 22 juillet 1991) et, en ce qui n'y est pas dérogé, par le statut général de la fonction publique. Il compte quatre grades, trois en sous-catégorie A1 et un en A2. Depuis 1999, leurs échelons correspondent aux niveaux de rémunération de la grille des agents de l'État (décret n° 99-2358). En poste à l'étranger, les agents perçoivent en outre une rémunération propre au service à l'étranger (décret n° 73-167).",
  "source": "Décret n° 91-1077 du 22 juillet 1991, art. 23",
  "terme": "Corps diplomatique"
 },
 "css": {
  "acronyme": "CSS",
  "autre": "المساهمة الاجتماعية التضامنية",
  "definition": "Contribution instituée « au profit des caisses sociales » par la loi de finances pour 2018 (art. 53), due par les personnes physiques soumises au barème de l'impôt sur le revenu et par les entreprises soumises à l'impôt sur les sociétés, y compris celles qui en sont exonérées. Depuis 2022, son produit alimente le compte de diversification des sources de sécurité sociale.",
  "source": "Loi n° 2017-66 du 18 décembre 2017, art. 53",
  "terme": "Contribution sociale de solidarité"
 },
 "depart-volontaire": {
  "autre": "المغادرة الاختيارية",
  "definition": "Cessation définitive de fonctions qu'un agent public soumis à l'un des statuts généraux peut demander, à titre exceptionnel, en contrepartie d'une indemnité de départ (loi n° 2018-5, art. 1er et 7). L'agent doit compter cinq ans au moins de travail effectif soumis à retenue pour la retraite, et une commission spéciale statue sur sa demande (art. 2 à 4). Il ne peut plus être recruté, à quelque titre que ce soit, par l'État, les collectivités locales et les établissements et entreprises publics (art. 7), et garde ses droits à pension de retraite ou à allocation de vieillesse selon la législation en vigueur (art. 8).",
  "source": "Loi n° 2018-5 du 23 janvier 2018, art. 1er",
  "terme": "Départ volontaire (agents publics)"
 },
 "difference-compensatrice": {
  "autre": "الفارق التعويضي في الأجر",
  "definition": "Écart de salaire qui compense les désavantages d'un emploi — danger, éloignement, pénibilité — pour que des candidats de même qualification l'acceptent. Notion de l'analyse économique, distincte de l'indemnité compensatrice, élément de rémunération prévu par les textes.",
  "source": "Strengthening State Capabilities: The Role of Financial Incentives in the Call to Public Service",
  "terme": "Différence compensatrice"
 },
 "echelon": {
  "autre": "الدرجة",
  "definition": "Subdivision d'un grade traduisant l'ancienneté ; l'avancement d'échelon, par ancienneté, fait progresser l'agent dans son grade et relève le traitement de base correspondant au couple grade × échelon dans la grille.",
  "source": "Décret n° 2007-268 du 12 février 2007",
  "terme": "Échelon"
 },
 "echelonnement-indiciaire": {
  "autre": "التدرّج القياسي",
  "definition": "Classement hiérarchique des grades d'un corps les uns par rapport aux autres. Il était fixé, corps par corps, par une longue série de décrets « relatifs au classement hiérarchique et à l'échelonnement indiciaire », qui attribuaient à chaque grade son chiffre indiciaire (au moins depuis le décret n°60-328 de 1960). Depuis 1998, ce classement situe chaque grade dans la grille de traitement de base sans recourir à une valeur du point d'indice.",
  "terme": "Échelonnement indiciaire"
 },
 "effectif-autorise": {
  "autre": "العدد الجملي للأعوان المرخص فيهم",
  "definition": "Nombre de personnels autorisé au titre de l'année budgétaire au profit des ministères, y compris leurs services centraux et régionaux, et des établissements publics dont les budgets sont rattachés pour ordre au budget de l'État (loi organique du budget n° 2019-15, art. 1er). La loi de finances le fixe par mission, et il fait l'objet d'un vote global (art. 45 et 48) ; ces dispositions s'appliquent au plus tard à la fin de l'année 2020 (art. 70). C'est une autorisation votée, non un effectif observé.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 1er",
  "terme": "Effectif global du personnel autorisé"
 },
 "elasticite-offre-travail": {
  "autre": "مرونة عرض العمل",
  "definition": "Rapport entre la variation relative de la quantité de travail offerte — nombre de candidats, d'engagements ou d'heures — et la variation relative du salaire qui la provoque. Pour un employeur public, elle mesure de combien un relèvement du salaire relatif accroît le nombre de candidats ou d'engagés.",
  "source": "Strengthening State Capabilities: The Role of Financial Incentives in the Call to Public Service",
  "terme": "Élasticité de l'offre de travail"
 },
 "emploi-fonctionnel": {
  "autre": "الخطة الوظيفية",
  "definition": "Emploi de l'administration centrale — secrétaire général de département, directeur général, directeur, sous-directeur, chef de service — que le décret n° 85-980 prend pour référence dans le régime des pensions civiles et militaires. La voiture de fonction y est évaluée, au titre de la retraite, par référence à la rémunération de l'emploi fonctionnel que le décret fait correspondre à chaque catégorie de bénéficiaires (art. 5), et les chefs de missions diplomatiques et consulaires cotisent sur la rémunération de l'emploi fonctionnel qui leur correspond (art. 4). Le décret emploie la notion sans la définir.",
  "source": "Décret n° 85-980 du 11 août 1985, art. 4 et 5",
  "terme": "Emploi fonctionnel"
 },
 "enseignant-chercheur": {
  "autre": "المدرس الباحث",
  "definition": "Membre du corps des enseignants chercheurs des universités, régi par un statut particulier pris en application du statut général de la fonction publique (décret n° 93-1825 du 6 septembre 1993). Le corps compte quatre grades permanents : professeur de l'enseignement supérieur, maître de conférences, maître assistant et assistant. Depuis 1999, les échelons de ces grades correspondent aux niveaux de rémunération de la sous-catégorie A1 de la grille des agents de l'État (décret n° 99-1804). La rémunération comprend en outre des indemnités propres au corps, dont l'indemnité d'encadrement et de recherche.",
  "source": "Décret n° 93-1825 du 6 septembre 1993, art. 2",
  "terme": "Enseignant-chercheur"
 },
 "entreprises-publiques": {
  "autre": "المنشآت العمومية",
  "definition": "Sous-secteur des comptes nationaux (Public Corporations) regroupant les unités contrôlées par l'État qui produisent des biens et services marchands ; au sens juridique, périmètre défini par la loi n°89-9.",
  "source": "Loi n° 89-9 du 1er février 1989, art. 8",
  "terme": "Entreprises publiques"
 },
 "epa": {
  "acronyme": "EPA",
  "autre": "المؤسسة العمومية ذات الصبغة الإدارية",
  "definition": "Organisme public doté de la personnalité morale et de l'autonomie financière, exerçant une mission administrative ; son personnel relève du statut général de la fonction publique, dont l'article premier vise l'ensemble de ces établissements (loi n°83-112).",
  "source": "Loi n° 83-112 du 12 décembre 1983",
  "terme": "Établissement public à caractère administratif"
 },
 "epic": {
  "acronyme": "EPIC",
  "autre": "المؤسسة العمومية ذات الصبغة الصناعية والتجارية",
  "definition": "Établissement public exerçant une activité industrielle ou commerciale, dont les agents relèvent de la loi n°85-78 et non du statut général de la fonction publique.",
  "source": "Loi n° 85-78 du 5 août 1985",
  "terme": "Établissement public à caractère industriel et commercial"
 },
 "epna": {
  "acronyme": "EPNA",
  "autre": "المؤسسة العمومية التي لا تكتسي صبغة إدارية",
  "definition": "Organisme public doté de la personnalité morale et de l'autonomie de gestion, exerçant une activité technique, économique ou sociale ; certains EPNA sont, par décret, considérés comme entreprises publiques.",
  "source": "Loi n° 89-9 du 1er février 1989, art. 8",
  "terme": "Établissement public à caractère non administratif"
 },
 "forces-de-securite-interieure": {
  "autre": "قوات الأمن الداخلي",
  "definition": "Corps chargés du maintien de l'ordre et de la sécurité publique, dotés d'un statut spécial distinct du statut général de la fonction publique (loi n°82-70 du 6 août 1982). Ce statut couvre les agents de la sûreté nationale, de la garde nationale, de la protection civile ainsi que des services des prisons et de la rééducation.",
  "source": "Loi n° 82-70 du 6 août 1982",
  "terme": "Forces de sécurité intérieure"
 },
 "grade": {
  "autre": "الرتبة",
  "definition": "Position d'un agent dans la hiérarchie d'un corps, déterminant ses fonctions et, combinée à l'échelon, son traitement de base ; les grades sont organisés en catégories par le décret n°99-12. L'avancement de grade traduit une promotion.",
  "source": "Décret n° 99-12 du 4 janvier 1999",
  "terme": "Grade"
 },
 "gratification-exceptionnelle": {
  "autre": "مكافأة استثنائية",
  "definition": "Gratification qui peut être accordée aux agents des forces de sécurité intérieure, sous forme de promotion à un grade supérieur, d'avancement d'un ou de plusieurs échelons ou d'une prime globale, à ceux qui ont amélioré la qualité des services, évité à l'administration des dégâts graves ou se sont distingués par un haut degré de perfection dans leurs fonctions (loi n° 82-70, art. 25 quater, ajouté par la loi n° 2000-58). Elle est accordée directement par le Président de la République, ou sur proposition du ministre de l'intérieur après avis du conseil d'honneur du corps ; le ministre peut lui-même l'accorder, sous forme de promotion ou d'avancement, pour courage ou blessure grave en service.",
  "source": "Loi n° 2000-58 du 13 juin 2000, art. 25 quater",
  "terme": "Gratification exceptionnelle"
 },
 "grille-des-salaires": {
  "autre": "شبكة الأجور",
  "definition": "Barème annexé au décret n°97-1832 du 16 septembre 1997, qui fixe directement en dinars, depuis le 1er janvier 1998, le traitement de base mensuel pour chaque couple grade × échelon. Elle comprend trois tableaux distincts : fonctionnaires, agents temporaires et ouvriers. Sa composition est celle du 1er avril 2007 : l'article 2 bis, inséré par le décret n°2007-268, y intègre une partie des indemnités spécifiques et dispose que la grille est fixée conformément aux annexes, et non calculée à partir d'un point d'indice. Elle ne se confond pas avec la grille indiciaire en vigueur jusqu'au 31 décembre 1997, qui attribuait à chaque emploi un chiffre indiciaire converti en dinars par un décret distinct.",
  "source": "Décret n° 2007-268 du 12 février 2007, art. 2 bis",
  "terme": "Grille des salaires"
 },
 "indemnite-charge-securite": {
  "autre": "منحة التكاليف الأمنية",
  "definition": "Indemnité propre aux agents des forces de sécurité intérieure, attribuée par un décret du 1er février 1992 avec trois autres indemnités du même corps : l'indemnité de risque, l'indemnité de commandement et de responsabilité et l'indemnité de logement. Pour les agents relevant du ministère de la justice, ses montants sont augmentés par tranches en 2004, puis de 2005 à 2007 (décrets n° 2004-1335 et 2005-3168).",
  "source": "Décret n° 2004-1335 du 7 juin 2004",
  "terme": "Indemnité de charge de sécurité"
 },
 "indemnite-charges-militaires": {
  "autre": "منحة الكلف العسكرية",
  "definition": "Indemnité servie aux officiers, sous-officiers et hommes de troupe des armées de terre, de l'air et de la mer. Instituée pour l'armée de terre par le décret n° 67-158 du 31 mai 1967, puis pour les deux autres armées en 1968, elle est annuelle et son taux dépend du grade et de la situation de famille. Depuis le 1er octobre 2013, elle est majorée d'un montant mensuel uniforme pour tous les grades (décret n° 2013-3797).",
  "source": "Décret n° 67-158 du 31 mai 1967, art. 1er",
  "terme": "Indemnité pour charges militaires"
 },
 "indemnite-compensatrice": {
  "autre": "المنحة التعويضية",
  "definition": "Différentiel alloué lors du passage du calcul indiciaire à la grille en dinars de 1998, égal à l'écart entre l'ancienne rémunération de base de l'agent et l'échelon de la nouvelle grille auquel il est reclassé (décret n°97-1832, art. 6). Ce n'est pas un complément pérenne : elle est maintenue lors des avancements d'échelon mais cesse d'être servie en cas de promotion, de changement de grille ou au terme du dépassement du dernier échelon du grade, l'agent étant alors rangé au traitement immédiatement supérieur à la somme de son traitement et de son indemnité (décret n°97-2127, art. 1 et 2).",
  "source": "Décret n° 97-1832 du 16 septembre 1997, art. 6",
  "terme": "Indemnité compensatrice"
 },
 "indemnite-complementaire-de-responsabilite": {
  "autre": "المنحة التكميلية بعنوان المسؤولية",
  "definition": "Indemnité mensuelle de la première modalité de rémunération d'un chef d'entreprise publique, versée en plus du salaire que le dirigeant percevait légalement juste avant sa nomination. Son montant dépend de la catégorie de l'entreprise ; le décret de 2015 n'en donne aucun pour la catégorie exceptionnelle. Elle se distingue de l'indemnité provisoire pour remboursement des frais liés à la responsabilité du décret n°2014-12.",
  "source": "Décret gouvernemental n° 2015-2217 du 11 décembre 2015, art. 3",
  "terme": "Indemnité complémentaire de responsabilité"
 },
 "indemnite-de-gestion-et-d-execution": {
  "autre": "منحة التصرف والتنفيذ",
  "definition": "Indemnité du corps administratif commun et des grades équivalents de la fonction publique, instituée par le décret n°82-505 du 16 mars 1982. De 1993 à 2013, les augmentations des salaires de ses bénéficiaires prennent la forme d'une majoration de cette indemnité : par cycles de trois ans de 1993 à 2010, chaque tranche prenant effet au 1er juillet ; puis par deux tranches de 35 dinars, au 1er juillet 2012 et au 1er janvier 2013 (décret n°2012-2959). Les autres corps reçoivent leur majoration sur leur indemnité propre, par des décrets parallèles.",
  "source": "Décret n° 93-2062 du 11 octobre 1993",
  "terme": "Indemnité de gestion et d'exécution"
 },
 "indemnite-de-magistrature": {
  "autre": "منحة القضاء",
  "definition": "Indemnité attribuée aux magistrats selon leur grade, qui s'ajoute au traitement de base. Le décret n° 85-814 du 7 juin 1985 l'attribue aux magistrats de l'ordre judiciaire ; les magistrats du Tribunal administratif et de la Cour des comptes ont la leur. Depuis 1999, le traitement de base des magistrats suit la grille des agents de l'État : l'indemnité de magistrature et les avantages d'un emploi fonctionnel attachés au grade sont ce qui distingue leur rémunération.",
  "source": "Décret n° 85-814 du 7 juin 1985",
  "terme": "Indemnité de magistrature"
 },
 "indemnite-de-permanence-magistrats": {
  "autre": "منحة الاستمرار",
  "definition": "Indemnité spécifique instituée au profit des magistrats de l'ordre judiciaire (décret n° 2001-2125, art. 1er), en contrepartie des séances de permanence qu'ils assurent en dehors de l'horaire administratif (art. 2). Servie mensuellement depuis le 1er janvier 2002, selon le grade, elle est soumise à l'impôt sur le revenu et aux retenues au titre de la retraite, de la prévoyance sociale et du capital décès (art. 3).",
  "source": "Décret n° 2001-2125 du 10 septembre 2001, art. 1er à 3",
  "terme": "Indemnité de permanence (magistrats)"
 },
 "indemnite-de-poste": {
  "autre": "منحة المركز",
  "definition": "Indemnité versée aux agents du ministère des affaires étrangères en service à l'étranger, en sus des émoluments de leur grade (décret n° 73-167 du 6 avril 1973). Son taux dépend de la zone du poste, parmi trois zones, et de la tranche d'indice de l'agent (décret n° 73-168 du 6 avril 1973).",
  "source": "Décret n° 73-167 du 6 avril 1973, art. 5",
  "terme": "Indemnité de poste"
 },
 "indemnite-de-representation": {
  "autre": "منحة التمثيل",
  "definition": "Indemnité annuelle allouée aux agents du ministère des affaires étrangères qui dirigent une mission à l'étranger : ambassadeur chef de mission, consul général ou chargé d'affaires dirigeant une mission diplomatique, consul dirigeant un consulat (décret n° 73-167 du 6 avril 1973). Son montant, fonction de la qualité du chef de mission, est fixé par arrêté du Premier ministre.",
  "source": "Décret n° 73-167 du 6 avril 1973, art. 7",
  "terme": "Indemnité de représentation"
 },
 "indemnite-de-responsabilite": {
  "autre": "منحة المسؤولية",
  "definition": "Élément de la deuxième modalité de rémunération d'un chef d'entreprise publique, servi chaque mois avec le traitement de base et l'indemnité de logement, selon la catégorie de l'entreprise. Il réunit les quatre indemnités que prévoyait le décret n°2014-12 (représentation, gestion, frais liés à la responsabilité, indemnité spéciale ou complémentaire) et il est soumis à l'impôt sur le revenu et aux retenues de sécurité sociale.",
  "source": "Décret gouvernemental n° 2015-2217 du 11 décembre 2015, art. 4",
  "terme": "Indemnité de responsabilité"
 },
 "indemnite-encadrement-recherche": {
  "autre": "منحة التأطير والبحث",
  "definition": "Indemnité instituée au profit du corps de l'enseignement supérieur par le décret n° 85-1405 du 8 novembre 1985, et servie aux enseignants chercheurs des universités selon leur grade. Ses taux sont augmentés par des décrets successifs, notamment en 2011 et de 2020 à 2021 ; l'augmentation générale des salaires de 2026 à 2028 est servie aux enseignants chercheurs par son intermédiaire.",
  "source": "Décret n° 85-1405 du 8 novembre 1985",
  "terme": "Indemnité d'encadrement et de recherche"
 },
 "indemnite-parlementaire": {
  "autre": "المنحة البرلمانية",
  "definition": "Indemnité mensuelle versée au président et aux membres de l'assemblée parlementaire pendant leur mandat. Le décret-loi n° 60-9 du 18 février 1960 l'institue et en fixe le montant forfaitaire ; le fonctionnaire élu ne la cumule pas avec son traitement. De 1960 à 1988, la loi fixe son montant ; depuis la loi de finances pour 1989 (art. 72 à 74), un décret le fixe, et l'indemnité peut, à la demande du parlementaire, être calculée sur la base des salaires et indemnités de son grade d'origine dans la fonction publique ou les entreprises publiques. La règle est étendue aux membres de la Chambre des conseillers en 2005.",
  "source": "Décret-loi n° 60-9 du 18 février 1960",
  "terme": "Indemnité parlementaire"
 },
 "indemnite-provisoire-complementaire": {
  "autre": "المنحة الوقتية التكميلية",
  "definition": "Indemnité instituée en 1982 au profit des personnels militaires et des personnels de la police nationale, de la sûreté nationale, de la garde nationale, de la protection civile et des services pénitentiaires et du travail rééducatif (décret n° 82-515 du 16 mars 1982). Elle est commune aux militaires et aux corps de sécurité intérieure, et ne se confond pas avec l'indemnité complémentaire provisoire servie aux agents civils.",
  "source": "Décret n° 82-515 du 16 mars 1982",
  "terme": "Indemnité provisoire complémentaire (militaires et forces de sécurité intérieure)"
 },
 "indemnite-specifique": {
  "autre": "المنحة الخصوصية",
  "definition": "Indemnité propre à chaque corps, s'ajoutant au traitement de base. La recomposition de 2007 (décret n°2007-267) a transféré une partie des indemnités spécifiques de corps vers le traitement de base, à effet du 1ᵉʳ avril 2007.",
  "terme": "Indemnité spécifique"
 },
 "irpp": {
  "acronyme": "IRPP",
  "autre": "الضريبة على دخل الأشخاص الطبيعيين",
  "definition": "Impôt direct et progressif frappant le revenu net global des personnes physiques, retenu à la source sur les salaires (code de l'IRPP et de l'IS, loi n°89-114).",
  "source": "Loi n° 89-114 du 30 décembre 1989",
  "terme": "Impôt sur le revenu des personnes physiques"
 },
 "magistrat": {
  "autre": "القاضي",
  "definition": "Membre d'un corps de magistrats doté d'un statut propre, distinct du statut général de la fonction publique. Le droit tunisien connaît trois statuts distincts : les magistrats de l'ordre judiciaire (loi n°67-29 du 14 juillet 1967), les magistrats du Tribunal administratif (loi n°72-67 du 1ᵉʳ août 1972) et les membres de la Cour des comptes (décret-loi n°70-6 du 26 septembre 1970). Depuis 1999, leurs échelons correspondent aux niveaux de rémunération de la sous-catégorie A1 de la grille des agents de l'État ; ce qui leur est propre tient à leurs indemnités, dont l'indemnité de magistrature.",
  "source": "Loi n° 67-29 du 14 juillet 1967",
  "terme": "Magistrat"
 },
 "mission-budgetaire": {
  "autre": "المهمة",
  "definition": "Ensemble de programmes qui concourent à des politiques publiques déterminées, et des crédits mis à la disposition de chaque chef de mission.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 1er",
  "terme": "Mission budgétaire"
 },
 "niveau-de-remuneration": {
  "autre": "مستوى التأجير",
  "definition": "Rang de la grille des salaires des agents de l'État établie en 1997, à laquelle correspond, dans chaque catégorie ou sous-catégorie de grades, un traitement de base en dinars. Des décrets de concordance, pris corps par corps en 1999 et 2000, font correspondre chaque échelon de chaque grade à un niveau de rémunération et remplacent les classements indiciaires antérieurs. L'agent promu à un grade de la catégorie immédiatement supérieure est reclassé au niveau dont le traitement de base est immédiatement supérieur à celui qu'il percevait (décret n° 97-1832, art. 10, rédaction du décret n° 2007-268). Les militaires et les forces de sécurité intérieure ont une grille de niveaux qui leur est propre.",
  "source": "Décret n° 97-1832 du 16 septembre 1997",
  "terme": "Niveau de rémunération"
 },
 "ouvrier-de-l-etat": {
  "autre": "عامل الدولة",
  "definition": "Agent public relevant du statut du personnel ouvrier de l'État, des collectivités publiques locales et des établissements publics à caractère administratif (décret n°73-384). Distincts des fonctionnaires depuis le statut des ouvriers permanents de 1956, les ouvriers ont toujours été rémunérés sur une grille propre ; ils sont classés par « unités » et apparaissent à ce titre dans les accords salariaux.",
  "terme": "Ouvrier de l'État"
 },
 "pensions-civiles-militaires": {
  "autre": "الجرايات المدنية والعسكرية",
  "definition": "Régime de retraite commun aux agents civils et militaires du secteur public, géré par la Caisse nationale de retraite et de prévoyance sociale (CNRPS) : il n'existe pas de caisse militaire distincte. Ce régime est fixé par la loi n°85-12 du 5 mars 1985 portant régime des pensions civiles et militaires de retraite et des survivants dans le secteur public, modifiée notamment par la loi n°2019-37. Au sein de ce régime commun, le volet militaire connaît des paramètres dérogatoires (durées de services et âges de jouissance différenciés selon le grade).",
  "source": "Loi n° 85-12 du 5 mars 1985",
  "terme": "Pensions civiles et militaires"
 },
 "point-indice": {
  "autre": "قيمة النقطة الاستدلالية",
  "definition": "Notion héritée du modèle français de carrière, qui n'opère pas en Tunisie depuis le 1er janvier 1998. Jusqu'au 31 décembre 1997, des décrets « fixant le traitement global annuel » tenaient ce rôle, en donnant sa valeur en dinars au chiffre indiciaire de chaque emploi. Depuis, aucun texte ne publie de « valeur du point » qui, appliquée à un indice, déterminerait le traitement de base : la grille annexée au décret n°97-1832 fixe les montants directement en dinars (art. 2 bis, inséré par le décret n°2007-268). Le terme subsiste dans le vocabulaire et dans certains décrets de classement des corps.",
  "terme": "Valeur du point d'indice"
 },
 "prime-de-depart-volontaire": {
  "autre": "منحة المغادرة",
  "definition": "Indemnité forfaitaire de départ que l'employeur d'origine verse, en une seule fois et immédiatement, à l'agent public dont la demande de départ volontaire est acceptée (loi n° 2018-5, art. 5). Elle est égale à trente-six salaires mensuels nets, calculés sur le dernier salaire mensuel net perçu, et ne peut dépasser 50 % des salaires nets que l'agent aurait perçus jusqu'à l'âge légal de mise à la retraite. Elle est exonérée de l'impôt sur le revenu et de la retenue à la source.",
  "source": "Loi n° 2018-5 du 23 janvier 2018, art. 5",
  "terme": "Prime de départ volontaire"
 },
 "prime-de-rendement": {
  "autre": "منحة المردودية",
  "definition": "Composante indemnitaire de la rémunération du régime indiciaire, s'ajoutant au traitement de base et aux indemnités spécifiques ; ces composantes sont souvent exclusives les unes des autres.",
  "terme": "Prime de rendement"
 },
 "prime-de-risque": {
  "autre": "منحة الخطر",
  "definition": "Prime mensuelle attribuée aux agents des services douaniers. Depuis le 1er septembre 2013, son montant est le même pour tous les grades, des sous-catégories A1, A2 et A3 aux catégories B, C et D (décret n° 2013-3798, art. 1er) ; il remplace les taux par grade fixés en 1997. Les militaires et les forces de sécurité intérieure perçoivent une indemnité de risque qui leur est propre.",
  "source": "Décret n° 2013-3798 du 25 septembre 2013, art. 1er",
  "terme": "Prime de risque"
 },
 "promotion": {
  "autre": "الترقية",
  "definition": "Accession du fonctionnaire au grade immédiatement supérieur à celui dont il est titulaire (loi n°83-112, art. 28). Elle emprunte deux voies : le concours interne, l'examen professionnel ou le cycle de formation ; ou le choix, sur liste d'aptitude établie après consultation de la commission administrative paritaire. À la différence de l'avancement d'échelon, automatique et lié à l'ancienneté, la promotion fait intervenir la sélection et la manière de servir.",
  "source": "Loi n° 83-112 du 12 décembre 1983, art. 28",
  "terme": "Promotion"
 },
 "recrutement-direct": {
  "autre": "الانتداب المباشر",
  "definition": "Recrutement dans le secteur public sans concours, par dérogation au concours externe sur dossiers et sur épreuves. La loi n° 2012-4 (art. 3) le réserve à un membre de chaque famille des martyrs de la révolution, aux blessés de la révolution et aux bénéficiaires de l'amnistie générale, ou, en cas d'empêchement, à un membre de leur famille. La loi n° 2020-38 le prévoit, par tranches annuelles consécutives, pour les diplômés du supérieur au chômage depuis dix ans et plus, les diplômés chômeurs de 35 ans et plus et un membre de chaque famille dont tous les membres sont au chômage (art. 1er à 3).",
  "source": "Loi n° 2012-4 du 22 juin 2012, art. 3",
  "terme": "Recrutement direct"
 },
 "regime-conventionnel-public": {
  "autre": "النظام الاتفاقي العمومي",
  "definition": "Catégorie d'analyse retenue dans ce précis pour les entreprises publiques non financières. La loi n° 85-78 régit les agents permanents des offices, des établissements industriels et commerciaux et des sociétés à capital entièrement public par des statuts particuliers approuvés par décret. Elle prévoit aussi, à titre transitoire, une option entre statut et convention sectorielle pour certaines sociétés à capital partiellement public.",
  "source": "Loi n° 85-78 du 5 août 1985, art. 1-2 et 75",
  "terme": "Régime conventionnel public"
 },
 "regime-indiciaire": {
  "autre": "النظام الاستدلالي للتأجير",
  "definition": "Régime de rémunération des agents de l'État, des collectivités locales et des établissements publics à caractère administratif, régis par le statut général (loi n°83-112), fondé sur un grade et un échelon. Depuis le 1er janvier 1998, à chaque couple grade × échelon correspond un traitement de base mensuel fixé directement en dinars par la grille annexée au décret n°97-1832 ; depuis le 1er avril 2007, une partie des indemnités spécifiques y est intégrée (décret n°2007-268, art. 2 bis). Le régime doit son nom au mécanisme en vigueur jusqu'au 31 décembre 1997, où un chiffre indiciaire attaché à l'emploi était converti en dinars par un décret distinct ; depuis, aucune « valeur du point » n'opère, et le point d'indice ne subsiste que dans le vocabulaire et dans certains décrets de classement des corps.",
  "terme": "Régime indiciaire"
 },
 "regime-marche-controle": {
  "autre": "نظام السوق الموجَّه",
  "definition": "Catégorie d'analyse retenue dans ce précis pour les entreprises publiques financières : banques et sociétés d'assurance. La rémunération des agents s'y fixe par la convention collective de leur branche, commune aux établissements publics et privés : celle des banques et établissements financiers, révisée et agréée le 17 février 2014 ; celle des assurances, agréée le 24 décembre 1975 pour le secteur entier, révisée en 1983 et suivie de quinze avenants de 1989 à 2022. La rémunération des directeurs généraux des banques publiques relève du décret gouvernemental n°2015-968 du 6 août 2015 : le conseil d'administration l'approuve, sur les éléments fixés par un comité de rémunération. Celle des chefs des autres entreprises publiques et sociétés à majorité publique relève du décret gouvernemental n°2015-2217 du 11 décembre 2015. La convention des assurances ne nomme aucune société.",
  "terme": "Régime de marché contrôlé"
 },
 "regime-statutaire-autonome": {
  "autre": "النظام الأساسي الخاص",
  "definition": "Catégorie retenue dans ce précis pour les corps régis par un statut propre, distinct du statut général de la fonction publique : magistrats, militaires, forces de sécurité intérieure et agents des douanes. Chaque corps reçoit un traitement ou une solde de base, placé depuis 1999-2000 sur une grille de niveaux de rémunération — la grille des agents de l'État pour les magistrats et les douanes, une grille propre aux militaires et aux forces de sécurité intérieure —, et des indemnités fixées corps par corps. Pour les trois premiers, le détachement procède d'une clause d'exclusion de champ, et non d'une sortie progressive : l'article premier de la loi n°83-112 portant statut général les écarte de son champ d'application et les renvoie à leurs textes propres — loi n°67-29 (magistrats de l'ordre judiciaire), loi n°67-20 (militaires), loi n°82-70 (forces de sécurité intérieure). L'autonomie des agents des douanes repose sur leur statut général propre (loi n°95-46 du 15 mai 1995).",
  "source": "Loi n° 83-112 du 12 décembre 1983, art. 1er",
  "terme": "Régime statutaire autonome"
 },
 "remuneration-dirigeants-entreprises-publiques": {
  "autre": "تأجير رؤساء المؤسسات والمنشآت العمومية",
  "definition": "Rémunération des chefs d'entreprises et d'établissements publics et des sociétés à majorité publique, c'est-à-dire des sociétés dont des participants publics et des entreprises publiques détiennent 50 % du capital ou plus. Le décret gouvernemental n°2015-2217 du 11 décembre 2015 en fixe le régime : classement de l'entreprise en six catégories, deux modalités de rémunération au choix du dirigeant, avantages en nature, exclusivité de la rémunération. Les directeurs généraux des banques publiques en sont exclus : ils relèvent du décret gouvernemental n°2015-968 du 6 août 2015. Le décret de 2015 abroge le décret n°90-1855 (1990) et le décret n°2014-12 (2014) ; le décret n°78-885 (1978) ouvre la suite de ces textes.",
  "source": "Décret gouvernemental n° 2015-2217 du 11 décembre 2015",
  "terme": "Rémunération des dirigeants d'entreprises publiques"
 },
 "retenue-a-la-source": {
  "autre": "الخصم من المورد",
  "definition": "Prélèvement de l'impôt opéré par celui qui paie une somme, pour le compte de celui qui la reçoit ; le montant retenu est reversé au Trésor et imputé sur l'impôt dû par ce dernier, sauf quand la loi la rend libératoire ou définitive et non restituable (code, art. 52 et 54). En matière d'impôt sur le revenu des personnes physiques, l'employeur l'opère lors du paiement du traitement et des indemnités imposables (code de l'IRPP et de l'IS, loi n°89-114). En matière de taxe sur la valeur ajoutée, l'État, les collectivités locales, les entreprises et les établissements publics retiennent une part de la taxe facturée par leurs fournisseurs : 50 % à compter de 1998, 25 % à compter de 2016.",
  "source": "Loi n° 89-114 du 30 décembre 1989",
  "terme": "Retenue à la source"
 },
 "salaire-d-efficience": {
  "autre": "أجر الكفاءة",
  "definition": "Salaire fixé au-dessus de celui qui suffirait à pourvoir l'emploi, pour accroître l'effort ou l'intégrité de l'agent : plus le salaire est élevé, plus l'agent perd s'il est révoqué, et plus une faute ou un pot-de-vin lui coûte. L'effet dépend de la probabilité de détection et de la sanction ; quand la détection est rare ou les pots-de-vin élevés, le salaire qui élimine la corruption devient très élevé.",
  "source": "Bureaucratic corruption and the rate of temptation: do wages in the civil service affect corruption, and by how much?",
  "terme": "Salaire d'efficience"
 },
 "service-fait": {
  "autre": "قاعدة الخدمة المنجزة",
  "definition": "Règle selon laquelle le droit à rémunération de l'agent public naît de l'exécution effective du service, et non de sa seule qualité d'agent. Posée par le statut général — les agents « ont droit, après service fait, à une rémunération » (loi n°83-112, art. 13) —, elle prolonge un principe général des finances publiques : aucun paiement ne peut être effectué qu'au véritable créancier justifiant de ses droits et pour l'acquittement d'un service fait (Code de la comptabilité publique, art. 41).",
  "source": "Loi n° 83-112 du 12 décembre 1983, art. 13",
  "terme": "Service fait"
 },
 "service-national": {
  "autre": "الخدمة الوطنية",
  "definition": "Obligation de tout citoyen âgé de vingt ans, qui y demeure tenu jusqu'à trente-cinq ans, ayant pour but la préparation du citoyen à la défense de la patrie et sa participation au développement global du pays (loi n° 2004-1, art. 1er et 2). Il revêt l'une de deux formes : le service militaire actif, ou le service national en dehors des unités des forces armées, auprès des forces de sécurité intérieure, par affectation individuelle dans les administrations et les entreprises ou dans la coopération technique (art. 3 et 4). Il succède au service militaire de la loi n° 67-19.",
  "source": "Loi n° 2004-1 du 14 janvier 2004, art. 1er à 4",
  "terme": "Service national"
 },
 "solde-militaire": {
  "autre": "أجور العسكريين",
  "definition": "Rémunération des militaires. Les officiers, sous-officiers et caporaux perçoivent une solde de base placée sur une grille : indiciaire jusqu'en 1997, puis, depuis 1999, une grille de niveaux de rémunération propre aux militaires et aux forces de sécurité intérieure. Les militaires non classés dans la grille de la fonction publique — soldats servant au-delà de la durée légale et appelés — ont reçu une solde journalière fixée par décret (décret n° 75-590, puis décret n° 79-96 du 11 janvier 1979) : les appelés jusqu'en 2011, où elle devient une indemnité mensuelle ; les soldats engagés et les soldats de 1re classe jusqu'en 2023, où ils entrent dans la grille. À la solde s'ajoutent des indemnités, dont l'indemnité pour charges militaires.",
  "source": "Décret n° 79-96 du 11 janvier 1979",
  "terme": "Solde (militaire)"
 },
 "statut-particulier": {
  "autre": "النظام الأساسي الخصوصي",
  "definition": "Texte, pris ou approuvé par décret, qui fixe les règles propres à un corps ou au personnel d'un organisme. Dans la fonction publique, les statuts particuliers déclinent corps par corps le statut général (loi n°83-112) : conditions de recrutement, d'avancement et obligations ; les statuts particuliers dérogatoires de son article 2 dérogent à certaines de ses dispositions sans en sortir. Dans les entreprises publiques, la loi n°85-78 régit les agents permanents des offices, des établissements industriels et commerciaux et des sociétés à capital entièrement public par des statuts particuliers approuvés par décret. Le personnel des organismes de sécurité sociale relève d'un statut approuvé par décret en 1999, puis d'un statut particulier approuvé par le décret présidentiel n°2022-76, qui abroge le précédent.",
  "terme": "Statut particulier"
 },
 "traitement-de-base": {
  "autre": "المرتب الأساسي",
  "definition": "Part principale de la rémunération d'un agent public du régime indiciaire, avant indemnités et primes. Depuis le 1er janvier 1998, son montant mensuel est fixé directement en dinars, pour chaque couple grade × échelon, par la grille des salaires annexée au décret n°97-1832, et non calculé à partir d'une valeur du point d'indice. Depuis le 1er avril 2007, une partie des indemnités spécifiques de corps y est intégrée (décret n°2007-268, art. 2 bis).",
  "source": "Décret n° 2007-268 du 12 février 2007, art. 2 bis",
  "terme": "Traitement de base"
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
