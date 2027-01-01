// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "autonomie-budgetaire": {
  "autre": "الاستقلالية في الميزانية",
  "definition": "Capacité d'une collectivité de décider seule des catégories, de la quantité et de la qualité des prestations qu'elle offre à ses résidents ; elle porte sur les dépenses, et les compétences dévolues en sont le véritable espace.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 68",
  "terme": "Autonomie budgétaire"
 },
 "autonomie-financiere": {
  "autre": "الاستقلالية المالية",
  "definition": "Situation d'une collectivité qui obtient par ses propres moyens les ressources dont elle a besoin, sans dépendre d'autres collectivités ; elle prend en compte toutes les ressources propres. L'autonomie fiscale, plus étroite, ne prend en compte que les impôts et les taxes.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 68",
  "terme": "Autonomie financière"
 },
 "capacite-emprunt": {
  "autre": "طاقة التداين",
  "definition": "Nouvel emprunt que le compte de fonctionnement d'une collectivité peut supporter : l'épargne nette, diminuée des coûts récurrents qu'entraîne l'investissement et augmentée des recettes qu'il procure, rapportée à la somme du taux d'intérêt et du taux d'amortissement.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 82-83",
  "terme": "Capacité d'emprunt"
 },
 "code-fiscalite-locale": {
  "autre": "مجلة الجباية المحلية",
  "definition": "Code promulgué par la loi n° 97-11 du 3 février 1997 et entré en vigueur le 1er janvier 1997, qui régit les droits et redevances perçus au profit des collectivités locales. Il compte huit chapitres, un par prélèvement : taxe sur les immeubles bâtis, taxe sur les terrains non bâtis, taxe sur les établissements à caractère industriel, commercial ou professionnel, taxe hôtelière, taxe sur les spectacles, contribution des propriétaires riverains, droit de licence sur les débits de boissons, et taxes et redevances diverses.",
  "source": "Loi n° 97-11 du 3 février 1997, art. 1-3",
  "terme": "Code de la fiscalité locale"
 },
 "collectivite-locale": {
  "autre": "الجماعة المحلية",
  "definition": "Entité publique territoriale qui exerce, par des organes élus et sur un budget propre, une part des affaires publiques au profit de ses résidents.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 16-18",
  "terme": "Collectivité locale"
 },
 "competences-partagees": {
  "autre": "الصلاحيات المشتركة",
  "definition": "Dans le code des collectivités locales de 2018, compétences que la collectivité exerce avec l'autorité centrale, en coordination et en coopération avec elle, selon des conditions renvoyées à une loi.",
  "source": "Loi organique n° 2018-29 du 9 mai 2018, art. 13 et 15",
  "terme": "Compétences partagées"
 },
 "competences-propres": {
  "autre": "الصلاحيات الذاتية",
  "definition": "Dans le code des collectivités locales de 2018, compétences que la collectivité exerce seule et de façon exclusive, sous réserve des cas prévus par le code.",
  "source": "Loi organique n° 2018-29 du 9 mai 2018, art. 13-14",
  "terme": "Compétences propres"
 },
 "competences-transferees": {
  "autre": "الصلاحيات المنقولة",
  "definition": "Dans le code des collectivités locales de 2018, compétences que l'autorité centrale transfère à la collectivité par la loi, avec les crédits et les moyens proportionnés aux charges qu'elles entraînent.",
  "source": "Loi organique n° 2018-29 du 9 mai 2018, art. 13 et 16",
  "terme": "Compétences transférées"
 },
 "comptable-public": {
  "autre": "محاسب الجماعة المحلية",
  "definition": "Agent de l'État chargé seul des encaissements et des paiements d'une collectivité locale ; il contrôle la légalité des dépenses, non leur opportunité.",
  "source": "Loi organique n° 2018-29 du 9 mai 2018, art. 129 et 186",
  "terme": "Comptable public"
 },
 "compte-financier": {
  "autre": "الحساب المالي",
  "definition": "Document qui retrace l'exécution du budget d'une collectivité locale à la clôture de l'exercice, arrêté par son conseil.",
  "source": "Loi n° 75-35 du 14 mai 1975, art. 25",
  "terme": "Compte financier"
 },
 "conseil-local": {
  "autre": "المجلس المحلي",
  "definition": "Conseil élu au niveau de la délégation, considéré comme une collectivité locale, qui délibère sur les projets de plans de développement locaux.",
  "source": "Loi organique n° 2025-4 du 12 mars 2025, art. 1 et 7",
  "terme": "Conseil local"
 },
 "conseil-superieur-collectivites-locales": {
  "autre": "المجلس الأعلى للجماعات المحلية",
  "definition": "Instance nationale formée de présidents de collectivités, consultée obligatoirement sur les projets de loi qui intéressent les collectivités locales, notamment leurs finances.",
  "source": "Loi organique n° 2018-29 du 9 mai 2018, art. 47-60",
  "terme": "Conseil supérieur des collectivités locales"
 },
 "contribution-fnah": {
  "autre": "المساهمة لفائدة الصندوق الوطني لتحسين السكن",
  "definition": "Contribution due par les redevables de la taxe sur les immeubles bâtis pour les immeubles d'habitation, égale à 4 % de l'assiette de cette taxe et recouvrée selon ses règles, au profit du Fonds national d'amélioration de l'habitat, fonds spécial du Trésor.",
  "source": "Loi n° 2004-90 du 31 décembre 2004, art. 13",
  "terme": "Contribution au profit du Fonds national d'amélioration de l'habitat"
 },
 "cpscl": {
  "acronyme": "CPSCL",
  "autre": "صندوق القروض ومساعدة الجماعات المحلية",
  "definition": "Caisse dotée de la personnalité civile et de l'autonomie financière, issue en 1976 de la transformation de la caisse des prêts aux communes de 1902 par la loi n° 75-37 du 14 mai 1975. Elle consent aux collectivités locales des prêts d'investissement, des subventions et des bonifications d'intérêts, sur une part du fonds commun, les remboursements de ses prêts et ses emprunts.",
  "source": "Loi n° 75-37 du 14 mai 1975, art. 1-4",
  "terme": "Caisse des prêts et de soutien des collectivités locales"
 },
 "decentralisation": {
  "autre": "اللامركزية",
  "definition": "Transfert d'autorité et de responsabilités — compétences, tâches et fonctions — du gouvernement central vers des gouvernements et des autorités de niveau intermédiaire ou local, ou vers des organismes presque autonomes. Elle prend deux formes, la délégation et la dévolution ; la déconcentration, qui laisse les compétences au centre, n'en est pas une.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 17",
  "terme": "Décentralisation"
 },
 "deconcentration": {
  "autre": "اللامحورية",
  "definition": "Organisation dans laquelle l'État central conserve ses responsabilités et ses compétences, mais les fait exécuter par des antennes régionales ou locales qui lui sont hiérarchiquement subordonnées, sans marge de manœuvre.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 17",
  "terme": "Déconcentration"
 },
 "delegation-competences": {
  "autre": "تفويض الصلاحيات",
  "definition": "Transfert de compétences aux collectivités assorti de normes ou de standards fixés par l'échelon central, que la collectivité doit respecter ; elle ne choisit que les modalités de mise en œuvre et supporte, en principe, le coût de ce qu'elle offre au-delà de la norme.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 17-18",
  "terme": "Délégation de compétences"
 },
 "delegation-speciale": {
  "autre": "النيابة الخصوصية",
  "definition": "Organe nommé par décret qui remplit les fonctions d'un conseil municipal dissous ou démissionnaire, ou celles du conseil d'une commune nouvellement créée, jusqu'à l'élection d'un nouveau conseil.",
  "source": "Loi n° 75-33 du 14 mai 1975, art. 13",
  "terme": "Délégation spéciale"
 },
 "depenses-obligatoires": {
  "autre": "النفقات الإجبارية",
  "definition": "Dépenses que la loi impose d'inscrire au budget d'une collectivité locale, telles que la rémunération du personnel ou les annuités d'emprunt ; elles peuvent être inscrites d'office.",
  "source": "Loi n° 75-35 du 14 mai 1975, art. 10",
  "terme": "Dépenses obligatoires"
 },
 "desequilibre-vertical": {
  "autre": "الاختلال العمودي",
  "definition": "Discordance, commune à toutes les collectivités, entre les ressources qui leur sont attribuées et les tâches qui leur sont confiées ; elle tient à la répartition entre niveaux de gouvernement, à la différence des déséquilibres propres à une collectivité.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 65 et 197",
  "terme": "Déséquilibre vertical"
 },
 "devolution-competences": {
  "autre": "إسناد الصلاحيات الذاتية",
  "definition": "Attribution aux collectivités de compétences propres, exercées avec les pleins pouvoirs et sans tutelle d'un échelon supérieur, ce qui suppose qu'elles disposent de ressources propres, notamment fiscales, à hauteur de ces compétences.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 17",
  "terme": "Dévolution de compétences"
 },
 "discipline-budgetaire": {
  "autre": "الانضباط في الميزانية",
  "definition": "Situation dans laquelle une loi impose aux collectivités des règles contraignantes sur le résultat de leur budget et de leurs comptes ; elle se distingue de la responsabilité budgétaire, attitude spontanément prudente des élus qui visent l'équilibre sans règle extérieure.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 81",
  "terme": "Discipline budgétaire"
 },
 "district": {
  "autre": "الإقليم",
  "definition": "Collectivité locale regroupant plusieurs gouvernorats, chargée de l'intégration et de la complémentarité du développement entre les zones qui la composent ; son conseil est élu par les membres d'autres conseils.",
  "source": "Décret n° 2023-589 du 21 septembre 2023, art. 1",
  "terme": "District"
 },
 "effort-fiscal": {
  "autre": "المجهود الجبائي",
  "definition": "Taux qu'une collectivité applique à ses propres bases d'imposition ; le taux moyen national est l'effort fiscal moyen. Un produit fiscal élevé n'est pas nécessairement le signe d'un effort élevé.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 251-252",
  "terme": "Effort fiscal"
 },
 "emprunt": {
  "autre": "الاقتراض",
  "definition": "Pour une collectivité, moyen de paiement des investissements et non revenu : il devra être remboursé par un excédent de recettes ou par l'impôt futur.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 28 et 66",
  "terme": "Emprunt"
 },
 "epargne-nette": {
  "autre": "الادّخار الصافي",
  "definition": "Excédent du compte de fonctionnement après paiement des intérêts de la dette et de l'amortissement des investissements existants.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 83",
  "terme": "Épargne nette"
 },
 "equilibre-reel": {
  "autre": "التوازن الحقيقي للميزانية",
  "definition": "Exigence que les autorisations de dépenses et les prévisions de recettes du budget local soient présentées et votées en équilibre, compte tenu des engagements antérieurs ; la loi ne la définit pas davantage.",
  "source": "Loi n° 75-35 du 14 mai 1975, art. 16",
  "terme": "Équilibre réel"
 },
 "faute-de-gestion": {
  "autre": "خطأ التصرّف",
  "definition": "Manquement d'un ordonnateur aux règles d'exécution du budget local, notamment l'engagement de dépenses au-delà des recettes réalisées ; il engage sa responsabilité.",
  "source": "Loi organique n° 2007-65 du 18 décembre 2007, art. 1",
  "terme": "Faute de gestion"
 },
 "flexibilite-fiscale": {
  "autre": "المرونة الجبائية",
  "definition": "Régime dans lequel une collectivité ne décide que du taux ou du coefficient d'un impôt, les autres éléments étant identiques pour toutes les collectivités ; les systèmes de centimes additionnels en relèvent.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 68 et 154",
  "terme": "Flexibilité fiscale"
 },
 "fonds-commun-collectivites-locales": {
  "acronyme": "FCCL",
  "autre": "المال المشترك للجماعات المحلية",
  "definition": "Fonds spécial du Trésor institué par la loi n° 75-36 du 14 mai 1975, à compter du 1er janvier 1976, qui répartit entre les conseils de gouvernorat, puis conseils régionaux, et les communes une dotation annuelle globale, selon des critères fixés par la loi ; une part en est mise en réserve. Alimenté d'abord par des parts d'impôts d'État, puis à partir de 1987 par une subvention du budget de l'État, il est supprimé par la loi de finances pour 2018.",
  "source": "Loi n° 75-36 du 14 mai 1975, art. 1-3",
  "terme": "Fonds commun des collectivités locales"
 },
 "haute-instance-finances-locales": {
  "autre": "الهيئة العليا للمالية المحلية",
  "definition": "Instance placée sous la supervision du Conseil supérieur des collectivités locales, qui propose les ressources transférables aux collectivités et leurs critères de répartition, évalue le coût des transferts de compétences et suit l'endettement local.",
  "source": "Loi organique n° 2018-29 du 9 mai 2018, art. 61-65",
  "terme": "Haute instance des finances locales"
 },
 "impot-exclusif": {
  "autre": "الأداء الحصري",
  "definition": "Impôt dont un seul niveau de gouvernement exploite l'assiette et perçoit l'intégralité du produit.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 153",
  "terme": "Impôt exclusif"
 },
 "impot-local": {
  "autre": "الأداء المحلي",
  "definition": "Prélèvement obligatoire perçu au profit d'une collectivité, sans contrepartie pour le contribuable et sans affectation : son produit va au compte général de la collectivité. C'est la définition de l'impôt en finances publiques, appliquée à la collectivité locale.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 152",
  "terme": "Impôt local"
 },
 "impot-partage": {
  "autre": "الأداء المشترك",
  "definition": "Impôt dont plusieurs échelons de gouvernement exploitent la même assiette, chacun pouvant, le cas échéant, choisir son taux.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 153-154",
  "terme": "Impôt partagé"
 },
 "libre-administration": {
  "autre": "التدبير الحر",
  "definition": "Droit et capacité effective, pour les collectivités, de régler et de gérer une part importante des affaires publiques au profit de leurs résidents, par des conseils élus au suffrage direct et universel ; il limite la tutelle de l'État central.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 16 et 18",
  "terme": "Libre administration"
 },
 "ordonnateur": {
  "autre": "آمر قبض وصرف",
  "definition": "Autorité qui ordonne les recettes et les dépenses d'un budget ; pour une collectivité locale et pour les conseils locaux, régionaux et de districts, son président.",
  "source": "Loi organique n° 2025-4 du 12 mars 2025, art. 5",
  "terme": "Ordonnateur"
 },
 "part-aux-recettes": {
  "autre": "المناب من محصول الأداءات",
  "definition": "Fraction fixe du produit d'un impôt dont l'échelon supérieur fixe l'assiette et le taux et qu'il encaisse, attribuée aux collectivités ; elle se répartit entre elles selon l'origine du produit ou selon une clé de répartition, qui peut viser à réduire les écarts de potentiel fiscal.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 154",
  "terme": "Part aux recettes"
 },
 "patrimoine-financier": {
  "autre": "الملك المالي",
  "definition": "Capitaux et immeubles qu'une collectivité détient à titre privé, qui ne sont pas nécessaires à la production des services et pourraient être vendus ; il s'oppose au patrimoine administratif, qui sert à produire les services et n'a pas de valeur de marché.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 64",
  "terme": "Patrimoine financier"
 },
 "perequation-besoins": {
  "autre": "تعديل الحاجيات",
  "definition": "Péréquation qui compense les écarts de besoins ou de coûts par rapport à la norme, selon des critères démographiques, géographiques ou topographiques liés à la dépense.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 201 et 252",
  "terme": "Péréquation des besoins"
 },
 "perequation-financiere": {
  "autre": "التعديل المالي",
  "definition": "Transfert qui compense les disparités entre collectivités échappant à leur contrôle — d'assiette fiscale, de besoins ou de coûts —, en application du principe de solidarité. Elle est verticale lorsque le fonds est doté par le seul gouvernement central, horizontale lorsque les collectivités au potentiel fiscal supérieur à la moyenne y contribuent.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 20-21 et 252",
  "terme": "Péréquation financière"
 },
 "perequation-ressources": {
  "autre": "تعديل الموارد",
  "definition": "Péréquation qui réduit les écarts de potentiel fiscal, en donnant davantage aux collectivités dont la base d'imposition est inférieure à la moyenne.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 201 et 252",
  "terme": "Péréquation des ressources"
 },
 "potentiel-fiscal": {
  "autre": "الطاقة الجبائية",
  "definition": "Produit fiscal qu'une collectivité collecterait si elle appliquait à ses bases d'imposition le taux moyen national.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 252",
  "terme": "Potentiel fiscal"
 },
 "pouvoir-reglementaire-local": {
  "autre": "السلطة الترتيبية",
  "definition": "Pouvoir du conseil d'une collectivité locale de prendre des règlements dans les limites de son territoire et de ses compétences ; il peut en déléguer une part à son président.",
  "source": "Loi organique n° 2018-29 du 9 mai 2018, art. 25-28",
  "terme": "Pouvoir réglementaire local"
 },
 "prix-reference-m2": {
  "autre": "الثمن المرجعي للمتر المربع المبني",
  "definition": "Prix au mètre carré de superficie couverte sur lequel est calculée l'assiette de la taxe sur les immeubles bâtis. Un décret en fixe, pour chacune des quatre catégories de superficie couverte, un minimum et un maximum ; dans ces limites, la collectivité locale le fixe par arrêté motivé, selon les services rendus.",
  "source": "Loi n° 97-11 du 3 février 1997, art. 4",
  "terme": "Prix de référence du mètre carré couvert"
 },
 "redevance-utilisation": {
  "autre": "معلوم الاستعمال",
  "definition": "Prix d'un service rendu, proportionné à l'avantage que l'usager en retire, affecté à la tâche qu'il finance et plafonné à son coût total ; un excédent durable serait un impôt déguisé.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 152-153",
  "terme": "Redevance d'utilisation"
 },
 "regle-d-or": {
  "autre": "القاعدة الذهبية",
  "definition": "Règle d'équilibre budgétaire qui, dans la forme dite « revisitée », combine l'équilibre du compte de fonctionnement, service de la dette compris, et le financement des investissements selon l'utilisation : seuls les investissements peuvent être financés par l'emprunt, remboursé sur leur durée d'utilisation, au rythme de leur amortissement.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 28 et 82",
  "terme": "Règle d'or"
 },
 "reserve-fonds-commun": {
  "autre": "مدّخر المال المشترك",
  "definition": "Part des ressources du fonds commun des collectivités locales qui n'est pas répartie selon les critères généraux, appelée « solde » par la loi de 1975 : 25 % jusqu'en 2006, puis 18 % à partir de 2007. Ses parts étaient fixées par la loi jusqu'en 1991, puis attribuées par décret entre la commune de Tunis, les communes sièges de gouvernorat, la caisse de prêts et de soutien et d'autres bénéficiaires.",
  "source": "Loi n° 75-36 du 14 mai 1975, art. 3",
  "terme": "Réserve du fonds commun"
 },
 "ressources-propres": {
  "autre": "الموارد الذاتية",
  "definition": "Ressources qu'une collectivité obtient par ses propres moyens : ses impôts, exclusifs ou partagés, ses redevances d'utilisation et le rendement de son patrimoine. Elles s'opposent aux ressources transférées par l'État.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 65 et 68",
  "terme": "Ressources propres"
 },
 "souverainete-fiscale": {
  "autre": "السيادة الجبائية",
  "definition": "Pouvoir d'une collectivité de définir le cercle des assujettis, l'assiette, le mode de calcul et le barème des taux d'un impôt. Elle est totale si la collectivité fixe tous ces éléments, partielle si elle n'en fixe qu'une partie ; la fiscalité obligatoire ne lui en laisse aucun.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 68 et 153-154",
  "terme": "Souveraineté fiscale"
 },
 "subsidiarite": {
  "autre": "التفريع",
  "definition": "Principe selon lequel l'exercice des responsabilités publiques incombe, de façon générale, aux autorités les plus proches des citoyens et les plus à même de les remplir, compte tenu de l'ampleur et de la nature de la tâche et des exigences d'efficacité et d'économie.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 16 et 19-20",
  "terme": "Subsidiarité"
 },
 "subvention-conditionnelle": {
  "autre": "المنحة المشروطة",
  "definition": "Transfert dont le montant varie avec la dépense subventionnée, ou avec la part que la collectivité bénéficiaire est prête à y consacrer.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 202",
  "terme": "Subvention conditionnelle"
 },
 "subvention-forfaitaire": {
  "autre": "المنحة الجزافية",
  "definition": "Transfert d'un montant fixe, indépendant de la participation de la collectivité bénéficiaire.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 202",
  "terme": "Subvention forfaitaire"
 },
 "subvention-globale": {
  "autre": "المنحة الشاملة",
  "definition": "Transfert dont le montant est à la libre disposition de la collectivité qui le reçoit.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 201",
  "terme": "Subvention globale"
 },
 "subvention-rationnee": {
  "autre": "المنحة المحدودة",
  "definition": "Transfert puisé dans une enveloppe limitée, dit à guichet fermé, ce qui oblige à fixer des critères de sélection des demandes. La subvention non rationnée, à guichet ouvert, est due dès que ses conditions sont remplies, quelle que soit la situation financière de celui qui la verse.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 203",
  "terme": "Subvention rationnée"
 },
 "subvention-specifique": {
  "autre": "المنحة الخصوصية",
  "definition": "Transfert affecté à une tâche ou à une dépense désignée par la collectivité qui le verse.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 201-202",
  "terme": "Subvention spécifique"
 },
 "taux-autonomie-financiere": {
  "autre": "نسبة الاستقلالية المالية",
  "definition": "Part des recettes propres d'une collectivité dans le total des ressources dont elle peut disposer, hors emprunt.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 68",
  "terme": "Taux d'autonomie financière"
 },
 "taux-de-facturation": {
  "autre": "نسبة الإصدار",
  "definition": "Rapport entre le montant effectivement facturé au titre d'un impôt et le produit que rapporterait sa base exploitée de manière efficace.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 79",
  "terme": "Taux de facturation"
 },
 "taux-de-recouvrement": {
  "autre": "نسبة الاستخلاص",
  "definition": "Rapport entre le montant effectivement encaissé au titre d'un impôt et le montant facturé.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 79",
  "terme": "Taux de recouvrement"
 },
 "taxe-etablissements": {
  "acronyme": "TCL",
  "autre": "المعلوم على المؤسسات ذات الصبغة الصناعية أو التجارية أو المهنية",
  "definition": "Taxe due au profit des collectivités locales par les personnes soumises à l'impôt sur le revenu au titre des bénéfices industriels et commerciaux ou des bénéfices non commerciaux et par les personnes morales soumises à l'impôt sur les sociétés, même exonérées de ces impôts. Assise à l'origine sur le chiffre d'affaires brut local, au taux de 0,2 %, elle ne peut être inférieure à un minimum calculé sur la superficie couverte des locaux exploités.",
  "source": "Loi n° 97-11 du 3 février 1997, art. 35-38",
  "terme": "Taxe sur les établissements à caractère industriel, commercial ou professionnel"
 },
 "taxe-finances-publiques": {
  "autre": "الرسم (بمفهوم المالية العمومية)",
  "definition": "Prélèvement obligatoire qu'une collectivité perçoit comme fournisseur exclusif de l'accès à un service ; il n'est dû que par celui qui demande l'accès, va au budget général sans affectation, et son montant ne dépend ni du volume ni du coût de la prestation. Les textes emploient souvent « taxe » dans un autre sens.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 152",
  "terme": "Taxe (au sens des finances publiques)"
 },
 "taxe-hoteliere": {
  "autre": "المعلوم على النزل",
  "definition": "Taxe due au profit des collectivités locales par les exploitants des établissements touristiques, au taux de 2 % de leur chiffre d'affaires brut global. Ces établissements sont exonérés de la taxe sur les établissements à caractère industriel, commercial ou professionnel et de la taxe sur les immeubles bâtis.",
  "source": "Loi n° 97-11 du 3 février 1997, art. 41-43",
  "terme": "Taxe hôtelière"
 },
 "taxe-immeubles-batis": {
  "acronyme": "TIB",
  "autre": "المعلوم على العقارات المبنية",
  "definition": "Taxe annuelle, due au 1er janvier par le propriétaire d'un immeuble bâti situé dans une zone relevant d'une collectivité locale, sauf si l'immeuble est affecté à une activité soumise à la taxe sur les établissements ou à la taxe hôtelière. Son assiette est égale à 2 % du prix de référence du mètre carré couvert multiplié par la superficie couverte ; son taux, de 8 à 14 %, croît avec le nombre de services dont bénéficie l'immeuble.",
  "source": "Loi n° 97-11 du 3 février 1997, art. 1-5",
  "terme": "Taxe sur les immeubles bâtis"
 },
 "taxe-terrains-non-batis": {
  "acronyme": "TNB",
  "autre": "المعلوم على الأراضي غير المبنية",
  "definition": "Taxe annuelle due par le propriétaire d'un terrain non bâti situé dans une zone relevant d'une collectivité locale, au taux de 0,3 % de la valeur vénale réelle du terrain ou, à défaut, selon un tarif au mètre carré fixé par décret pour chaque zone du plan d'aménagement urbain, selon sa densité.",
  "source": "Loi n° 97-11 du 3 février 1997, art. 30-33",
  "terme": "Taxe sur les terrains non bâtis"
 },
 "transfert-financier": {
  "autre": "التحويلات المالية",
  "definition": "Ressource versée par un niveau de gouvernement à un autre. Selon leur objectif, les transferts financent les tâches déléguées, incitent, corrigent les effets de débordement ou assurent la péréquation.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 195-198",
  "terme": "Transfert financier"
 },
 "tutelle": {
  "autre": "سلطة الإشراف",
  "definition": "Contrôle qu'exerce l'échelon central sur les décisions des collectivités. Il porte sur la légalité de la décision, c'est-à-dire le respect de la procédure, ou sur son opportunité, c'est-à-dire son objet, son contenu et sa priorité ; il s'exerce a priori ou a posteriori.",
  "source": "L'économie politique et institutionnelle de la décentralisation en Tunisie : état des lieux, bilan et enjeux, p. 18-19",
  "terme": "Tutelle"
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
