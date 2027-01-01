// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "economie-informelle": {
  "autre": "الاقتصاد غير المنظم",
  "definition": "Ensemble des activités productives de personnes ou d'unités économiques qui ne sont pas couvertes, en droit ou en pratique, par les dispositifs formels, qu'elles soient exercées ou non contre rémunération ou profit (résolution de la 21e Conférence internationale des statisticiens du travail, 2023, § 10 et 13). Les activités dont les biens ou services sont interdits par la loi en sont exclues ; une production en principe légale, exercée sans l'autorisation requise, y reste incluse (§ 14).",
  "source": "Résolution sur les statistiques de l'économie informelle (2023), § 13-14",
  "terme": "Économie informelle"
 },
 "economie-non-observee": {
  "acronyme": "ENO",
  "autre": "الاقتصاد غير الملاحَظ",
  "definition": "Ensemble des activités productives que les données de base des comptes nationaux ne saisissent pas : activités souterraines, activités illégales, activités du secteur informel, production des ménages pour leur usage final propre, et activités omises par les lacunes de la collecte statistique (manuel de l'OCDE, de l'OIT, du FMI et du CIS-STAT, 2002, § 1.9). La notion sert l'exhaustivité du produit intérieur brut ; elle ne mesure pas l'informel à part.",
  "source": "Measuring the Non-Observed Economy: A Handbook, § 1.9, p. 12",
  "terme": "Économie non observée"
 },
 "economie-souterraine": {
  "autre": "الاقتصاد الخفي",
  "definition": "Production légale et productive au sens économique, mais délibérément dissimulée aux pouvoirs publics pour éviter l'impôt sur le revenu, la taxe sur la valeur ajoutée ou d'autres impôts, les cotisations de sécurité sociale, les normes légales (salaire minimum, durée maximale du travail, sécurité, santé) ou les formalités administratives (Système de comptabilité nationale de 1993, § 6.34, cité par le manuel de l'OCDE sur l'économie non observée, 2002, § 3.6). La résolution de 1993 sur le secteur informel la distingue de celui-ci, dont les activités ne visent pas nécessairement à se soustraire à l'impôt ou aux cotisations (§ 5).",
  "source": "Measuring the Non-Observed Economy: A Handbook, § 3.6, p. 37",
  "terme": "Économie souterraine"
 },
 "emploi-informel": {
  "autre": "العمل غير المنظم",
  "definition": "Toute activité exercée pour produire des biens ou fournir des services contre rémunération ou profit qui n'est pas couverte, en droit ou en pratique, par les dispositifs formels : droit commercial, déclaration des activités économiques, impôt sur le revenu, législation du travail, sécurité sociale (résolution de la vingt et unième Conférence internationale des statisticiens du travail, 2023, § 56). Elle comprend notamment les salariés dont la relation d'emploi n'est pas, en pratique, formellement reconnue par l'employeur ou ne donne pas un accès effectif à ces dispositifs.",
  "source": "Résolution sur les statistiques de l'économie informelle (2023), § 56",
  "terme": "Emploi informel"
 },
 "enquete-mixte": {
  "autre": "المسح المختلط للأسر والمؤسسات",
  "definition": "Enquête en deux phases : une enquête auprès des ménages repère les entreprises du secteur informel et leurs propriétaires ; une seconde enquête interroge tout ou partie de ces propriétaires sur leur entreprise. La première phase sert de base de sondage et couvre les unités quels que soient leur taille, leur activité et leur lieu de travail (résolution de la 15e Conférence internationale des statisticiens du travail, 1993, § 25). Les enquêtes « 1-2-3 » en sont une forme.",
  "source": "Résolution concernant les statistiques de l'emploi dans le secteur informel, adoptée par la quinzième Conférence internationale des statisticiens du travail (janvier 1993), § 25",
  "terme": "Enquête mixte ménages-entreprises"
 },
 "entreprise-individuelle-menage": {
  "autre": "المؤسسة الفردية التابعة للأسرة",
  "definition": "Unité qui produit des biens ou des services sans constituer une personne morale distincte du ménage ou des membres du ménage auxquels elle appartient, et sans tenir un ensemble complet de comptes, bilan compris, qui sépare ses activités de production des autres activités de ses propriétaires (résolution de la 15e Conférence internationale des statisticiens du travail, 1993, § 7, au sens du Système de comptabilité nationale). Elle peut appartenir à un seul membre d'un ménage, à plusieurs membres du même ménage ou à des membres de ménages différents associés. Le secteur informel est formé de telles entreprises.",
  "source": "Résolution concernant les statistiques de l'emploi dans le secteur informel, adoptée par la quinzième Conférence internationale des statisticiens du travail (janvier 1993), § 7",
  "terme": "Entreprise individuelle de ménage"
 },
 "methode-residuelle": {
  "autre": "طريقة الرصيد المتبقّي",
  "definition": "Estimation indirecte qui retranche de l'emploi total, mesuré par un recensement ou une enquête auprès des ménages, l'emploi enregistré, mesuré par les recensements ou enquêtes d'établissements, les affiliations à la sécurité sociale ou les fichiers fiscaux. Le solde approche l'emploi informel ou l'emploi dans le secteur informel selon les catégories comparées ; il compte des emplois et non des personnes, et varie avec le critère d'enregistrement retenu (manuel de l'OIT Measuring informality, 2013, § 3.45 à 3.48).",
  "source": "Measuring informality: A statistical manual on the informal sector and informal employment, § 3.45-3.48",
  "terme": "Méthode du solde"
 },
 "mimic": {
  "acronyme": "MIMIC",
  "autre": "نموذج الأسباب المتعدّدة والمؤشرات المتعدّدة",
  "definition": "Modèle d'équations structurelles qui traite l'économie souterraine comme une variable non observée : il la relie d'une part à des causes observées (poids des impôts directs, taille de l'État, réglementation, chômage…), d'autre part à des indicateurs observés (monnaie en circulation, taux d'activité, croissance de la population active). Le modèle ne donne qu'un indice relatif ; un calage sur une estimation tirée d'une autre méthode est nécessaire pour obtenir un niveau en part du PIB (Schneider, Buehn et Montenegro, 2010, p. 6-10 et 13).",
  "source": "Shadow Economies All over the World: New Estimates for 162 Countries from 1999 to 2007, p. 6-10 et 13",
  "terme": "Modèle à causes multiples et indicateurs multiples"
 },
 "secteur-informel": {
  "autre": "القطاع غير المنظم",
  "definition": "Ensemble des unités économiques qui produisent des biens et des services destinés principalement au marché, pour en tirer un revenu ou un profit, sans être reconnues par les pouvoirs publics comme producteurs marchands distincts. Ces entreprises individuelles de ménages cumulent cinq caractères : elles ne sont ni détenues ni contrôlées par l'État, n'ont pas de personnalité juridique distincte de leurs propriétaires, ne tiennent pas une comptabilité complète à des fins fiscales, ne sont pas inscrites à un registre public et n'emploient aucun salarié à emploi formel (résolution de la 21e Conférence internationale des statisticiens du travail, 2023, § 40). La résolution de 1993 retenait le non-enregistrement ou une taille inférieure à un seuil d'emploi (§ 8 et 9). L'INS retient les unités qui produisent pour le marché sans identifiant fiscal, ou avec un identifiant fiscal mais sans comptabilité à déposer chaque année auprès des services fiscaux (note sur l'emploi informel de 2019, p. 6).",
  "source": "Résolution sur les statistiques de l'économie informelle (2023), § 40",
  "terme": "Secteur informel"
 },
 "travail-informel": {
  "autre": "العمل غير المنظم بمفهومه الواسع",
  "definition": "Activités productives de personnes qui ne sont pas couvertes, en droit ou en pratique, par les dispositifs formels. Le travail informel comprend l'emploi informel et, au-delà, la production pour usage final propre, le bénévolat, le stage non rémunéré et les autres formes de travail, lorsqu'elles échappent à ces dispositifs (résolution de la 21e Conférence internationale des statisticiens du travail, 2023, § 53).",
  "source": "Résolution sur les statistiques de l'économie informelle (2023), § 53",
  "terme": "Travail informel"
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
