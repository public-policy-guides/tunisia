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
 "afh": {
  "acronyme": "AFH",
  "autre": "الوكالة العقارية للسكنى",
  "definition": "Établissement public créé en 1973, à caractère non administratif depuis 2021, qui acquiert, aménage et cède des terrains destinés à l'habitat et exerce la promotion immobilière, sous la tutelle du ministère chargé de l'habitat. Elle compte parmi les réalisateurs du programme spécifique pour le logement social créé en 2012 ; depuis le 1er janvier 2026, le fonds de promotion du logement pour les salariés contribue au financement des logements et des lots sociaux qu'elle réalise.",
  "source": "Décret gouvernemental n° 2021-327 du 5 mai 2021, art. 1er et 2",
  "terme": "Agence foncière d'habitation"
 },
 "aide-a-la-personne": {
  "autre": "الدعم الموجّه إلى الأسر",
  "definition": "Aide publique au logement versée au ménage, selon ses ressources, pour alléger son loyer ou ses charges de logement, et qui le suit quel que soit le logement occupé. Elle s'oppose à l'aide à la pierre. Fack (2005) estime qu'en France, de 1973 à 2002, 50 à 80 % des aides à la personne perçues par les locataires à bas revenus sont absorbés par la hausse de leurs loyers.",
  "source": "Fack, L'incidence des aides au logement en France (2005), p. 17",
  "terme": "Aide à la personne"
 },
 "aide-a-la-pierre": {
  "autre": "الدعم الموجّه إلى البناء",
  "definition": "Aide publique attachée au logement plutôt qu'au ménage : subvention, prêt à taux réduit ou financement accordé pour construire, acheter ou réhabiliter des logements, ou logement produit par un organisme public. Elle s'oppose à l'aide à la personne.",
  "source": "Fack, L'incidence des aides au logement en France (2005)",
  "terme": "Aide à la pierre"
 },
 "allergie-gluten": {
  "autre": "حساسية دابوق القمح",
  "definition": "Maladie dont les textes de 2025 et 2026 font la condition d'une allocation mensuelle de l'Amen social pour les dépenses alimentaires. Elle est établie par un certificat d'un médecin de la santé publique, qui atteste la nécessité d'un régime sans gluten au long cours ; depuis le 15 juillet 2026, une commission médicale en examine la preuve.",
  "source": "Loi n° 2024-48 du 9 décembre 2024, art. 26",
  "terme": "Allergie au gluten"
 },
 "allocation-familiale": {
  "autre": "المنحة العائلية",
  "definition": "Prestation trimestrielle servie par rang d'enfant, calculée en pourcentage d'une rémunération trimestrielle bornée. Le taux unique de 15 % de 1960 devient un barème dégressif par rang en 1976, et le nombre de rangs servis passe de quatre à trois en 1989.",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 61",
  "terme": "Allocation familiale"
 },
 "allocation-familiale-non-contributive": {
  "autre": "المنحة العائلية غير القائمة على الاشتراكات",
  "definition": "Allocation mensuelle servie au titre des enfants de moins de six ans des catégories pauvres et à revenu limité, créée en 2022. Elle est servie sans plafonnement du nombre d'enfants. Parmi les catégories à revenu limité, elle exclut les personnes affiliées à un régime de sécurité sociale.",
  "source": "Arrêté conjoint du ministre des affaires sociales et de la ministre des finances du 1er avril 2022, art. 2-3",
  "terme": "Allocation familiale non contributive"
 },
 "amen-social": {
  "autre": "برنامج الأمان الاجتماعي",
  "definition": "Programme institué par la loi organique n° 2019-10, qui refonde l'assistance autour d'un ciblage par score, d'un transfert monétaire permanent et d'un accès aux soins.",
  "source": "Loi organique n° 2019-10 du 30 janvier 2019, art. 1",
  "terme": "Amen social"
 },
 "amg1": {
  "acronyme": "AMG1",
  "autre": "بطاقة العلاج المجاني",
  "definition": "Titre ouvrant la gratuité des soins dans les structures publiques, attribué à tout Tunisien indigent, à son conjoint et à ses enfants légalement à charge, dans la limite d'un nombre global de cartes et de quotas régionaux fixés par arrêté conjoint.",
  "source": "Décret n° 98-1812 du 21 septembre 1998, art. 2",
  "terme": "Carte de soins gratuits"
 },
 "amg2": {
  "acronyme": "AMG2",
  "autre": "بطاقة العلاج بالتعريفة المنخفضة",
  "definition": "Titre ouvrant l'accès aux soins publics à tarif réduit, moyennant un droit annuel d'affiliation, sous une condition de ressources exprimée en multiples du salaire minimum et modulée par la taille de la famille.",
  "source": "Décret n° 98-409 du 18 février 1998, art. 2 et 10",
  "terme": "Carte de soins à tarifs réduits"
 },
 "appui-financier-occasionnel": {
  "autre": "الدعم المادي الظرفي",
  "definition": "Aides ponctuelles servies aux bénéficiaires de l'Amen social à des occasions déterminées — mois de Ramadan, fêtes religieuses, rentrée scolaire et universitaire — par opposition au transfert monétaire permanent.",
  "source": "Arrêté conjoint du ministre des affaires sociales et de la ministre des finances du 8 décembre 2022",
  "terme": "Appui financier occasionnel"
 },
 "assure-social": {
  "autre": "المضمون الاجتماعي",
  "definition": "Personne affiliée à l'un des régimes de sécurité sociale à raison de son activité, et qui ouvre de ce fait des droits pour elle-même et pour ses ayants droit.",
  "source": "Loi n° 2004-71 du 2 août 2004, art. 4",
  "terme": "Assuré social"
 },
 "ayant-droit": {
  "autre": "ذو الحقّ",
  "definition": "Personne qui tient son droit à prestations de son lien avec un assuré social, et non d'une affiliation propre : conjoint, enfants à charge, et selon les cas ascendants.",
  "source": "Loi n° 2004-71 du 2 août 2004, art. 4",
  "terme": "Ayant droit"
 },
 "capital-deces": {
  "autre": "رأس مال الوفاة",
  "definition": "Équivalent du secteur public de l'indemnité de décès, servi par la Caisse nationale de retraite et de prévoyance sociale. Il s'exprime en pourcentage de la rémunération annuelle de référence, décroissant avec l'âge du retraité au décès.",
  "source": "Décret n° 93-308 du 1er février 1993",
  "terme": "Capital-décès"
 },
 "carence": {
  "autre": "فترة الانتظار",
  "definition": "Nombre de jours d'arrêt non indemnisés à l'ouverture du droit. Il est de vingt jours en maladie ordinaire et de trois jours pour les affections de longue durée sous la loi n° 60-30 ; de trois jours en accident du travail, sauf hospitalisation ou gravité prouvée.",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 72",
  "terme": "Délai de carence"
 },
 "carnet-de-soins-familial": {
  "autre": "دفتر عائلي للمعالجة",
  "definition": "Carnet délivré par l'organisme de sécurité sociale à l'affilié, qui ouvre à lui et à sa famille les consultations externes et l'hospitalisation gratuites dans les formations du ministère de la Santé publique : aux assurés de la CNSS depuis la convention de 1961, aux étudiants depuis 1965 (carnet « étudiant »), et aux agents publics qui ont choisi en 1973 le régime des prestations en nature. À ces derniers, la Caisse de prévoyance sociale le délivre après trois mois de fonctions au moins (décret n° 73-91, art. 3).",
  "source": "Décret n° 73-91 du 12 mars 1973, art. 3",
  "terme": "Carnet de soins familial"
 },
 "carte-de-soins": {
  "autre": "بطاقة العلاج",
  "definition": "Titre délivré au chef de famille, de 1958 à 1981, qui ouvre aux malades indigents et aux personnes à sa charge les soins des établissements publics, gratuitement ou contre une contribution. Carte annuelle accordée selon le revenu en 1958 (loi n° 58-67, art. 3), elle donne aussi accès à l'hospitalisation gratuite en 1960 ; en 1969, elle devient une carte familiale valable deux ans, réservée aux Tunisiens non imposables à la contribution personnelle d'État (loi n° 69-2, art. 27). La loi n° 81-12 la remplace par le livret de soins. Les cartes de soins gratuits et à tarifs réduits de 1998 sont des titres distincts.",
  "source": "Loi n° 58-67 du 26 juin 1958, art. 3",
  "terme": "Carte de soins"
 },
 "categories-pauvres": {
  "autre": "الفئات الفقيرة",
  "definition": "Catégorie légale de bénéficiaires de l'Amen social, définie par la loi organique n° 2019-10 à partir d'un revenu inférieur au seuil de pauvreté ou d'une situation de privation multidimensionnelle. Elle ouvre le transfert monétaire permanent.",
  "source": "Loi organique n° 2019-10 du 30 janvier 2019, art. 2",
  "terme": "Catégories pauvres"
 },
 "categories-revenu-limite": {
  "autre": "الفئات محدودة الدخل",
  "definition": "Seconde catégorie légale de l'Amen social, au-dessus des catégories pauvres. Elle n'ouvre pas le transfert monétaire permanent mais donne accès aux soins à tarif réduit et, depuis 2022, à l'allocation familiale non contributive.",
  "source": "Loi organique n° 2019-10 du 30 janvier 2019, art. 2",
  "terme": "Catégories à revenu limité"
 },
 "cavis": {
  "acronyme": "CAVIS",
  "autre": "صندوق تأمين الشيخوخة والعجز والباقين بقيد الحياة بعد وفاة المنتفع بجراية",
  "definition": "Caisse autonome créée dans le cadre de la Caisse nationale de sécurité sociale par le décret n° 76-981 du 19 novembre 1976 pour gérer le régime unique issu de la fusion du régime légal de pensions de vieillesse, d'invalidité et de survie des salariés non agricoles, institué par le décret n° 74-499, avec les régimes conventionnels du même ordre (art. 1). Seule chargée du régime légal, elle peut aussi gérer des régimes conventionnels à titre principal ou complémentaire (art. 2) ; la CNSS assure pour son compte le recouvrement, le contrôle et le service des prestations (art. 24). Le décret n° 89-107 lui délègue la gestion des pensions du régime des travailleurs tunisiens à l'étranger. Le décret n° 94-1477 abroge le décret n° 76-981 et transfère à la CNSS les régimes légaux et conventionnels qu'elle gérait (art. 1-2).",
  "source": "Décret n° 76-981 du 19 novembre 1976, art. 1-2",
  "terme": "Caisse d'assurance vieillesse, invalidité et survivants"
 },
 "ciblage": {
  "autre": "الاستهداف",
  "definition": "Opération consistant à sélectionner les bénéficiaires d'une prestation d'assistance parmi les demandeurs, par condition de ressources, par score ou par contingentement. En Tunisie, les trois techniques coexistent.",
  "source": "Loi organique n° 2019-10 du 30 janvier 2019, art. 9",
  "terme": "Ciblage"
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
 "condition-de-ressources": {
  "autre": "شرط الموارد",
  "definition": "Plafond de revenu, exprimé en multiples du salaire minimum et modulé par la taille du ménage, dont le franchissement ferme le droit à une prestation d'assistance. C'est le pendant, côté non contributif, du stage de cotisation.",
  "source": "Décret gouvernemental n° 2020-317 du 19 mai 2020, art. 5",
  "terme": "Condition de ressources"
 },
 "contribution-fnah": {
  "autre": "المساهمة لفائدة الصندوق الوطني لتحسين السكن",
  "definition": "Contribution due par les redevables de la taxe sur les immeubles bâtis pour les immeubles d'habitation, égale à 4 % de l'assiette de cette taxe et recouvrée selon ses règles, au profit du Fonds national d'amélioration de l'habitat, fonds spécial du Trésor.",
  "source": "Loi n° 2004-90 du 31 décembre 2004, art. 13",
  "terme": "Contribution au profit du Fonds national d'amélioration de l'habitat"
 },
 "contribution-frais-creche": {
  "autre": "المساهمة في مصاريف رياض الأطفال",
  "definition": "Contribution mensuelle versée directement à la crèche au titre des enfants de deux à trente-six mois des assurées sociales dont le revenu ne dépasse pas un plafond exprimé en multiples du salaire minimum. La loi vise « les assurées sociales » et le décret « la mère bénéficiaire ».",
  "source": "Loi n° 94-88 du 26 juillet 1994, art. 2-4",
  "terme": "Contribution aux frais de crèche"
 },
 "contribution-frais-soins": {
  "autre": "المساهمة في تغطية مصاريف العلاج والإقامة",
  "definition": "Somme due, depuis la loi de finances pour 1983, par les patients des établissements hospitaliers et sanitaires publics pour les consultations externes et l'hospitalisation, sauf par les malades qui paient eux-mêmes leurs soins et par les bénéficiaires des actions de prévention. La loi de finances en fixe le montant selon le type d'établissement ; celle de 1986 le module selon l'établissement et le service.",
  "source": "Loi n° 82-91 du 31 décembre 1982, art. 105",
  "terme": "Contribution aux frais de soins et d'hospitalisation"
 },
 "contribution-personnelle-etat": {
  "acronyme": "CPE",
  "autre": "الضريبة الشخصية للدولة",
  "definition": "Impôt progressif sur le revenu global des personnes physiques, qui surmontait les impôts distincts frappant chaque catégorie de revenu, dits cédulaires. Elle procédait du décret du 31 mars 1932 ; son dernier barème, fixé par l'article 8 de la loi de finances pour 1986, a été détaillé en table de cotes d'impôt par le décret n° 86-1188 du 12 novembre 1986. L'article 2 de la loi n° 89-114 du 30 décembre 1989 la supprime, avec les impôts cédulaires, pour les revenus réalisés à compter du 1er janvier 1990, que frappe désormais l'impôt sur le revenu des personnes physiques.",
  "source": "Loi n° 89-114 du 30 décembre 1989, art. 2",
  "terme": "Contribution personnelle d'État"
 },
 "elasticite-offre-logement": {
  "autre": "مرونة عرض المساكن",
  "definition": "Variation en pourcentage de la quantité de logements offerts quand leur prix augmente de 1 %. Selon Glaeser et Gyourko (2018), l'offre est rigide là où le foncier est rare et les règles d'urbanisme strictes : le prix s'y écarte du coût de construction, et une aide à la demande se reporte dans les prix plutôt que d'accroître le parc.",
  "source": "Glaeser et Gyourko, The economic implications of housing supply (2018), p. 13",
  "terme": "Élasticité de l'offre de logement"
 },
 "element-de-subvention": {
  "autre": "عنصر المنحة في القرض الميسّر",
  "definition": "Part d'un prêt à taux réduit qui équivaut à un don : différence entre le montant prêté et la valeur actualisée, au taux du marché, des remboursements dus au taux bonifié. ONU-Habitat (2011) juge celui des prêts au logement tunisiens « difficult to calculate ».",
  "source": "UN-Habitat, Tunisia housing profile (2011), p. 63",
  "terme": "Élément de subvention d'un prêt bonifié"
 },
 "enfant-a-charge": {
  "autre": "الطفل المتكفَّل به",
  "definition": "Notion qui commande l'ouverture des prestations familiales. Les bornes d'âge de l'article 54 de la loi n° 60-30 ont été relevées par la loi n° 96-65 : seize ans sans condition, vingt et un ans en cas de scolarité, sans limite en cas d'infirmité ou de maladie incurable.",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 54",
  "terme": "Enfant à charge"
 },
 "epargne-logement": {
  "autre": "الادخار السكني",
  "definition": "Régime institué par la loi n° 73-24 du 7 mai 1973, qui exige de l'acquéreur d'un logement une épargne préalable. Le décret n° 77-964 du 24 novembre 1977 le modifie et prévoit des prêts « pour parfaire l'épargne exigée » ; le décret n° 77-965 du même jour ouvre aux salariés gagnant de 1,5 à 3 SMIG un prêt du fonds de promotion du logement pour les salariés qui complète cette épargne.",
  "source": "Décret n° 77-964 du 24 novembre 1977, art. 1er et 3",
  "terme": "Épargne-logement"
 },
 "eviction-logement": {
  "autre": "مزاحمة البناء الخاص",
  "definition": "Remplacement, par un logement aidé ou produit par la puissance publique, d'un logement que le marché aurait produit ; seule la part des logements aidés qui ne remplace pas une production privée accroît le parc. Sinai et Waldfogel (2005) estiment qu'aux États-Unis trois logements aidés en remplacent en moyenne deux, et que l'éviction est plus faible là où la demande non satisfaite est forte.",
  "source": "Sinai et Waldfogel, Do low-income housing subsidies increase the occupied housing stock? (2005)",
  "terme": "Éviction de la construction privée"
 },
 "filiere-privee": {
  "autre": "المنظومة العلاجية الخاصة",
  "definition": "Modalité de prise en charge des soins du régime de base d'assurance maladie, fondée sur la coordination des étapes des soins par un médecin conventionné que l'assuré choisit, le « médecin de famille » (décret n° 2007-1367, art. 2). L'assuré consulte d'abord ce médecin, qui l'oriente au besoin (art. 11) ; la CNAM paie directement les prestataires conventionnés, sauf en médecine dentaire (art. 12).",
  "source": "Décret n° 2007-1367 du 11 juin 2007, art. 2",
  "terme": "Filière privée"
 },
 "filiere-publique": {
  "autre": "المنظومة العلاجية العمومية",
  "definition": "Modalité de prise en charge des soins du régime de base d'assurance maladie, fondée sur la coordination des étapes des soins délivrés dans les structures sanitaires publiques du ministère de la Santé, les polycliniques de la sécurité sociale et les autres structures publiques conventionnées avec la CNAM (décret n° 2007-1367, art. 2). L'assuré qui ne choisit pas de modalité y est inscrit d'office avec ses ayants droit (art. 5) ; il y paie un ticket modérateur plafonné chaque année.",
  "source": "Décret n° 2007-1367 du 11 juin 2007, art. 2",
  "terme": "Filière publique"
 },
 "fnah": {
  "acronyme": "FNAH",
  "autre": "الصندوق الوطني لتحسين السكن",
  "definition": "Fonds qui finance, par des prêts et des subventions, l'éradication des logements rudimentaires dans le cadre d'un programme national, l'entretien et la réhabilitation des logements par les propriétaires privés et, depuis 2012, par les occupants privés, des opérations des collectivités locales, la réhabilitation et la rénovation urbaine confiées à des organismes, et la réparation des logements après une catastrophe ; ces emplois sont fixés par la loi n° 2004-77 du 2 août 2004. Sa gestion est confiée par convention à une banque. Fonds spécial du Trésor, il est alimenté depuis 2005 par une contribution adossée à la taxe sur les immeubles bâtis.",
  "source": "Loi n° 2004-77 du 2 août 2004, art. 1er-4",
  "terme": "Fonds national d'amélioration de l'habitat"
 },
 "fonds-foprolos": {
  "autre": "صندوق النهوض بالمسكن لفائدة الأجراء",
  "definition": "Fonds créé par la loi n° 77-54 du 3 août 1977, distinct de la contribution des employeurs qui l'alimente ; la loi de finances complémentaire du même jour en fait un fonds spécial du Trésor. Il est destiné à venir en aide aux salariés qui veulent accéder à la propriété d'un logement, par des prêts et, depuis 2016, des dons. Depuis le 1er janvier 2026, il contribue aussi au financement de la construction de logements et de l'aménagement de lots sociaux par la SNIT et ses filiales, la SPROLS et l'AFH. Ses ressources sont la contribution, l'amortissement et les intérêts de ses prêts.",
  "source": "Loi n° 77-54 du 3 août 1977, art. 5-6",
  "terme": "Fonds de promotion du logement pour les salariés"
 },
 "fonds-solidarite-nationale": {
  "autre": "صندوق التضامن الوطني",
  "definition": "Fonds spécial du Trésor ouvert dans les écritures du trésorier général de Tunisie par l'article 29 de la loi de finances pour 1993, dans sa rédaction du décret-loi n° 2011-55, pour financer les interventions décidées par le ministre chargé des affaires sociales au profit des catégories à faible revenu et des agglomérations privées d'infrastructure de base. Le ministre en est l'ordonnateur. La loi de finances pour 2013 (art. 12) le supprime et transfère le solde de ses ressources au compte du fonds national de la solidarité sociale.",
  "source": "Décret-loi n° 2011-55 du 9 juin 2011, art. 1er (art. 29 nouveau de la loi n° 92-122)",
  "terme": "Fonds de solidarité nationale"
 },
 "fonds-special-tresor": {
  "autre": "الحسابات الخاصة في الخزينة",
  "definition": "Compte du Trésor auquel la loi de finances affecte des recettes et dont elle arrête chaque année les prévisions dans un tableau annexé. La loi de finances pour 1971 (art. 48) fait de la Caisse générale de compensation un fonds spécial du Trésor, auquel reviennent les taxes et redevances de compensation.",
  "source": "Loi n° 70-66 du 31 décembre 1970, art. 48",
  "terme": "Fonds spéciaux du Trésor"
 },
 "foprolos": {
  "acronyme": "FOPROLOS",
  "autre": "المساهمة الراجعة لصندوق النهوض بالمسكن لفائدة الأجراء",
  "definition": "Prélèvement dû par tout employeur, public ou privé, à l'exception des exploitants agricoles privés, institué en 1977 au taux de 2 % des salaires soumis à cotisation sociale, ramené en 1989 à 1 % des salaires et rétributions. Il alimente un fonds qui finance l'accès des salariés au logement.",
  "source": "Loi n° 77-54 du 3 août 1977, art. 1-2",
  "terme": "Contribution au fonds de promotion du logement pour les salariés"
 },
 "incidence-fiscale": {
  "autre": "توزيع العبء الجبائي",
  "definition": "Répartition de la charge réelle d'un impôt entre les agents — acheteurs et vendeurs, employeurs et salariés —, distincte de la désignation de la personne légalement redevable. Selon la Mirrlees Review (2011), supporte l'impôt celui dont il réduit le bien-être, qui n'est pas nécessairement celui qui le verse ; selon Alm, Annez et Modi (2004), la répartition d'un droit de mutation entre acheteur et vendeur dépend des élasticités de la demande et de l'offre.",
  "source": "Tax by Design: The Mirrlees Review, p. 27-28",
  "terme": "Incidence fiscale"
 },
 "indemnite-de-deces": {
  "autre": "منحة الوفاة",
  "definition": "Somme versée aux ayants droit au décès du travailleur ou d'un membre de sa famille, exprimée en multiples de l'indemnité journalière : cent vingt fois pour le travailleur lui-même, et selon un barème dégressif par âge pour les autres membres du foyer.",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 83-87",
  "terme": "Indemnité de décès"
 },
 "indemnite-journaliere": {
  "autre": "التعويض اليومي",
  "definition": "Revenu de remplacement versé par jour d'arrêt de travail, calculé en fraction du salaire journalier moyen. Sa fraction et son délai de carence varient selon la branche : maladie au titre de la loi n° 60-30, accident du travail au titre de la loi n° 94-28, qui la porte aux deux tiers de la rémunération quotidienne habituelle.",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 77",
  "terme": "Indemnité journalière"
 },
 "indemnite-perte-emploi": {
  "autre": "الحماية الاجتماعية للعمال الذين يفقدون شغلهم لأسباب اقتصادية أو فنية",
  "definition": "Mécanisme de la loi n° 96-101 qui garantit, en cas de cessation de paiement de l'entreprise, les indemnités de licenciement et les droits légaux des travailleurs ayant perdu leur emploi pour des raisons économiques ou technologiques. Il maintient temporairement les prestations familiales et le droit aux soins, sans créer de revenu de remplacement.",
  "source": "Loi n° 96-101 du 18 novembre 1996, art. 2-9",
  "terme": "Protection contre la perte d'emploi"
 },
 "livret-de-soins": {
  "autre": "دفتر العلاج",
  "definition": "Titre délivré par les services du ministère de la Santé publique, de 1981 à 1998, qui remplace la carte de soins et ouvre la gratuité, totale ou partielle, des consultations externes et des soins dans les établissements sanitaires de l'État. La loi n° 81-12 en crée trois catégories, selon le revenu de la famille et le nombre de personnes à sa charge ; la loi n° 87-29 n'en retient que deux à partir du 1er janvier 1988. Les décrets de 1998 le remplacent par les cartes de soins gratuits et à tarifs réduits.",
  "source": "Loi n° 81-12 du 2 mars 1981, art. unique (art. 27 nouveau de la loi n° 69-2)",
  "terme": "Livret de soins"
 },
 "location-vente": {
  "autre": "الكراء المملّك",
  "definition": "Mode de cession d'un logement par contrat de location-vente. Depuis le 14 février 2026, la SNIT et ses filiales et la SPROLS peuvent céder ainsi les logements sociaux financés par le fonds de promotion du logement pour les salariés ; depuis le 20 juin 2026, le prix plafond au mètre carré des logements de promoteur ne s'applique pas à ces cessions, et les loyers sont fixés selon le coût de chaque projet par convention entre l'opérateur et le ministère chargé de l'habitat.",
  "source": "Décret n° 2026-123 du 19 juin 2026, art. 9 bis",
  "terme": "Location-vente"
 },
 "logement-rudimentaire": {
  "autre": "المساكن البدائية",
  "definition": "Habitation insalubre occupée en permanence. Le décret n° 86-438 du 12 avril 1986 range parmi les logements rudimentaires « les gourbis, les kibs, les maamras, les baraques et les tentes » ; le décret n° 2012-1224 du 10 août 2012 retient les locaux habités en permanence dont les matériaux, la surface ou la solidité « ne répondent pas aux normes sanitaires et techniques minimales d'habitabilité ». Leur remplacement est l'objet du programme national de 1986, d'un emploi du Fonds national d'amélioration de l'habitat et du programme spécifique pour le logement social.",
  "source": "Décret n° 2012-1224 du 10 août 2012, art. 7",
  "terme": "Logement rudimentaire"
 },
 "logement-social": {
  "autre": "السكن الاجتماعي",
  "definition": "Logement destiné aux ménages à faible revenu et produit ou financé avec une aide publique. Dans le programme spécifique pour le logement social, le décret n° 2012-1224 du 10 août 2012 le définit comme un logement individuel extensible d'un prix de 45 000 D au plus, ou un logement collectif de 65 000 D au plus. Depuis 2026, la SNIT, ses filiales et la SPROLS peuvent vendre en location-vente ou à tempérament les logements sociaux financés par le fonds de promotion du logement pour les salariés.",
  "source": "Décret n° 2012-1224 du 10 août 2012, art. 20",
  "terme": "Logement social"
 },
 "majoration-salaire-unique": {
  "autre": "منحة الأجر الوحيد",
  "definition": "Majoration trimestrielle des prestations familiales, créée par la loi n° 80-36 avec effet au 1er mai 1980. Trois conditions cumulatives : des enfants à charge, un droit ouvert aux allocations familiales, et un conjoint n'exerçant aucune activité professionnelle — c'est cette dernière qui donne au dispositif son nom.",
  "source": "Loi n° 80-36 du 28 mai 1980, art. 65 bis",
  "terme": "Majoration pour salaire unique"
 },
 "pnafn": {
  "acronyme": "PNAFN",
  "autre": "البرنامج الوطني لمساعدة العائلات المعوزة",
  "definition": "Programme d'assistance dont la loi de finances rectificative de 1986 autorise le financement par les organismes de sécurité sociale. L'arrêté conjoint du 10 juillet 2024 constate que son allocation mensuelle est alors fixée à 180 dinars et autorise son relèvement dans la limite du transfert monétaire de l'Amen social.",
  "source": "Loi n° 86-83 du 1er septembre 1986, art. 13",
  "terme": "Programme national d'aide aux familles nécessiteuses"
 },
 "premier-logement": {
  "autre": "المسكن الأول",
  "definition": "Logement qu'un ménage sans logement acquiert pour son habitation principale, et nom du programme créé par la loi de finances pour 2017 au profit des catégories à revenu moyen. Dans la rédaction du décret n° 2017-161 du 31 janvier 2017, le logement est neuf, compte au moins deux chambres et un salon, est réalisé par un promoteur agréé et coûte 200 000 D au plus ; le programme prête aux familles dont le revenu est compris entre 4,5 et 10 SMIG une partie de l'autofinancement, à un taux bonifié. Depuis 2025, le programme couvre aussi la construction d'un premier logement. Depuis 2023, les prêts du fonds de promotion du logement pour les salariés financent eux aussi un premier logement.",
  "source": "Décret gouvernemental n° 2017-161 du 31 janvier 2017, art. 3, 5-6",
  "terme": "Premier logement"
 },
 "prestation-monetaire": {
  "autre": "المنفعة النقدية",
  "definition": "Prestation qui procure directement une somme d'argent au bénéficiaire, par un versement ponctuel ou périodique. Elle correspond souvent à ce que les textes juridiques appellent une indemnité ou une prestation en espèces, sans remplacer la dénomination propre de chaque indemnité, allocation ou transfert. La loi n° 60-30 vise ainsi les « indemnités en espèces », tandis que la loi organique n° 2019-10 nomme « transferts financiers directs » les transferts monétaires mensuels et les distingue du « soutien financier » occasionnel.",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 68",
  "terme": "Prestation monétaire"
 },
 "prestation-non-monetaire": {
  "autre": "المنفعة غير النقدية",
  "definition": "Prestation fournie sous forme de bien, de soin, de service ou d'accès à un service, et non par le versement d'une somme. Elle correspond à la catégorie traditionnellement appelée prestation en nature, sans que les deux expressions soient toujours interchangeables. La loi n° 60-30 oppose aux indemnités en espèces l'octroi des soins, et la loi organique n° 2019-10 distingue les transferts et soutiens financiers des prestations de soins.",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 68",
  "terme": "Prestation non monétaire"
 },
 "prestations-familiales": {
  "autre": "المنح العائلية",
  "definition": "Prestations servies au titre des enfants à charge. L'article 51 de la loi n° 60-30 comprend les allocations familiales, les allocations pour congés de naissance et les allocations pour congés de jeunes travailleurs. La majoration pour salaire unique et la contribution aux frais de crèche ont été ajoutées par des textes ultérieurs.",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 51",
  "terme": "Prestations familiales"
 },
 "programme-specifique-logement-social": {
  "autre": "البرنامج الخصوصي للسكن الاجتماعي",
  "definition": "Programme créé par la loi de finances complémentaire pour 2012 « au profit des catégories sociales à faible revenu », pour remplacer les logements rudimentaires et réaliser des projets d'habitation. Il est financé par le budget de l'État, le recouvrement des prêts et des dons, et réalisé par les conseils régionaux, les sociétés immobilières publiques, la SPROLS, l'Agence de réhabilitation et de rénovation urbaine, l'AFH et des promoteurs privés. Dans la rédaction du décret d'août 2012, il s'adresse aux familles sans logement dont le revenu ne dépasse pas 3 SMIG, en trois catégories, par une prise en charge de la moitié du coût de remplacement d'un logement rudimentaire ou une subvention à l'achat d'un logement social.",
  "source": "Loi n° 2012-1 du 16 mai 2012, art. 27-32",
  "terme": "Programme spécifique pour le logement social"
 },
 "promoteur-agree": {
  "autre": "الباعث العقاري المصادق عليه",
  "definition": "Promoteur immobilier titulaire de l'agrément de l'administration. Depuis 1977, le fonds de promotion du logement pour les salariés prête pour l'achat d'un logement neuf à un promoteur agréé ; depuis 2023, le terrain qu'il finance peut être acheté à un promoteur agréé « ou du privé ». Le logement du programme du premier logement est réalisé par un promoteur agréé.",
  "source": "Décret gouvernemental n° 2017-161 du 31 janvier 2017, art. 3",
  "terme": "Promoteur immobilier agréé"
 },
 "quota-regional": {
  "autre": "الحصّة الجهوية",
  "definition": "Contingentement prévu par les décrets relatifs aux cartes de soins gratuits et à tarifs réduits. Ces décrets disposent que le nombre global de cartes et sa répartition régionale sont fixés par arrêté conjoint.",
  "source": "Décret n° 98-1812 du 21 septembre 1998, art. 2",
  "terme": "Quota régional"
 },
 "regime-conventionnel-soins": {
  "autre": "النظام التعاقدي (التغطية الصحية)",
  "definition": "Couverture de la maladie ordinaire et de l'accouchement que l'employeur assure à ses salariés et à leurs ayants droit par un contrat d'assurance de groupe ou une mutuelle approuvée, et qui lui vaut, depuis le 1er octobre 1996, une réduction de deux points du taux global de cotisation à la CNSS. La caisse ne prend plus alors en charge que les interventions chirurgicales de plus de 50 points et les maladies de longue durée. L'employeur finance le régime pour moitié au moins, et la participation du salarié est limitée à 20 % des frais calculés sur les tarifs officiels.",
  "source": "Décret n° 97-1645 du 25 août 1997, art. 1-3",
  "terme": "Régime conventionnel d'entreprise"
 },
 "regime-de-prevoyance": {
  "autre": "نظام الحيطة",
  "definition": "Régime obligatoire institué par un décret du 12 avril 1951 en faveur des personnels de l'État et des collectivités publiques, qui couvre les interventions chirurgicales, la longue maladie et le décès. Géré d'abord par la Société de prévoyance des fonctionnaires et employés tunisiens, il est confié en 1959 à la Caisse de prévoyance sociale (loi n° 59-45, art. 1).",
  "source": "Loi n° 59-45 du 15 avril 1959, art. 1",
  "terme": "Régime de prévoyance"
 },
 "regime-prestations-en-nature": {
  "autre": "نظام التعويضات العينية",
  "definition": "Régime que peuvent choisir, depuis la loi n° 72-2, les affiliés à la prévoyance des agents publics : consultations et hospitalisation gratuites dans les formations sanitaires et hospitalières du ministère de la Santé publique, sur présentation d'un carnet de soins familial, à partir du 1er avril 1973. L'autre branche de l'option est le maintien du régime de prévoyance de 1951, qui reste la règle à défaut de choix. En contrepartie, la caisse verse au ministère un forfait annuel fixé par convention.",
  "source": "Loi n° 72-2 du 15 février 1972, art. 3",
  "terme": "Régime des prestations en nature"
 },
 "rente-accident-travail": {
  "autre": "إيراد حادث الشغل",
  "definition": "Revenu périodique servi au titre d'une incapacité permanente, converti en capital en dessous de quinze pour cent d'incapacité et majoré en cas de recours à une tierce personne. Une rente de survivants est servie au conjoint et aux orphelins.",
  "source": "Loi n° 94-28 du 21 février 1994, art. 39 et s.",
  "terme": "Rente d'accident du travail"
 },
 "salaire-journalier-moyen": {
  "autre": "الأجر اليومي المتوسّط",
  "definition": "Assiette de référence des indemnités journalières, reconstituée à partir des rémunérations d'une période antérieure à l'arrêt. Sa définition a été réécrite par l'article 88 nouveau de la loi n° 98-91.",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 88-90",
  "terme": "Salaire journalier moyen"
 },
 "score-eligibilite": {
  "autre": "أنموذج التنقيط",
  "definition": "Note calculée à partir de variables observables du ménage — le proxy means test — servant à départager les demandeurs de l'Amen social. L'arrêté du 19 mai 2020 en énumère les dimensions sans fixer les pondérations.",
  "source": "Arrêté du ministre des affaires sociales du 19 mai 2020, art. 2",
  "terme": "Score d'éligibilité"
 },
 "smig": {
  "acronyme": "SMIG",
  "autre": "الأجر الأدنى المضمون لمختلف المهن",
  "definition": "Rémunération horaire ou mensuelle minimale légale applicable aux salariés des secteurs non agricoles régis par le code du travail. L'État le fixe par décret depuis le 1er janvier 1974. Il est fixé à l'heure et au mois, pour deux régimes de durée du travail : 48 heures et 40 heures par semaine.",
  "source": "Décret gouvernemental n° 2017-668 du 5 juin 2017",
  "terme": "Salaire minimum interprofessionnel garanti"
 },
 "snit": {
  "acronyme": "SNIT",
  "autre": "الشركة الوطنية العقارية للبلاد التونسية",
  "definition": "Entreprise à caractère commercial régie par le droit des sociétés anonymes, dont le capital est apporté par l'État et dont les statuts sont en vigueur depuis le 1er septembre 1957. Elle réalise des opérations immobilières pour son compte, celui de l'État ou des collectivités, gère des immeubles et conduit des programmes de construction. Depuis le 14 février 2026, elle et ses filiales peuvent vendre les logements sociaux financés par le fonds de promotion du logement pour les salariés par paiement échelonné ou en location-vente.",
  "source": "Loi n° 57-19 du 10 septembre 1957, statut, art. 1er-3",
  "terme": "Société nationale immobilière de Tunisie"
 },
 "sprols": {
  "acronyme": "SPROLS",
  "autre": "شركة النهوض بالمساكن الاجتماعية",
  "definition": "Établissement public à caractère industriel et commercial créé par la loi n° 77-53 du 3 août 1977 pour « promouvoir la construction de logements au profit des assurés sociaux ». Elle réalise et gère les programmes immobiliers de la Caisse nationale de sécurité sociale et de la Caisse d'assurance vieillesse, invalidité et survivants, qui ont apporté son capital initial, et loue des logements aux assurés sociaux. Placée à l'origine sous la tutelle des Affaires sociales, elle relève de l'Équipement depuis 2010. Depuis le 14 février 2026, elle peut vendre les logements sociaux financés par le fonds de promotion du logement pour les salariés par paiement échelonné ou en location-vente.",
  "source": "Loi n° 77-53 du 3 août 1977, art. 1er-4",
  "terme": "Société de promotion des logements sociaux"
 },
 "stage-cotisation": {
  "autre": "مدة الانخراط الدنيا",
  "definition": "Durée minimale d'affiliation et de cotisation exigée avant qu'une prestation puisse être servie. C'est le maillon qui distingue une prestation contributive d'une prestation d'assistance : le droit s'achète par un passé de cotisations, non par un niveau de ressources.",
  "source": "Loi n° 60-30 du 14 décembre 1960, art. 71 et 78",
  "terme": "Stage de cotisation"
 },
 "systeme-de-remboursement": {
  "autre": "نظام استرجاع المصاريف",
  "definition": "Modalité de prise en charge des soins du régime de base d'assurance maladie : l'assuré se soigne auprès des prestataires conventionnés des secteurs public et privé, paie les frais, puis en obtient le remboursement par la CNAM dans la limite des taux de prise en charge applicables (décret n° 2007-1367, art. 2).",
  "source": "Décret n° 2007-1367 du 11 juin 2007, art. 2",
  "terme": "Système de remboursement"
 },
 "tarif-de-responsabilite": {
  "autre": "تعريفة الكفالة",
  "definition": "Montant de référence dans la limite duquel le régime de prévoyance des agents publics de 1951 rembourse les frais de soins, à une quotité propre à chaque risque ; ce qui le dépasse reste à la charge de l'affilié. À partir de 1973, pour les frais de séjour, il est égal, à l'hôpital public, au tarif fixé pour les malades payants de la catégorie du malade et, en clinique privée, aux deux tiers du tarif réglementaire (arrêté du 12 mars 1973, art. 24 nouveau).",
  "source": "Bertrand, Le régime de prévoyance (BEST, 1952, I), p. 51-52",
  "terme": "Tarif de responsabilité"
 },
 "ticket-moderateur": {
  "autre": "المعلوم التعديلي",
  "definition": "Part des frais de soins qui reste à la charge du bénéficiaire dans le régime de base d'assurance maladie : l'écart entre le montant dû pour les soins, calculé sur les tarifs conventionnels, et le montant que la CNAM prend en charge (décret n° 2007-1367, art. 2). Dans la filière publique, il est plafonné chaque année.",
  "source": "Décret n° 2007-1367 du 11 juin 2007, art. 2",
  "terme": "Ticket modérateur"
 },
 "tmm": {
  "acronyme": "TMM",
  "autre": "معدل نسبة الفائدة في السوق النقدية",
  "definition": "Taux d'intérêt moyen du marché monétaire tunisien, publié par la Banque centrale de Tunisie. Le décret-loi n° 2020-30 (art. 12) en fait un seuil fiscal : les revenus des dépôts à terme dont le taux de rémunération dépasse, au 1er janvier de l'année, le TMM diminué d'un point supportent une retenue de 35 %, définitive et non restituable.",
  "terme": "Taux moyen du marché monétaire"
 },
 "transfert-monetaire": {
  "autre": "التحويل النقدي المباشر",
  "definition": "Versement mensuel de l'Amen social, composé d'une allocation de base et d'un supplément par enfant à charge, doublé pour l'enfant titulaire d'une carte de handicap. La base a été revalorisée en 2022 puis chaque année jusqu'en 2026, avec effet au 1er janvier pour chacune de ces revalorisations.",
  "source": "Arrêté conjoint du ministre des affaires sociales et du ministre des finances du 19 mai 2020, art. 2",
  "terme": "Transfert monétaire direct"
 },
 "unite-de-gestion-par-objectifs": {
  "autre": "وحدة تصرف حسب الأهداف",
  "definition": "Structure temporaire créée au sein d'un ministère pour réaliser un projet défini, sous l'autorité du ministre. Celle du ministère des affaires sociales, créée en 2014, réalise le projet de banque de données sur les familles nécessiteuses et à revenu limité.",
  "source": "Décret n° 2014-1526 du 30 avril 2014, art. 1",
  "terme": "Unité de gestion par objectifs"
 },
 "vente-a-temperament": {
  "autre": "البيع بالتقسيط",
  "definition": "Vente dont le prix est payé par versements échelonnés ; les lois n° 2026-1 et 2026-2 du 13 février 2026 parlent de vente « par paiement échelonné ». Depuis le 14 février 2026, la SNIT et ses filiales et la SPROLS peuvent vendre ainsi les logements sociaux financés par le fonds de promotion du logement pour les salariés ; depuis le 20 juin 2026, le prix plafond au mètre carré des logements de promoteur ne s'applique pas à ces ventes, et les mensualités sont fixées selon le coût de chaque projet par convention entre l'opérateur et le ministère chargé de l'habitat.",
  "source": "Loi n° 2026-1 du 13 février 2026",
  "terme": "Vente à tempérament"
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
