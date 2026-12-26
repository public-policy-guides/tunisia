// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "afh": {
  "acronyme": "AFH",
  "autre": "الوكالة العقارية للسكنى",
  "definition": "Établissement public créé en 1973, à caractère non administratif depuis 2021, qui acquiert, aménage et cède des terrains destinés à l'habitat et exerce la promotion immobilière, sous la tutelle du ministère chargé de l'habitat. Elle compte parmi les réalisateurs du programme spécifique pour le logement social créé en 2012 ; depuis le 1er janvier 2026, le fonds de promotion du logement pour les salariés contribue au financement des logements et des lots sociaux qu'elle réalise.",
  "source": "Décret gouvernemental n° 2021-327 du 5 mai 2021, art. 1er et 2",
  "terme": "Agence foncière d'habitation"
 },
 "arru": {
  "acronyme": "ARRU",
  "autre": "وكالة التهذيب والتجديد العمراني",
  "definition": "Établissement public à caractère industriel et commercial créé en 1981 pour les opérations de réhabilitation et de rénovation urbaine : dans des périmètres fixés par décret, il acquiert les terrains, réalise les équipements de base et collectifs, restaure ou rénove les immeubles, construit des logements ou cède les terrains aménagés aux promoteurs.",
  "source": "Loi n° 81-69 du 1er août 1981, art. 1er",
  "terme": "Agence de réhabilitation et de rénovation urbaine"
 },
 "snit": {
  "acronyme": "SNIT",
  "autre": "الشركة الوطنية العقارية للبلاد التونسية",
  "definition": "Entreprise à caractère commercial régie par le droit des sociétés anonymes, dont le capital est apporté par l'État et dont les statuts sont en vigueur depuis le 1er septembre 1957. Elle réalise des opérations immobilières pour son compte, celui de l'État ou des collectivités, gère des immeubles et conduit des programmes de construction. Depuis le 14 février 2026, elle et ses filiales peuvent vendre les logements sociaux financés par le fonds de promotion du logement pour les salariés par paiement échelonné ou en location-vente.",
  "source": "Loi n° 57-19 du 10 septembre 1957, statut, art. 1er-3",
  "terme": "Société nationale immobilière de Tunisie"
 },
 "sogemt": {
  "acronyme": "SOGEMT",
  "autre": "الشركة العامة للمقاولات والمعدات والأشغال",
  "definition": "Entreprise publique de travaux sous la tutelle du ministère de l'Équipement, dont les commandes de fournitures échappent depuis 2007 à la réglementation des marchés publics. La loi de finances pour 2024 convertit en participation de l'État à son capital le principal de ses dettes fiscales.",
  "source": "Rapport sur les entreprises publiques (annexe 9 au projet de loi de finances pour 2024), p. 118, tableau 33",
  "terme": "Société générale d'entreprises de matériel et de travaux"
 },
 "sprols": {
  "acronyme": "SPROLS",
  "autre": "شركة النهوض بالمساكن الاجتماعية",
  "definition": "Établissement public à caractère industriel et commercial créé par la loi n° 77-53 du 3 août 1977 pour « promouvoir la construction de logements au profit des assurés sociaux ». Elle réalise et gère les programmes immobiliers de la Caisse nationale de sécurité sociale et de la Caisse d'assurance vieillesse, invalidité et survivants, qui ont apporté son capital initial, et loue des logements aux assurés sociaux. Placée à l'origine sous la tutelle des Affaires sociales, elle relève de l'Équipement depuis 2010. Depuis le 14 février 2026, elle peut vendre les logements sociaux financés par le fonds de promotion du logement pour les salariés par paiement échelonné ou en location-vente.",
  "source": "Loi n° 77-53 du 3 août 1977, art. 1er-4",
  "terme": "Société de promotion des logements sociaux"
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
