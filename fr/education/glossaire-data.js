// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
 "abandon-scolaire": {
  "autre": "الانقطاع المدرسي",
  "definition": "Sortie d'un élève de l'école en cours d'année ou à son terme, sans passage ni redoublement ; l'INS publie chaque année le nombre d'abandons au premier cycle de l'enseignement de base public.",
  "source": "INS, Annuaire statistique, éditions successives",
  "terme": "Abandon scolaire"
 },
 "accreditation": {
  "autre": "الاعتماد",
  "definition": "Reconnaissance accordée à l'issue de l'évaluation prévue par la loi n° 2008-19, qui ouvre droit à des crédits budgétaires supplémentaires.",
  "source": "Loi n° 2008-19 du 25 février 2008, art. 41-55",
  "terme": "Accréditation"
 },
 "allocation-supplementaire": {
  "autre": "منحة التكلفة الإضافية",
  "definition": "Complément ajouté à la bourse nationale en Tunisie pour couvrir les frais de fournitures scolaires, égal à une mensualité de la bourse.",
  "source": "Décret n° 2009-3040 du 19 octobre 2009, art. 3",
  "terme": "Allocation supplémentaire"
 },
 "amen-social": {
  "autre": "برنامج الأمان الاجتماعي",
  "definition": "Programme institué par la loi organique n° 2019-10, qui refonde l'assistance autour d'un ciblage par score, d'un transfert monétaire permanent et d'un accès aux soins.",
  "source": "Loi organique n° 2019-10 du 30 janvier 2019, art. 1",
  "terme": "Amen social"
 },
 "animateur-jardins-enfants": {
  "autre": "منشط رياض الأطفال",
  "definition": "Agent d'un corps de la fonction publique affecté aux jardins d'enfants publics ; celui du ministère de la famille, de la femme, de l'enfance et des personnes âgées est régi par le statut particulier du décret n° 2024-721.",
  "source": "Décret n° 2024-721 du 31 décembre 2024",
  "terme": "Animateur des jardins d'enfants"
 },
 "annee-preparatoire": {
  "autre": "السنة التحضيرية",
  "definition": "Dernière année de l'éducation préscolaire, pour les enfants de cinq à six ans, qui prépare au cycle primaire ; la loi d'orientation n° 2002-80 la rattache à l'enseignement de base sans lui appliquer ni la gratuité ni l'obligation scolaire (art. 18).",
  "source": "Loi d'orientation n° 2002-80 du 23 juillet 2002, art. 16-18",
  "terme": "Année préparatoire"
 },
 "apprentissage": {
  "autre": "التدريب المهني",
  "definition": "Formation organisée dans un cadre contractuel entre l'apprenti et l'entreprise, principalement en entreprise, complétée par une formation théorique ; elle est ouverte de quinze à vingt ans, sous un contrat écrit visé par l'administration.",
  "source": "Loi n° 2008-10 du 11 février 2008, art. 15",
  "terme": "Apprentissage"
 },
 "assurance-qualite": {
  "autre": "ضمان الجودة",
  "definition": "Ensemble des procédures d'évaluation de la qualité des établissements et des formations, que la loi n° 2008-19 tient pour un élément fondamental de l'enseignement supérieur.",
  "source": "Loi n° 2008-19 du 25 février 2008, art. 5 et 41-55",
  "terme": "Assurance qualité"
 },
 "baccalaureat": {
  "autre": "البكالوريا",
  "definition": "Diplôme qui sanctionne l'enseignement secondaire, attribué à l'issue d'un examen national organisé en deux sessions, principale et de contrôle, et qui ouvre l'accès à l'enseignement supérieur.",
  "source": "Arrêté du 24 juin 1992, art. 1er-2",
  "terme": "Baccalauréat"
 },
 "baccalaureat-professionnel": {
  "autre": "البكالوريا المهنية",
  "definition": "Diplôme qui sanctionne l'autre filière du deuxième niveau de la formation professionnelle initiale, créé par la loi n° 2008-10 ; il ouvre l'accès au marché du travail et à l'enseignement supérieur dans les spécialités compatibles.",
  "source": "Loi n° 2008-10 du 11 février 2008, art. 9 et 12",
  "terme": "Baccalauréat professionnel"
 },
 "bourse-alternance": {
  "autre": "منحة التداول",
  "definition": "Bourse nationale d'études à l'étranger servie pour un séjour de six mois au plus par an.",
  "source": "Arrêté du 26 octobre 2009, art. 26",
  "terme": "Bourse d'alternance"
 },
 "bourse-hebergement": {
  "autre": "منحة السكن",
  "definition": "Somme mensuelle versée à l'étudiant qui remplit les conditions de l'hébergement universitaire mais n'est pas hébergé faute de place ; elle cesse si une place se libère.",
  "source": "Arrêté du 18 janvier 2016 (hébergement universitaire), art. 6",
  "terme": "Bourse d'hébergement"
 },
 "bourse-integration-universitaire": {
  "autre": "منحة الإدماج الجامعي",
  "definition": "Bourse versée en une seule tranche au nouveau bachelier inscrit dans l'enseignement supérieur public, sous le plafond de revenu de la bourse nationale ; créée par le décret n° 2018-927, l'arrêté du 4 décembre 2018 en fixe les conditions d'attribution et le montant.",
  "source": "Arrêté du 4 décembre 2018",
  "terme": "Bourse d'intégration universitaire"
 },
 "bourse-nationale": {
  "autre": "المنحة الوطنية للدراسات الجامعية",
  "definition": "Bourse mensuelle accordée par l'État, dans la limite des crédits ouverts chaque année, aux étudiants et élèves de l'enseignement supérieur, en Tunisie ou à l'étranger, sous condition de ressources des parents ; en Tunisie, elle est servie dix mois et exclut les bénéficiaires d'un présalaire.",
  "source": "Décret n° 2009-3040 du 19 octobre 2009, art. 3-4",
  "terme": "Bourse nationale d'études universitaires"
 },
 "bourse-scolaire": {
  "autre": "المنحة المدرسية",
  "definition": "Aide accordée à l'élève de l'enseignement secondaire public dont la famille est nécessiteuse, qui couvre une fraction de ses frais de pension ou de demi-pension, jamais ses fournitures ; elle n'a pas de montant en dinars. Depuis 2016, l'office des services scolaires l'attribue.",
  "source": "Décret n° 71-356 du 28 septembre 1971, art. 3",
  "terme": "Bourse scolaire"
 },
 "bourse-specifique": {
  "autre": "المنحة الخصوصية",
  "definition": "Bourse nationale d'études à l'étranger composée de deux éléments, un élément fixe et un élément complémentaire servi sous forme de prêt ; elle va aux domaines de formation prioritaires et oblige, depuis 2001, à exercer trois ans au moins en Tunisie.",
  "source": "Décret n° 2009-3040 du 19 octobre 2009, art. 3",
  "terme": "Bourse spécifique"
 },
 "brevet-technicien-professionnel": {
  "acronyme": "BTP",
  "autre": "شهادة مؤهل التقني المهني",
  "definition": "Diplôme qui sanctionne l'une des deux filières du deuxième niveau de la formation professionnelle initiale ; l'autre est sanctionnée par le baccalauréat professionnel.",
  "source": "Loi n° 2008-10 du 11 février 2008, art. 9",
  "terme": "Brevet de technicien professionnel"
 },
 "brevet-technicien-superieur": {
  "acronyme": "BTS",
  "autre": "شهادة مؤهل التقني السامي",
  "definition": "Diplôme qui sanctionne le troisième niveau de la formation professionnelle initiale, ouvert aux titulaires du baccalauréat professionnel ou du baccalauréat de l'enseignement secondaire.",
  "source": "Loi n° 2008-10 du 11 février 2008, art. 9",
  "terme": "Brevet de technicien supérieur"
 },
 "cadre-general-reference": {
  "autre": "الإطار المرجعي العام",
  "definition": "Cadre fixé par arrêté qui détermine, pour chaque diplôme de la formation professionnelle, le profil de sortie, la durée minimale de formation et la formation générale.",
  "source": "Loi n° 2008-10 du 11 février 2008, art. 52",
  "terme": "Cadre général de référence des diplômes"
 },
 "cantine-scolaire": {
  "autre": "المطعم المدرسي",
  "definition": "Service de restauration des établissements éducatifs publics, géré depuis le 31 décembre 2016 par l'office des services scolaires.",
  "source": "Décret gouvernemental n° 2016-664 du 25 mai 2016, art. 2 et 8",
  "terme": "Cantine scolaire"
 },
 "cenaffif": {
  "acronyme": "CENAFFIF",
  "autre": "المركز الوطني لتكوين المكوّنين وهندسة التكوين",
  "definition": "Établissement public créé par la loi de 1993, chargé de la formation et du perfectionnement des personnels de la formation professionnelle, de la recherche pédagogique et de l'élaboration des programmes et des méthodes ; classé établissement public n'ayant pas le caractère administratif en 2003, siège à Radès.",
  "source": "Loi n° 93-12 du 17 février 1993, art. 1-2",
  "terme": "Centre national de formation des formateurs et d'ingénierie de formation"
 },
 "certificat-aptitude-professionnelle": {
  "acronyme": "CAP",
  "autre": "شهادة الكفاءة المهنية",
  "definition": "Diplôme qui sanctionne le premier niveau de la formation professionnelle initiale, ouvert à ceux qui ont achevé la neuvième année de l'enseignement de base.",
  "source": "Loi n° 2008-10 du 11 février 2008, art. 9",
  "terme": "Certificat d'aptitude professionnelle"
 },
 "certificat-de-competence": {
  "autre": "شهادة مهارة",
  "definition": "Certificat qui sanctionne une formation organisée pour ceux qui n'ont pas le niveau scolaire requis pour accéder au premier niveau de la formation professionnelle.",
  "source": "Loi n° 2008-10 du 11 février 2008, art. 13",
  "terme": "Certificat de compétence"
 },
 "cheque-formation": {
  "autre": "صك التكوين",
  "definition": "Titre émis dans le cadre d'un programme annuel par lequel l'État prend en charge des dépenses de formation professionnelle initiale dans un établissement privé.",
  "source": "Décret gouvernemental n° 2016-620 du 20 mai 2016",
  "terme": "Chèque-formation"
 },
 "classification-nationale-qualifications": {
  "autre": "السلم الوطني للمهارات",
  "definition": "Classification des qualifications professionnelles fixée par décret en application de l'article 52 de la loi n° 2008-10.",
  "source": "Loi n° 2008-10 du 11 février 2008, art. 52",
  "terme": "Classification nationale des qualifications"
 },
 "cnfcpp": {
  "acronyme": "CNFCPP",
  "autre": "المركز الوطني للتكوين المستمر والترقية المهنية",
  "definition": "Établissement public créé par la loi de 1993, chargé de la formation continue, du perfectionnement et de la reconversion des travailleurs dans les instituts de promotion supérieure du travail ; classé établissement public n'ayant pas le caractère administratif en 1997, siège à Tunis.",
  "source": "Loi n° 93-12 du 17 février 1993, art. 1 et 3",
  "terme": "Centre national de formation continue et de promotion professionnelle"
 },
 "coefficient-budgetaire": {
  "autre": "المعامل الميزانياتي",
  "definition": "Part d'un poste de dépense dans la dépense totale de consommation des ménages.",
  "source": "INS, EBCNV 2021, communiqué",
  "terme": "Coefficient budgétaire"
 },
 "college-pilote": {
  "autre": "المدرسة الإعدادية النموذجية",
  "definition": "École préparatoire à laquelle on accède par un concours ouvert à la fin du cycle primaire, ajoutée aux établissements éducatifs publics par la loi n° 2008-9.",
  "source": "Loi n° 2008-9 du 11 février 2008, art. 2-3",
  "terme": "Collège pilote"
 },
 "commission-regionale-bourses-scolaires": {
  "autre": "اللجنة الجهوية للمنح المدرسية",
  "definition": "Commission instituée dans chaque gouvernorat, sur la proposition de laquelle le ministre accorde les bourses scolaires, dans la limite des crédits.",
  "source": "Décret n° 71-356 du 28 septembre 1971, art. 9-11",
  "terme": "Commission régionale des bourses scolaires"
 },
 "condition-de-ressources": {
  "autre": "شرط الموارد",
  "definition": "Plafond de revenu, exprimé en multiples du salaire minimum et modulé par la taille du ménage, dont le franchissement ferme le droit à une prestation d'assistance. C'est le pendant, côté non contributif, du stage de cotisation.",
  "source": "Décret gouvernemental n° 2020-317 du 19 mai 2020, art. 5",
  "terme": "Condition de ressources"
 },
 "conseil-des-universites": {
  "autre": "مجلس الجامعات",
  "definition": "Organe créé en 1997 par refonte de l'article 12 de la loi de 1989, chargé de délibérer sur la coordination entre les universités et sur le régime des études des différents diplômes universitaires ; présidé par le ministre.",
  "source": "Loi n° 97-21 du 22 mars 1997, art. 12 nouveau",
  "terme": "Conseil des universités"
 },
 "conseil-superieur-education": {
  "autre": "المجلس الأعلى للتربية",
  "definition": "Organe consulté sur les questions d'intérêt national relatives à l'éducation (loi n° 91-65, art. 2), dont le décret n° 2000-2260 fixe les attributions, la composition et le fonctionnement, sous la présidence du Premier ministre. À distinguer du Conseil supérieur de l'éducation nationale de 1958 et du Conseil supérieur de l'éducation et de l'enseignement de 2022-2024.",
  "source": "Décret n° 2000-2260 du 10 octobre 2000",
  "terme": "Conseil supérieur de l'éducation"
 },
 "conseil-superieur-education-enseignement": {
  "autre": "المجلس الأعلى للتربية والتعليم",
  "definition": "Instance constitutionnelle prévue par la Constitution de 2022 (art. 135), qui donne son avis sur les grands plans nationaux d'éducation, d'enseignement, de recherche scientifique, de formation professionnelle et d'emploi ; le décret-loi n° 2024-2 l'organise et la dote de la personnalité juridique et de l'autonomie financière. À distinguer du Conseil supérieur de l'éducation de 1991 et de 2000.",
  "source": "Décret-loi n° 2024-2 du 16 septembre 2024",
  "terme": "Conseil supérieur de l'éducation et de l'enseignement"
 },
 "contrat-apprentissage": {
  "autre": "عقد التدريب",
  "definition": "Contrat écrit, conforme à un modèle et visé par le ministère de la formation professionnelle, par lequel une entreprise forme un apprenti âgé de quinze à vingt ans.",
  "source": "Loi n° 93-10 du 17 février 1993, art. 21-22 et 26",
  "terme": "Contrat d'apprentissage"
 },
 "contrat-formation-recherche": {
  "autre": "عقد التكوين والبحث",
  "definition": "Contrat conclu entre l'État et chaque université ou établissement, apparu avec la loi de 2000 et systématisé par la loi de 2008, qui fixe pour quatre ans leurs obligations, les moyens et crédits que l'État leur alloue et les ressources propres qu'ils s'engagent à mobiliser.",
  "source": "Loi n° 2000-67 du 17 juillet 2000, art. 5 nouveau",
  "terme": "Contrat de formation et de recherche"
 },
 "contribution-vie-universitaire": {
  "autre": "مساهمة الطلبة المالية في الحياة الجامعية",
  "definition": "Somme annuelle due par l'étudiant de l'enseignement supérieur public au titre de l'inscription, de la bibliothèque, des examens, du contrôle médical et des activités, fixée par décret selon le cycle puis, depuis 1997, selon le groupe de disciplines.",
  "source": "Décret n° 95-1419 du 31 juillet 1995, art. 2-4",
  "terme": "Contribution financière des étudiants à la vie universitaire"
 },
 "cours-particuliers": {
  "autre": "الدروس الخصوصية",
  "definition": "Cours payants donnés par des enseignants du public hors de leur emploi du temps, permis depuis 2015 dans la seule enceinte des établissements éducatifs publics, à des montants fixés par arrêté conjoint.",
  "source": "Décret gouvernemental n° 2015-1619 du 30 octobre 2015, art. 6-7 et 10",
  "terme": "Cours particuliers"
 },
 "cout-unitaire": {
  "autre": "كلفة التلميذ",
  "definition": "Dépense publique d'éducation d'un niveau d'enseignement rapportée au nombre de ses élèves ou étudiants.",
  "terme": "Coût unitaire"
 },
 "credit-enseignement-superieur": {
  "autre": "الرصيد",
  "definition": "Unité capitalisable attachée à chaque unité d'enseignement, à raison de quatre à sept, dont la licence compte 180 et chaque semestre 30.",
  "source": "Décret n° 2008-3123 du 22 septembre 2008, art. 5 et 21-22",
  "terme": "Crédit (enseignement supérieur)"
 },
 "credits-de-paiement": {
  "autre": "اعتمادات الدفع",
  "definition": "Crédits qui permettent d'ordonnancer les dépenses dans l'année ; ceux qui ne sont pas employés à la fin de l'année sont annulés.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 22",
  "terme": "Crédits de paiement"
 },
 "cycle-preparatoire": {
  "autre": "المرحلة الإعدادية",
  "definition": "Second cycle de l'enseignement de base, d'une durée de trois ans, dispensé dans les écoles préparatoires, ou collèges. À distinguer de l'année préparatoire, qui précède le cycle primaire.",
  "source": "Loi d'orientation n° 2002-80 du 23 juillet 2002, art. 22",
  "terme": "Cycle préparatoire"
 },
 "cycle-primaire": {
  "autre": "المرحلة الابتدائية",
  "definition": "Premier cycle de l'enseignement de base, d'une durée de six ans, dispensé dans les écoles primaires.",
  "source": "Loi d'orientation n° 2002-80 du 23 juillet 2002, art. 22",
  "terme": "Cycle primaire"
 },
 "cycles-court-moyen-long": {
  "autre": "المراحل الثلاث: القصيرة والمتوسّطة والطويلة",
  "definition": "Architecture des études supérieures instituée par la loi de 1976, répartissant les formations en un cycle court, un cycle moyen et un cycle long, avec passerelles ; antérieure au système LMD.",
  "source": "Loi n° 76-65 du 12 juillet 1976, art. 7",
  "terme": "Cycles court, moyen et long"
 },
 "depenses-de-developpement": {
  "autre": "نفقات التنمية",
  "definition": "Dépenses du titre II du budget de l'État sous la loi organique n° 67-53 (section 3 du tableau de l'Annuaire statistique), distinctes des dépenses de gestion du titre I.",
  "source": "Décret n° 2009-3750 du 21 décembre 2009",
  "terme": "Dépenses de développement"
 },
 "depenses-de-gestion": {
  "autre": "نفقات التصرف",
  "definition": "Titre I du budget de l'État sous la loi organique n° 67-53, qui regroupe les rémunérations publiques, les moyens des services et les interventions publiques.",
  "source": "Décret n° 2009-3750 du 21 décembre 2009",
  "terme": "Dépenses de gestion"
 },
 "diplome-fin-enseignement-base": {
  "autre": "شهادة ختم التعليم الأساسي",
  "definition": "Diplôme que l'élève peut obtenir, à la fin du cycle préparatoire, par un examen national, obligatoire en 1991 et facultatif depuis 2002 ; depuis la loi n° 2008-9, il est général ou technique.",
  "source": "Loi n° 2008-9 du 11 février 2008, art. 1er",
  "terme": "Diplôme de fin de l'enseignement de base"
 },
 "diplome-universitaire-technologie": {
  "acronyme": "DUT",
  "autre": "الشهادة الجامعية للتكنولوجيا",
  "definition": "Diplôme d'une filière technologique courte institué en 2004, préparé en 2 400 heures au moins réparties sur six semestres (trois ans) dans les disciplines techniques et technologiques, ouvert aux titulaires du baccalauréat ; institué sans référence au système LMD.",
  "source": "Décret n° 2004-2722 du 21 décembre 2004, art. 1-3",
  "terme": "Diplôme universitaire de technologie"
 },
 "direction-generale-enfance": {
  "autre": "الإدارة العامة للطفولة",
  "definition": "Administration dont relèvent les jardins d'enfants, rattachée en octobre 2002 au ministère des affaires de la femme, de la famille et de l'enfance ; son transfert fonde la bascule de la tutelle des jardins d'enfants vers le ministère chargé de la famille.",
  "source": "Décret n° 2002-2103 du 23 septembre 2002, art. 1",
  "terme": "Direction générale de l'enfance"
 },
 "doctorat": {
  "autre": "الدكتوراه",
  "definition": "Diplôme national qui sanctionne le troisième cycle du système LMD, cycle de formation et de recherche de trois ans après le mastère.",
  "source": "Loi n° 2008-19 du 25 février 2008, art. 3",
  "terme": "Doctorat"
 },
 "droits-inscription": {
  "autre": "رسوم التسجيل",
  "definition": "Droits perçus, à l'inscription, des élèves des établissements d'enseignement publics, avec les droits d'assurance et de bibliothèque ; prévus par la loi n° 91-65, fixés pour les écoles préparatoires et les lycées en 1992, étendus aux écoles primaires en 2010.",
  "source": "Décret n° 92-1185 du 22 juin 1992, art. 1",
  "terme": "Droits d'inscription"
 },
 "ecole-preparatoire": {
  "autre": "المدرسة الإعدادية",
  "definition": "Établissement public où est dispensé le cycle préparatoire, second cycle de l'enseignement de base.",
  "source": "Loi d'orientation n° 2002-80 du 23 juillet 2002, art. 30",
  "terme": "École préparatoire"
 },
 "education-prescolaire": {
  "autre": "التربية قبل المدرسية",
  "definition": "Éducation dispensée aux enfants de trois à six ans dans des établissements et espaces spécialisés, avant leur entrée à l'école primaire ; sa dernière année est l'année préparatoire.",
  "source": "Loi d'orientation n° 2002-80 du 23 juillet 2002, art. 16",
  "terme": "Éducation préscolaire"
 },
 "enseignement-de-base": {
  "autre": "التعليم الأساسي",
  "definition": "Enseignement de neuf ans, obligatoire, institué par la loi n° 91-65 sous le nom d'école de base, qui comprend un cycle primaire de six ans et un cycle préparatoire de trois ans (loi d'orientation n° 2002-80, art. 22). L'année préparatoire s'y rattache depuis 2002, hors gratuité et hors obligation.",
  "source": "Loi d'orientation n° 2002-80 du 23 juillet 2002, art. 19-22",
  "terme": "Enseignement de base"
 },
 "enseignement-moyen": {
  "autre": "التعليم المتوسط",
  "definition": "Enseignement de trois ans créé par la loi n° 58-118, dispensé dans les collèges moyens en sections générale, commerciale et industrielle, et sanctionné par le brevet d'enseignement moyen.",
  "source": "Loi n° 58-118 du 4 novembre 1958, art. 10-13",
  "terme": "Enseignement moyen"
 },
 "enseignement-secondaire": {
  "autre": "التعليم الثانوي",
  "definition": "Enseignement du second degré, sanctionné par le baccalauréat : six ans sous la loi de 1958, quatre ans depuis 1991. Depuis la loi d'orientation n° 2002-80, il est ouvert aux élèves qui ont achevé l'enseignement de base et comprend un an de tronc commun puis trois ans dans une filière.",
  "source": "Loi d'orientation n° 2002-80 du 23 juillet 2002, art. 25-28",
  "terme": "Enseignement secondaire"
 },
 "epa": {
  "acronyme": "EPA",
  "autre": "المؤسسة العمومية ذات الصبغة الإدارية",
  "definition": "Organisme public doté de la personnalité morale et de l'autonomie financière, exerçant une mission administrative ; son personnel relève du statut général de la fonction publique, dont l'article premier vise l'ensemble de ces établissements (loi n°83-112).",
  "source": "Loi n° 83-112 du 12 décembre 1983",
  "terme": "Établissement public à caractère administratif"
 },
 "epna": {
  "acronyme": "EPNA",
  "autre": "المؤسسة العمومية التي لا تكتسي صبغة إدارية",
  "definition": "Organisme public doté de la personnalité morale et de l'autonomie de gestion, exerçant une activité technique, économique ou sociale ; certains EPNA sont, par décret, considérés comme entreprises publiques.",
  "source": "Loi n° 89-9 du 1er février 1989, art. 8",
  "terme": "Établissement public à caractère non administratif"
 },
 "epst": {
  "acronyme": "EPST",
  "autre": "المؤسسة العمومية ذات الصبغة العلمية والتكنولوجية",
  "definition": "Catégorie d'établissement public distincte de l'établissement public à caractère administratif. La loi n° 2008-19 permet d'y ériger une université qui remplit des conditions fixées par décret ; l'université ainsi érigée est soumise à la législation commerciale, sauf contrariété avec cette loi, et ses agents restent régis par le statut général de la fonction publique.",
  "source": "Loi n° 2008-19 du 25 février 2008, art. 10",
  "terme": "Établissement public à caractère scientifique et technologique"
 },
 "etablissement-educatif-prive": {
  "autre": "المؤسسة التربوية الخاصة",
  "definition": "Établissement préscolaire, primaire, préparatoire, secondaire ou d'enseignement à distance créé par une personne privée sur autorisation préalable du ministre chargé de l'éducation.",
  "source": "Décret n° 2008-486 du 22 février 2008, art. 1er et 4",
  "terme": "Établissement éducatif privé"
 },
 "etablissement-enseignement-superieur-prive": {
  "autre": "المؤسسة الخاصة للتعليم العالي",
  "definition": "Établissement assurant des formations postsecondaires, constitué en société anonyme sur autorisation du ministre, au capital minimal de 150 000 dinars en 2000, porté à 2 000 000 dinars en 2008.",
  "source": "Loi n° 2000-73 du 25 juillet 2000, art. 1er et 4",
  "terme": "Établissement d'enseignement supérieur privé"
 },
 "fonds-national-reforme-educative": {
  "autre": "الصندوق الوطني للإصلاح التربوي",
  "definition": "Fonds créé par la loi de finances pour 2024, alimenté par des dons et par une part des bénéfices d'établissements éducatifs privés et de certaines sociétés, qui finance la réforme du système éducatif ; l'ordonnateur en est le président du Conseil supérieur de l'éducation et de l'enseignement (« président du Conseil supérieur de l'éducation », dans les termes de la loi), et, jusqu'à sa nomination, le ministre de l'Éducation à titre provisoire. Le terme français est une traduction : la loi n'a pas d'édition française.",
  "source": "Loi n° 2023-13 du 11 décembre 2023, art. 15",
  "terme": "Fonds national de la réforme éducative"
 },
 "formation-en-alternance": {
  "autre": "التكوين بالتداول",
  "definition": "Formation organisée dans un cadre contractuel entre les structures de formation professionnelle et les entreprises, par périodes alternées ; elle est ouverte dès quinze ans.",
  "source": "Loi n° 2008-10 du 11 février 2008, art. 15",
  "terme": "Formation en alternance"
 },
 "formation-professionnelle-initiale": {
  "autre": "التكوين المهني الأساسي",
  "definition": "Formation qui fait acquérir les connaissances et compétences nécessaires à l'exercice d'un métier, organisée en trois niveaux sanctionnés par des diplômes. Depuis la loi n° 2017-13, elle est obligatoire jusqu'à dix-huit ans pour qui ne s'est pas inséré dans la vie professionnelle, sauf s'il poursuit sa scolarité.",
  "source": "Loi n° 2008-10 du 11 février 2008, art. 7-9",
  "terme": "Formation professionnelle initiale"
 },
 "foyer-scolaire": {
  "autre": "المبيت المدرسي",
  "definition": "Hébergement des élèves internes des établissements éducatifs publics, géré depuis le 31 décembre 2016 par l'office des services scolaires.",
  "source": "Décret gouvernemental n° 2016-664 du 25 mai 2016, art. 2",
  "terme": "Foyer scolaire"
 },
 "fraction-de-bourse": {
  "autre": "جزء المنحة",
  "definition": "Part des frais couverte par la bourse scolaire — quart, demi, trois quarts ou bourse complète —, déterminée par le total de points obtenu au barème ; le quart de bourse disparaît en 1972.",
  "source": "Décret n° 71-356 du 28 septembre 1971, annexe",
  "terme": "Fraction de bourse"
 },
 "gratuite-enseignement": {
  "autre": "مجانية التعليم",
  "definition": "Garantie par l'État du droit à l'enseignement sans frais dans les établissements éducatifs publics, de principe depuis 1958 ; l'enseignement supérieur public est gratuit, sous réserve des droits d'inscription (loi n° 2008-19, art. 7), et la Constitution de 2022 garantit l'enseignement public gratuit à toutes ses étapes.",
  "source": "Loi d'orientation n° 2002-80 du 23 juillet 2002, art. 4",
  "terme": "Gratuité de l'enseignement"
 },
 "hebergement-universitaire": {
  "autre": "السكن الجامعي",
  "definition": "Logement des étudiants de l'enseignement public dans les foyers universitaires, réservé aux boursiers depuis 1992 et accordé depuis 2016 selon la distance du domicile et l'âge de l'étudiant, contre une contribution mensuelle.",
  "source": "Arrêté du 18 janvier 2016 (hébergement universitaire)",
  "terme": "Hébergement universitaire"
 },
 "homologation-certificats-diplomes": {
  "autre": "التنظير",
  "definition": "Procédure par laquelle le ministre, sur demande d'un organisme public ou privé et après examen par une commission permanente, reconnaît par arrêté, pour cinq ans, un certificat ou diplôme de formation professionnelle et le rattache à un niveau de la classification nationale (décret de 1994).",
  "source": "Décret n° 94-1397 du 20 juin 1994, art. 4-10",
  "terme": "Homologation des certificats et diplômes"
 },
 "indemnite-apprentissage": {
  "autre": "منحة التدريب",
  "definition": "Indemnité servie par l'entreprise à l'apprenti, non soumise aux cotisations de sécurité sociale, dont les montants minima sont fixés par décret.",
  "source": "Loi n° 93-10 du 17 février 1993, art. 24",
  "terme": "Indemnité d'apprentissage"
 },
 "ingenierie-de-formation": {
  "autre": "هندسة التكوين",
  "definition": "Ensemble des méthodologies de conception des plans de formation, de réalisation des moyens didactiques et d'évaluation du système de formation ; mission recentrée du CENAFFIF par la loi de 2003.",
  "source": "Loi n° 2003-77 du 11 décembre 2003, art. 1",
  "terme": "Ingénierie de formation"
 },
 "instance-evaluation-qualite-accreditation": {
  "autre": "الهيئة الوطنية للتقييم وضمان الجودة والاعتماد",
  "definition": "Établissement public institué par la loi n° 2008-19 pour l'évaluation, l'assurance qualité et l'accréditation dans l'enseignement supérieur.",
  "source": "Loi n° 2008-19 du 25 février 2008, art. 42",
  "terme": "Instance nationale de l'évaluation, de l'assurance-qualité et de l'accréditation"
 },
 "interventions-publiques": {
  "autre": "التدخل العمومي",
  "definition": "Partie des dépenses de gestion que l'Annuaire statistique range sous « autres dépenses ».",
  "source": "Décret n° 2009-3750 du 21 décembre 2009",
  "terme": "Interventions publiques"
 },
 "ipst": {
  "acronyme": "IPST",
  "autre": "معهد الترقية العليا للشغل",
  "definition": "Établissement auxiliaire du Centre national de formation continue et de promotion professionnelle où se déroulent la formation continue, le perfectionnement et la reconversion des travailleurs (loi de 1993).",
  "source": "Loi n° 93-12 du 17 février 1993, art. 3",
  "terme": "Institut de promotion supérieure du travail"
 },
 "iset": {
  "acronyme": "ISET",
  "autre": "المعهد العالي للدراسات التكنولوجية",
  "definition": "Établissement public à caractère scientifique et technologique qui dispense un enseignement supérieur préparant aux fonctions d'encadrement technique dans la production, les services et la recherche appliquée.",
  "source": "Loi n° 92-50 du 18 mai 1992, art. 1er-2",
  "terme": "Institut supérieur des études technologiques"
 },
 "jardin-d-enfants": {
  "autre": "روضة الأطفال",
  "definition": "Établissement d'éducation préscolaire, public ou privé, dont l'ouverture est soumise à un cahier des charges approuvé par arrêté ministériel.",
  "source": "Décret n° 2001-1908 du 14 août 2001, art. 1er-2",
  "terme": "Jardin d'enfants"
 },
 "kouttab": {
  "autre": "الكتّاب القرآني",
  "definition": "Établissement ouvert sur autorisation administrative, qui accueille des enfants d'au moins quatre ans pour leur faire apprendre le Coran, les préceptes islamiques et les règles préliminaires de la langue arabe.",
  "source": "Arrêté du 6 septembre 1980, art. 1er, 6 et 8",
  "terme": "Kouttab coranique"
 },
 "lecons-de-soutien": {
  "autre": "دروس الدعم",
  "definition": "Leçons gratuites organisées dans l'établissement éducatif public pour aider l'élève à renforcer ses capacités et à consolider ses acquis.",
  "source": "Décret gouvernemental n° 2015-1619 du 30 octobre 2015, art. 1er et 4",
  "terme": "Leçons de soutien"
 },
 "licence": {
  "autre": "الإجازة",
  "definition": "Diplôme national qui sanctionne le premier cycle du système LMD, trois ans d'études et 180 crédits après le baccalauréat ; elle est appliquée ou fondamentale.",
  "source": "Loi n° 2008-19 du 25 février 2008, art. 3",
  "terme": "Licence (enseignement supérieur)"
 },
 "licence-appliquee": {
  "autre": "الإجازة التطبيقية",
  "definition": "Licence de trois ans et 180 crédits, tournée vers le marché de l'emploi et comprenant des stages, vers laquelle le décret n° 2008-3123 oriente les deux tiers au moins des étudiants.",
  "source": "Décret n° 2008-3123 du 22 septembre 2008, art. 4-5 et 11",
  "terme": "Licence appliquée"
 },
 "licence-fondamentale": {
  "autre": "الإجازة الأساسية",
  "definition": "Licence de trois ans et 180 crédits qui prépare à la poursuite d'études en mastère de recherche ou professionnel.",
  "source": "Décret n° 2008-3123 du 22 septembre 2008, art. 4-5 et 11",
  "terme": "Licence fondamentale"
 },
 "lmd": {
  "acronyme": "LMD",
  "autre": "الإجازة والماجستير والدكتوراه",
  "definition": "Organisation des études supérieures en trois cycles sanctionnés chacun par un diplôme : licence en trois ans après le baccalauréat, mastère en deux ans après la licence, doctorat en trois ans après le mastère.",
  "source": "Loi n° 2008-19 du 25 février 2008, art. 3",
  "terme": "Licence, mastère, doctorat"
 },
 "loi-de-reglement": {
  "autre": "قانون غلق ميزانية الدولة",
  "definition": "Loi de finances qui arrête le montant définitif des recettes et des dépenses du budget de l'État d'une année.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 3 et 65-67",
  "terme": "Loi de règlement du budget"
 },
 "lycee-pilote": {
  "autre": "المعهد النموذجي",
  "definition": "Établissement public d'enseignement secondaire dont le régime d'études est fixé par arrêté du ministre chargé de l'éducation. Les collèges pilotes s'y ajoutent en 2008.",
  "source": "Loi d'orientation n° 2002-80 du 23 juillet 2002, art. 30",
  "terme": "Lycée pilote"
 },
 "maitrise": {
  "autre": "الأستاذية",
  "definition": "Diplôme du régime antérieur au système LMD, obtenu en quatre ans d'études organisés en deux cycles de deux ans ; la licence du système LMD le remplace à partir de 2006-2007.",
  "source": "Décret n° 93-2333 du 22 novembre 1993, art. 2, 13 et 14",
  "terme": "Maîtrise"
 },
 "mastere": {
  "autre": "الماجستير",
  "definition": "Diplôme national qui sanctionne le deuxième cycle du système LMD, deux ans d'études et 120 crédits après la licence ; il est professionnel ou de recherche.",
  "source": "Loi n° 2008-19 du 25 février 2008, art. 3",
  "terme": "Mastère"
 },
 "mastere-de-recherche": {
  "autre": "ماجستير البحث",
  "definition": "Diplôme national de deux ans et 120 crédits, ouvert aux meilleurs titulaires d'une licence fondamentale, qui donne accès au doctorat.",
  "source": "Décret n° 2012-1227 du 1er août 2012, art. 2, 5 et 24",
  "terme": "Mastère de recherche"
 },
 "mastere-professionnel": {
  "autre": "الماجستير المهني",
  "definition": "Diplôme national de deux ans et 120 crédits, ouvert aux meilleurs titulaires d'une licence appliquée ou fondamentale.",
  "source": "Décret n° 2012-1227 du 1er août 2012, art. 2, 5 et 11",
  "terme": "Mastère professionnel"
 },
 "mission-budgetaire": {
  "autre": "المهمة",
  "definition": "Ensemble de programmes qui concourent à des politiques publiques déterminées, et des crédits mis à la disposition de chaque chef de mission.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 1er",
  "terme": "Mission budgétaire"
 },
 "moueddeb": {
  "autre": "المؤدب",
  "definition": "Maître d'un kouttab coranique, qui perçoit, lorsqu'il est reconnu, une indemnité mensuelle servie par la direction du culte.",
  "source": "Arrêté du 6 septembre 1980, art. 16",
  "terme": "Moueddeb"
 },
 "moyenne-annuelle": {
  "autre": "المعدل السنوي",
  "definition": "Moyenne générale de l'élève sur l'année de terminale, qui entre dans la moyenne finale du baccalauréat à compter de l'arrêté du 2 novembre 2001 et en sort avec l'arrêté du 12 août 2016.",
  "source": "Arrêté du 2 novembre 2001, art. 14 nouveau",
  "terme": "Moyenne annuelle"
 },
 "moyens-des-services": {
  "autre": "وسائل المصالح",
  "definition": "Partie des dépenses de gestion que l'Annuaire statistique range sous « biens et services ».",
  "source": "Décret n° 2009-3750 du 21 décembre 2009",
  "terme": "Moyens des services"
 },
 "nomenclature-budgetaire": {
  "autre": "تبويب الميزانية",
  "definition": "Classement des recettes et des dépenses d'un budget en titres, parties, sections, articles et paragraphes ; pour les communes, un modèle approuvé par décret gouvernemental.",
  "source": "Décret gouvernemental n° 2020-52 du 23 janvier 2020, annexe",
  "terme": "Nomenclature budgétaire"
 },
 "obligation-scolaire": {
  "autre": "إجبارية التعليم الأساسي",
  "definition": "Obligation d'enseignement de six à seize ans, imposée par la loi n° 91-65 et reprise par la loi d'orientation n° 2002-80, pour tout élève capable de poursuivre normalement ses études ; le tuteur qui s'y soustrait est puni d'une amende. La Constitution de 2022 lui donne un rang constitutionnel.",
  "source": "Loi d'orientation n° 2002-80 du 23 juillet 2002, art. 1er et 20",
  "terme": "Obligation scolaire"
 },
 "oeuvres-universitaires": {
  "autre": "الخدمات الجامعية",
  "definition": "Services rendus aux étudiants — hébergement, restauration, bourses —, qui forment un programme du budget du ministère de l'enseignement supérieur.",
  "source": "Projet annuel de performance 2014, enseignement supérieur et recherche",
  "terme": "Œuvres universitaires"
 },
 "office-oeuvres-scolaires": {
  "autre": "ديوان الخدمات المدرسية",
  "definition": "Établissement public à caractère administratif créé en 2016, sous la tutelle du ministère de l'Éducation, qui gère depuis le 31 décembre 2016 les cantines et les foyers des établissements éducatifs publics et attribue les bourses scolaires. L'édition française du décret de 2016 le nomme « office des œuvres scolaires » ; l'édition arabe, qui fait foi, dit « services ».",
  "source": "Décret gouvernemental n° 2016-664 du 25 mai 2016, art. 1er-2",
  "terme": "Office des services scolaires"
 },
 "office-oeuvres-universitaires": {
  "autre": "ديوان الخدمات الجامعية",
  "definition": "Établissement public qui loge et nourrit les étudiants de l'enseignement public ; trois offices, pour le Nord, le Centre et le Sud, remplacent en 1988 l'office national créé en 1970.",
  "source": "Loi n° 88-135 du 3 décembre 1988, art. 1er-2",
  "terme": "Office des œuvres universitaires"
 },
 "orientation-d-office": {
  "autre": "التوجيه الآلي",
  "definition": "Affectation de l'élève, par l'administration, dans un établissement situé hors de sa délégation de résidence ; elle lui vaut des points au barème de la bourse scolaire depuis 1972.",
  "source": "Décret n° 72-229 du 5 juillet 1972, annexe",
  "terme": "Orientation d'office"
 },
 "pension-demi-pension": {
  "autre": "الإقامة ونصف الإقامة",
  "definition": "Régimes de l'élève interne et de l'élève demi-pensionnaire, dont les frais forment l'assiette de la bourse scolaire.",
  "source": "Arrêté du 3 octobre 1966, art. 3",
  "terme": "Pension et demi-pension"
 },
 "pib": {
  "acronyme": "PIB",
  "autre": "الناتج المحلي الإجمالي",
  "definition": "Valeur totale des biens et services produits sur le territoire au cours d'une période. Sert de dénominateur aux ratios de finances publiques du précis : masse salariale, rendement de l'impôt, recettes fiscales.",
  "source": "System of National Accounts 2008",
  "terme": "Produit intérieur brut"
 },
 "presalaire": {
  "autre": "المرتب القبلي",
  "definition": "Rémunération perçue pendant leurs études par certains étudiants, qui les exclut de la bourse nationale.",
  "source": "Décret n° 2009-3040 du 19 octobre 2009, art. 4",
  "terme": "Présalaire"
 },
 "president-universite": {
  "autre": "رئيس الجامعة",
  "definition": "Responsable qui dirige l'université depuis 2000, nommé par décret parmi les professeurs de l'enseignement supérieur ; il remplace le recteur et, depuis 2011, est élu.",
  "source": "Loi n° 2000-67 du 17 juillet 2000, art. 8 nouveau",
  "terme": "Président d'université"
 },
 "pret-universitaire": {
  "autre": "القرض الجامعي",
  "definition": "Aide servie sous forme de prêt, dans la limite des crédits, à l'étudiant qui ne bénéficie pas de la bourse nationale ; elle est remboursable sur dix ans.",
  "source": "Décret n° 86-688 du 10 juillet 1986, art. 1er et 8",
  "terme": "Prêt universitaire"
 },
 "programme-budgetaire": {
  "autre": "البرنامج",
  "definition": "Politique publique déterminée relevant d'une mission, qui regroupe un ensemble homogène de sous-programmes et d'activités sous la conduite d'un chef de programme.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 1er",
  "terme": "Programme budgétaire"
 },
 "projet-annuel-performance": {
  "acronyme": "PAP",
  "autre": "المشروع السنوي للأداء",
  "definition": "Document qui présente, pour chaque mission, son découpage en programmes, ses orientations stratégiques, et les objectifs et indicateurs de chaque programme.",
  "source": "Loi organique n° 2019-15 du 13 février 2019, art. 1er",
  "terme": "Projet annuel de performance"
 },
 "rachat-examen": {
  "autre": "الإسعاف",
  "definition": "Admission du candidat au baccalauréat, ou au diplôme de fin d'études de l'enseignement de base, dont la moyenne, inférieure à 10 sur 20, atteint au moins 9, sous des conditions de moyenne annuelle, de notes et de conduite.",
  "source": "Arrêté du 24 juin 1992, art. 17",
  "terme": "Rachat (examen)"
 },
 "recteur-universite": {
  "autre": "رئيس الجامعة",
  "definition": "Responsable qui dirige l'université, nommé par décret ; titre français en usage de 1960 à 2000, d'abord pour l'université de Tunis puis pour les universités régionales, avant son remplacement par le président d'université. En arabe, le terme رئيس الجامعة désigne indistinctement le recteur et le président : la distinction n'existe qu'en français.",
  "source": "Décret n° 60-98 du 31 mars 1960, art. 3",
  "terme": "Recteur d'université"
 },
 "redoublement": {
  "autre": "الرسوب",
  "definition": "Maintien d'un élève dans la même année d'études à la rentrée suivante ; l'INS publie chaque année le nombre de redoublants du premier cycle de l'enseignement de base public.",
  "source": "INS, Annuaire statistique, éditions successives",
  "terme": "Redoublement"
 },
 "remunerations-publiques": {
  "autre": "التأجير العمومي",
  "definition": "Partie des dépenses de gestion, dans la nomenclature antérieure à la loi organique du budget de 2019, consacrée à la rémunération des agents de l'État.",
  "source": "Décret n° 2009-3750 du 21 décembre 2009",
  "terme": "Rémunérations publiques"
 },
 "repartition-des-credits": {
  "autre": "توزيع الاعتمادات",
  "definition": "Ventilation, par décret, des crédits du budget de l'État ouverts par la loi de finances, présentée en tableaux.",
  "source": "Décret n° 2009-3750 du 21 décembre 2009",
  "terme": "Répartition des crédits"
 },
 "restauration-universitaire": {
  "autre": "الإطعام الجامعي",
  "definition": "Service de repas à prix réduit des restaurants universitaires, ouvert aux étudiants de l'enseignement public et organisé par l'arrêté du 18 janvier 2016.",
  "source": "Arrêté du 18 janvier 2016 (restauration universitaire)",
  "terme": "Restauration universitaire"
 },
 "session-de-controle": {
  "autre": "دورة المراقبة",
  "definition": "Seconde session de l'examen du baccalauréat, ouverte au candidat non admis à la session principale dont la moyenne atteint 8 sur 20 en 1992 (7 sous condition de moyenne annuelle), puis 7 sur 20 depuis l'arrêté du 2 novembre 2001.",
  "source": "Arrêté du 24 juin 1992, art. 15",
  "terme": "Session de contrôle"
 },
 "session-principale": {
  "autre": "الدورة الرئيسية",
  "definition": "Première session de l'examen national du baccalauréat, à l'issue de laquelle est admis le candidat dont la moyenne atteint 10 sur 20.",
  "source": "Arrêté du 24 juin 1992, art. 1er-2 et 14",
  "terme": "Session principale"
 },
 "smig": {
  "acronyme": "SMIG",
  "autre": "الأجر الأدنى المضمون لمختلف المهن",
  "definition": "Rémunération horaire ou mensuelle minimale légale applicable aux salariés des secteurs non agricoles régis par le code du travail. L'État le fixe par décret depuis le 1er janvier 1974. Il est fixé à l'heure et au mois, pour deux régimes de durée du travail : 48 heures et 40 heures par semaine.",
  "source": "Décret gouvernemental n° 2017-668 du 5 juin 2017",
  "terme": "Salaire minimum interprofessionnel garanti"
 },
 "tuteur": {
  "autre": "الولي",
  "definition": "Personne responsable de l'élève, passible d'une amende lorsqu'elle s'abstient de l'inscrire ou le retire de l'école avant seize ans.",
  "source": "Loi d'orientation n° 2002-80 du 23 juillet 2002, art. 21",
  "terme": "Tuteur"
 },
 "universite-de-tunis": {
  "autre": "جامعة تونس",
  "definition": "Établissement public unique érigé en 1960, groupant toutes les facultés, écoles supérieures et instituts de recherche du pays ; organe national de l'enseignement supérieur jusqu'à la création des universités régionales en 1986.",
  "source": "Décret n° 60-98 du 31 mars 1960, art. 1-2",
  "terme": "Université de Tunis"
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
