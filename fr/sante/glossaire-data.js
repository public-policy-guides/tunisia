// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "affilie": {
  "autre": "المنخرط",
  "definition": "Personne qui ouvre le droit à la couverture — chef d'affiliation —, par opposition au bénéficiaire, qui ajoute à l'affilié ses ayants droit. Les affiliés sont de trois à quatre fois moins nombreux que les bénéficiaires ; les deux grandeurs ne doivent pas être confondues ni additionnées.",
  "source": "Blel et Chahed, Lettre du CRES n° 5, 2014, p. 3, note 6",
  "terme": "Affilié"
 },
 "apci": {
  "acronyme": "APCI",
  "autre": "الأمراض الثقيلة أو المزمنة المتكفل بها كليا",
  "definition": "Affections lourdes ou chroniques dont les soins sont pris en charge intégralement par le régime de base d'assurance maladie, sans ticket modérateur, dans la limite des tarifs conventionnels. Leur liste est fixée par l'arrêté conjoint du ministre des affaires sociales et du ministre de la santé publique du 25 juin 2007.",
  "source": "Arrêté conjoint du 25 juin 2007 (affections lourdes ou chroniques)",
  "terme": "Affections prises en charge intégralement"
 },
 "ayant-droit": {
  "autre": "ذو الحقّ",
  "definition": "Personne qui tient son droit à prestations de son lien avec un assuré social, et non d'une affiliation propre : conjoint, enfants à charge, et selon les cas ascendants.",
  "source": "Loi n° 2004-71 du 2 août 2004, art. 4",
  "terme": "Ayant droit"
 },
 "beneficiaire": {
  "autre": "المنتفع",
  "definition": "Personne couverte par le régime d'assurance maladie : l'affilié — l'assuré social qui ouvre le droit — et ses ayants droit. La CNAM compte ainsi deux grandeurs distinctes : les affiliés et les bénéficiaires, ces derniers regroupant les affiliés des trois filières, les salariés à faibles revenus et les étudiants, avec leurs ayants droit.",
  "source": "Blel et Chahed, Lettre du CRES n° 5, 2014, p. 3, note 6",
  "terme": "Bénéficiaire (assurance maladie)"
 },
 "carte-sanitaire": {
  "autre": "الخريطة الصحية",
  "definition": "Instrument de planification et d'autorisation qui répartit sur le territoire les structures sanitaires et les équipements lourds (scanners, IRM, hémodialyse…) soumis à normalisation du ministère de la Santé, et en encadre la création.",
  "source": "Loi n° 91-63 du 29 juillet 1991",
  "terme": "Carte sanitaire"
 },
 "centre-soins-sante-base": {
  "acronyme": "CSB",
  "autre": "مركز الصحة الأساسية",
  "definition": "Structure sanitaire publique de proximité, premier contact du système de soins, qui délivre les soins de santé de base (prévention, soins courants, suivi mère-enfant, programmes nationaux).",
  "source": "Loi n° 91-63 du 29 juillet 1991",
  "terme": "Centre de soins de santé de base"
 },
 "charges-techniques": {
  "autre": "الأعباء الفنية",
  "definition": "Charges du compte de résultat d'une caisse de sécurité sociale au titre de ses régimes de prestations, par opposition à ses charges administratives. Dans les états financiers de la CNAM, elles totalisent les trois régimes — assurance maladie, assurances sociales en espèces, accidents du travail et maladies professionnelles — et se distinguent des prestations décaissées, qui sont une mesure de trésorerie.",
  "source": "États financiers de la Caisse nationale d'assurance maladie, exercices 2011 à 2015, p. 3",
  "terme": "Charges techniques (d'une caisse)"
 },
 "comptes-de-la-sante": {
  "autre": "الحسابات الوطنية للصحة",
  "definition": "Cadre comptable qui retrace l'ensemble des dépenses de santé d'un pays et leurs financeurs, selon la méthodologie internationale des comptes de la santé de l'OMS (System of Health Accounts). En Tunisie, ils sont établis par un groupe multisectoriel du pôle d'économie de la santé du ministère de la Santé, à partir des données des ministères, de la CNAM, des assurances et mutuelles et des enquêtes de l'INS.",
  "source": "Le financement des soins de santé en Tunisie. État actuel des dépenses de soins et perspectives de socialisation, sur le chemin de la couverture santé universelle, p. 791-792",
  "terme": "Comptes de la santé"
 },
 "corps-medical-hospitalo-sanitaire": {
  "autre": "السلك الطبي الاستشفائي الصحي",
  "definition": "Corps des médecins de la santé publique (médecine générale et de première ligne) — médecin, médecin principal, médecin major de la santé publique —, distinct du corps médical des hôpitaux (pratique hospitalière spécialisée) et du corps hospitalo-universitaire.",
  "source": "Décret n° 2008-3449 du 10 novembre 2008, art. 17-18",
  "terme": "Corps médical hospitalo-sanitaire"
 },
 "depense-catastrophique": {
  "autre": "الإنفاق الصحي الكارثي",
  "definition": "Dépense de santé payée directement par un ménage qui dépasse un seuil de sa capacité de payer : 40 % de ses dépenses non alimentaires selon la définition de l'OMS, ou 10 % de ses dépenses totales selon le seuil utilisé par la Banque mondiale.",
  "source": "Évaluation économique de la réforme de l'assurance maladie en Tunisie, p. 48, note 43, et p. 122-127",
  "terme": "Dépense catastrophique de santé"
 },
 "depense-courante-de-sante": {
  "autre": "النفقات الجارية للصحة",
  "definition": "Valeur des biens et services de santé consommés dans le pays pendant l'année, hors formation de capital (bâtiments et équipements), selon le cadre des comptes de la santé. La base mondiale de l'OMS la répartit entre financement public intérieur, financement privé intérieur — qui comprend les paiements directs des ménages — et ressources extérieures.",
  "source": "Le financement des soins de santé en Tunisie. État actuel des dépenses de soins et perspectives de socialisation, sur le chemin de la couverture santé universelle, encadré 1, p. 792",
  "terme": "Dépense courante de santé"
 },
 "depenses-totales-de-sante": {
  "acronyme": "DTS",
  "autre": "النفقات الجملية للصحة",
  "definition": "Dans les comptes de la santé du ministère, somme de la dépense courante de santé et de la formation brute de capital — bâtiments et équipements. Elles ne se raccordent pas à la série de l'OMS, qui ne retient que la dépense courante.",
  "source": "Le financement des soins de santé en Tunisie. État actuel des dépenses de soins et perspectives de socialisation, sur le chemin de la couverture santé universelle, encadré 1, p. 792",
  "terme": "Dépenses totales de santé"
 },
 "etablissement-public-sante": {
  "acronyme": "EPS",
  "autre": "المؤسسة العمومية للصحة",
  "definition": "Catégorie d'établissement public créée par la réforme de 1990-1991, dotée de la personnalité civile et de l'autonomie financière, moins autonome que l'établissement public à caractère industriel et commercial mais plus que l'établissement public à caractère administratif ; chaque établissement est doté d'un conseil d'administration et d'un directeur général.",
  "source": "Loi n° 91-63 du 29 juillet 1991",
  "terme": "Établissement public de santé"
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
 "forfait-conventionnel": {
  "autre": "المبلغ الجزافي التعاقدي",
  "definition": "Rémunération forfaitaire fixée par la convention ou ses avenants pour certains actes (accouchement, radiothérapie, actes à radio-éléments…), correspondant au maximum percevable par le médecin conventionné.",
  "source": "Arrêté du 15 août 2007 (avenant n° 1, médecins de libre pratique)",
  "terme": "Forfait conventionnel"
 },
 "honoraires-conventionnels": {
  "autre": "الأتعاب التعاقدية",
  "definition": "Honoraires perçus par le professionnel de santé en contrepartie de ses prestations, fixés par la convention sectorielle entre la caisse et le syndicat ; ils servent de base au remboursement ou au paiement direct et sont opposables, tout dépassement étant interdit.",
  "source": "Arrêté du 6 février 2007 (médecins de libre pratique), p. 390",
  "terme": "Honoraires conventionnels"
 },
 "hopital-circonscription": {
  "autre": "المستشفى المحلي",
  "definition": "Structure hospitalière de première ligne, de niveau primaire, implantée au niveau de la circonscription dans l'organisation sanitaire par niveaux ; avec les hôpitaux universitaires, c'est la catégorie dont le nombre a le plus augmenté entre 1956 et 1987.",
  "source": "Loi n° 91-63 du 29 juillet 1991",
  "terme": "Hôpital de circonscription"
 },
 "hopital-regional": {
  "autre": "المستشفى الجهوي",
  "definition": "Structure hospitalière de niveau secondaire, implantée au chef-lieu de gouvernorat, intermédiaire entre l'hôpital de circonscription et le pôle hospitalo-universitaire dans l'organisation sanitaire par niveaux.",
  "source": "Loi n° 91-63 du 29 juillet 1991",
  "terme": "Hôpital régional"
 },
 "indemnite-non-clientele": {
  "autre": "منحة عدم مباشرة العيادة الخاصة",
  "definition": "Indemnité mensuelle compensant l'interdiction d'exercer une clientèle privée, propre aux corps médicaux hospitaliers à plein temps intégral ; son montant varie selon le grade (et, pour les médecins majors de la santé publique, selon l'ancienneté).",
  "source": "Décret n° 89-299 du 15 février 1989",
  "terme": "Indemnité de non-clientèle"
 },
 "lettre-cle": {
  "autre": "الحرف المصطلح عليه",
  "definition": "Lettre affectée à une catégorie d'actes professionnels de la nomenclature générale, dont la valeur en dinars, multipliée par le coefficient de l'acte, donne le tarif de l'acte dans les structures sanitaires publiques (arrêté du 19 décembre 1996, art. 10).",
  "source": "Arrêté du 19 décembre 1996, art. 10",
  "terme": "Lettre clé"
 },
 "malade-payant": {
  "autre": "المريض الخاضع لدفع مقابل",
  "definition": "Malade d'une structure sanitaire publique que ne visent ni la gratuité des soins, ni les tarifs réduits, ni la prise en charge conventionnelle des articles 35 à 37 de la loi n° 91-63 ; il paie le tarif réglementaire des consultations, des journées d'hospitalisation et des actes fixé par l'arrêté du 19 décembre 1996 (art. 1er).",
  "source": "Arrêté du 19 décembre 1996, art. 1",
  "terme": "Malade payant"
 },
 "medecin-conventionne": {
  "autre": "الطبيب المتعاقد",
  "definition": "Médecin ayant adhéré à la convention sectorielle liant son syndicat à la caisse ; les actes d'un médecin non conventionné ne sont pas couverts.",
  "source": "Arrêté du 6 février 2007 (médecins de libre pratique), p. 391",
  "terme": "Médecin conventionné"
 },
 "medecin-de-famille": {
  "autre": "طبيب العائلة",
  "definition": "Médecin conventionné librement choisi par l'assuré social, pivot du parcours de soins coordonné : il assure le premier contact et oriente, au besoin, vers les autres prestataires.",
  "source": "Arrêté du 6 février 2007 (médecins de libre pratique), p. 391",
  "terme": "Médecin de famille"
 },
 "parcours-soins-coordonne": {
  "autre": "مسار العلاج المنسّق",
  "definition": "Modalité d'accès aux soins que la convention propose aux assurés : celui qui y adhère choisit librement un médecin de famille, premier recours qui l'oriente ensuite vers les soins spécialisés et coordonne les interventions. La convention réserve un accès direct à certaines spécialités.",
  "source": "Arrêté du 6 février 2007 (médecins de libre pratique), p. 391",
  "terme": "Parcours de soins coordonné"
 },
 "plan-developpement-quinquennal": {
  "autre": "المخطط الخماسي للتنمية",
  "definition": "Cadre de planification économique et sociale arrêté par l'État pour cinq ans, qui fixe les priorités et les investissements publics, dont ceux du secteur de la santé (équipement hospitalier, formation des personnels, couverture sanitaire). La politique sanitaire d'avant 1991 se lit dans la succession de ces plans depuis le début des années 1960.",
  "source": "République tunisienne. Étude du secteur de la santé, § 6.1, pp. 73-75",
  "terme": "Plan de développement quinquennal"
 },
 "resultat-technique": {
  "autre": "النتيجة الفنية",
  "definition": "Différence entre les produits techniques et les charges techniques du compte de résultat d'une caisse, avant charges administratives et autres produits et charges ; les états financiers de la CNAM l'impriment sous le nom de « marge brute ».",
  "source": "États financiers de la Caisse nationale d'assurance maladie, exercices 2011 à 2015, p. 3",
  "terme": "Résultat technique"
 },
 "subvention-equilibre": {
  "autre": "منحة التوازن",
  "definition": "Subvention versée par l'État à un établissement public de santé pour équilibrer son budget, aux côtés des recettes d'activité (dont les remboursements des caisses) et des dons ; elle fait partie du cadre budgétaire de l'établissement.",
  "source": "Décret n° 91-1844 du 2 décembre 1991, art. 12-17",
  "terme": "Subvention d'équilibre"
 },
 "systeme-de-remboursement": {
  "autre": "نظام استرجاع المصاريف",
  "definition": "Modalité de prise en charge des soins du régime de base d'assurance maladie : l'assuré se soigne auprès des prestataires conventionnés des secteurs public et privé, paie les frais, puis en obtient le remboursement par la CNAM dans la limite des taux de prise en charge applicables (décret n° 2007-1367, art. 2).",
  "source": "Décret n° 2007-1367 du 11 juin 2007, art. 2",
  "terme": "Système de remboursement"
 },
 "ticket-moderateur": {
  "autre": "المعلوم التعديلي",
  "definition": "Part des frais de soins qui reste à la charge du bénéficiaire dans le régime de base d'assurance maladie : l'écart entre le montant dû pour les soins, calculé sur les tarifs conventionnels, et le montant que la CNAM prend en charge (décret n° 2007-1367, art. 2). Dans la filière publique, il est plafonné chaque année.",
  "source": "Décret n° 2007-1367 du 11 juin 2007, art. 2",
  "terme": "Ticket modérateur"
 },
 "tiers-payant": {
  "autre": "نظام الدفع من قبل الغير",
  "definition": "Mécanisme par lequel le patient ne paie que sa part (ticket modérateur) et la caisse règle directement le reliquat au professionnel de santé, sans avance de la totalité des frais par l'assuré.",
  "source": "Arrêté du 6 février 2007 (médecins de libre pratique), p. 393",
  "terme": "Tiers payant"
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
