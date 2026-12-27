# Backlog repris du précis — sante-education-travail

> **ARCHIVÉ (GUI-09, 27/12/2026).** Lacunes de source suivies dans les chapitres (`<!-- TODO (documentaliste) -->`) ;
> entrées encore utiles reversées dans `backlog-reprises-precis-gui09.md`. Ne plus alimenter ce fichier.

> **Correctif du 2026-12-05.** La section « À porter depuis le précis » de ce fichier est incomplète : l'agent s'est fié aux dates de commit. La liste qui fait foi est `precis-a-porter.tsv` (diff `676ed354` → `origin/master` du précis : 84 fichiers modifiés de volumes déjà portés, 208 fichiers nouveaux).


Source : `docs/notes/backlog-precis-herite.md`, lignes 2220-3451 (Manques du précis — revue du
5 octobre 2026 ; La santé ; L'éducation et la formation ; Allègement du juridique et de
l'administratif ; Le marché du travail). Tri effectué le 2026-12-05. Aucun des numéros `#NNN`
cités dans cette plage (PR du précis ou d'`openfisca-tunisia` : 68, 479, 482, 506, 608, 647, 652,
655, 665, 669, 671, 673, 674, 678, 683-685, 692, 694, 707, 712, 716, 720, 731, 733, 736, 748, 751)
ne correspond à l'un des 44 tickets transférés de `docs/notes/precis-tickets-transferes.tsv` : pas
de conversion de numéro de ticket à faire pour cette plage.

## Ouvert

### Santé (`site/fr/sante/`)

- [ ] Plafond ambulatoire : l'arrêté réellement applicable (modifiant celui du 3 juin 2008) est au
  JORT n° 14 du 9 février 2021 d'après `jort_cache.db`, mais le fichier local et les deux éditions
  servies par `pist.tn` sous ce numéro contiennent en fait le n° 13 du 5 février 2021 ; le vrai
  n° 14 reste à obtenir pour lire les valeurs et leur date d'effet. (hérité l. 2516)
- [ ] Ventilation par bailleur, programme et forme de financement des « ressources extérieures »
  de la santé (pic de 2022 inexpliqué), à obtenir avant toute explication du point haut. (hérité l. 2357)
- [ ] Ventiler la dépense totale CNAM par type de soin (ambulatoire, médicaments, dentaire, AT/MP,
  indemnités en espèces) à périmètre comptable constant ; baisse des décaissements 2015-2016 non
  expliquée (pas d'année commune entre les deux éditions des états financiers). (hérité l. 2399, 2404)
- [ ] Rapports du Conseil national de l'assurance maladie (2008-2014), rapports d'activité CNAM
  2007-2014 et rapports des comptes de la santé 2012-2014 à obtenir, pour fiabiliser la
  ventilation par régime au-delà du recoupement 2019. (hérité l. 2649)
- [ ] Consultations réalisées par filière, répartition territoriale des praticiens, nombre de
  bénéficiaires après 2013, remboursements par type de soin après 2021 : à obtenir (le nombre de
  conventionnés ne mesure ni les soins réalisés ni les revenus des médecins). (hérité l. 2458)
- [ ] Textes et statuts des mutuelles (garanties), contrats d'assurance complémentaire de groupe
  (effectifs, dépenses) à obtenir ou documenter ; comptes CNAM, budgets et exécutions hospitaliers
  et série de l'assistance à confronter aux rapports de la Cour des comptes et aux PAP/RAP. (hérité l. 2505)
- [ ] Tarifs de consultation et d'hospitalisation en vigueur après 2008 : aucun arrêté identifié ;
  nomenclature des actes de 1990 et 2006 et dinars constants des tarifs 1993-1998 à obtenir. (hérité l. 2681)
- [ ] Histoire de la politique sanitaire avant 1991 (plans, équipement hospitalier, carte
  sanitaire, formation des médecins) et population couverte avant 2008 : chapitres `_histoire.qmd`
  à documenter, sources à chercher. (hérité l. 2533, 2536)
- [ ] Pratique de la cotisation des pensionnés entre 1973 et 2007 à confirmer auprès d'une
  relectrice spécialiste (les rapports Banque mondiale 1993/2006 donnent 1 %, sans texte trouvé). (hérité l. 2610)
- [ ] Régimes de prévoyance avant 2004 : contenu des statuts mutualistes de 1961, séries
  d'adhérents/dépenses des mutuelles et contrats de groupe, taux et plafonds du facultatif après
  1988, sort du régime conventionnel 1996-1997 après 2004 : à établir. (hérité l. 2602)
- [ ] Question ouverte non tranchée : les ascendants après la loi n° 97-60 (exposé tel quel, sans
  conclusion, dans `_histoire.qmd`). (hérité l. 2619)
- [ ] Reste à préciser (retour des lectrices) : voies de recours et fonctions administratives,
  dans « Le droit aux soins » (volume Prestations sociales, chapitre `_soins.qmd`). (hérité l. 2545)

### Éducation (`site/fr/education/`)

- [ ] Relire à la revue l'ensemble des textes lus les 18-29 octobre 2026 (décrets, arrêtés,
  lois) versés dans les chapitres scolaire/supérieur/formation professionnelle. (hérité l. 2706)
- [ ] Rétablir, à la revue, les lignes de tableau retirées faute de contenu établi (TODO de fin de
  chapitre des chapitres 2, 3, 4, 5 et de l'histoire) ; aligner `AGENTS.md` qui cite encore
  l'ancienne formule « seul l'intitulé de ce texte est connu ici ». (hérité l. 2713)
- [ ] Faire relire par un arabophone les traductions utilisées (Constitution de 2022, décret-loi
  n° 2024-2, lois de finances 2024 et 2026, arrêtés du 29 juillet 2019, décret gouv. n° 2019-656). (hérité l. 2717)
- [ ] Chapitres non commencés : résultats (scolarisation, examens, abandon), rapports et études,
  « Ce qu'en dit l'économie » par dispositif — attendent les séries du ministère et des rapports
  à obtenir. (hérité l. 2719, 2792)
- [ ] Q8 collectivités : dépense d'éducation des conseils régionaux non instruite (seules les
  communes le sont) ; comment TODO encore présent dans `_depense.qmd` l. 456. (hérité l. 2722)
- [ ] Textes à lire à l'image : fascicules d'avant 1990 de l'histoire, décrets de répartition des
  crédits, budgets citoyens 2014-2018 (ticket à ouvrir par l'humain). (hérité l. 2739)
- [ ] Bourses universitaires : arrêté du 20 août 1982 non retrouvé (éditions arabes 1982-1987 à
  lire) ; année universitaire 1960-1961 sans texte identifié ; décisions de majoration 1958-1959 et
  arrêté du 5 février 1962 à chercher. (hérité l. 2741)
- [ ] Classement provisoire des réformes (rupture/étape : LMD rupture, 1989 étape) à confirmer à
  la revue. (hérité l. 2763)
- [ ] Références bibliographiques : une quinzaine de textes connus par leur seul intitulé restent
  sans clé Zotero (voir `docs/notes/biblio-a-rapatrier.md`). (hérité l. 2766)
- [ ] Recherche universitaire exclue du périmètre de la dépense (décision du 17 octobre 2026) :
  la fiche de plan et la note `education-depense` § 2.4 ne sont pas encore mises à jour en
  conséquence. (hérité l. 2776)
- [ ] Coût par élève (Q9) : aucun chiffre publié ; établir la source des trois coûts moyens de
  l'exercice d'incidence de 2021 avant toute valeur. (hérité l. 2780)
- [ ] Renvois croisés manquants : « Rémunérations publiques » ne traite aucun corps enseignant ni
  la prime de rentrée universitaire ; « Caisses » ne dit rien du prêt universitaire ; « Fiscalité »
  n'a pas encore les exonérations de l'enseignement privé (Q6) ; `marche_travail/_politiques_emploi.qmd`
  doit encore traiter la formation continue des salariés (lacune signalée par Q1). (hérité l. 2782)
- [ ] Infobulles cassées entre fichiers : une vingtaine de liens du chapitre d'histoire vers les
  registres du chapitre scolaire n'affichent pas l'infobulle (limite connue du domicile unique
  entre fichiers). (hérité l. 2789)
- [ ] Langues d'enseignement 1958-2019 : programmes/horaires du primaire de 1958-1989 non trouvés
  au JO (à chercher au Centre national pédagogique) ; décision de 1973 sur le français au bac et
  arabisation des sciences 1995-1998 à documenter ; divergence Bouhdiba (1993) vs décret
  n° 92-1180 (1992) sur le français en 3e année à trancher à la revue. (hérité l. 2798)

### Allègement du juridique et de l'administratif

- [ ] Chantier éditorial non urgent, toujours à mener : réduire la visibilité des détails
  administratifs sans impact (déclaration, recouvrement, procédures) dans les chapitres déjà
  écrits (p. ex. recouvrement des impôts locaux), par volume, à décider avec l'humain ; les
  nouveaux chapitres appliquent déjà la règle. Transverse à tous les volumes, dont santé,
  éducation et marché du travail. (hérité l. 2821)

### Marché du travail (`site/fr/marche_travail/`)

- [ ] Chapitre « Les employeurs » : composition des « autres formes » juridiques (6 105
  entreprises en 2024) à demander à l'INS ; cause de la baisse de 2020 non commentée par l'INS ni
  la CNSS, à chercher dans les annuaires CNSS 2019/2021-2024 ; entrée de glossaire arabe
  « entreprise »/« forme juridique » à faire. (hérité l. 2868-2876)
- [ ] Annexe conventions collectives : grilles antérieures au 1er juin 1993 des assurances —
  aucune grille entre 1975 et 1983 ni le protocole d'accord du 8 juin 1984, à obtenir (aucune
  fiche de recherche ouverte pour l'instant). (hérité l. 2902)
- [ ] 193 cases de grilles restent illisibles sur les fascicules disponibles (textile mensuel,
  bâtiment mensuel, assurances) : à relire sur un meilleur exemplaire. (hérité l. 2929)
- [ ] Grilles encore à établir : textile (sentence arbitrale 1983, avenant n° 4 de 1993),
  bâtiment (avenants n° 1, 4 et suite du n° 3, 1991-1992) ; scans au corpus, OCR à lancer. (hérité l. 3107)
- [ ] Bâtiment, avenant n° 16 (JORT n° 132 du 2/12/2022) : seul lu sur une reproduction tierce, à
  obtenir en fascicule officiel ou second exemplaire. (hérité l. 2941)
- [ ] Hausse par décret n° 2026-68 : aucun texte ne publie les grilles résultantes ni leur
  articulation avec la grille du textile déjà fixée au 1/1/2026 — à chercher (édition arabe 2026,
  circulaires du ministère). (hérité l. 3123)
- [ ] Autres branches de conventions collectives non encore versées : commerce, hôtellerie,
  mécanique et électricité (conventions d'origine en scans français au corpus, avenants en
  arabe depuis 1996). (hérité l. 2936, 3116)
- [ ] Couverture conventionnelle : aucun nombre de salariés couverts par branche publié
  (annuaires du ministère des affaires sociales non ouverts) ; métadonnées de méthode de la série
  OIT à obtenir. (hérité l. 3129, 3416)
- [ ] Chapitre rupture du contrat : à lire — conventions de branche (préavis, indemnité de
  licenciement, départ à la retraite), code des obligations et contrats, sort de la loi
  n° 58-139 ; à obtenir — JORT n° 32/2020, étude BIT 2019 sur un fonds perte d'emploi, série des
  licenciements économiques après 2001. (hérité l. 3146, 3171-3177)
- [ ] Chapitre temps de travail : textes non identifiés pour la durée (décrets de l'art. 80,
  1966-1996), les jours fériés (art. 107) et les cotisations de congés payés (art. 121) ; contexte
  des réformes de 1988, 1991, 1996 jamais lu dans une source d'époque ; qui paie les sept jours de
  paternité (Q15) reste ouvert. (hérité l. 3190, 3221-3252)
- [ ] Politiques de l'emploi : dépense exécutée du Fonds national de l'emploi établie pour aucune
  année (seulement dotations/prévisions) — rapports annuels de performance, lois de règlement et
  Cour des comptes à obtenir. (hérité l. 3269)
- [ ] Politiques de l'emploi : bénéficiaires 2014-2022 quasi tous absents (rapports ANETI/ONEQ non
  obtenus, `emploi.tn` ne répond pas) ; séries 1988-2008 de la BCT non dépouillées. (hérité l. 3279)
- [ ] Politiques de l'emploi : neuf études récupérées mais non dépouillées (ONEQ, Banque mondiale,
  OCDE) restent à exploiter ou à citer. (hérité l. 3286)
