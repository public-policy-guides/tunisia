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
 "compte-financier": {
  "autre": "الحساب المالي",
  "definition": "Document qui retrace l'exécution du budget d'une collectivité locale à la clôture de l'exercice, arrêté par son conseil.",
  "source": "Loi n° 75-35 du 14 mai 1975, art. 25",
  "terme": "Compte financier"
 },
 "consommation-finale": {
  "autre": "الاستهلاك النهائي",
  "definition": "Emploi du revenu disponible en biens et services consommés. La dépense de consommation finale rapporte la dépense à qui la paie ; la consommation finale effective la corrige des transferts sociaux en nature (santé, éducation) pour l'attribuer à qui en bénéficie.",
  "source": "INS, Présentation générale du SCNT97, p. 16-17",
  "terme": "Consommation finale"
 },
 "formation-brute-capital-fixe": {
  "acronyme": "FBCF",
  "autre": "التكوين الخام لرأس المال الثابت",
  "definition": "Acquisitions, nettes de cessions, d'actifs fixes produits (bâtiments, équipements, ouvrages) par les producteurs résidents au cours de la période ; principale composante de l'investissement au compte de capital.",
  "source": "INS, Présentation générale du SCNT97, p. 14",
  "terme": "Formation brute de capital fixe"
 },
 "incidence-fiscale": {
  "autre": "توزيع العبء الجبائي",
  "definition": "Répartition de la charge réelle d'un impôt entre les agents — acheteurs et vendeurs, employeurs et salariés —, distincte de la désignation de la personne légalement redevable. Selon la Mirrlees Review (2011), supporte l'impôt celui dont il réduit le bien-être, qui n'est pas nécessairement celui qui le verse ; selon Alm, Annez et Modi (2004), la répartition d'un droit de mutation entre acheteur et vendeur dépend des élasticités de la demande et de l'offre.",
  "source": "Tax by Design: The Mirrlees Review, p. 27-28",
  "terme": "Incidence fiscale"
 },
 "mission-budgetaire": {
  "autre": "المهمة",
  "definition": "Ensemble de programmes qui concourent à des politiques publiques déterminées, et des crédits mis à la disposition de chaque chef de mission.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 1er",
  "terme": "Mission budgétaire"
 },
 "revenu-disponible-brut": {
  "autre": "الدخل المتاح الخام",
  "definition": "Solde du compte de distribution secondaire du revenu d'un secteur institutionnel : revenu primaire corrigé des impôts courants, cotisations et prestations, et autres transferts courants. Il se partage entre consommation finale et épargne.",
  "source": "INS, Présentation générale du SCNT97, p. 16",
  "terme": "Revenu disponible brut"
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
