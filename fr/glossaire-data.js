// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "capacite-besoin-financement": {
  "autre": "القدرة على التمويل أو الحاجة إليه",
  "definition": "Solde du compte de capital d'un secteur institutionnel, reporté au compte financier : capacité de financement s'il est positif (le secteur prête à d'autres), besoin de financement s'il est négatif (il emprunte).",
  "source": "INS, Présentation générale du SCNT97, p. 17",
  "terme": "Capacité ou besoin de financement"
 },
 "consommation-finale": {
  "autre": "الاستهلاك النهائي",
  "definition": "Emploi du revenu disponible en biens et services consommés. La dépense de consommation finale rapporte la dépense à qui la paie ; la consommation finale effective la corrige des transferts sociaux en nature (santé, éducation) pour l'attribuer à qui en bénéficie.",
  "source": "INS, Présentation générale du SCNT97, p. 16-17",
  "terme": "Consommation finale"
 },
 "epargne-nationale-brute": {
  "autre": "الادّخار الوطني الخام",
  "definition": "Revenu national disponible brut diminué de la consommation finale ; solde du compte d'utilisation du revenu. Notion des comptes nationaux, à distinguer de l'« épargne nette » budgétaire de la règle d'or des collectivités locales.",
  "source": "INS, Les comptes de la nation, éditions successives, p. 30",
  "terme": "Épargne nationale brute"
 },
 "formation-brute-capital-fixe": {
  "acronyme": "FBCF",
  "autre": "التكوين الخام لرأس المال الثابت",
  "definition": "Acquisitions, nettes de cessions, d'actifs fixes produits (bâtiments, équipements, ouvrages) par les producteurs résidents au cours de la période ; principale composante de l'investissement au compte de capital.",
  "source": "INS, Présentation générale du SCNT97, p. 14",
  "terme": "Formation brute de capital fixe"
 },
 "impots-produits-nets-subventions": {
  "autre": "الضرائب على المنتجات صافية من الدعم",
  "definition": "Impôts assis sur les produits (TVA, droits de consommation, droits de douane…) diminués des subventions sur les produits. Leur ajout à la somme des valeurs ajoutées aux prix de base fait passer au PIB aux prix du marché.",
  "source": "INS, Présentation générale du SCNT97, p. 9-10",
  "terme": "Impôts sur les produits nets de subventions"
 },
 "pib": {
  "acronyme": "PIB",
  "autre": "الناتج المحلي الإجمالي",
  "definition": "Valeur totale des biens et services produits sur le territoire au cours d'une période. Sert de dénominateur aux ratios de finances publiques du guide : masse salariale, rendement de l'impôt, recettes fiscales.",
  "source": "System of National Accounts 2008",
  "terme": "Produit intérieur brut"
 },
 "revenu-disponible-brut": {
  "autre": "الدخل المتاح الخام",
  "definition": "Solde du compte de distribution secondaire du revenu d'un secteur institutionnel : revenu primaire corrigé des impôts courants, cotisations et prestations, et autres transferts courants. Il se partage entre consommation finale et épargne.",
  "source": "INS, Présentation générale du SCNT97, p. 16",
  "terme": "Revenu disponible brut"
 },
 "revenu-exploitation-mixte": {
  "autre": "فائض الاستغلال / الدخل المختلط",
  "definition": "Solde du compte d'exploitation : rémunération du capital après rémunération du travail et impôts nets sur la production. On parle de revenu mixte pour l'entreprise individuelle, où travail et capital ne sont pas dissociés.",
  "source": "INS, Présentation générale du SCNT97, p. 15",
  "terme": "Revenu d'exploitation / revenu mixte"
 },
 "revenu-national-brut": {
  "acronyme": "RNB",
  "autre": "الدخل الوطني الخام",
  "definition": "PIB augmenté des revenus des facteurs (travail et capital) reçus de l'extérieur, nets de ceux versés à l'extérieur. Solde des revenus primaires de l'économie nationale.",
  "source": "INS, Les comptes de la nation, éditions successives, p. 30",
  "terme": "Revenu national brut"
 },
 "revenu-national-disponible-brut": {
  "acronyme": "RNDB",
  "autre": "الدخل الوطني المتاح الخام",
  "definition": "Revenu national brut augmenté des autres transferts courants reçus de l'extérieur, nets de ceux versés. Il mesure le revenu dont dispose la nation pour la consommation finale et l'épargne.",
  "source": "INS, Les comptes de la nation, éditions successives, p. 30",
  "terme": "Revenu national disponible brut"
 },
 "secteur-institutionnel": {
  "autre": "القطاع المؤسسي",
  "definition": "Regroupement d'unités à autonomie de décision, classées selon leur comportement économique : sociétés non financières, sociétés financières, administrations publiques, ménages (y compris ISBLSM) et reste du monde. Ossature des comptes nationaux tunisiens (SCNT97).",
  "source": "INS, Présentation générale du SCNT97, p. 5",
  "terme": "Secteur institutionnel"
 },
 "valeur-ajoutee-brute": {
  "autre": "القيمة المضافة (الخام)",
  "definition": "Solde du compte de production : production diminuée de la consommation intermédiaire. La somme des valeurs ajoutées des secteurs, augmentée des impôts nets de subventions sur les produits, donne le PIB.",
  "source": "INS, Présentation générale du SCNT97, p. 14",
  "terme": "Valeur ajoutée (brute)"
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
