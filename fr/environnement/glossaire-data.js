// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "anged": {
  "acronyme": "ANGed",
  "autre": "الوكالة الوطنية للتصرف في النفايات",
  "definition": "Établissement public n'ayant pas un caractère administratif créé par le décret n° 2005-2317 du 22 août 2005, placé sous la tutelle du ministère chargé de l'environnement. Elle conduit les programmes nationaux de gestion des déchets, gère les systèmes publics de reprise (sacs et emballages, huiles et filtres usagés), soutient la collecte et le recyclage et prend en charge les déchets dangereux.",
  "source": "Décret n° 2005-2317 du 22 août 2005, art. 1",
  "terme": "Agence nationale de gestion des déchets"
 },
 "anpe-environnement": {
  "acronyme": "ANPE",
  "autre": "الوكالة الوطنية لحماية المحيط",
  "definition": "Établissement public à caractère industriel et commercial créé par la loi n° 88-91 du 2 août 1988, chargé de la lutte contre la pollution, des normes de rejet, de l'agrément des investissements de dépollution et des études d'impact. Placée à sa création sous la tutelle du Premier ministre, le département de l'environnement n'existant pas encore, elle relève aujourd'hui du ministère chargé de l'environnement. À ne pas confondre avec l'Agence nationale pour l'emploi et le travail indépendant (ANETI), elle aussi désignée « ANPE » dans un autre champ.",
  "source": "Loi n° 88-91 du 2 août 1988, art. 1",
  "terme": "Agence nationale de protection de l'environnement"
 },
 "fonds-de-depollution": {
  "acronyme": "FODEP",
  "autre": "صندوق إزالة التلوث",
  "definition": "Compte spécial du Trésor ouvert par la loi de finances pour 1993, alimenté par la taxe pour la protection de l'environnement et par des prêts de bailleurs, qui sert de guichet de subventions à l'investissement de dépollution industrielle. Ses primes relèvent du décret n° 93-2120.",
  "source": "Loi n° 92-122 du 29 décembre 1992, art. 35-37",
  "terme": "Fonds de dépollution"
 },
 "fonds-protection-esthetique-environnement": {
  "autre": "صندوق حماية وجمالية البيئة",
  "definition": "Compte spécial du Trésor créé par la loi de finances pour 2004 sous le nom de « fonds de la propreté de l'environnement et de l'esthétique des villes », renommé par la loi de finances pour 2005. Il finance des interventions de propreté et d'embellissement de l'environnement urbain.",
  "source": "Loi n° 2003-80 du 29 décembre 2003, art. 52-53",
  "terme": "Fonds de la protection et de l'esthétique de l'environnement"
 },
 "onas": {
  "acronyme": "ONAS",
  "autre": "الديوان الوطني للتطهير",
  "definition": "Établissement public créé en 1974, chargé de la collecte et du traitement des eaux usées des villes. Il perçoit les redevances d'assainissement et reçoit une subvention d'exploitation du budget.",
  "source": "Loi n° 93-41 du 19 avril 1993, art. 1er et 2",
  "terme": "Office national de l'assainissement"
 },
 "sonede": {
  "acronyme": "SONEDE",
  "autre": "الشركة الوطنية لاستغلال وتوزيع المياه",
  "definition": "Établissement public créé en 1968, qui a le monopole de la fourniture d'eau potable sur le territoire tunisien. Elle facture aussi, pour le compte de l'Office national de l'assainissement, les redevances d'assainissement de ses abonnés.",
  "source": "Loi n° 68-22 du 2 juillet 1968, art. 1er et 2",
  "terme": "Société nationale d'exploitation et de distribution des eaux"
 },
 "taxe-protection-environnement": {
  "autre": "المعلوم للمحافظة على البيئة",
  "definition": "Taxe dont le produit est affecté au fonds de dépollution, compte spécial du Trésor. Elle est due sur les produits énumérés au tableau annexé à l'article 58 de la loi de finances pour 2003, sur le chiffre d'affaires hors taxe sur la valeur ajoutée des fabricants et sur la valeur en douane des produits importés. Le tableau est complété par des lois de finances ultérieures.",
  "source": "Loi n° 2002-101 du 17 décembre 2002, art. 58-59",
  "terme": "Taxe pour la protection de l'environnement"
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
