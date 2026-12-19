// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "autoconsommation-electrique-renouvelable": {
  "autre": "الاستهلاك الذاتي",
  "definition": "Régime institué par la loi de 2015 permettant de produire de l'électricité renouvelable pour sa propre consommation ; les excédents sont vendus à la STEG, dans la limite fixée par le décret de 2016. La loi de 2019 en élargit le bénéfice à toute collectivité ou entreprise, publique ou privée, de l'industrie, de l'agriculture et des services.",
  "source": "Loi n° 2015-12 du 11 mai 2015, art. 9-11",
  "terme": "Autoconsommation (régime d')"
 },
 "commission-technique-production-privee-electricite-enr": {
  "autre": "اللجنة الفنية للإنتاج الخاص للكهرباء من الطاقات المتجددة",
  "definition": "Commission instituée par la loi de 2015 (art. 29), chargée d'instruire les projets de production privée d'électricité renouvelable soumis aux régimes des autorisations et des concessions.",
  "source": "Loi n° 2015-12 du 11 mai 2015, art. 29",
  "terme": "Commission technique de production privée d'électricité à partir des énergies renouvelables"
 },
 "ctf": {
  "acronyme": "CTF",
  "autre": "الشركة التونسية للتنقيب",
  "definition": "Société anonyme du secteur de l'énergie, qui fore et entretient des puits. Son capital est détenu presque entièrement par des actionnaires publics autres que l'État, et elle est placée sous la tutelle du ministère chargé de l'énergie.",
  "source": "Rapport sur les entreprises publiques (annexe 9 au projet de loi de finances pour 2021), p. 10 et 15",
  "terme": "Compagnie tunisienne de forage"
 },
 "etap": {
  "acronyme": "ETAP",
  "autre": "المؤسسة التونسية للأنشطة البترولية",
  "definition": "Entreprise publique qui commercialise le pétrole brut et le gaz revenant à l'État. Jusqu'en 2014, elle cède le brut à la STIR à un prix de cession préférentiel ; depuis la séparation de 2015, elle reverse au Trésor le produit de la vente du pétrole de l'État.",
  "source": "Rapport sur la compensation des carburants (2014), p. 6-9",
  "terme": "Entreprise tunisienne d'activités pétrolières"
 },
 "plan-solaire-tunisien": {
  "acronyme": "PST",
  "autre": "المخطط الشمسي التونسي",
  "definition": "Stratégie nationale de développement des énergies renouvelables, dans sa version révisée de septembre 2015, qui fixe l'objectif de porter la part du renouvelable dans la production d'électricité à 30 % en 2030 (contre 14 % visé en 2020), soit une capacité cible de 3 815 MW dont 1 510 MW de photovoltaïque.",
  "source": "Plan Solaire Tunisien — nouvelle version, p. 10-13",
  "terme": "Plan Solaire Tunisien"
 },
 "prosol-elec": {
  "autre": "برنامج بروسول إلك",
  "definition": "Programme de diffusion du photovoltaïque résidentiel copiloté par l'Agence nationale pour la maîtrise de l'énergie (ANME) et la STEG, avec un appui bancaire : le ménage reçoit une prime et un crédit remboursé sur sa facture d'électricité, la STEG rachetant les excédents injectés dans le réseau. Lancé en 2010 et testé par une phase pilote en 2010-2011.",
  "source": "ANME, PROSOL Elec",
  "terme": "PROSOL Elec"
 },
 "regime-autorisations-enr": {
  "autre": "نظام التراخيص",
  "definition": "Régime de production privée d'électricité renouvelable, institué par la loi de 2015 (art. 12-23), sous lequel la production est vendue à la STEG en deçà du seuil de concession ; il est soumis à une autorisation administrative et le prix d'achat est fixé par arrêté du ministre.",
  "source": "Loi n° 2015-12 du 11 mai 2015, art. 12-23",
  "terme": "Régime des autorisations (électricité renouvelable)"
 },
 "regime-concessions-enr": {
  "autre": "نظام اللزمات",
  "definition": "Régime de production privée d'électricité renouvelable, institué par la loi de 2015 (art. 24-28), réservé aux gros projets destinés à l'exportation ou à la consommation locale au-delà du seuil de concession ; chaque contrat de concession est approuvé par une loi.",
  "source": "Loi n° 2015-12 du 11 mai 2015, art. 24-28",
  "terme": "Régime des concessions (électricité renouvelable)"
 },
 "sndp": {
  "acronyme": "SNDP",
  "autre": "الشركة الوطنية لتوزيع البترول",
  "definition": "Société publique qui distribue en Tunisie les carburants, les combustibles et les lubrifiants. Elle prend ce nom en 1977 et reprend alors l'actif et le passif de la société AGIP S.A. Tunis, dont l'État souscrit la moitié du capital en 1963.",
  "source": "Décret n° 77-466 du 11 mai 1977, art. 1er, 2 et 4",
  "terme": "Société nationale de distribution des pétroles"
 },
 "sotrapil": {
  "acronyme": "SOTRAPIL",
  "autre": "شركة النقل بواسطة الأنابيب",
  "definition": "Société anonyme à participation publique qui transporte des hydrocarbures par deux oléoducs, de Bizerte à Radès et de Radès à l'aéroport de Tunis-Carthage, ce dernier pour le carburant d'aviation. Une partie de son capital est vendue en Bourse en 2001.",
  "source": "Rapport sur les entreprises publiques (annexe 9 au projet de loi de finances pour 2024), p. 95 et 103-104",
  "terme": "Société de transport des hydrocarbures par pipelines"
 },
 "steg": {
  "acronyme": "STEG",
  "autre": "الشركة التونسية للكهرباء والغاز",
  "definition": "Entreprise publique qui achète du gaz — importé d'Algérie, ou prélevé au titre de la redevance due par le gazoduc qui traverse le territoire — pour produire l'électricité et distribuer le gaz. Elle est l'un des bénéficiaires de la ligne budgétaire « carburants ».",
  "source": "Rapport sur la compensation des carburants (2014), p. 6-9",
  "terme": "Société tunisienne de l'électricité et du gaz"
 },
 "steg-energies-renouvelables": {
  "acronyme": "STEG-ER",
  "autre": "ستاغ للطاقات المتجددة",
  "definition": "Filiale par laquelle la STEG porte sa propre production d'électricité renouvelable, au titre du régime dit « STEG en propre ».",
  "source": "STEG-ER, avis n° 01/2016",
  "terme": "STEG Énergies renouvelables"
 },
 "stir": {
  "acronyme": "STIR",
  "autre": "الشركة التونسية لصناعات التكرير",
  "definition": "Entreprise publique qui achète du pétrole brut, le raffine et importe des produits finis. Elle est l'un des bénéficiaires de la ligne budgétaire « carburants ».",
  "source": "Rapport sur la compensation des carburants (2014), p. 6-9",
  "terme": "Société tunisienne des industries de raffinage"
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
