// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "coefficient-budgetaire": {
  "autre": "المعامل الميزانياتي",
  "definition": "Part d'un poste de dépense dans la dépense totale de consommation des ménages.",
  "source": "INS, EBCNV 2021, communiqué",
  "terme": "Coefficient budgétaire"
 },
 "consommation-finale": {
  "autre": "الاستهلاك النهائي",
  "definition": "Emploi du revenu disponible en biens et services consommés. La dépense de consommation finale rapporte la dépense à qui la paie ; la consommation finale effective la corrige des transferts sociaux en nature (santé, éducation) pour l'attribuer à qui en bénéficie.",
  "source": "INS, Présentation générale du SCNT97, p. 16-17",
  "terme": "Consommation finale"
 },
 "quintile-niveau-de-vie": {
  "autre": "الشريحة الخُمسية لمستوى العيش",
  "definition": "Chacun des cinq groupes d'effectif égal obtenus en classant la population par niveau de vie croissant : le premier quintile réunit le cinquième le plus modeste, le cinquième quintile le plus aisé. L'étude de l'INS, du CRES et de la BAD (2013) classe ainsi la population selon le revenu ou la dépense.",
  "source": "INS, Impact des subventions alimentaires (2013)",
  "terme": "Quintile de niveau de vie"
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
