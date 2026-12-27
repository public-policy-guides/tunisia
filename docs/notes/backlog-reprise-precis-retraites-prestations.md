# Backlog repris du précis — retraites-prestations

> **ARCHIVÉ (GUI-09, 27/12/2026).** Lacunes de source suivies dans les chapitres (`<!-- TODO (documentaliste) -->`) ;
> entrées encore utiles reversées dans `backlog-reprises-precis-gui09.md`. Ne plus alimenter ce fichier.

> **Correctif du 2026-12-05.** La section « À porter depuis le précis » de ce fichier est incomplète : l'agent s'est fié aux dates de commit. La liste qui fait foi est `precis-a-porter.tsv` (diff `676ed354` → `origin/master` du précis : 84 fichiers modifiés de volumes déjà portés, 208 fichiers nouveaux).


Source : `docs/notes/backlog-precis-herite.md`, lignes 903 à 1490 (sections « Retraites » et
« Prestations sociales »). Tri effectué le 2026-12-05. Vérifications croisées dans
`site/fr/retraites`, `site/fr/prestations_sociales`, `docs/notes/backlog-bascule-retraites.md`,
`docs/notes/backlog-edition-arabe.md`, `docs/notes/backlog-bascule-12-volumes.md` et, pour les
dates de commit, le dépôt `precis-socio-fiscal-tunisie` (aucun commit sur `precis/fr/retraites`
ni `precis/fr/prestations_sociales` depuis le 25 novembre 2026 : rien de plus récent à porter).

## Ouvert

### Retraites — CNRPS, régimes spéciaux, magistrats

