// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "afi": {
  "acronyme": "AFI",
  "autre": "الوكالة العقارية الصناعية",
  "definition": "Établissement public à caractère industriel et commercial créé en 1973 et recréé en 1991, qui étudie, aménage et équipe les zones industrielles, artisanales et de services pour en céder ou en louer les terrains aux promoteurs. Depuis 2022, l'État peut lui vendre au dinar symbolique des terrains de son domaine privé à vocation industrielle.",
  "source": "Loi n° 91-37 du 8 juin 1991, art. 1er et 2",
  "terme": "Agence foncière industrielle"
 },
 "ciments-bizerte": {
  "autre": "شركة اسمنت بنزرت",
  "definition": "Société qui produit du clinker et du ciment à Bizerte. L'État gère la cimenterie de Bizerte de 1959 à 1974 ; en 1975, la loi l'autorise à souscrire au capital de la Société des Ciments Portland de Bizerte par le rachat d'actions détenues par des actionnaires français.",
  "source": "Loi n° 75-30 du 28 avril 1975, article unique",
  "terme": "Ciments de Bizerte"
 },
 "cimoek": {
  "autre": "شركة اسمنت أم الكليل",
  "definition": "Entreprise publique qui produit du ciment et de la chaux artificielle à Tajérouine, au gouvernorat du Kef. En 2000, l'État convertit en capital près de 34 MD de ses créances sur la société et abandonne le reste de ses dettes fiscales.",
  "source": "Loi n° 2000-36 du 21 mars 2000, art. 2",
  "terme": "Ciments d'Oum El Kélil"
 },
 "cpg": {
  "acronyme": "CPG",
  "autre": "شركة فسفاط قفصة",
  "definition": "Entreprise publique qui extrait le phosphate dans la région de Gafsa. L'État est autorisé à souscrire à son capital en 1960.",
  "source": "Loi n° 2005-109 du 26 décembre 2005, article unique",
  "terme": "Compagnie des phosphates de Gafsa"
 },
 "el-fouladh": {
  "autre": "الشركة التونسية لصناعة الحديد «الفولاذ»",
  "definition": "Entreprise publique de sidérurgie, au capital de laquelle l'État souscrit depuis 1962, qui produit du fer laminé, des fils tréfilés et des structures métalliques. L'État a pris en charge en 2013 une partie de ses dettes bancaires.",
  "source": "Décret-loi n° 62-22 du 30 août 1962, art. 1er",
  "terme": "Société tunisienne de sidérurgie El Fouladh"
 },
 "gct": {
  "acronyme": "GCT",
  "autre": "المجمع الكيميائي التونسي",
  "definition": "Entreprise publique qui produit des engrais phosphatés, dont le triple superphosphate. Ses emprunts d'investissement et le financement de ses importations d'ammoniac, de soufre et d'engrais bénéficient de la garantie de l'État.",
  "source": "Loi n° 2012-15 du 15 août 2012, article unique",
  "terme": "Groupe chimique tunisien"
 },
 "prets-retrocedes": {
  "autre": "القروض المعاد إقراضها",
  "definition": "Prêts extérieurs que l'État reprête à une entreprise ou à un établissement public, qui les lui rembourse. Les rapports de la Cour des comptes sur la clôture du budget en donnent les remboursements, et les classent depuis la gestion 2020 parmi les ressources d'emprunt.",
  "source": "Rapport sur la clôture du budget de l'État pour 2024, p. 50 et 52",
  "terme": "Prêts rétrocédés"
 },
 "sncpa": {
  "acronyme": "SNCPA",
  "autre": "الشركة الوطنية لعجين الحلفاء والورق",
  "definition": "Entreprise publique qui produit de la pâte d'alfa et du papier. L'État souscrit à l'augmentation de son capital en 1984 et en 1985, puis de nouveau en 1988, dans le cadre de son assainissement.",
  "source": "Loi n° 88-86 du 16 juillet 1988, art. 1er",
  "terme": "Société nationale de cellulose et de papier alfa"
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
