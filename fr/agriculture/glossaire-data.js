// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "abandon-creances-agricoles": {
  "autre": "التخلّي عن الديون الفلاحية",
  "definition": "Remise, au profit du petit exploitant, du principal et des intérêts de crédits agricoles impayés en deçà d'un plafond par bénéficiaire. Organisé de 2013 à 2016 pour les crédits obtenus jusqu'à fin 2012 dont le principal ne dépasse pas 5 000 dinars, par enveloppes budgétaires et examen des commissions régionales.",
  "source": "Loi n° 2013-54 du 30 décembre 2013 (LF 2014), art. 79",
  "terme": "Abandon de créances agricoles"
 },
 "agence-fonciere-agricole": {
  "acronyme": "AFA",
  "autre": "الوكالة العقارية للفلاحة",
  "definition": "Établissement public créé en 1977 sous le nom d'Agence de la réforme agraire des périmètres publics irrigués, renommé en 1999. Elle réalise les opérations immobilières de la réforme agraire : acquisition des parcelles excédentaires, échanges, remembrement et cession des terres aux agriculteurs.",
  "source": "Loi n° 77-17 du 16 mars 1977",
  "terme": "Agence foncière agricole"
 },
 "ammonitrate": {
  "autre": "الأمونيتر",
  "definition": "Engrais azoté (nitrate d'ammonium) produit et importé par le Groupe chimique tunisien et cédé aux agriculteurs à un prix administré. L'écart entre le coût supporté par le groupe et ce prix constitue le soutien à l'engrais.",
  "source": "Le prix de la tonne de l'ammonitrate destiné aux agriculteurs fixé à 500 dinars la tonne (ministère du Commerce)",
  "terme": "Ammonitrate"
 },
 "apia": {
  "acronyme": "APIA",
  "autre": "وكالة النهوض بالاستثمارات الفلاحية",
  "definition": "Établissement public créé en 1982, sous la tutelle du ministre de l'Agriculture, guichet de l'investissement agricole et de pêche : il promeut l'investissement, instruit l'agrément des projets et décide, en aval, des primes, participations et prêts fonciers servis au producteur.",
  "source": "Loi n° 82-67 du 6 août 1982, art. 16",
  "terme": "Agence de promotion des investissements agricoles"
 },
 "calamite-naturelle-agricole": {
  "autre": "الجائحة الطبيعية الفلاحية",
  "definition": "Aléa climatique — sécheresse, inondation, tempête, grêle — qui détruit la récolte ou le cheptel. Chaque calamité ouvrant droit à indemnisation est reconnue par un texte daté qui en constate la survenance et annexe la liste des gouvernorats, des cultures et de la période concernés.",
  "source": "Loi n° 86-106 du 31 décembre 1986 (LF 1987), art. 52-56",
  "terme": "Calamité naturelle agricole"
 },
 "centre-technique-agricole": {
  "autre": "المركز الفني للقطاع الفلاحي",
  "definition": "Personne morale d'intérêt économique public, créée par arrêté du ministre de l'Agriculture à l'initiative des organisations professionnelles pour une filière ou un secteur. Institué sans capital, il adapte aux exploitations les résultats de la recherche et assure la vulgarisation du progrès technique.",
  "source": "Loi n° 96-4 du 19 janvier 1996",
  "terme": "Centre technique agricole"
 },
 "comptes-speciaux-agricoles": {
  "autre": "الحسابات الخاصة الفلاحية",
  "definition": "Comptes par lesquels l'État dote la Banque nationale agricole de ressources affectées au crédit agricole. À distinguer des comptes spéciaux d'épargne des particuliers ; ils relèvent des comptes de la banque et sont décrits au livre des entreprises publiques.",
  "terme": "Comptes spéciaux agricoles"
 },
 "crda": {
  "acronyme": "CRDA",
  "autre": "المندوبية الجهوية للتنمية الفلاحية",
  "definition": "Administration agricole de l'État dans le gouvernorat. Créés en 1974, les commissariats deviennent en 1989 des établissements publics à caractère administratif dotés de l'autonomie financière, un par gouvernorat, sous la tutelle du ministre de l'Agriculture ; ils mettent en œuvre la politique agricole, gèrent le domaine public hydraulique et l'infrastructure des périmètres publics irrigués, et conduisent la vulgarisation.",
  "source": "Loi n° 89-44 du 8 mars 1989, art. 1",
  "terme": "Commissariat régional au développement agricole"
 },
 "credit-agricole-bonifie": {
  "autre": "القرض الفلاحي المدعّم",
  "definition": "Prêt consenti au petit agriculteur ou au petit pêcheur à un taux inférieur à celui du marché, l'État prenant à sa charge une partie du coût (bonification d'intérêt). Réglé en 1995, à distinguer de la bonification de retraite. Son public est le petit exploitant, assorti d'un apport propre minimal.",
  "source": "Décret n° 95-793 du 2 mai 1995",
  "terme": "Crédit agricole bonifié"
 },
 "credit-saisonnier-campagne": {
  "autre": "القرض الموسمي",
  "definition": "Crédit à court terme qui finance une campagne agricole — pour la céréaliculture, les intrants et travaux d'une saison. L'État prend en charge une partie de son intérêt depuis 2023, pour les crédits dont le principal n'excède pas 50 000 dinars accordés aux petits céréaliculteurs.",
  "source": "Décret n° 2023-545 du 20 juillet 2023",
  "terme": "Crédit saisonnier de campagne"
 },
 "credits-de-paiement": {
  "autre": "اعتمادات الدفع",
  "definition": "Crédits qui permettent d'ordonnancer les dépenses dans l'année ; ceux qui ne sont pas employés à la fin de l'année sont annulés.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 22",
  "terme": "Crédits de paiement"
 },
 "ctama": {
  "acronyme": "CTAMA",
  "autre": "الصندوق التونسي للتأمين التعاوني الفلاحي",
  "definition": "Société d'assurance à forme mutuelle régie par le code des assurances, acteur principal de l'assurance mutuelle agricole. Elle réassure et garantit un réseau de caisses régionales d'assurances mutuelles agricoles et occupe une position dominante sur le risque agricole, couvert à titre contractuel et de droit privé.",
  "source": "Loi n° 92-24 du 9 mars 1992 (code des assurances)",
  "terme": "Caisse tunisienne d'assurances mutuelles agricoles"
 },
 "encouragement-developpement-agriculture": {
  "autre": "تشجيع الدولة على تنمية الفلاحة",
  "definition": "Régime d'aide fondateur institué en 1963 pour la conservation des eaux et du sol, la productivité des terres cultivées et les constructions rurales. L'aide est technique (avant-projets) et financière, par subventions et prêts bonifiés ; son barème est réécrit en 1990 (subvention, prêt, bonification, indemnité compensatrice).",
  "source": "Loi n° 63-17 du 27 mai 1963",
  "terme": "Encouragement de l'État au développement de l'agriculture"
 },
 "epa": {
  "acronyme": "EPA",
  "autre": "المؤسسة العمومية ذات الصبغة الإدارية",
  "definition": "Organisme public doté de la personnalité morale et de l'autonomie financière, exerçant une mission administrative ; son personnel relève du statut général de la fonction publique, dont l'article premier vise l'ensemble de ces établissements (loi n°83-112).",
  "source": "Loi n° 83-112 du 12 décembre 1983",
  "terme": "Établissement public à caractère administratif"
 },
 "fonds-indemnisation-calamites": {
  "autre": "صندوق التعويض عن الأضرار الفلاحية الناتجة عن الجوائح الطبيعية",
  "definition": "Fonds créé en 1987 sous le nom de fonds de mutualité, renommé en 2018. Il indemnise l'agriculteur des zones reconnues d'un pourcentage des dommages subis, apprécié au vu d'une expertise. Alimenté par une subvention de l'État et les contributions des agriculteurs qui y souscrivent.",
  "source": "Loi n° 2017-66 du 18 décembre 2017 (LF 2018), art. 17",
  "terme": "Fonds d'indemnisation des dommages agricoles dus aux calamités naturelles"
 },
 "fonds-national-garantie": {
  "acronyme": "FNG",
  "autre": "الصندوق الوطني للضمان",
  "definition": "Fonds qui prend en charge, pour les agriculteurs sinistrés d'une calamité reconnue, les intérêts du rééchelonnement de leurs crédits de campagne. Il est distinct du fonds d'indemnisation des dommages agricoles dus aux calamités naturelles : il intervient sur le crédit, non sur l'indemnisation du dommage.",
  "source": "Arrêté du 7 mai 2026 (calamité de sécheresse), pp. 861-863",
  "terme": "Fonds national de garantie"
 },
 "fosda": {
  "acronyme": "FOSDA",
  "autre": "الصندوق الخاص لتنمية الفلاحة",
  "definition": "Fonds spécial du Trésor, dit Compte central de développement agricole, qui finance les avantages du code d'incitations aux investissements et des primes d'autres textes, pour les projets agricoles les plus importants. Rattaché à la politique d'encouragement de 1963, géré par la Banque nationale agricole.",
  "source": "Rapport sur l'activité des fonds spéciaux — annexe 10 au projet de loi de finances 2020",
  "terme": "Fonds spécial de développement agricole"
 },
 "fosdap": {
  "acronyme": "FOSDAP",
  "autre": "الصندوق الخاص لتنمية الفلاحة والصيد البحري",
  "definition": "Fonds spécial du Trésor qui porte les primes et prêts d'investissement des petits projets d'agriculture, de pêche et d'aquaculture servis par l'APIA, ainsi que les prêts fonciers agricoles. Le « P » s'ajoute à « agricole » : le fonds couvre ensemble l'agriculture et la pêche, et n'est pas un fonds distinct de la pêche. Géré par la Banque nationale agricole avec la Banque tunisienne de solidarité.",
  "source": "Rapport sur l'activité des fonds spéciaux — annexe 10 au projet de loi de finances 2020",
  "terme": "Fonds spécial de développement agricole et de la pêche"
 },
 "fspa": {
  "acronyme": "FSPA",
  "autre": "الصندوق الخاص للنهوض بالفلاحة",
  "definition": "Fonds spécial du Trésor rattaché au ministère de l'Agriculture, créé par la loi de finances pour 1973. Il aide notamment les attributaires de lots domaniaux et constitue l'ancêtre budgétaire du soutien à l'investissement agricole.",
  "source": "Loi n° 72-87 du 27 décembre 1972 (LF 1973), art. 28-30",
  "terme": "Fonds spécial de promotion agricole"
 },
 "groupement-developpement-agricole": {
  "acronyme": "GDA",
  "autre": "مجمع التنمية الفلاحية",
  "definition": "Association d'usagers chargée de la gestion locale de l'eau d'irrigation, héritière des groupements d'intérêt collectif (GIC). Le code des eaux renvoie à ces groupements pour les associations d'usagers ; leur texte-cadre moderne n'est pas identifié ici.",
  "source": "Loi n° 75-16 du 31 mars 1975 (code des eaux)",
  "terme": "Groupement de développement agricole"
 },
 "groupement-interprofessionnel": {
  "autre": "المجمع المهني المشترك",
  "definition": "Personne morale d'intérêt économique public, dotée de la personnalité civile et de l'autonomie financière, qui réunit autour d'un produit les producteurs, transformateurs et exportateurs d'une filière agricole. Institué sans capital et sans distribution de bénéfices, il lie les phases de la filière, régularise les marchés et perçoit des cotisations interprofessionnelles.",
  "source": "Loi n° 93-84 du 26 juillet 1993",
  "terme": "Groupement interprofessionnel"
 },
 "mise-en-valeur-agricole": {
  "autre": "الإحياء الفلاحي",
  "definition": "Obligation faite au propriétaire d'une terre d'un périmètre public irrigué de l'équiper à l'irrigation, de la protéger contre la stagnation des eaux et d'y pratiquer des cultures irriguées. Une terre est réputée mise en valeur lorsque 90 % au moins de sa superficie sont irrigués dans les cinq ans qui suivent la fourniture de l'eau ; le manquement entraîne la déchéance du droit à l'eau.",
  "source": "Loi n° 63-18 du 27 mai 1963",
  "terme": "Mise en valeur agricole"
 },
 "mission-budgetaire": {
  "autre": "المهمة",
  "definition": "Ensemble de programmes qui concourent à des politiques publiques déterminées, et des crédits mis à la disposition de chaque chef de mission.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 1er",
  "terme": "Mission budgétaire"
 },
 "nomenclature-budgetaire": {
  "autre": "تبويب الميزانية",
  "definition": "Classement des recettes et des dépenses d'un budget en titres, parties, sections, articles et paragraphes ; pour les communes, un modèle approuvé par décret gouvernemental.",
  "source": "Décret gouvernemental n° 2020-52 du 23 janvier 2020, annexe",
  "terme": "Nomenclature budgétaire"
 },
 "office-mise-en-valeur": {
  "autre": "ديوان تهيئة المناطق السقوية",
  "definition": "Établissement public qui équipe un périmètre irrigué et y organise la production. L'État en crée par vagues à partir de 1958 (vallée de la Medjerda) ; les offices à vocation régionale sont absorbés en 1989 par les commissariats régionaux au développement agricole.",
  "source": "Loi n° 80-32 du 26 mai 1980",
  "terme": "Office de mise en valeur des périmètres irrigués"
 },
 "orge-fourragere": {
  "autre": "الشعير العلفي",
  "definition": "Orge destinée à l'alimentation du bétail, dont l'Office des céréales centralise la vente aux fabricants d'aliments du bétail selon des quotas attribués par le ministère de l'Agriculture. L'écart entre le prix de cession aux industriels et le prix d'achat aux producteurs forme un soutien implicite.",
  "source": "Vente — Office des céréales",
  "terme": "Orge fourragère"
 },
 "perimetre-prive-irrigue": {
  "autre": "المنطقة السقوية الخاصة",
  "definition": "Périmètre irrigué créé et aménagé par l'exploitant lui-même, par opposition au périmètre public irrigué aménagé par l'État. L'État en subventionne la création — points d'eau et aménagements — au titre de l'aide à l'irrigation privée réglée depuis 1972.",
  "source": "Décret n° 72-171 du 10 mai 1972",
  "terme": "Périmètre privé irrigué"
 },
 "perimetre-public-irrigue": {
  "acronyme": "PPI",
  "autre": "المنطقة السقوية العمومية",
  "definition": "Zone où l'État, en contrepartie de l'aménagement hydraulique qu'il réalise, encadre la taille et l'usage des propriétés agricoles et soumet l'accès à l'eau d'irrigation à une obligation de mise en valeur. Son régime foncier est fixé par la réforme agraire des périmètres publics irrigués de 1963.",
  "source": "Loi n° 63-18 du 27 mai 1963",
  "terme": "Périmètre public irrigué"
 },
 "phosphate-diammonique": {
  "acronyme": "DAP",
  "autre": "الفسفاط ثنائي الأمونيوم",
  "definition": "Engrais phosphaté (DAP) produit et importé par le Groupe chimique tunisien et cédé aux agriculteurs à un prix administré, au même titre que l'ammonitrate.",
  "terme": "Phosphate diammonique"
 },
 "pret-foncier-agricole": {
  "autre": "القرض العقاري الفلاحي",
  "definition": "Prêt servi au jeune agriculteur ou pêcheur pour l'acquisition de terres agricoles, au titre des encouragements à l'investissement. Instruit par l'APIA et imputé sur les ressources du fonds spécial de développement agricole et de la pêche.",
  "source": "Loi n° 82-67 du 6 août 1982",
  "terme": "Prêt foncier agricole"
 },
 "prime-investissement-agricole": {
  "autre": "منحة الاستثمار الفلاحي",
  "definition": "Avantage financier servi au producteur au titre de l'investissement agricole, à distinguer de l'avantage fiscal. La prime approuvée (engagée, au titre d'un projet agréé) se distingue de la prime versée (décaissée). Instruite par l'APIA et décaissée par les fonds spéciaux du Trésor.",
  "source": "Loi n° 82-67 du 6 août 1982",
  "terme": "Prime d'investissement agricole"
 },
 "prise-en-charge-interet": {
  "autre": "تكفّل الدولة بفارق نسبة الفائدة",
  "definition": "Forme moderne de la bonification : au lieu d'un prêt à taux réduit, l'État couvre une partie de l'écart entre le taux du crédit et un taux de référence. Instituée en 2023 pour les crédits saisonniers de la céréaliculture, dans la limite de trois points au-dessus du taux moyen du marché monétaire.",
  "source": "Décret n° 2023-545 du 20 juillet 2023",
  "terme": "Prise en charge d'intérêt"
 },
 "prix-administre-cession": {
  "autre": "سعر التفويت الإداري",
  "definition": "Prix de vente d'un intrant fixé par l'administration — pour l'engrais, par le ministère du Commerce — en deçà du coût supporté par l'opérateur. L'écart entre ce coût et le prix administré est le soutien implicite à l'intrant.",
  "terme": "Prix administré de cession"
 },
 "recouvrement-des-couts": {
  "autre": "استرجاع التكاليف",
  "definition": "Part du coût d'un service — ici la fourniture de l'eau d'irrigation — couverte par le prix facturé à l'usager. Pour l'eau d'irrigation, le tarif couvre au mieux les coûts d'exploitation et de maintenance, jamais l'investissement.",
  "terme": "Recouvrement des coûts"
 },
 "redevance-domaine-public-hydraulique": {
  "autre": "معلوم استعمال الملك العمومي للمياه",
  "definition": "Prélèvement dû pour l'utilisation des eaux du domaine public, à distinguer du tarif de livraison de l'eau dans un périmètre : il frappe le prélèvement de la ressource, en amont de la distribution. Son montant est fixé par arrêté du ministre chargé des finances.",
  "source": "Loi n° 75-16 du 31 mars 1975 (code des eaux)",
  "terme": "Redevance du domaine public hydraulique"
 },
 "smsa": {
  "acronyme": "SMSA",
  "autre": "الشركة التعاونية للخدمات الفلاحية",
  "definition": "Structure de services au monde rural, régie par la loi de 2005, distincte de l'assurance : elle ne porte pas le risque climatique mais appartient à la même économie mutualiste du secteur agricole.",
  "source": "Loi n° 2005-94 du 18 octobre 2005",
  "terme": "Société mutuelle de services agricoles"
 },
 "societe-mise-en-valeur-agricole": {
  "autre": "شركة إحياء وتنمية الأراضي الفلاحية",
  "definition": "Société chargée de mettre en valeur et de développer des terres agricoles, notamment domaniales. Elle est le public d'une vague d'abandons de créances antérieure (prorogée en 2001 et 2002), distincte de l'abandon des créances des petits exploitants de 2013.",
  "terme": "Société de mise en valeur et de développement agricole"
 },
 "souscription-annuelle-fonds": {
  "autre": "الانخراط السنوي في الصندوق",
  "definition": "Inscription de l'agriculteur au fonds d'indemnisation des calamités, campagne par campagne, dans un délai fixé par communiqué conjoint des ministres de l'Agriculture et des Finances. Cette souscription conditionne le droit à l'indemnisation en cas de calamité reconnue.",
  "source": "Décret n° 2025-213 du 24 avril 2025",
  "terme": "Souscription annuelle au fonds"
 },
 "subvention-implicite-irrigation": {
  "autre": "الدعم الضمني للري",
  "definition": "Écart entre le coût du service de l'eau d'irrigation — mobilisation, transport, distribution, maintenance — et le prix facturé à l'exploitant. Supportée par les gestionnaires régionaux et, au-delà, par le budget de l'État ; elle n'apparaît pas comme une ligne de dépense nommée.",
  "terme": "Subvention implicite à l'irrigation"
 },
 "subvention-multiplication-semences": {
  "autre": "دعم إكثار البذور",
  "definition": "Soutien de l'État à la production, par des coopératives d'agriculteurs, de semences certifiées de grandes cultures. L'Office des céréales donne aux coopératives l'aval financier d'accès au crédit ; la subvention, d'abord réservée aux variétés locales, est étendue aux variétés importées en 2020.",
  "terme": "Subvention à la multiplication des semences"
 },
 "tarif-eau-irrigation": {
  "autre": "تعريفة مياه الري",
  "definition": "Prix administré que l'exploitant d'un périmètre public irrigué paie pour l'eau livrée, au mètre cube consommé, souvent assorti d'une part fixe à l'hectare. Fixé jusqu'en 1966 par arrêté publié, il est depuis arrêté par chaque gestionnaire régional hors Journal officiel ; il n'existe pas de série nationale homogène.",
  "source": "Arrêté du 30 octobre 1974 (distribution des eaux d'irrigation)",
  "terme": "Tarif de l'eau d'irrigation"
 },
 "vulgarisation-agricole": {
  "autre": "الإرشاد الفلاحي",
  "definition": "Transfert du progrès technique vers les exploitations agricoles. La conçoit et la met en œuvre l'Agence de la vulgarisation et de la formation agricoles, créée en 1990 ; elle est relayée sur le terrain par les commissariats régionaux au développement agricole et les centres techniques.",
  "source": "Loi n° 90-73 du 30 juillet 1990",
  "terme": "Vulgarisation agricole"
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