- [ ] Engendrer depuis les paramètres le tableau des trois régimes spéciaux
  (`tbl-regimes-speciaux`, règles d'ouverture/calcul/jouissance) et les taux du gouvernement et
  des gouverneurs ; bloqué par deux fichiers de paramètres OpenFisca sans extension `.yaml`
  (nœud `gouvernement_deputes_gouverneurs` non chargé, issue openfisca-tunisia #473). (hérité l. 910)
- [ ] Départs avant l'âge légal (loi n° 87-7, loi n° 2017-51, régime de 2022-2028) : reste à
  obtenir — exposé des motifs et débats parlementaires (1987, 2009), convention CNRPS/ministère
  des Finances, arrêté du Premier ministre de 1987, nombre de départs 2017-2021 et 2022-2025,
  décision sur la bonification et le plafond du taux de liquidation. (hérité l. 960)
- [ ] Fonds de retraite anticipée 2009 : pourcentages d'affectation 2009/2011/2012 (corps des
  fascicules arabes 2009-2012 non océrisé), question à l'humain sur le taux de 30 % du décret
  n° 2009-2508, dépenses du compte (annexes des lois de règlement), page de l'avis n° 27-2009.
  (hérité l. 954)
- [ ] Magistrats de l'ordre judiciaire : sort du décret n° 85-614 après 1988 restent les éditions
  arabes et les pages non océrisées des fascicules 1988-1996 ; texte consolidé de l'art. 42 ;
  pensions des magistrats non traitées. (hérité l. 972)
- [ ] Régimes spéciaux (députés, gouvernement) : application aux députés du relèvement d'un
  point du décret-loi n° 2011-48 ; régime des assemblées postérieures à 2014 (aucun texte
  identifié) ; rectificatifs du décret n° 82-1030 et de la loi n° 81-6 à relire sur scans locaux
  (homonymes de numéro à lever). (hérité l. 981)

### Retraites — RSNA, barème, séries longues

- [ ] Prolonger les figures du taux d'équilibre RSNA : annuaires CNSS 2021 à 2024 à chercher
  (fiche `tunisia-data/sources/cnss-annuaires.md`) ; écart 2018 (1 289 940 actifs vs salariés +
  non-assujettis) à élucider auprès de la CNSS. (hérité l. 916)
- [ ] Étendre aux autres régimes (RSA, RSAA, RTNS, complémentaire) le même exercice que pour la
  branche pensions RSNA 1990-2004 : résultat de la branche et réallocations du taux global par
  décret (1988, 1994, 2003). (hérité l. 933)
- [ ] Barème d'actualisation RSNA : méthode de calcul des coefficients restant hors JORT ; barèmes
  2025-2026 non identifiés (`docs/recherches.yml`). (hérité l. 993)
- [ ] Autres lectures restantes : série du SMAG journalier, articles propres du RACI et du RTTE,
  textes de départ anticipé du régime agricole. (hérité l. 999)
- [ ] Question ouverte (voie du *Journal officiel* jugée épuisée) : comment les pensions du
  régime non agricole ont été liquidées entre le 23 septembre 1990 et le 30 juin 1994 ;
  ne subsistent que circulaires/rapports CNSS, avis non publié du Tribunal administratif,
  doctrine — aucun au corpus local. (hérité l. 1007)
- [ ] Tableaux manuels restants (règles non datées) : survivants RSNA (état 1974 du remariage,
  plafond de cumul, cumul invalidité/survivant) ; conditions de chaque cas de départ anticipé ;
  autres distinctions de l'art. 32 de la loi n° 85-12 ; conditions d'âge/études/ressources de la
  pension d'orphelin. (hérité l. 1025)
- [ ] Vérifier séparément la date portée en amont pour le repère du modèle (âge légal, art. 32
  loi n° 85-12) avant toute modification, au-delà du point clos sur la source primaire
  (5 mai 2019). (hérité l. 940)

### Prestations sociales — aides exceptionnelles et non contributives

- [ ] Aides exceptionnelles Covid 2020-2021 : texte fixant les montants avant les arrêtés de
  juillet/août 2020 (archives web pm.gov.tn et social.gov.tn) ; date de l'aide de 60 D de
  Ramadan ; dates de versement et de premier paiement ; nombre de cartes de soins à tarifs
  réduits en 2020 (connu seulement par la Banque mondiale) ; clés bibliographiques manquantes
  (décrets-lois n° 2020-3/2020-4, décret n° 2020-184, loi n° 2020-45, rapport annuel de
  performance 2021). (hérité l. 1059)
- [ ] Décret-loi n° 2020-30 (pensions à 180 D) : prolongation ou relèvement éventuel du seuil,
  conventions de gestion, bénéficiaires et coût. (hérité l. 1077)
- [ ] PNAFN : neuf des onze paliers de montant (1987-2018) restent sans fondement textuel publié ;
  piste non suivie (budgets économiques 2012-2018, circulaires, Wayback Machine sur
  social.gov.tn). (hérité l. 1087 et l. 1242)
- [ ] Amen social — plafonds et score : valider la lecture du décompte des alinéas de l'art. 5 du
  décret n° 2020-45 avant d'engendrer les plafonds majorés ; trancher si l'édition arabe fait
  foi pour la condition « à charge » ; circulaires du score (mai 2022, octobre 2025) hors JORT,
  à obtenir du ministère (`r-amen-seuil-score-circulaires`) ; règle de cumul du supplément de
  10 D et de l'allocation de 30 D depuis 2025 (`r-amen-cumul-supplement-6-18`) ; régime du
  salaire minimum des plafonds (`r-amen-smig-regime`). (hérité l. 1329)
- [ ] Six études citées de seconde main (CRES-BAD 2017, CRES-Banque mondiale 2021, *Tunisia
  Economic Monitor* automne 2025, analyse CEQ, rapport Amen social 2022, UNICEF 2019) à
  récupérer avant toute section d'études ; taux d'exclusion de 53,1 % non repris faute de
  méthode documentée. (hérité l. 1391)
- [ ] Séries à verser à `tunisia-data` (ménages du transfert, enfants 0-5/6-18 ans, ménages
  vérifiés/payés par moyen numérique, couverture par décile) avec relecture à l'image préalable
  des PDF Banque mondiale (PAD4815 fig. 4, fig. 7 ; PAD4414 tableau 6). (hérité l. 1381)
- [ ] Dépenses exécutées de l'Amen social (absentes du rapport du ministère) et PIB employé par
  la Banque mondiale pour ses parts de 0,60-0,61 % : écart avec les parts calculées
  (0,56-0,68 %) non expliqué. (hérité l. 1430)
- [ ] Arrêtés d'application des art. 71 et 81 de la loi de finances pour 2026 non identifiés à la
  date de la recherche (fiche `r-lf2026-art71-81-arretes`). (hérité l. 1273)
- [ ] Articulation entre l'art. 26 de la LF 2025 et l'art. 35 de la LF 2026 (montant servi du
  1er janvier au 15 juillet 2026, survie de l'art. 26, cumul) : aucun texte identifié. (hérité l. 1268)
- [ ] Suite de la banque de données (décret n° 2014-1526) après mai 2019 : éditions arabes
  2021-2026 non lues (couvertes par les seuls intitulés) ; lien entre le « scoring » de l'art. 3
  du décret de 2014 et le score Amen social non établi par aucun texte lu. (hérité l. 1270)
- [ ] Édition française de la loi de finances pour 2025 (art. 17/26) introuvable sur pist.tn ;
  seule source la copie locale du corpus. (hérité l. 1282 et l. 1473)

### Prestations sociales — prestations familiales et autres risques

- [ ] Lois modifiant les art. 52, 54 et 61 de la loi n° 60-30 de 2014 à 2026 : reste à rejouer le
  motif arabe sur les éditions arabes après normalisation (fiche `r-pf-art61-apres-1988`) ; décret
  éventuel de fixation des indemnités familiales du secteur public postérieur à 1996 (fiche
  `r-pf-taux-apres-1996`) ; décret du 8 juin 1944 à obtenir (hors couverture de `jort_cache.db`).
  (hérité l. 1230)
- [ ] Dépense des allocations familiales 1990-2004 : 221 valeurs de 1999 masquées par la reliure
  restent à lire sur l'original papier (tunisia-data#26) ; allocataires, enfants, montant moyen,
  dépense avant 1990 et après 2004 toujours en TODO. (hérité l. 1241)
- [ ] Allocataire du secteur privé (loi n° 60-30) : cas non codés dans le modèle (couple non
  séparé depuis 1996 avec deux parents ouvrant droit, tutelle, décès, articulation art. 55/64) ;
  art. 61 (1963) à relire avec la série 1961-1975 ; article transitoire final de la loi n° 63-26
  (numéro illisible) et art. 57 du Code du statut personnel non lus. (hérité l. 1129)
- [ ] Circulaire n° 42 de 1996 (annexe engendrée) : circularité (garder la transcription
  d'origine en référence), payeur qui ne distingue pas la caisse de la mère de celle du père,
  cas 34 (bénéficiaire non nommé par la circulaire, TODO documentaliste maintenu). (hérité l. 1122)
- [ ] Prestations de soins du régime de base (D13 du ticket de lectures) et relance de la fiche
  `r-lf2025-art17-decret` (D10) : non traités. (hérité l. 1482)
- [ ] Non établi : qui gère en 2026 la réparation des accidents du travail des agents publics
  (loi n° 95-56 art. 5 vs loi n° 2004-71 art. 8, donnés côte à côte) ; ce que recouvrent les
  lignes « Capital-décès » et « Indemnité de décès » des comptes de la CNSS ; absence de texte
  postérieur modifiant les taux de 1960 et 1994. (hérité l. 1477)
- [ ] Loi n° 60-30 : art. 77, 82 à 87 sans modificatif identifié après 1981 (fiche
  `r-ar-etat-2026-modificatifs`, décision humaine du 2 novembre 2026 restée un TODO de
  vérification) ; convention du 10 octobre 1973 (décret n° 74-899) à obtenir, le JORT ne la
  reproduit pas ; rectificatif du décret n° 87-529 repris mais non comparé. (hérité l. 1468)
- [ ] Séries postérieures à 2004 à obtenir (CNAM pour maladie/couches/accidents du travail,
  CNRPS pour le capital-décès) et effectifs de bénéficiaires. (hérité l. 1484)
- [ ] Décret n° 75-952 : taux relevés mais pas encore portés aux paramètres OpenFisca-Tunisie
  (le tableau engendré ne remonte pas à 1976 tant que ce n'est pas fait) ; arrêtés des quotas
  régionaux des cartes AMG et décret d'application du fonds perte d'emploi de la LF 2025 restant
  à identifier. (hérité l. 1294)
- [ ] Onze paliers de l'allocation PNAFN entre 1987 et 2018 sans fondement textuel : décisions ou
  circulaires de la direction générale de la promotion sociale à chercher hors du JORT.
  (hérité l. 1242)

## À porter depuis le précis

Aucun : vérification du journal Git de `precis-socio-fiscal-tunisie` — aucun commit touchant
`precis/fr/retraites` ou `precis/fr/prestations_sociales` depuis le 25 novembre 2026 (dernier
commit retraites le 25/11, prestations le 25/11), donc rien de plus récent que ce qui est déjà
recopié dans `site/fr/retraites` et `site/fr/prestations_sociales` des repères.

## Déjà suivi / fait / outillage / obsolète

| Point | Classement | Justification | Ligne héritée |
|---|---|---|---|
| Relecture arabe de « الفارق التكميلي » et des intitulés de colonnes (tbl-cnrps-*) | OUTILLAGE | Traduction/relecture-ar, infra éditoriale, pas un fait documentaire | l. 913 |
| Tableaux arabes faits main des trois chapitres retraites attendent la retraduction | OUTILLAGE | Synchronisation de traduction, relève du pipeline AR du socle | l. 1043 |
| `precis/ar/prestations_sociales/_quarto.yml` ↔ `.qmd` arabes non resynchronisés, renvoi `@sec-prest-contributives` non résolu | OUTILLAGE | Traduction différée, infra arabe du précis | l. 1206-1211 |
| Chapitre arabe des prestations familiales garde l'ancien plan et une légende « constantes de 1990 » obsolète | OUTILLAGE | Traduction différée | l. 1236 |
| Libellés arabes de plusieurs figures (aide permanente, montée en charge, montant max) en repli sur le français | OUTILLAGE | Traduction différée, répétée à plusieurs endroits du backlog | l. 1378, l. 1415 |
| « Amen social » resté en « AMEN social » dans `glossaire.yml` (16 occurrences) | OUTILLAGE | Tâche de terminologue sur fichier de configuration éditoriale, pas un fait de contenu | l. 1202 |
| Nettoyer `scripts/generate_cotisations_tables.py` qui écrit encore des tableaux obsolètes (`cnrps_maladie`, etc.) dans `prestations_sociales/tables/` | OUTILLAGE | Script générateur du précis ; absent de `reperes/scripts/` (tables figées en snapshot) | l. 1458-1461 |
| Tableaux faits main sans paramètre amont, renvoi à `backlog-modele.md` (`tbl-rsna-coeur`, `tbl-ar-etat-2026`, etc.) | OUTILLAGE | `backlog-modele.md` est un fichier du précis, absent des repères (tables copiées en snapshot octet-identique) ; suivi du modèle OpenFisca hors périmètre repères | l. 1037-1042, l. 1462-1466 |
| TODO (documentaliste/rédacteur) du précis repris verbatim dans les chapitres (articles à lire, comptes individuels, etc.) | DEJA-SUIVI | `docs/notes/backlog-bascule-retraites.md`, point 4 : ces TODO HTML sont déjà recopiés tel quels dans les chapitres `site/fr/retraites`, donc visibles sans ce backlog | l. 1267, l. 1333, l. 1417, l. 1482 |
| Liens vers volumes non basculés (cotisations_sociales, caisses, prestations_sociales, rémunérations publiques) dans les chapitres retraites | DEJA-SUIVI | `docs/notes/backlog-bascule-retraites.md`, point 1 (« Liens inter-volumes morts ») | l. 1443 |
| Onglet « Base législative » absent sous les tableaux engendrés (pas d'exposition du modèle) | DEJA-SUIVI | `docs/notes/backlog-bascule-retraites.md`, point 2, décision déjà actée pour tout le volume | l. 994-998 |
| Terme `g-indemnite-perte-emploi` absent de la loi n° 96-101 ; `index.qmd` nomme encore le chapitre « la perte d'emploi » | OUVERT mineur classé ici | Toilettage terminologique local, sans enjeu documentaire, à regrouper avec la prochaine passe terminologue | l. 1486-1489 |
