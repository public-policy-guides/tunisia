// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "entreprise-totalement-exportatrice": {
  "autre": "المؤسسات المصدرة كليا",
  "definition": "Entreprises qui vendent la totalité de leurs marchandises ou de leurs produits, ou rendent la totalité de leurs services, à l'étranger, et celles qui rendent la totalité de leurs services en Tunisie pour un usage à l'étranger (article 69 du code de l'impôt sur le revenu des personnes physiques et de l'impôt sur les sociétés, dans la rédaction de la loi n° 2017-8). Le même article les autorise à écouler sur le marché local une part de leur production dans la limite de 30 % de leur chiffre d'affaires à l'export de l'année précédente. La notion vient du code d'incitations aux investissements de 1993 (article 10) ; l'article 69 est abrogé par la loi de finances pour 2019 (article 37).",
  "source": "Loi n° 2017-8 du 14 février 2017, art. 1er (art. 69 nouveau du code de l'IRPP et de l'IS)",
  "terme": "Entreprises totalement exportatrices"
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
