// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "autorisation-de-transport": {
  "autre": "رخصة النقل",
  "definition": "Acte administratif préalable requis pour exercer une activité de transport public de personnes ou de marchandises pour compte d'autrui. Centralisée au ministre chargé des transports par la loi n° 85-77 de 1985, l'autorisation est décentralisée en 1993 et 1996 vers le président de la commune (périmètre communal) et le gouverneur (gouvernorat), le ministre restant compétent au-delà ; la loi n° 2004-33 de 2004 la maintient pour le transport non régulier.",
  "source": "Loi n° 2004-33 du 19 avril 2004, art. 17-24",
  "terme": "Autorisation de transport"
 },
 "autorite-regionale-organisatrice": {
  "autre": "السلطة الجهوية لتنظيم النقل البري",
  "definition": "Autorité instituée par la loi n° 2004-33 du 19 avril 2004 à côté de l'État pour organiser et contrôler le transport urbain et régional de personnes dans le cadre des plans de développement ; le gouverneur en exerce les missions dans la limite de ses compétences. L'État garde les plans directeurs, le financement des infrastructures, la fixation des tarifs et le transport interurbain.",
  "source": "Loi n° 2004-33 du 19 avril 2004, art. 4-7",
  "terme": "Autorité régionale organisatrice des transports terrestres"
 },
 "cahier-des-charges": {
  "autre": "كرّاس الشروط",
  "definition": "Acte approuvé par décret qui fixe les conditions d'exécution d'un service de transport et les obligations de service public mises à la charge de l'opérateur, en contrepartie desquelles peut s'ouvrir un droit à compensation. Le cahier des charges des chemins de fer (décret n° 2001-2621 du 9 novembre 2001) plafonne les tarifs et impose des obligations de service public ; la loi n° 2004-33 y soumet aussi le transport de marchandises pour compte d'autrui et la location de véhicules.",
  "source": "Décret n° 2001-2621 du 9 novembre 2001",
  "terme": "Cahier des charges"
 },
 "concession-autoroutiere": {
  "autre": "لزمة الطريق السيّارة",
  "definition": "Convention par laquelle l'État confie à un opérateur la construction et l'exploitation d'un tronçon autoroutier, sur le domaine public routier, contre perception d'un péage, selon les formes du décret n° 87-654 du 20 avril 1987. Le régime autoroutier bascule en 1995 de la construction directe sur fonds publics à la concession à péage.",
  "source": "Décret n° 87-654 du 20 avril 1987",
  "terme": "Concession autoroutière"
 },
 "contrat-de-performance": {
  "autre": "عقد أداء",
  "definition": "Contrat pluriannuel rattaché au budget par objectifs, signé entre le ministre et le dirigeant d'un établissement public pour une période bornée, qui programme des indicateurs de performance (rentabilité, emploi) plutôt qu'un plan de concours financiers. Distinct du contrat-programme, qui procède du régime des entreprises publiques (loi n° 89-9). La Société du port d'Enfidha en est liée pour 2022-2025.",
  "terme": "Contrat de performance"
 },
 "contrat-programme": {
  "autre": "عقد البرنامج",
  "definition": "Convention pluriannuelle par laquelle l'État et une entreprise ou un établissement public arrêtent les objectifs d'exploitation et d'investissement de l'organisme et les concours financiers de l'État, dans le cadre du régime des participations et entreprises publiques (loi n° 89-9 du 1er février 1989) ; le ministère de tutelle et l'organisme la signent. Pour les caisses de sécurité sociale, elle est arrêtée par le conseil d'administration et approuvée par la tutelle (décret n° 2000-1902 pour la CNSS ; décret n° 2005-321 pour la CNAM) ; pour les opérateurs de transport, elle fixe objectifs, moyens et concours.",
  "source": "Loi n° 89-9 du 1er février 1989",
  "terme": "Contrat-programme"
 },
 "credits-de-paiement": {
  "autre": "اعتمادات الدفع",
  "definition": "Crédits qui permettent d'ordonnancer les dépenses dans l'année ; ceux qui ne sont pas employés à la fin de l'année sont annulés.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 22",
  "terme": "Crédits de paiement"
 },
 "domaine-public-routier": {
  "autre": "الملك العمومي للطرقات",
  "definition": "Ensemble des routes et autoroutes appartenant à l'État, classées par la loi n° 86-17 du 7 mars 1986 (autoroutes, routes à grande circulation ou nationales, routes régionales, routes locales) ; son occupation peut être concédée. C'est le cadre domanial commun à la route et à l'autoroute.",
  "source": "Loi n° 86-17 du 7 mars 1986",
  "terme": "Domaine public routier"
 },
 "fonds-developpement-autoroutes": {
  "autre": "صندوق تنمية الطرقات السيّارة",
  "definition": "Compte spécial du Trésor institué par la loi de finances pour 1999 (art. 16 et 17) pour financer la réalisation des projets autoroutiers, alimenté par le produit des opérations de privatisation revenant à l'État et ordonnancé par le ministre chargé de l'équipement. Supprimé par la loi de finances pour 2019 (art. 10), qui en verse les reliquats au budget de l'État ; il aura vécu des gestions 1999 à 2018.",
  "source": "Loi n° 98-111 du 28 décembre 1998, art. 16 et 17",
  "terme": "Fonds de développement des autoroutes"
 },
 "mission-budgetaire": {
  "autre": "المهمة",
  "definition": "Ensemble de programmes qui concourent à des politiques publiques déterminées, et des crédits mis à la disposition de chaque chef de mission.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 1er",
  "terme": "Mission budgétaire"
 },
 "obligation-service-public": {
  "autre": "موجبات المرفق العمومي",
  "definition": "Sujétion mise à la charge d'un opérateur de transport — maintien de dessertes déficitaires, tarifs réduits, gratuités — dans l'intérêt général, qu'il n'assumerait pas dans son seul intérêt commercial. Le cahier des charges des chemins de fer de 2001 en ouvre la contrepartie : un droit à compensation du déficit des lignes de banlieue, des tarifs réduits et des gratuités (art. 19 à 21 et 27).",
  "source": "Décret n° 2001-2621 du 9 novembre 2001, art. 19-21 et 27",
  "terme": "Obligation de service public"
 },
 "programme-budgetaire": {
  "autre": "البرنامج",
  "definition": "Politique publique déterminée relevant d'une mission, qui regroupe un ensemble homogène de sous-programmes et d'activités sous la conduite d'un chef de programme.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 1er",
  "terme": "Programme budgétaire"
 },
 "rapport-annuel-performance": {
  "acronyme": "RAP",
  "autre": "التقرير السنوي للأداء",
  "definition": "Document qui fait ressortir la performance réalisée au regard des objectifs et des indicateurs du projet annuel de performance de la même année.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 1er",
  "terme": "Rapport annuel de performance"
 },
 "transport-urbain-regional-interurbain": {
  "autre": "النقل الحضري والجهوي وبين المدن",
  "definition": "Les trois périmètres emboîtés que distingue la loi n° 2004-33 du 19 avril 2004 : le transport urbain, à l'intérieur du périmètre de transport urbain assimilé au territoire communal ; le transport régional, au-delà de l'urbain, dans la compétence de l'autorité régionale organisatrice ; le transport interurbain, pour le reste, organisé par l'État.",
  "source": "Loi n° 2004-33 du 19 avril 2004, art. 13-14",
  "terme": "Transport urbain, régional et interurbain"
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