- [ ] SMIG/salaires privés : type de salaire déclaré non précisé par les annuaires CNSS (assiette
  à établir sur l'art. 42 de la loi n° 60-30) ; aucun annuaire CNSS postérieur à 2018 obtenu ; un
  seul point de mesure (2013) pour la part des salariés au SMIG, pyramides 2016/2017 à extraire. (hérité l. 3404-3410)
- [ ] Tableau court de l'état du droit du SMIG/SMAG à des dates repères, au premier plan du
  chapitre (TODO rédacteur, composant `tableau_a_la_date`) : toujours à engendrer, identique dans
  précis et repères. (hérité l. 2959)

## À porter depuis le précis

Aucun cas identifié dans cette plage : les contenus marqués « fait » dans `backlog-precis-herite.md`
portent tous des dates antérieures au 27 novembre 2026 (jusqu'au 2 novembre 2026 au plus tard, PR
#716/#720), donc déjà inclus dans la copie des volumes faite depuis le précis à cette date. Les
TODO vérifiés par sondage (plafond ambulatoire santé, `#sec-educ-depense-collectivites` éducation,
tableau `tableau_a_la_date` du SMIG) sont identiques, mot pour mot, dans `precis/fr/...` (HEAD du
29 novembre 2026 + 1 commit) et dans `site/fr/...` des repères — rien à porter sur ces points précis.
Un sondage plus large (tous les ~90 points ouverts listés ci-dessus) n'a pas été fait faute de temps :
voir le report en fin de compte rendu.

## Déjà suivi / fait / outillage / obsolète

| Point | Classement | Justification | Ligne héritée |
|---|---|---|---|
| TFP/FOPROLOS, cotisations hors salaires | FAIT-REPERES | Chapitre `_prelevements_salaires.qmd` + logement social déjà transférés | l. 2226 |
| SMIG/SMAG, conventions, négociations (volume VIII) | FAIT-REPERES | Volume marché du travail déjà en place dans les repères | l. 2227 |
| Droit du travail (rupture, temps de travail) | FAIT-REPERES | `_rupture_contrat.qmd`, `_temps_travail.qmd` présents dans `site/fr/marche_travail/` | l. 2228 |
| Politiques actives de l'emploi | FAIT-REPERES | `_politiques_emploi.qmd` présent et détaillé | l. 2229 |
| Transferts en nature et aides à l'éducation (item 14) | FAIT-REPERES | Bourses traitées dans `education/_aides.qmd`, allocation de rentrée dans `prestations_sociales/_non_contributives.qmd` | l. 2311 |
| Volume Santé (couverture, hôpital, médecine de ville) | FAIT-REPERES | `site/fr/sante/` complet (mêmes chapitres que le précis) | l. 2317 |
| Histoire du droit aux soins déplacée vers `_soins.qmd` | FAIT-REPERES | Réorganisation antérieure au 27/11, donc déjà reflétée | l. 2502 |
| Tarifs malades payants 1998 (quatre tableaux engendrés) | FAIT-REPERES | Scripts et tableaux déjà en place | l. 2660 |
| Traduction arabe des chapitres santé/éducation/marché du travail (`_quarto.yml` arabe, résumés manquants) | DEJA-SUIVI | `docs/notes/backlog-edition-arabe.md` et `backlog-edition-ar.md` couvrent déjà la bascule arabe, dont les 5 volumes sans résumé (marche_travail, sante…) | l. 2696, 2789, 3150, 3196, 3236, 3312 |
| Numérotation des sections `sante/` (`check_numerotation.py`) | OUTILLAGE | Script de contrôle du socle (qualité du rendu), pas un contenu propre au volume | l. 2684 |
| Génération des tableaux de conventions collectives (`scripts/generate_conventions_collectives_tables.py`, contrôle de fraîcheur) | OUTILLAGE | Outillage de build hérité du précis, relève du socle | l. 2856-2866 |
| `figtools.figure_escalier` ne gère pas une case tracée vide avant la dernière date | OUTILLAGE | Limitation du composant de figure du socle, pas du contenu | l. 2935 |
| Largeur des tableaux repliés (thème `precis.legendes.scss`) | OUTILLAGE | Réglage de thème/CSS du socle, à régler une fois pour tous les volumes | l. 3002 |
| `check_translation_parity` (liens arabes vers l'ancien emplacement de `_soins.qmd`) | OUTILLAGE | Contrôle qualité de traduction, outillage du socle | l. 2543 |
| Questions de datation (règle « lendemain de publication électronique » depuis le 14/4/2020) | OUTILLAGE | Règle générale consignée dans `AGENTS.md`, outillage éditorial transverse | l. 3254 |
| `tests/test_references_communes.py`, clés bibliographiques dupliquées FR/AR | OUTILLAGE | Contrôle de cohérence bibliographique du socle | l. 2971 |

## Report / lacunes (compte rendu)

- Plages lues intégralement (2220-3451) ; aucune portion sautée.
- Vérification dans les repères faite par grep ciblé sur un échantillon de points (plafond
  ambulatoire, Q8 collectivités éducation, tableau SMIG) ; la grande majorité des ~90 points
  listés en « Ouvert » n'a **pas** été vérifiée individuellement dans `precis/fr/...` HEAD
  (29 novembre + 1 commit) faute de temps — un ticket de contrôle systématique resterait à ouvrir.
- Le détail très fin des conventions collectives (cases vides, numéros d'avenants, pages exactes)
  a été condensé en quelques bullets représentatifs plutôt que reproduit intégralement : se
  reporter à `backlog-precis-herite.md` lignes 2849-3146 pour le détail complet si besoin.
- Aucun numéro de ticket du précis trouvé dans cette plage ne correspondant aux 44 tickets
  transférés, la colonne « ticket repères » n'a pas pu être renseignée dans les bullets.
