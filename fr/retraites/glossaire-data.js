// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "allocation-de-vieillesse": {
  "autre": "منحة الشيخوخة",
  "definition": "Prestation servie à l'assuré dont la carrière est trop courte pour ouvrir droit à pension. Dans le secteur public, l'agent qui compte au moins cinq années d'ancienneté sans atteindre la durée de services requise choisit entre le remboursement de ses contributions et une allocation égale à la moitié du SMIG du régime de 2 400 heures par an (loi n° 85-12, art. 42) ; depuis la loi n° 97-74, cette allocation est réversible au profit du conjoint survivant et des orphelins, dans les conditions applicables aux pensions. Dans le régime des salariés non agricoles, le décret n° 74-499 la servait en capital à l'assuré qui, ayant atteint l'âge et cessé son activité sans remplir la condition de stage, comptait au moins 60 mois de cotisations : une mensualité de la pension qu'il aurait perçue s'il avait accompli le stage, par période de six mois cotisée, convertible sur demande en rente viagère (art. 39-43) ; le décret n° 82-1030 l'y a remplacée par la pension proportionnelle ; le régime des salariés agricoles la conserve en capital à partir de 20 trimestres (loi n° 81-6, art. 70-73).",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 42",
  "terme": "Allocation de vieillesse"
 },
 "annuite-liquidable": {
  "autre": "السنة القابلة للتصفية",
  "definition": "Année de services prise en compte pour la liquidation de la pension, qui rapporte un pourcentage de la rémunération de liquidation. Dans le régime des pensions civiles et militaires, chacune rapporte 2 % pour les dix premières années, 3 % pour les dix suivantes et 2 % au-delà de vingt, dans la limite de 90 % ; toute période inférieure à une année est comptée par trimestres (loi n° 85-12, art. 35 et 38).",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 35 et 38",
  "terme": "Annuité liquidable"
 },
 "augmentation-optionnelle-age": {
  "autre": "الترفيع الاختياري في سنّ الإحالة على التقاعد",
  "definition": "Faculté ouverte à l'agent public, par le titre II bis que la loi n° 2019-37 insère dans la loi n° 85-12, de rester en activité d'un à trois ans au-delà de l'âge légal, sur demande écrite présentée six mois avant cet âge ; pour les enseignants du supérieur de l'article 29 bis, la prolongation peut atteindre cinq ans et l'âge de 70 ans. L'option est définitive et irrévocable. Chaque année supplémentaire rapporte 2 % au taux de liquidation, et chaque trimestre 0,50 %.",
  "source": "Loi n° 2019-37 du 30 avril 2019, art. 3 (art. 71 bis et 71 ter)",
  "terme": "Augmentation optionnelle de l'âge de mise à la retraite"
 },
 "avantage-en-nature": {
  "autre": "الامتياز العيني",
  "definition": "Élément de la rémunération servi autrement qu'en espèces. Dans le régime des pensions civiles et militaires, la loi n° 85-12 le compte parmi les éléments permanents sur lesquels est calculée la contribution, et dispose qu'il « est évalué par référence à son équivalent en espèces en vertu des règlements administratifs » (art. 10). Les décrets n° 85-980 et 85-1176 y rangent le logement de fonction et la voiture de fonction ; le premier évalue la voiture de fonction par référence à la rémunération d'un emploi fonctionnel (art. 5). Cette définition ne vaut que pour ce régime : l'impôt sur le revenu, notamment, évalue les avantages en nature selon ses propres règles.",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 10",
  "terme": "Avantage en nature"
 },
 "bonification": {
  "autre": "الترفيع في مدّة الخدمات",
  "definition": "Période ajoutée à la durée des services effectifs pour le calcul de la pension. La loi n° 85-12 en accorde, selon la durée des services, aux ouvriers des travaux pénibles et insalubres, aux agents des cadres actifs et à ceux qui exercent des fonctions astreignantes (art. 32), ainsi qu'aux militaires et agents des forces de sécurité intérieure blessés en service, aux agents atteints d'une invalidité de 80 % au moins et aux agents mis à la retraite pour suppression d'emplois (art. 33). Son effet reste borné par le plafond du taux de liquidation. La loi n° 2009-39 (art. 5) accorde aux agents mis à la retraite avant l'âge légal une bonification égale à la période qui reste à accomplir pour l'atteindre ; le texte ne dit pas si ce plafond la borne.",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 32-33",
  "terme": "Bonification"
 },
 "cadres-actifs": {
  "autre": "الأسلاك النشيطة",
  "definition": "Agents publics classés en partie active par des décrets propres à chaque corps, qui bénéficient d'un âge de mise à la retraite dérogatoire : 55 ans dans la loi n° 85-12, 57 ans depuis la loi n° 2019-37 (art. 29). Ils bénéficient d'une bonification égale à la période restant à courir jusqu'à 60 ans dans la rédaction de 1985, puis 62 ans depuis le 5 mai 2019, dans la limite de deux à cinq ans selon la durée des services (art. 32).",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 29 et 32",
  "terme": "Cadres actifs"
 },
 "capital-deces": {
  "autre": "رأس مال الوفاة",
  "definition": "Équivalent du secteur public de l'indemnité de décès, servi par la Caisse nationale de retraite et de prévoyance sociale. Il s'exprime en pourcentage de la rémunération annuelle de référence, décroissant avec l'âge du retraité au décès.",
  "source": "Décret n° 93-308 du 1er février 1993",
  "terme": "Capital-décès"
 },
 "cavis": {
  "acronyme": "CAVIS",
  "autre": "صندوق تأمين الشيخوخة والعجز والباقين بقيد الحياة بعد وفاة المنتفع بجراية",
  "definition": "Caisse autonome créée dans le cadre de la Caisse nationale de sécurité sociale par le décret n° 76-981 du 19 novembre 1976 pour gérer le régime unique issu de la fusion du régime légal de pensions de vieillesse, d'invalidité et de survie des salariés non agricoles, institué par le décret n° 74-499, avec les régimes conventionnels du même ordre (art. 1). Seule chargée du régime légal, elle peut aussi gérer des régimes conventionnels à titre principal ou complémentaire (art. 2) ; la CNSS assure pour son compte le recouvrement, le contrôle et le service des prestations (art. 24). Le décret n° 89-107 lui délègue la gestion des pensions du régime des travailleurs tunisiens à l'étranger. Le décret n° 94-1477 abroge le décret n° 76-981 et transfère à la CNSS les régimes légaux et conventionnels qu'elle gérait (art. 1-2).",
  "source": "Décret n° 76-981 du 19 novembre 1976, art. 1-2",
  "terme": "Caisse d'assurance vieillesse, invalidité et survivants"
 },
 "classe-de-revenus": {
  "autre": "شريحة الدخل",
  "definition": "Dans les régimes de la CNSS dont l'assiette n'est pas un revenu déclaré, niveau de revenu forfaitaire auquel l'assuré choisit d'adhérer, qui fixe ses cotisations et entre dans le calcul de sa pension. Les travailleurs non salariés non agricoles cotisent en 1982 sur six classes fixées en dinars (décret n° 82-1359, art. 7), puis, en 1989, sur neuf classes de 2/3 à 15 fois le SMIG (décret n° 89-1611) ; depuis le décret n° 95-1166, les non-salariés des deux secteurs choisissent entre dix classes, de 1 à 18 fois le SMIG ou le SMAG (art. 7). Les travailleurs tunisiens à l'étranger disposent de quatre classes, de 2, 4, 6 et 9 fois le SMIG (décret n° 89-107, art. 6), et les artistes, créateurs et intellectuels de dix classes, de 2 à 18 fois le SMIG (décret n° 2003-894, art. 5). Depuis 1989, le revenu de référence de la pension est la moyenne pondérée des coefficients des classes auxquelles l'assuré a adhéré, appliquée au salaire minimum. Ne se confond pas avec la tranche du barème de l'impôt sur le revenu.",
  "source": "Décret n° 95-1166 du 3 juillet 1995, art. 7",
  "terme": "Classe de revenus"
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
 "coordination-des-regimes": {
  "autre": "التنسيق بين أنظمة الضمان الاجتماعي",
  "definition": "Ensemble des règles qui fixent les droits à pension de la personne ayant relevé de plusieurs régimes légaux d'assurance vieillesse, d'invalidité et de survivants. Elle fait l'objet de la loi n° 88-84 du 16 juillet 1988, puis de la loi n° 2003-8 du 21 janvier 2003, portant liquidation des droits des personnes bénéficiant de la couverture de plusieurs régimes légaux, et du décret n° 2003-1128 du 19 mai 2003.",
  "source": "Loi n° 88-84 du 16 juillet 1988",
  "terme": "Coordination des régimes"
 },
 "cotisations-sociales": {
  "autre": "الاشتراكات الاجتماعية",
  "definition": "Prélèvements obligatoires assis sur les salaires, finançant les régimes de sécurité sociale (retraite, maladie, prestations familiales).",
  "source": "Loi n° 60-30 du 14 décembre 1960",
  "terme": "Cotisations sociales"
 },
 "decote": {
  "autre": "التخفيض في الجراية",
  "definition": "Réduction appliquée à la pension en cas de départ anticipé, proportionnelle au temps restant à courir jusqu'à l'âge de droit commun. Dans le régime des salariés non agricoles, le départ pour convenance personnelle ouvert par le décret n° 82-1030 après 360 mois de cotisations supporte une décote de 0,5 % par trimestre restant à courir jusqu'à 60 ans ; le décret n° 2007-2148 maintient ce taux, par trimestre restant à courir jusqu'à l'âge normal de la retraite, et porte à 55 ans l'entrée en jouissance (art. 15 ter).",
  "source": "Décret n° 82-1030 du 15 juillet 1982, art. 1 (art. 15 bis et 17, al. 3)",
  "terme": "Décote"
 },
 "elements-permanents-remuneration": {
  "autre": "العناصر القارة للمرتب",
  "definition": "Éléments de la rémunération, en espèces ou en nature, sur lesquels est calculée la contribution au régime des pensions civiles et militaires (loi n° 85-12, art. 10), et qui forment aussi la rémunération sur laquelle la pension est liquidée, l'article 36 rattachant celle-ci à la rémunération ayant fait l'objet de retenues. La loi pose le critère de la permanence, n'énonce aucune exclusion et renvoie la liste au décret : deux décrets l'énumèrent, le n° 85-980 pour les agents de l'État, des collectivités publiques locales et des établissements publics à caractère administratif, le n° 85-1176 pour ceux des établissements publics à caractère industriel et commercial et des sociétés nationales. Ces deux listes nomment les éléments un à un ; quarante et un décrets les ont modifiées de 1986 à 2024, presque tous pour y ajouter des éléments. D'autres indemnités sont déclarées soumises à retenue pour pension par le décret même qui les institue, sans que les listes soient modifiées. Toute augmentation de l'un de ces éléments entraîne la péréquation des pensions (art. 37).",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 10",
  "terme": "Éléments permanents de la rémunération"
 },
 "emoluments-de-base": {
  "autre": "المرتبات الأساسية",
  "definition": "Assiette de la pension dans la rédaction initiale de la loi n° 59-18 : les derniers émoluments soumis à retenue afférents à l'emploi et classe, ou au grade et échelon, occupés effectivement depuis six mois au moins (art. 21). La pension d'ancienneté ou proportionnelle est fixée à 2 % des émoluments de base par annuité liquidable (art. 22). Le décret-loi n° 70-1 leur substitue les émoluments globaux indiciaires, avec une nouvelle liquidation des pensions à compter du 1er juillet 1970. La notion ne se confond pas avec le traitement de base des grilles de rémunération publique actuelles.",
  "source": "Loi n° 59-18 du 5 février 1959, art. 21 et 22",
  "terme": "Émoluments de base"
 },
 "emoluments-globaux-indiciaires": {
  "autre": "المرتبات الجملية التابعة للرقم القياسي المعين",
  "definition": "Assiette de la pension que le décret-loi n° 70-1 substitue aux émoluments de base de la loi n° 59-18, avec une nouvelle liquidation des pensions à compter du 1er juillet 1970 : les derniers émoluments globaux indiciaires afférents à l'emploi et classe, ou au grade et échelon, occupés effectivement depuis six mois au moins (art. 21 nouveau). La pension d'ancienneté ou proportionnelle en est fixée à 2 % par annuité liquidable, dans la limite de 80 %, avec un plancher de 60 % des émoluments globaux indiciaires afférents à l'indice 100 (art. 22 nouveau) ; ils bornent aussi le total de la pension et de la rente d'invalidité (art. 26 § III nouveau). La loi n° 73-71 ajoute à l'assiette les indemnités ayant le caractère d'un complément de salaire.",
  "source": "Décret-loi n° 70-1 du 14 septembre 1970, art. 1 (art. 21 et 22 nouveaux) et art. 2",
  "terme": "Émoluments globaux indiciaires"
 },
 "emploi-fonctionnel": {
  "autre": "الخطة الوظيفية",
  "definition": "Emploi de l'administration centrale — secrétaire général de département, directeur général, directeur, sous-directeur, chef de service — que le décret n° 85-980 prend pour référence dans le régime des pensions civiles et militaires. La voiture de fonction y est évaluée, au titre de la retraite, par référence à la rémunération de l'emploi fonctionnel que le décret fait correspondre à chaque catégorie de bénéficiaires (art. 5), et les chefs de missions diplomatiques et consulaires cotisent sur la rémunération de l'emploi fonctionnel qui leur correspond (art. 4). Le décret emploie la notion sans la définir.",
  "source": "Décret n° 85-980 du 11 août 1985, art. 4 et 5",
  "terme": "Emploi fonctionnel"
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
 "fonctions-astreignantes": {
  "autre": "الوظائف المرهقة",
  "definition": "Fonctions dont la liste est fixée par le décret n° 85-1178 du 24 septembre 1985 et dont l'exercice ouvre un âge de mise à la retraite dérogatoire, cumulé avec une durée de 35 ans de services : 55 ans dans la loi n° 85-12, 57 ans depuis la loi n° 2019-37 (art. 28). Les agents concernés bénéficient d'une bonification égale à la période restant à courir jusqu'à 60 ans dans la rédaction de 1985, puis 62 ans depuis le 5 mai 2019 (art. 32).",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 28 et 32",
  "terme": "Fonctions astreignantes"
 },
 "forces-de-securite-interieure": {
  "autre": "قوات الأمن الداخلي",
  "definition": "Corps chargés du maintien de l'ordre et de la sécurité publique, dotés d'un statut spécial distinct du statut général de la fonction publique (loi n°82-70 du 6 août 1982). Ce statut couvre les agents de la sûreté nationale, de la garde nationale, de la protection civile ainsi que des services des prisons et de la rééducation.",
  "source": "Loi n° 82-70 du 6 août 1982",
  "terme": "Forces de sécurité intérieure"
 },
 "indemnite-caractere-familial": {
  "autre": "المنحة ذات الصبغة العائلية",
  "definition": "Indemnité servie par rang d'enfant aux agents publics chargés de famille, selon des taux mensuels fixés par décret, et qui s'ajoute dans les mêmes conditions à la pension de retraite (loi n° 85-12, art. 40), comme elle s'ajoutait déjà depuis le 1er mai 1981 (loi n° 81-70, art. 4). La loi n° 88-39 en limite le droit aux trois premiers enfants ; le décret n° 96-1906 en fixe les taux depuis le 1er novembre 1996.",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 40",
  "terme": "Indemnité à caractère familial"
 },
 "indemnite-revenu-unique": {
  "autre": "منحة الدخل الوحيد",
  "definition": "Indemnité servie à l'agent public chargé de famille dont le ménage ne dispose que d'un seul revenu, et qui s'ajoute à la pension de retraite dans les mêmes conditions que pour les agents en activité (loi n° 85-12, art. 40) ; le droit des retraités date du 1er mai 1981 (loi n° 81-70, art. 4-5). Selon le manuel de liquidation de la CNRPS (2013), elle suppose au moins un enfant ouvrant droit à l'indemnité familiale. Elle est distincte de la majoration pour salaire unique du secteur privé.",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 40",
  "terme": "Indemnité de revenu unique"
 },
 "jouissance-differee": {
  "autre": "الانتفاع المؤجَّل بالجراية",
  "definition": "Report, jusqu'à un âge fixé par le texte, du service d'une pension dont le droit est acquis. Dans le secteur public, la pension de l'agent mis à la retraite sur sa demande ou licencié pour insuffisance professionnelle est différée jusqu'à 50 ans, celle de l'agent révoqué ou démissionnaire jusqu'à l'âge légal (loi n° 85-12, art. 41). Dans le régime des salariés non agricoles, les départs anticipés de l'article 15 bis ouvrent le droit sans condition d'âge, mais la pension n'est servie qu'à 50 ans (décret n° 82-1030) ; depuis le décret n° 2007-2148, le départ pour convenance personnelle n'est servi qu'à 55 ans.",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 41",
  "terme": "Jouissance différée"
 },
 "limite-calcul-prestations": {
  "autre": "الحدّ الأقصى لاحتساب المنافع",
  "definition": "Montant au-delà duquel les salaires ne sont pas pris en compte pour le calcul du salaire de référence et des prestations. Dans le régime des salariés non agricoles, elle est de six fois le SMIG rapporté à 2 400 heures par an : fixée par le décret n° 74-499 (art. 18), reprise à l'identique par le décret n° 90-1455, puis de nouveau par le décret n° 94-1429 (art. 1er), qui précise qu'il s'agit du SMIG du régime de 48 heures ; le régime agricole amélioré la fixe à six fois le SMAG rapporté à 300 jours. Ce n'est pas un plafond de cotisation : la fraction du salaire qui l'excède forme l'assiette du régime complémentaire.",
  "source": "Décret n° 74-499 du 27 avril 1974, art. 18",
  "terme": "Limite de calcul des prestations"
 },
 "mise-a-la-retraite-avant-age-legal": {
  "autre": "الإحالة على التقاعد قبل بلوغ السن القانونية",
  "definition": "Mesure temporaire instituée par la loi n° 2009-39 du 8 juillet 2009 : les agents publics affiliés à la CNRPS qui atteignent l'âge légal du 1er janvier 2010 au 31 décembre 2012 peuvent, avec 15 ans d'activité ayant donné lieu à retenues, demander leur mise à la retraite avant cet âge. Une commission spéciale du Premier ministère statue, dans la limite de 7 000 agents ; la pension est immédiate, bonifiée de la période restant à courir jusqu'à l'âge légal, et les pensions et contributions de cette période sont à la charge de l'employeur. Le terme désigne aussi les programmes ultérieurs de même schéma : celui de la loi n° 2017-51 du 28 juin 2017 (âge légal atteint du 1er janvier 2018 au 1er janvier 2021) et le programme de 2022 à 2028.",
  "source": "Loi n° 2009-39 du 8 juillet 2009",
  "terme": "Mise à la retraite avant l'âge légal"
 },
 "mise-a-la-retraite-d-office": {
  "autre": "الإحالة الوجوبية على التقاعد",
  "definition": "Mise à la retraite prononcée par l'administration, et non à la demande de l'agent. Dans le secteur public, la loi n° 88-71 l'ajoute, à compter du 1er janvier 1989, aux cas d'admission à la retraite avant l'âge légal, après quinze ans de services effectifs ; hors militaires et agents des forces de sécurité intérieure, elle est décidée par décret au vu d'un rapport de l'employeur et des observations de l'agent. Elle ouvre une pension à jouissance immédiate. La même loi fait bénéficier les agents mis à la retraite d'office de la bonification de l'article 33, égale à la période restant à courir jusqu'à l'âge légal, à condition que son rendement ne dépasse pas 20 % de la rémunération de liquidation ; la loi n° 2019-37, qui réécrit l'article 33, maintient ce plafond. Les militaires mis à la retraite d'office ou atteints par la limite d'âge de leur grade bénéficient d'une bonification égale à la période restant à courir jusqu'à 60 ans (loi n° 85-12, art. 67), repère porté à 62 ans par la loi n° 2019-37.",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 5, 6, 33 et 67",
  "terme": "Mise à la retraite d'office"
 },
 "pension-anciennete": {
  "autre": "جراية التقاعد بالأقدمية",
  "definition": "Pension du régime des pensions civiles et militaires institué par la loi n° 59-18. L'agent civil y a droit à la double condition de soixante ans d'âge et de trente années accomplies de services effectifs, civils ou militaires (art. 9 § I) ; l'âge peut être réduit de cinq ans au maximum pour les emplois classés dans la partie active, désignés par décret (art. 10). Les militaires l'acquièrent sans condition d'âge, après trente ans de services pour les officiers, vingt-cinq ans pour les sous-officiers et vingt ans pour les caporaux et soldats (art. 12). Elle est fixée à 2 % des émoluments de base par annuité liquidable (art. 22). La double condition d'âge et de durée est reprise mot pour mot par la loi n° 73-71, puis par la loi de finances pour 1980.",
  "source": "Loi n° 59-18 du 5 février 1959, art. 9 § I",
  "terme": "Pension d'ancienneté"
 },
 "pension-de-reversion": {
  "autre": "جراية القرين الباقي على قيد الحياة",
  "definition": "Pension servie au conjoint survivant, calculée en pourcentage de la pension dont bénéficiait ou aurait pu bénéficier l'assuré décédé. Elle est de 75 % dans le secteur public, réduite pendant le service de pensions d'orphelins sans descendre au-dessous de 50 % (loi n° 85-12, art. 43) ; de 50 % dans le régime des salariés non agricoles (décret n° 74-499, art. 31), majorable jusqu'à 75 % sous condition depuis le décret n° 81-188 ; et de 50 % dans le régime des salariés agricoles (loi n° 81-6, art. 61-63).",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 43",
  "terme": "Pension de réversion"
 },
 "pension-minimale-garantie": {
  "autre": "الجراية الدنيا المضمونة",
  "definition": "Montant, exprimé en fraction du salaire minimum, auquel la pension est portée lorsque son calcul donne un résultat inférieur. Il est des deux tiers du SMIG du régime de 2 400 heures par an dans le secteur public (loi n° 85-12, art. 39 ; déjà dans la rédaction de 1981 de la loi n° 59-18) et, pour les pensions de vieillesse et d'invalidité, dans le régime des salariés non agricoles ; depuis 1982, la moitié du SMIG s'applique dans ce régime aux retraites anticipées des tirets a) et b) de l'article 15 bis et aux pensions proportionnelles (décret n° 82-1030, art. 5). Le régime agricole amélioré le fixe à la moitié du SMAG rapporté à 300 jours.",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 39",
  "terme": "Pension minimale garantie"
 },
 "pension-proportionnelle": {
  "autre": "الجراية النسبية",
  "definition": "Pension servie, dans le régime des salariés non agricoles, à l'assuré qui atteint l'âge requis sans remplir la condition de stage mais compte au moins 60 mois de cotisations. Instituée par le décret n° 82-1030 en remplacement de l'allocation de vieillesse en capital, elle est calculée sur la base de la pension à laquelle l'assuré aurait eu droit s'il avait accompli le stage, au prorata des mois cotisés. Son minimum est la moitié du SMIG, et elle est réversible.",
  "source": "Décret n° 82-1030 du 15 juillet 1982, art. 3",
  "terme": "Pension proportionnelle"
 },
 "pension-proportionnelle-1959": {
  "autre": "جراية التقاعد النسبي",
  "definition": "Pension que la loi n° 59-18, dans sa rédaction initiale, ouvre à l'agent public, hors de la pension d'ancienneté, dans des cas qu'elle énumère (art. 9 § II) : sans condition d'âge ni de durée en cas d'invalidité ; sans condition de durée pour l'agent qui atteint la limite d'âge de son emploi, ou soixante ans, sans droit à la pension d'ancienneté ; après quinze ans de services en cas de licenciement pour suppression d'emplois ou pour insuffisance professionnelle, et pour les femmes mères de trois enfants vivants de moins de seize ans ; à cinquante ans et après vingt ans de services, sur demande ou d'office, dans la limite d'un nombre de pensions fixé chaque année par la loi de finances. Elle est calculée comme la pension d'ancienneté, à 2 % des émoluments de base par annuité liquidable (art. 22). La loi n° 73-71 regroupe ensuite ces cas sous une même condition de quinze ans, et la loi de finances pour 1980 ne mentionne plus le contingent. Elle ne se confond pas avec la pension proportionnelle du régime des salariés non agricoles, instituée par le décret n° 82-1030.",
  "source": "Loi n° 59-18 du 5 février 1959, art. 9 § II",
  "terme": "Pension proportionnelle (loi n° 59-18)"
 },
 "pension-temporaire-orphelin": {
  "autre": "الجراية الوقتية لليتيم",
  "definition": "Pension servie à l'orphelin de l'assuré décédé jusqu'à un âge limite. Dans le secteur public, elle est de 10 % de la pension de retraite par orphelin jusqu'à 21 ans, sans condition d'âge en cas de maladie incurable ou d'invalidité permanente ; la loi n° 2007-43 la prolonge jusqu'à 25 ans pour les études supérieures sans bourse et l'ouvre sans condition d'âge à la fille sans ressources (loi n° 85-12, art. 45-47). Dans le régime des salariés non agricoles, elle est collective et fixée à 30 % depuis le décret n° 81-188 ; dans le régime des salariés agricoles, elle est de 20 %, ou de 30 % pour l'orphelin de père et de mère (loi n° 81-6, art. 64-65).",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 45",
  "terme": "Pension temporaire d'orphelin"
 },
 "pensions-civiles-militaires": {
  "autre": "الجرايات المدنية والعسكرية",
  "definition": "Régime de retraite commun aux agents civils et militaires du secteur public, géré par la Caisse nationale de retraite et de prévoyance sociale (CNRPS) : il n'existe pas de caisse militaire distincte. Ce régime est fixé par la loi n°85-12 du 5 mars 1985 portant régime des pensions civiles et militaires de retraite et des survivants dans le secteur public, modifiée notamment par la loi n°2019-37. Au sein de ce régime commun, le volet militaire connaît des paramètres dérogatoires (durées de services et âges de jouissance différenciés selon le grade).",
  "source": "Loi n° 85-12 du 5 mars 1985",
  "terme": "Pensions civiles et militaires"
 },
 "perequation": {
  "autre": "تنظير الجرايات",
  "definition": "Mécanisme de revalorisation des pensions du secteur public : la pension est réajustée lors de toute augmentation de l'un des éléments permanents de la rémunération du grade ou de la fonction sur la base desquels elle a été liquidée, ainsi que lors de l'institution d'une indemnité permanente attachée à ce grade ou à cette fonction (loi n° 85-12, art. 37). Depuis le 1er janvier 2002, la péréquation donne lieu à contribution : la loi de finances pour 2002 (art. 86) rend la contribution du retraité due pendant toute la période de service de la pension et de ses accessoires, et celle de l'employeur sur une période de 36 mois ; la loi n° 2007-43 reformule la règle, en mettant à la charge du retraité la totalité des contributions, à l'exception de la quote-part de l'employeur pendant 36 mois. Elle se distingue de la révision de la pension, qui est une reliquidation (art. 54), et de la revalorisation par référence au salaire minimum du secteur privé.",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 37",
  "terme": "Péréquation des pensions"
 },
 "regime-artistes": {
  "autre": "نظام الضمان الاجتماعي للفنانين والمبدعين والمثقفين",
  "definition": "Régime de sécurité sociale des artistes, créateurs et intellectuels, créé par la loi n° 2002-104 du 30 décembre 2002, exécutoire le 5 janvier 2003, et géré par la CNSS ; il comprend notamment les pensions de vieillesse, d'invalidité et de survivants (art. 1). Le décret n° 2003-894 du 21 avril 2003, exécutoire le 5 mai 2003, en fixe les modalités d'application.",
  "source": "Loi n° 2002-104 du 30 décembre 2002, art. 1",
  "terme": "Régime des artistes, créateurs et intellectuels"
 },
 "regime-bas-revenus": {
  "autre": "نظام العملة ذوي الدخل المحدود",
  "definition": "Régime de sécurité sociale institué par la loi n° 2002-32 du 12 mars 2002, exécutoire le 21 mars 2002, pour certaines catégories de travailleurs des secteurs agricole et non agricole : les employés de maison ; les personnes employées par l'État, les collectivités locales et les établissements publics administratifs qui ne sont couvertes par aucun autre régime ; les petits pêcheurs et petits armateurs ; les agriculteurs exploitant au plus cinq hectares en sec ou un hectare en irrigué ; les artisans travaillant à la pièce (art. 1). La loi ne lui donne pas de nom abrégé. La pension de vieillesse y est ouverte à 65 ans après 120 mois de cotisations ; son montant minimum est de 30 % du salaire minimum garanti du secteur, majoré, par trimestre supplémentaire, de 0,5 % du salaire ayant servi au calcul des cotisations — les deux tiers de ce salaire minimum —, dans la limite de 80 % de ce salaire (art. 7, 13 et 14). Le décret n° 2002-916 du 22 avril 2002, exécutoire le 7 mai 2002, en fixe les modalités d'application ; le décret gouvernemental n° 2019-379 du 22 avril 2019, exécutoire le 4 mai 2019, l'étend aux femmes récoltant les huîtres et aux ouvriers saisonniers et mobiles du milieu rural travaillant dans le secteur agricole, y compris la femme employée dans ce secteur.",
  "source": "Loi n° 2002-32 du 12 mars 2002, art. 1, 7, 13 et 14",
  "terme": "Régime des travailleurs à faibles revenus"
 },
 "regime-complementaire": {
  "autre": "النظام التكميلي",
  "definition": "Régime facultatif de pension de vieillesse, d'invalidité et de survivants du secteur privé, organisé par un règlement publié par arrêté du ministre des affaires sociales du 18 novembre 1978, applicable à compter du 1er janvier 1974 (art. 2). Les employeurs y adhèrent par contrat auprès de la CAVIS (règlement, art. 3-4), dont les régimes ont été transférés à la CNSS en 1994. Il porte sur la fraction du salaire qui excède la limite de calcul des prestations du régime légal, c'est-à-dire sur le salaire différentiel (règlement, art. 1 et 6). C'est un régime par points : chaque période de cotisation acquiert des points égaux à la cotisation contractuelle divisée par le salaire de référence de la période, et la pension est le nombre de points multiplié par la valeur du point (règlement, art. 10 et 17). L'arrêté du 27 janvier 1997, exécutoire le 16 février 1997, ouvre la pension de réversion au conjoint survivant et ne suspend plus la pension qu'en cas de remariage avant 55 ans.",
  "source": "Arrêté du ministre des affaires sociales du 18 novembre 1978, art. 2 et règlement, art. 1, 3-4, 6, 10 et 17",
  "terme": "Régime complémentaire"
 },
 "regime-conventionnel-retraite": {
  "autre": "النظام التعاقدي",
  "definition": "Dans le secteur privé, régime de pensions de vieillesse, d'invalidité ou de survie institué par convention hors du régime légal, notamment sous la forme d'un contrat groupe souscrit par des employeurs. La loi n° 60-30 permet à la CNSS d'en gérer selon des conventions particulières (art. 5) et oblige les organismes qui couvrent la vieillesse à déclarer leurs régimes (art. 119) ; la loi n° 60-33 renvoie à un décret le soin de dire s'ils subsistent hors du régime général ou fusionnent avec lui (art. 5). À titre provisoire, le décret n° 74-499 maintient ceux qui sont gérés en contrat groupe et dont les avantages sont au moins équivalents à ceux du régime légal, et ouvre aux employeurs et aux salariés un droit d'option de trois mois pour y rester, avec dispense de la cotisation légale (art. 59-62). Le décret n° 76-981 réalise la fusion : les régimes qui font double emploi avec le régime légal sont transférés à la CAVIS, la fraction qui l'excède y devenant régime complémentaire, et les droits acquis sont maintenus (art. 1 et 25) ; le décret n° 94-1477 les transfère à la CNSS (art. 2). Ne se confond pas avec le régime conventionnel public de rémunération des entreprises publiques.",
  "source": "Décret n° 74-499 du 27 avril 1974, art. 59-62",
  "terme": "Régime conventionnel de retraite"
 },
 "regime-travailleuses-agricoles": {
  "autre": "نظام الضمان الاجتماعي للعاملات الفلاحيات",
  "definition": "Régime spécifique de sécurité sociale des travailleuses agricoles, institué par le décret-loi n° 2024-4 du 22 octobre 2024, relatif au régime de protection sociale des travailleuses agricoles, exécutoire le 24 octobre 2024, et géré par la CNSS ; il comporte les prestations de l'assurance maladie et les pensions de vieillesse, d'invalidité et de survivants (art. 1, 17 et 18). Il couvre la travailleuse agricole non salariée, à titre principal et pour son propre compte, et la salariée qui travaille au moins 15 jours par mois, en moyenne au moins 45 jours par trimestre ou 180 jours par an, sauf si son employeur est affilié à un régime légal couvrant les mêmes risques pour tous ses employés (art. 17). L'État prend en charge, pendant les trois premières années d'activité, les cotisations de la non-salariée et la quote-part de la salariée (art. 20 et 23). La pension de vieillesse est ouverte à 65 ans, ou dès 60 ans, après 120 mois de cotisations effectives et validées (art. 26-27) ; ses taux et ses modalités sont renvoyés à un décret (art. 33).",
  "source": "Décret-loi n° 2024-4 du 22 octobre 2024, art. 1, 17-18, 20, 23, 26-27 et 33",
  "terme": "Régime de sécurité sociale des travailleuses agricoles"
 },
 "rente-compensatrice": {
  "autre": "الإيراد التعويضي",
  "definition": "Rente servie par la CNRPS, à la charge de l'employeur, aux agents publics victimes d'un accident du travail ou d'une maladie professionnelle, au titre de la loi n° 95-56 du 28 juin 1995, dont les militaires et les agents des forces de sécurité intérieure sont exclus (art. 2). Selon le manuel de liquidation de la caisse (2013), elle est servie depuis janvier 1996 avec une formule et des bornes identiques à celles de la rente viagère d'invalidité.",
  "source": "Manuel de liquidation des pensions & accessoires, p. 88-89",
  "terme": "Rente compensatrice"
 },
 "rente-viagere-invalidite": {
  "autre": "الإيراد العمري للعجز",
  "definition": "Rente qui s'ajoute à la pension de l'agent public admis à la retraite pour invalidité. L'invalidité des agents publics reste régie par la loi n° 59-18, maintenue sur ce point par l'article 76 de la loi n° 85-12 ; dans la rédaction de l'article 26 § II issue de la loi n° 81-70, le montant de la rente est égal au produit de la rémunération soumise à retenue pour pension par le taux de l'invalidité. L'article 26 § III de la loi n° 59-18 plafonne le total de la rente et de la pension cumulable : aux émoluments de base de l'article 21 dans la rédaction de 1959, aux émoluments globaux indiciaires visés à l'article 21 dans la rédaction issue du décret-loi n° 70-1. Le manuel de liquidation de la CNRPS (2013) calcule la rente, lui, sur la pension de retraite, et plafonne le total de la pension et de la rente à 100 % de la rémunération de base.",
  "source": "Loi n° 81-70 du 1er août 1981, art. 4 (art. 26 § II de la loi n° 59-18)",
  "terme": "Rente viagère d'invalidité"
 },
 "retraite-anticipee-volontaire": {
  "autre": "التقاعد المبكّر الاختياري",
  "definition": "Système de départ anticipé des agents publics institué, hors de la loi n° 85-12, par la loi n° 87-7 du 6 mars 1987. Il est distinct du droit général au départ anticipé de l'article 30 de la loi n° 85-12 et de la mise à la retraite avant l'âge légal instituée par la loi n° 2009-39 du 8 juillet 2009. L'article 7 de la loi n° 2019-37 laisse régis par les textes en vigueur à leur date, pour l'âge légal, les programmes de mise à la retraite avant l'âge légal et de départ volontaire dont l'exécution a commencé avant son entrée en vigueur ; il ne nomme aucune de ces lois.",
  "source": "Loi n° 87-7 du 6 mars 1987",
  "terme": "Retraite anticipée volontaire"
 },
 "revalorisation-pensions": {
  "autre": "تعديل الجرايات",
  "definition": "Ajustement du montant des pensions liquidées du secteur privé par référence au salaire minimum. Dans le régime des salariés non agricoles, la révision discrétionnaire de 1974 (décret n° 74-499, art. 53) devient automatique à chaque augmentation du SMIG, avec effet au 1er mai 1980, sous la forme d'une somme égale à la hausse du SMIG horaire rapportée à 200 heures par mois et affectée du taux de la pension (décret n° 81-187), règle appliquée jusqu'au 31 décembre 2000 ; depuis le 1er janvier 2001, la majoration est un taux : la pension est augmentée du taux de variation du SMIG horaire rapporté à 48 heures par semaine, soit le SMIG du régime de 48 heures (décret n° 2001-779). Les régimes agricoles la rattachent au SMAG (loi n° 81-6, art. 80). Son équivalent dans le secteur public est la péréquation.",
  "source": "Décret n° 81-187 du 14 février 1981, art. 1 (art. 53 nouveau)",
  "terme": "Revalorisation des pensions"
 },
 "revenu-forfaitaire": {
  "autre": "الدخل التقديري",
  "definition": "Revenu conventionnel, et non constaté, sur lequel reposent les cotisations, et par suite la pension, des assurés dont le revenu réel n'est pas déclaré. Dans le régime des travailleurs non salariés, c'est le revenu de la classe de revenus choisie par l'assuré : la pension de 1982 se calcule sur la moyenne pondérée des revenus forfaitaires de la carrière (décret n° 82-1359, art. 19), et, depuis 1995, les classes sont des multiples du SMIG ou du SMAG (décret n° 95-1166, art. 7). Les travailleurs tunisiens à l'étranger cotisent de même sur le revenu forfaitaire de leur classe (décret n° 89-107, art. 7). Pour les pêcheurs à la part embarqués sur des bateaux de moins de 30 tonneaux, les pêcheurs indépendants et les petits armateurs, l'assiette était égale au SMIG mensuel affecté d'un coefficient de 1 à 3 selon la fonction à bord (décret n° 77-546, art. 3), de 1977 à leur passage au régime agricole amélioré au 1er octobre 1989 (loi n° 89-73).",
  "source": "Décret n° 95-1166 du 3 juillet 1995, art. 7",
  "terme": "Revenu forfaitaire"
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
 "rsna": {
  "acronyme": "RSNA",
  "autre": "نظام الأجراء غير الفلاحيين",
  "definition": "Régime de sécurité sociale des salariés du secteur privé non agricole, institué par la loi n° 60-30 du 14 décembre 1960 et géré par la CNSS. L'article 34 de cette loi en fixe le champ par énumération : salariés des établissements industriels et commerciaux, des professions libérales, des coopératives, des sociétés civiles, des syndicats et des associations, personnels des transports, salariés du commerce et du bâtiment. Sa branche des pensions de vieillesse, d'invalidité et de survivants est régie par le décret n° 74-499 du 27 avril 1974, en vigueur au 1er janvier 1974, auquel renvoient les régimes des travailleurs non salariés et des Tunisiens à l'étranger.",
  "source": "Loi n° 60-30 du 14 décembre 1960",
  "terme": "Régime des salariés non agricoles"
 },
 "rtns": {
  "acronyme": "RTNS",
  "autre": "نظام العملة غير الأجراء",
  "definition": "Régime de sécurité sociale des travailleurs non salariés des secteurs agricole et non agricole, géré par la CNSS. Les non-salariés sont couverts depuis le 1er juillet 1982 par deux décrets du 21 octobre 1982 : le décret n° 82-1359, pour les travailleurs indépendants du secteur non agricole, et le décret n° 82-1360, pour les exploitants et travailleurs indépendants de l'agriculture. Le décret n° 95-1166 du 3 juillet 1995, exécutoire le 19 juillet 1995, les fusionne en un régime unique et les abroge, en conservant leurs affiliés et en transférant leurs réserves (art. 34-39). Le régime procède par extension : l'article premier de ce décret rend applicables aux non-salariés des articles de la loi n° 60-30 et les articles du décret n° 74-499 relatifs à l'invalidité, aux survivants et à la liquidation des pensions. Les cotisations et les pensions reposent sur un revenu forfaitaire fixé par classes de revenus, dans le secteur non agricole depuis 1982 et dans les deux secteurs depuis 1995.",
  "source": "Décret n° 95-1166 du 3 juillet 1995, art. 1 et 34-39",
  "terme": "Régime des travailleurs non salariés"
 },
 "rtte": {
  "acronyme": "RTTE",
  "autre": "نظام الضمان الاجتماعي للعملة التونسيين بالخارج",
  "definition": "Régime de sécurité sociale des travailleurs tunisiens à l'étranger, salariés ou non, qui ne sont pas couverts par une convention bilatérale, institué par le décret n° 89-107 du 10 janvier 1989, obligatoire le 19 janvier 1989. L'adhésion y est volontaire, mais couvre obligatoirement les pensions en même temps que les assurances sociales. Il étend à ces travailleurs les articles du décret n° 74-499 relatifs à l'invalidité, aux survivants et à la liquidation, et la gestion des pensions en est déléguée à la Caisse d'assurance vieillesse, d'invalidité et de survivants (CAVIS). Il fixe lui-même les règles de la pension de vieillesse, reprises du décret n° 82-1359 des non-salariés non agricoles, sur une assiette de classes de revenus exprimées en multiples du SMIG.",
  "source": "Décret n° 89-107 du 10 janvier 1989, art. 1-3, 6 et 18-23",
  "terme": "Régime des travailleurs tunisiens à l'étranger"
 },
 "salaire-differentiel": {
  "autre": "الأجر التفاضلي",
  "definition": "Fraction du salaire qui excède la limite fixée par le régime légal pour le calcul des prestations, et qui forme l'assiette du régime complémentaire de pension de vieillesse, d'invalidité et de survivants organisé par l'arrêté du ministre des affaires sociales du 18 novembre 1978 (règlement, art. 1 et 6). Il commence là où s'arrête la limite de six fois le SMIG et se déplace avec elle.",
  "source": "Arrêté du ministre des affaires sociales du 18 novembre 1978, règlement, art. 1 et 6",
  "terme": "Salaire différentiel"
 },
 "salaire-moyen-reference": {
  "autre": "الأجر المتوسط المرجعي",
  "definition": "Assiette de la pension dans les régimes du secteur privé, calculée comme une moyenne de salaires sur une période qui précède l'ouverture du droit. Dans le régime des salariés non agricoles, il est établi, à compter du 1er janvier 1974, sur les trois ou cinq dernières années, la période la plus avantageuse étant retenue, et la moyenne porte sur 36 ou 60 mois (décret n° 74-499, art. 18-19). Le décret n° 90-1455 porte la période aux dix dernières années à compter du 23 septembre 1990, sans modifier l'article 19, qui maintient la moyenne sur 36 ou 60 mois ; il prévoit l'actualisation des salaires selon un barème fixé par arrêté. Le décret n° 94-1429 abroge et remplace ces deux articles : la période est de cinq, sept puis dix dernières années, et la moyenne porte sur 60, 84 puis 120 mois, à compter respectivement des 1er juillet 1994, 1995 et 1996 ; le barème d'actualisation est fixé chaque année par arrêté, le premier arrêté retrouvé datant du 17 novembre 1994. Le salaire de référence est borné par la limite de calcul des prestations. Dans le régime des salariés agricoles, il est forfaitaire : le SMAG rapporté à 300 jours, affecté du coefficient multiplicateur moyen ayant servi de base au calcul des cotisations au cours des trois ou cinq dernières années précédant l'âge d'ouverture du droit (loi n° 81-6, art. 50).",
  "source": "Décret n° 74-499 du 27 avril 1974, art. 18-19",
  "terme": "Salaire moyen de référence"
 },
 "securite-sociale-pecheurs": {
  "autre": "الضمان الاجتماعي للصيادين البحريين",
  "definition": "Extension aux pêcheurs, par le décret n° 77-546 du 15 juin 1977, obligatoire le 23 juin 1977, des régimes de sécurité sociale issus des lois n° 60-30 et 60-33 et du décret n° 74-499 : elle vise les pêcheurs, les patrons pêcheurs même propriétaires de leur barque, les armateurs travaillant sur un bateau de pêche dont ils assurent l'équipement, et les petits armateurs (art. 1). Ce n'est pas un régime de pension distinct : la pension des pêcheurs est celle du régime des salariés non agricoles. Sa particularité est l'assiette : pour les pêcheurs à la part embarqués sur des bateaux de moins de 30 tonneaux, les pêcheurs indépendants et les petits armateurs, les cotisations reposent sur un revenu forfaitaire égal au SMIG mensuel affecté d'un coefficient de 1 à 3 selon la fonction à bord (art. 3) ; sur les bateaux de 30 tonneaux et plus, sur le salaire réel (art. 4). La loi n° 89-73 fait passer les premiers au régime agricole amélioré au 1er octobre 1989 et, depuis la loi n° 2002-32, les pêcheurs des bateaux de cinq tonneaux au plus relèvent du régime des travailleurs à faibles revenus.",
  "source": "Décret n° 77-546 du 15 juin 1977, art. 1, 3 et 4",
  "terme": "Sécurité sociale des pêcheurs"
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
 "solde-de-reforme": {
  "autre": "منحة الإصلاح",
  "definition": "Prestation propre au volet militaire du régime des pensions civiles et militaires, organisée par les articles 69 à 71 de la loi n° 85-12, dont le montant ne peut jamais être inférieur à la pension minimale garantie (art. 70). Selon le manuel de liquidation de la CNRPS (2013), le titulaire d'une seule solde de réforme est exclu des indemnités à caractère familial et de l'indemnité de revenu unique.",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 69-71",
  "terme": "Solde de réforme"
 },
 "stage-cotisation": {
  "autre": "مدة الانخراط الدنيا",
  "definition": "Durée minimale d'affiliation et de cotisation exigée avant qu'une prestation puisse être servie. C'est le maillon qui distingue une prestation contributive d'une prestation d'assistance : le droit s'achète par un passé de cotisations, non par un niveau de ressources.",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 71 et 78",
  "terme": "Stage de cotisation"
 },
 "taux-de-liquidation": {
  "autre": "نسبة تصفية الجراية",
  "definition": "Pourcentage appliqué à la rémunération de liquidation ou au salaire de référence pour obtenir le montant de la pension, acquis en fonction de la durée de services ou de cotisation et borné par un plafond. Dans le secteur public, il s'acquiert par annuités jusqu'à 90 % (loi n° 85-12, art. 38) ; dans le régime des salariés non agricoles, il est de 40 % pour 120 mois de cotisations, majoré de 2 % par année supplémentaire jusqu'à 80 % (décret n° 74-499, art. 17) ; le régime des salariés agricoles applique le même barème exprimé en trimestres (loi n° 81-6, art. 49).",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 38",
  "terme": "Taux de liquidation"
 },
 "travaux-penibles-insalubres": {
  "autre": "الأشغال الشاقّة وغير الصحّية",
  "definition": "Tâches dont l'accomplissement ouvre un âge de mise à la retraite abaissé. Dans le secteur public, les ouvriers qui les accomplissent, désignés par le décret n° 85-1177 du 24 septembre 1985 en dix-sept catégories, partent à 55 ans, puis à 57 ans depuis la loi n° 2019-37 (loi n° 85-12, art. 27), et bénéficient d'une bonification de deux à cinq ans selon la durée des services (art. 32). Dans le régime des salariés non agricoles, les travaux pénibles ou insalubres dont les catégories sont fixées par arrêté ouvrent la retraite à 55 ans, moyennant une majoration du stage (décret n° 74-499, art. 15-16).",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 27",
  "terme": "Travaux pénibles et insalubres"
 },
 "validation-des-services": {
  "autre": "إدماج الخدمات",
  "definition": "Prise en compte, pour le droit à pension et son calcul, de périodes qui n'ont pas donné lieu à cotisation, moyennant le versement des contributions correspondantes. Dans le secteur public, l'agent la demande par écrit dans un délai maximum d'un an à partir de l'âge légal ; les contributions, à sa charge, sont assises sur la moyenne entre sa rémunération à la date d'adhésion et celle à la date de la demande, et payables par tranches n'excédant pas 20 % de sa rémunération (loi n° 85-12, art. 14-21). La loi n° 95-105 du 14 décembre 1995 institue un système unique de validation commun aux régimes légaux. Le régime agricole amélioré admet la validation des périodes d'emploi agricole accomplies depuis le 1er janvier 1981, moyennant cotisations arriérées.",
  "source": "Loi n° 85-12 du 5 mars 1985, art. 14-21",
  "terme": "Validation des services"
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
