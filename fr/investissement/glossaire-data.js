// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "entreprises-publiques": {
  "autre": "المنشآت العمومية",
  "definition": "Sous-secteur des comptes nationaux (Public Corporations) regroupant les unités contrôlées par l'État qui produisent des biens et services marchands ; au sens juridique, périmètre défini par la loi n°89-9.",
  "source": "Loi n° 89-9 du 1er février 1989, art. 8",
  "terme": "Entreprises publiques"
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
 "pib": {
  "acronyme": "PIB",
  "autre": "الناتج المحلي الإجمالي",
  "definition": "Valeur totale des biens et services produits sur le territoire au cours d'une période. Sert de dénominateur aux ratios de finances publiques du guide : masse salariale, rendement de l'impôt, recettes fiscales.",
  "source": "System of National Accounts 2008",
  "terme": "Produit intérieur brut"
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
