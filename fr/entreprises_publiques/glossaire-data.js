// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "attt": {
  "acronyme": "ATTT",
  "autre": "الوكالة الفنية للنقل البري",
  "definition": "Établissement public à caractère industriel et commercial, sous la tutelle du ministère chargé du transport, créé en 1995 pour la visite technique des véhicules et renommé en 1998. Il est chargé des formalités et des opérations techniques relatives aux véhicules, des permis de conduire et des gares routières, et perçoit à son profit les redevances de ces prestations.",
  "source": "Loi n° 98-108 du 28 décembre 1998, art. 1er et 4",
  "terme": "Agence technique des transports terrestres"
 },
 "bfpme": {
  "acronyme": "BFPME",
  "autre": "بنك تمويل المؤسسات الصغرى والمتوسطة",
  "definition": "Société anonyme bancaire créée en 2005, sous la tutelle du ministère des Finances, dont l'État et les autres actionnaires publics détiennent tout le capital. Elle finance les petites et moyennes entreprises ; l'État a souscrit à son capital en 2005, en 2009 et en 2024.",
  "source": "Rapport sur les entreprises publiques (annexe 9 au projet de loi de finances pour 2025), p. 36",
  "terme": "Banque de financement des petites et moyennes entreprises"
 },
 "bh": {
  "acronyme": "BH",
  "autre": "بنك الإسكان",
  "definition": "Banque publique issue en 1989 de la transformation de la Caisse nationale d'épargne-logement, établissement public créé en 1973 ; elle gère le régime d'épargne-logement par convention avec le ministère des Finances.",
  "source": "Loi n° 89-18 du 22 février 1989, art. 1er à 3",
  "terme": "Banque de l'habitat"
 },
 "bna": {
  "acronyme": "BNA",
  "autre": "البنك الوطني الفلاحي",
  "definition": "Société anonyme bancaire créée en 1959, sous la tutelle du ministère des Finances, dont l'État et les autres actionnaires publics détiennent 50,23 % du capital selon le rapport sur les entreprises publiques joint à la loi de finances pour 2025. Elle gère des crédits des comptes spéciaux agricoles de l'État et, depuis 2026, consacre au moins 30 % de ses financements à l'investissement aux filières de production agricole.",
  "source": "Rapport sur les entreprises publiques (annexe 9 au projet de loi de finances pour 2025), p. 34",
  "terme": "Banque nationale agricole"
 },
 "bts": {
  "acronyme": "BTS",
  "autre": "البنك التونسي للتضامن",
  "definition": "Société anonyme bancaire créée en 1997, sous la tutelle du ministère des Finances, dont l'État et les autres actionnaires publics détiennent 69,26 % du capital selon le rapport sur les entreprises publiques joint à la loi de finances pour 2025. Banque généraliste, elle finance surtout les petits projets et les associations de microcrédit ; une partie de son capital vient de dotations du Fonds de solidarité nationale converties en actions.",
  "source": "Rapport sur les entreprises publiques (annexe 9 au projet de loi de finances pour 2025), p. 37",
  "terme": "Banque tunisienne de solidarité"
 },
 "cession-participations-publiques": {
  "autre": "التفويت في المساهمات العمومية",
  "definition": "Vente par l'État de tout ou partie de ses participations directes ou indirectes dans une société. Autorisée de façon générale en 1987 (loi n° 87-47), organisée en 1989 (loi n° 89-9) : décision du Premier ministre après avis d'une commission ; la loi n° 94-102 y ajoute l'action spécifique et la vente de blocs d'actions par appel d'offres.",
  "source": "Loi n° 89-9 du 1er février 1989, art. 23",
  "terme": "Cession des participations publiques"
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
 "compensation-des-prix": {
  "autre": "الدعم",
  "definition": "Action de l'État sur les prix des produits et services de première nécessité, que l'article 3 de la loi n° 70-26 confie à la Caisse générale de compensation « notamment au moyen de subvention et de péréquation ». Les rapports du ministère des Finances en répartissent la dépense en trois postes : produits de base, carburants et transport.",
  "source": "Loi n° 70-26 du 19 mai 1970, art. 3",
  "terme": "Compensation des prix"
 },
 "contrat-programme": {
  "autre": "عقد البرنامج",
  "definition": "Convention pluriannuelle par laquelle l'État et une entreprise ou un établissement public arrêtent les objectifs d'exploitation et d'investissement de l'organisme et les concours financiers de l'État, dans le cadre du régime des participations et entreprises publiques (loi n° 89-9 du 1er février 1989) ; le ministère de tutelle et l'organisme la signent. Pour les caisses de sécurité sociale, elle est arrêtée par le conseil d'administration et approuvée par la tutelle (décret n° 2000-1902 pour la CNSS ; décret n° 2005-321 pour la CNAM) ; pour les opérateurs de transport, elle fixe objectifs, moyens et concours.",
  "source": "Loi n° 89-9 du 1er février 1989",
  "terme": "Contrat-programme"
 },
 "cpscl": {
  "acronyme": "CPSCL",
  "autre": "صندوق القروض ومساعدة الجماعات المحلية",
  "definition": "Caisse dotée de la personnalité civile et de l'autonomie financière, issue en 1976 de la transformation de la caisse des prêts aux communes de 1902 par la loi n° 75-37 du 14 mai 1975. Elle consent aux collectivités locales des prêts d'investissement, des subventions et des bonifications d'intérêts, sur une part du fonds commun, les remboursements de ses prêts et ses emprunts.",
  "source": "Loi n° 75-37 du 14 mai 1975, art. 1-4",
  "terme": "Caisse des prêts et de soutien des collectivités locales"
 },
 "ctn": {
  "acronyme": "CTN",
  "autre": "الشركة التونسية للملاحة",
  "definition": "Société anonyme créée en 1959, dont l'État détient la majorité du capital. Elle assure des liaisons maritimes régulières de passagers et de véhicules entre la Tunisie et des ports européens, et transporte des marchandises. L'État a souscrit à ses augmentations de capital et garantit des emprunts qu'elle contracte pour acheter des navires.",
  "source": "Rapport sur les entreprises publiques (annexe 9 au projet de loi de finances pour 2020), p. 64",
  "terme": "Compagnie tunisienne de navigation"
 },
 "entreprises-publiques": {
  "autre": "المنشآت العمومية",
  "definition": "Sous-secteur des comptes nationaux (Public Corporations) regroupant les unités contrôlées par l'État qui produisent des biens et services marchands ; au sens juridique, périmètre défini par la loi n°89-9.",
  "source": "Loi n° 89-9 du 1er février 1989, art. 8",
  "terme": "Entreprises publiques"
 },
 "epna": {
  "acronyme": "EPNA",
  "autre": "المؤسسة العمومية التي لا تكتسي صبغة إدارية",
  "definition": "Organisme public doté de la personnalité morale et de l'autonomie de gestion, exerçant une activité technique, économique ou sociale ; certains EPNA sont, par décret, considérés comme entreprises publiques.",
  "source": "Loi n° 89-9 du 1er février 1989, art. 8",
  "terme": "Établissement public à caractère non administratif"
 },
 "etap": {
  "acronyme": "ETAP",
  "autre": "المؤسسة التونسية للأنشطة البترولية",
  "definition": "Entreprise publique qui commercialise le pétrole brut et le gaz revenant à l'État. Jusqu'en 2014, elle cède le brut à la STIR à un prix de cession préférentiel ; depuis la séparation de 2015, elle reverse au Trésor le produit de la vente du pétrole de l'État.",
  "source": "Rapport sur la compensation des carburants (2014), p. 6-9",
  "terme": "Entreprise tunisienne d'activités pétrolières"
 },
 "fonds-special-tresor": {
  "autre": "الحسابات الخاصة في الخزينة",
  "definition": "Compte du Trésor auquel la loi de finances affecte des recettes et dont elle arrête chaque année les prévisions dans un tableau annexé. La loi de finances pour 1971 (art. 48) fait de la Caisse générale de compensation un fonds spécial du Trésor, auquel reviennent les taxes et redevances de compensation.",
  "source": "Loi n° 70-66 du 31 décembre 1970, art. 48",
  "terme": "Fonds spéciaux du Trésor"
 },
 "garantie-etat": {
  "autre": "ضمان الدولة",
  "definition": "Engagement par lequel l'État se substitue à une entreprise ou à un établissement public dans ses obligations envers un prêteur, si l'emprunteur fait défaut. La loi de finances en fixe chaque année le plafond (depuis l'année financière 1958-59 ; loi organique du budget n° 2019-15, article 45). On distingue les garanties accordées dans l'année et l'encours de la dette garantie.",
  "source": "Ministère des Finances, rapport sur la dette publique, 2024, p. 61",
  "terme": "Garantie de l'État"
 },
 "liquidation-amiable": {
  "autre": "التصفية الرضائية",
  "definition": "Liquidation d'une entreprise ou d'un établissement public, décidée après avis de la commission d'assainissement et de restructuration des entreprises à participations publiques, sous un régime propre ajouté en 1999 à la loi n° 89-9 : les dettes nées de la liquidation passent avant les créances antérieures, et les poursuites sont suspendues trois ans au plus.",
  "source": "Loi n° 99-38 du 3 mai 1999, art. 1er (art. 34 à 41 de la loi n° 89-9)",
  "terme": "Liquidation à l'amiable"
 },
 "mtk": {
  "acronyme": "MTK",
  "autre": "مصنع التبغ بالقيروان",
  "definition": "Établissement public à caractère industriel et commercial créé en 1981, qui exploite au profit de l'État, au même titre que la Régie nationale des tabacs et des allumettes, le monopole fiscal des tabacs, des allumettes et des cartes à jouer.",
  "source": "Loi n° 81-14 du 2 mars 1981, art. 1er et 2",
  "terme": "Manufacture des tabacs de Kairouan"
 },
 "oaca": {
  "acronyme": "OACA",
  "autre": "ديوان الطيران المدني والمطارات",
  "definition": "Établissement public à caractère industriel et commercial, créé en 1970 sous le nom d'Office des ports aériens de Tunisie et renommé en 1998. Il exploite les aéroports, assure le contrôle de la navigation aérienne et perçoit à son profit les redevances de ses prestations.",
  "source": "Loi n° 98-110 du 28 décembre 1998, art. 1er à 4",
  "terme": "Office de l'aviation civile et des aéroports"
 },
 "office-cereales": {
  "autre": "ديوان الحبوب",
  "definition": "Établissement public créé en 1962, qui a le monopole des importations et des exportations de céréales et achète les céréales à la production. Il reçoit du budget la subvention d'achat des céréales importées et locales.",
  "source": "Décret-loi n° 70-7 du 26 septembre 1970, art. 1er et 2",
  "terme": "Office des céréales"
 },
 "office-commerce": {
  "acronyme": "OCT",
  "autre": "الديوان التونسي للتجارة",
  "definition": "Établissement public à caractère industriel et commercial créé en 1962 pour développer les échanges avec l'étranger, en particulier les exportations. Il importe les produits de base dont un arrêté de 1989 fixe la liste, parmi lesquels le sucre, le café et le thé.",
  "source": "Décret-loi n° 62-6 du 3 avril 1962, art. 1er et 2",
  "terme": "Office du commerce de la Tunisie"
 },
 "ommp": {
  "acronyme": "OMMP",
  "autre": "ديوان البحرية التجارية والموانئ",
  "definition": "Établissement public à caractère industriel et commercial créé en 1965 sous le nom d'Office des ports nationaux et renommé en 1998. Il exerce les attributions de l'autorité maritime et de l'autorité portuaire, assure la police portuaire et exploite les ports maritimes de commerce.",
  "source": "Loi n° 98-109 du 28 décembre 1998, art. 1er",
  "terme": "Office de la marine marchande et des ports"
 },
 "onas": {
  "acronyme": "ONAS",
  "autre": "الديوان الوطني للتطهير",
  "definition": "Établissement public créé en 1974, chargé de la collecte et du traitement des eaux usées des villes. Il perçoit les redevances d'assainissement et reçoit une subvention d'exploitation du budget.",
  "source": "Loi n° 93-41 du 19 avril 1993, art. 1er et 2",
  "terme": "Office national de l'assainissement"
 },
 "onh": {
  "acronyme": "ONH",
  "autre": "الديوان الوطني للزيت",
  "definition": "Établissement public créé en 1962, qui achète, importe et vend l'huile végétale subventionnée et intervient sur le marché de l'huile d'olive. Il a eu de 1970 à 1994 le monopole de l'achat de l'huile d'olive à la production, de son exportation et de l'importation des huiles végétales comestibles.",
  "source": "Décret-loi n° 70-13 du 16 octobre 1970, art. 1er et 2",
  "terme": "Office national de l'huile"
 },
 "onp": {
  "autre": "الديوان الوطني للبريد",
  "definition": "Établissement public créé en 1998 sous le nom commercial « La Poste tunisienne ». Il exerce l'activité postale et fournit les services financiers de la Caisse d'épargne nationale tunisienne et des comptes courants postaux.",
  "source": "Décret n° 98-1305 du 15 juin 1998, art. 1er à 3",
  "terme": "Office national des postes"
 },
 "otd": {
  "acronyme": "OTD",
  "autre": "ديوان الأراضي الدولية",
  "definition": "Établissement public créé en 1961, réputé commerçant, qui gère et met en valeur les terres agricoles du domaine de l'État que celui-ci lui affecte, au moyen de complexes agricoles et d'unités industrielles et alimentaires. En 2004, l'État abandonne 135,4 MD de ses créances sur l'Office.",
  "source": "Décret-loi n° 61-15 du 30 septembre 1961, art. 1er à 4",
  "terme": "Office des terres domaniales"
 },
 "participation-publique": {
  "autre": "مساهمة عمومية",
  "definition": "Participation au capital d'une société détenue par l'État, une collectivité locale, un établissement public ou une société dont le capital est entièrement détenu par l'État (loi n° 89-9, article 8). Une société est une entreprise publique quand ces participations dépassent, seules ou ensemble, 50 % de son capital.",
  "source": "Loi n° 89-9 du 1er février 1989, art. 8",
  "terme": "Participation publique"
 },
 "pharmacie-centrale": {
  "acronyme": "PCT",
  "autre": "الصيدلية المركزية للبلاد التونسية",
  "definition": "Établissement public à caractère industriel et commercial créé en 1961, sous la tutelle du ministère de la santé. Il a le monopole de l'importation des médicaments et des produits qu'un arrêté conjoint énumère, et ravitaille les formations sanitaires publiques, les répartiteurs et les officines.",
  "source": "Loi n° 90-105 du 26 novembre 1990, art. 1er et 2",
  "terme": "Pharmacie centrale de Tunisie"
 },
 "prets-retrocedes": {
  "autre": "القروض المعاد إقراضها",
  "definition": "Prêts extérieurs que l'État reprête à une entreprise ou à un établissement public, qui les lui rembourse. Les rapports de la Cour des comptes sur la clôture du budget en donnent les remboursements, et les classent depuis la gestion 2020 parmi les ressources d'emprunt.",
  "source": "Rapport sur la clôture du budget de l'État pour 2024, p. 50 et 52",
  "terme": "Prêts rétrocédés"
 },
 "prets-tresor": {
  "autre": "قروض الخزينة",
  "definition": "Prêts que l'État accorde aux établissements et entreprises publics. Comme pour la garantie de l'État, la loi de finances en fixe chaque année le montant maximal (loi organique du budget n° 2019-15, article 45).",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 45",
  "terme": "Prêts du Trésor"
 },
 "privatisation": {
  "autre": "التخصيص",
  "definition": "Nom que la Direction générale de la privatisation donne à ses opérations sur les entreprises à participations publiques : privatisation totale ou partielle, ouverture du capital en bourse, concession, liquidation. Le budget de l'État inscrit des « recettes de privatisation » sur une ligne propre.",
  "source": "Direction générale de la privatisation, bilan global",
  "terme": "Privatisation"
 },
 "regie-alcools": {
  "autre": "وكالة الكحول",
  "definition": "Établissement public à caractère industriel et commercial créé par la loi de finances pour 1975, qui exploite au profit de l'État le monopole des alcools. Il est placé sous la tutelle du ministère des Finances.",
  "source": "Loi n° 74-101 du 25 décembre 1974, art. 43 et 44",
  "terme": "Régie des alcools"
 },
 "rnta": {
  "acronyme": "RNTA",
  "autre": "الوكالة الوطنية للتبغ والوقيد",
  "definition": "Établissement public créé en 1964, qui exploite au profit de l'État le monopole fiscal des tabacs, des allumettes et des cartes à jouer. Il est placé sous la tutelle du ministère des Finances.",
  "source": "Loi n° 64-57 du 28 décembre 1964, art. 1er et 2",
  "terme": "Régie nationale des tabacs et des allumettes"
 },
 "sonede": {
  "acronyme": "SONEDE",
  "autre": "الشركة الوطنية لاستغلال وتوزيع المياه",
  "definition": "Établissement public créé en 1968, qui a le monopole de la fourniture d'eau potable sur le territoire tunisien. Elle facture aussi, pour le compte de l'Office national de l'assainissement, les redevances d'assainissement de ses abonnés.",
  "source": "Loi n° 68-22 du 2 juillet 1968, art. 1er et 2",
  "terme": "Société nationale d'exploitation et de distribution des eaux"
 },
 "srt": {
  "autre": "الشركة الجهوية للنقل",
  "definition": "Entreprise publique de transport d'un gouvernorat ou d'une région, sous la tutelle du ministère du Transport. L'État a abandonné ses créances sur ces sociétés par des lois de 1989, 1999 et 2005.",
  "source": "Loi n° 89-74 du 2 septembre 1989, article unique",
  "terme": "société régionale de transport"
 },
 "stb": {
  "acronyme": "STB",
  "autre": "الشركة التونسية للبنك",
  "definition": "Banque publique au capital de laquelle l'État souscrit depuis 1957. En 2012, l'État a mis en jeu sa garantie pour des emprunts extérieurs de la banque et inscrit le montant dans ses capitaux propres comme dotation non remboursable ; de 2013 à 2015, il a souscrit à l'augmentation de son capital.",
  "source": "Loi n° 57-15 du 17 août 1957, art. 1er",
  "terme": "Société tunisienne de banque"
 },
 "steg": {
  "acronyme": "STEG",
  "autre": "الشركة التونسية للكهرباء والغاز",
  "definition": "Entreprise publique qui achète du gaz — importé d'Algérie, ou prélevé au titre de la redevance due par le gazoduc qui traverse le territoire — pour produire l'électricité et distribuer le gaz. Elle est l'un des bénéficiaires de la ligne budgétaire « carburants ».",
  "source": "Rapport sur la compensation des carburants (2014), p. 6-9",
  "terme": "Société tunisienne de l'électricité et du gaz"
 },
 "stir": {
  "acronyme": "STIR",
  "autre": "الشركة التونسية لصناعات التكرير",
  "definition": "Entreprise publique qui achète du pétrole brut, le raffine et importe des produits finis. Elle est l'un des bénéficiaires de la ligne budgétaire « carburants ».",
  "source": "Rapport sur la compensation des carburants (2014), p. 6-9",
  "terme": "Société tunisienne des industries de raffinage"
 },
 "transtu": {
  "acronyme": "Transtu",
  "autre": "شركة النقل بتونس",
  "definition": "Établissement public créé en 2003 par la fusion de la Société nationale des transports et de la Société du métro léger de Tunis. Il assure le transport public de personnes à Tunis et dans ses banlieues et reçoit de l'État des compensations pour les tarifs préférentiels et le transport gratuit de certaines catégories de voyageurs.",
  "source": "Loi n° 2003-33 du 28 avril 2003, art. 1er, 2 et 5",
  "terme": "Société des transports de Tunis"
 },
 "ttn": {
  "acronyme": "TTN",
  "autre": "شركة شبكة تونس للتجارة",
  "definition": "Société anonyme sous la tutelle du ministère des Finances, au capital de 2 MD, détenu à 85,25 % par des actionnaires publics autres que l'État et sans participation directe de celui-ci. Son organigramme et ses emplois fonctionnels sont fixés par décret depuis 2006.",
  "source": "Rapport sur les entreprises publiques (annexe 9 au projet de loi de finances pour 2021), p. 13-14",
  "terme": "Tunisie Trade Net"
 },
 "tunisair": {
  "autre": "شركة الخطوط التونسية",
  "definition": "Société tunisienne de l'air, compagnie aérienne nationale. L'État a souscrit à ses augmentations de capital et garantit des emprunts qu'elle contracte auprès de banques étrangères pour acheter des avions.",
  "source": "Loi n° 74-70 du 3 août 1974, article unique",
  "terme": "Tunisair"
 },
 "tunisie-autoroutes": {
  "autre": "شركة تونس الطرقات السيارة",
  "definition": "Société anonyme créée en 1992, dont l'État détient la quasi-totalité du capital. Elle exploite par le péage les autoroutes que l'État lui concède, les entretient et en construit de nouvelles sections.",
  "source": "Rapport sur les entreprises publiques (annexe 9 au projet de loi de finances pour 2020), p. 121",
  "terme": "Tunisie Autoroutes"
 },
 "tunisie-telecom": {
  "autre": "اتصالات تونس",
  "definition": "Nom commercial de la Société nationale des télécommunications, société anonyme issue en 2004 de l'Office national des télécommunications, créé en 1995 ; opérateur public des réseaux de télécommunications.",
  "source": "Loi n° 2004-30 du 5 avril 2004, art. 1er",
  "terme": "Tunisie Télécom"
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
