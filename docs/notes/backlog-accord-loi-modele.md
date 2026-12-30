# Backlog — accord loi ↔ modèle (SOC-10, jalon tn-j6)

Outil : `ppg-agreement` (core #79). Lit `dispositifs/*.yml` (paramètres à `chemin`, `valeurs` saisies
d'après la loi) et l'instantané `data/instantanes.yml` ; planchers dans `agreement.lock.yml`.

## Gestes (rejouables)

    free -g   # available ≥ 10 Go
    systemd-run --user --scope -q -p MemoryMax=14G -p MemorySwapMax=0 uv run --with-editable \
      ../../openfisca-tunisia ppg-snapshots --module openfisca_tunisia:CountryTaxBenefitSystem \
      --from-measures dispositifs --output data/instantanes.yml
    uv run ppg-agreement --csv /tmp/agr-tn.csv        # --write-lock après une amélioration jugée

## Première mesure (25/12, openfisca-tunisia cb5901cd, core f850cd7)

- `dispositifs/irpp.yml` n'avait aucune section `parametres` : ajout de `bareme_irpp`
  (`chemin: impot_revenu.bareme`), valeurs 1990, 2017, 2025 saisies d'après le JORT (2017 : JORT
  n° 105/2016 p. 3832 — et non 3831, page de l'article 13 : corrigé le 25/12, voir ci-dessous ; 2025 : JORT n° 149/2024 p. 6429, couche texte de jort_texte.db ; 1990 : note
  commune DGI n° 3/2017, qui reproduit le barème en vigueur jusqu'au 31/12/2016) et non d'après les
  tableaux du chapitre, générés depuis le modèle.
- Résultat : valeur 3/3, date 3/3, texte 3/3 (100 %) ; **aucun désaccord**. Planchers écrits.
- `uv.lock` : ppg-core monté à f850cd7 (seule dépendance changée) pour disposer de `ppg-agreement`.

## Deuxième mesure (25/12 : déductions pour charges de famille ; openfisca-tunisia #580, core #80)

- `dispositifs/irpp.yml` : étape `irpp-famille-2019` (loi 2017-66, art. 54, JORT n° 101 du 19-12-2017,
  p. 4289, couche texte ; effet aux revenus 2019 par l'art. 67 § 4) et cinq paramètres
  `deduction_famille_{chef_de_famille,enf1..enf4}` (`impot_revenu.deductions.famille.*`), valeurs
  1990 (code de 1989, art. 40, JORT n° 1 de 1990, p. 8, lu à l'image) et 2019.
- openfisca-tunisia #580 (0.200.2) : référence JORT de la valeur de 1990 des cinq paramètres (le modèle
  n'en avait pas, ou une entrée non datée sans acte) ; instantané capturé sur cette branche.
- core #80 : `act_ids` ne franchit plus une mention de journal (le faux acte « loi 101 » créait 5
  désaccords de texte à 2019). Report « Pour le core » ci-dessous : **fait**.
- Résultat : valeur 13/13, date 13/13, texte 13/13 (100 %) ; planchers réécrits.

## Troisième mesure (25/12 : enfant étudiant, enfant infirme, parent à charge, limites d'âge ; openfisca-tunisia #581)

- `dispositifs/irpp.yml` : cinq étapes, une par loi, chacune lue sur la couche texte du JORT :
  `irpp-infirme-2004` (LF 2005 art. 50, JORT n° 105/2004 p. 3440), `irpp-famille-2009` (LF 2010
  art. 40, n° 102/2009 p. 3919), `irpp-famille-2013` (LF 2014 art. 94, n° 105/2013 p. 3699),
  `irpp-infirme-2017` (LF 2018 art. 55, n° 101/2017 p. 4290), `irpp-parent-2019` (LF 2020 art. 41,
  n° 104/2019 p. 4435) ; sept paramètres `deduction_famille_{enf_sup,infirme,parent_taux,parent_max,
  parent_plaf,age,age_sup}`, valeurs 1990 lues à l'image (JORT n° 1/1990 p. 8, art. 40 § II-IV).
  Rattachement explicite (`etapes:`) : plusieurs étapes commencent le même jour (2017, 2019), et
  l'ordre de la liste garde aux paramètres déjà mesurés leur étape par défaut.
- Dates (années de revenus) : aucune de ces lois n'a de clause propre pour ces articles (clauses
  générales « à compter du 1er janvier N+1 » relues : LF 2005 art. 89, LF 2010 art. 56, LF 2014
  art. 95, LF 2020 art. 58 ; LF 2018 art. 67 § 4 ne vise que les art. 29 et 54). Année N retenue
  comme le modèle : notes communes 33/2005, 7/2018, 3/2020 **citées par le modèle, non relues** ;
  2009 et 2013 dérivés de la même lecture, sans note.
- openfisca-tunisia #581 (0.200.3) : références 1990 de `age`, `age_sup`, `parent_taux` ; journal et
  page des relèvements ; paragraphe de `enf_sup` corrigé (§ 1 et non § 2) ; **correction** :
  `nb_enf` comptait l'enfant de 20 ans (`age <= 20`) alors que le code dit « moins de 20 ans ».
- Résultat : valeur 28/28, date 28/28, texte 28/28 (100 %) ; planchers réécrits.

## Quatrième mesure (25/12 : minimum d'impôt de l'art. 12 bis ; openfisca-tunisia #584)

- Paramètre `minimum_impot_avantages` (`impot_revenu.minimum_impot.taux`, datation `effet`) et cinq
  étapes `irpp-minimum-{1993,1994,1997,1999,2017}`. L'écart connu (0 jusqu'en 1998 dans le modèle)
  est corrigé dans le modèle (30 % 1993-1996, 45 % 1997-1998). Résultat : 34/34 sur les trois
  composantes ; planchers réécrits.
- Restent à mesurer : `impot_revenu.tspr.*`, `impot_revenu.exoneration.seuil`.

## Correction de pagination (25/12, openfisca-tunisia #583)

- L'article 14 de la LF 2017 (barème, abattement des salaires) est en **p. 3832** du JORT n° 105 du
  27-12-2016 (en-tête de page de la couche texte, `pdftotext`, et image du fascicule) ; la page 3831
  porte les articles 10 à 13. Erreur reprise partout (modèle, dispositif, chapitre fr/ar, générateur
  des tableaux, notice `lf-2017` des references.json) : corrigée partout, tableaux régénérés, pages
  IRPP rendues (golden : deux pages, texte de cellule seul).
- L'article 73 de la LF 2014 (exonération des 5 000 dinars, abrogation de l'abattement SMIG) est en
  **p. 3692** du JORT n° 105 du 31-12-2013, et non 3691 (modèle seul).
- Écart de texte noté, non tranché : la LF 2014 art. 73 § 1 ajoute à l'article 38 du code un
  « numéro 22 » ; la LF 2017 art. 14 § 5 abroge le « point 23 … tel que ajouté par le paragraphe 1
  de l'article 73 » de la LF 2014. Numérotation à vérifier dans l'édition arabe (texte qui fait foi).

## Incertitudes ouvertes (créée le 29/12 à la demande de roadmap)

Une ligne par point : lot, texte, lecture retenue, ce qui la confirmerait.

- Lots 13 à 23, D. gouv. 2015-462, D. 2016-1, 2019-209, 2019-1133, 2020-767, 2022-797 : crans cumulés entre eux et avec les
  majorations propres des corps (« lecture cumulative », probable). Non confirmée par une grille indépendante
  (recherche du 29/12, `tier-c/lot20-verification.md`). Confirmerait : grille ministérielle ou syndicale, bulletin
  de paie type ou simulateur donnant l'ISM seule après 2018. Essai de relock de deploy (29/12, 0.201.35 → 0.201.45) :
  0 écart sur 1 053 montants de cas types et sur les 8 agrégats, les ISM ne nourrissant ni les uns ni les autres ;
  le lab ne peut donc pas juger cette lecture. Piste : un cas type « agent public » lisant les ISM (à proposer).
- Lots 14 et 16, D. 2014-2597 et 2014-2598 : lecture A (hausse datée du 1/1/2014) retenue, le juriste penche
  pour B. Confirmerait : note CNRPS, fiche de paie de 2014, texte arabe.
- Lot 13 : 315 ISM A1 à « +40 au 1/7/2019, +50 au 1/1/2020 » : convention de date (avec ou sans rappel).
  Confirmerait : circulaire d'application de 2019-1133.
- Lots 17 et 18, D. 2012-518 (contrôleurs des règlements municipaux) : arrêt à la publication (2012-06-08),
  faute de clause d'effet. Confirmerait : note de la DGFP ou texte d'application.
- Lots 18 et 19, D. 2004-1327, 2013-3114, 2014-2438 : date de publication retenue, sans clause d'effet.
  Confirmerait : circulaire ou texte d'application daté.
- Lot 19, EPS et jeunesse et sports : baisse 756 → 573 entre 2010 et 2014 laissée (indécidable). Confirmerait :
  texte de 2010-2014 réduisant l'indemnité, ou erreur de saisie avérée du modèle.
- Lot 21, D. 2014-3774 : tranches « en janvier » datées du 1er janvier ; cumul avec 2016-1 probable. D. gouv.
  2019-215 : 1 187 / 1 083 lus comme valeurs finales de mars 2019 (2016-1 et 2019-209 inclus). D. gouv. 2018-842 :
  affectation 977/833 par grade déduite de la hiérarchie (tableau mêlé à l'extraction). Confirmerait : texte
  arabe relu à l'image, grille du ministère de l'éducation ou de la jeunesse et des sports.

## Reports

- [ ] **Périmètre étroit** : un seul paramètre (le barème). Étendre aux paramètres IRPP dont le chapitre
  donne des valeurs vérifiées : déductions pour charges de famille (`impot_revenu.deductions.famille` : chef de famille, quatre enfants, enfant étudiant, infirme, parent à charge, limites d'âge : FAITS le 25/12),
  abattements des salaires et pensions (`impot_revenu.tspr.*`), seuil d'exonération
  (`impot_revenu.exoneration.seuil`) ; minimum d'impôt FAIT le 25/12 (4e mesure). Chaque ajout demande des
  étapes datées dans le dispositif (sinon désaccords de date) : à instruire avec le juriste.
- [ ] **Étapes du dispositif non publiées** (constaté 25/12) : aucune page rendue ne reprend les
  `etapes` de `dispositifs/irpp.yml` (ni le texte de l'étape 2017 ni celui de 2019) ; la chronologie de
  la page IRPP n'est pas câblée sur le dispositif. À vérifier avec le socle (`policies` de
  structure-fr.yml) avant de compter sur le dispositif pour l'affichage.
- [ ] **Notes communes non relues** : 33/2005, 7/2018, 3/2020 (rattachement des relèvements de
  l'art. 40 à l'année de revenus N-1) ; aucune note pour les relèvements de 2009 et 2013. À trouver
  (site de la DGI ; `tunisia-data/data/raw/minfinances/notes_communes` n'en a que trois autres) et
  lire pour passer ces dates de « lecture du modèle » à « attestée ».
- [ ] **Âge de l'enfant** : la loi dit « au 1er janvier de l'année d'imposition » ; le modèle lit
  l'âge au premier mois de la période (année de revenus). Si l'année d'imposition est celle de la
  déclaration (N+1), l'écart est d'un an : à instruire avec le juriste.
- [x] (25/12, openfisca-tunisia #585 = 0.201.1, tunisia PR accord-tspr-mesure : accord 49/49, planchers relevés) **Prochaine mesure : `impot_revenu.tspr.*`** (abat_sal 10 % 1990 ; max_abat_sal ∞ puis 2 000 D
  en 2017, LF 2017 art. 14 § 2 p. 3832 ; abat_pen 25 % puis 30/40/50 % 2027-2029 ; abat_pen_etr 0,
  25 % 1997, 80 % 2006 ; abattement_pour_salaire_minimum 500 D 2004, 1 000 D 2009, abrogé 2014 :
  LF 2005 art. 49 p. 3440, LF 2010 art. 39 § 2 p. 3919, LF 2014 art. 73 § 2 p. 3692 ; smig_ext) et
  `impot_revenu.exoneration.seuil` (5 000 D 2014, LF 2014 art. 73-1 p. 3692 ; abrogé 2017, LF 2017
  art. 14 § 5 p. 3832, qui vise le « point 23 » de l'art. 38). Valeurs à lire au JORT (1990 :
  art. 25-26 du code, JORT n° 1/1990 p. 6) avant d'écrire.
- [ ] **Page PNAFN non rendue** (25/12, PR #84) : `pnafn_allocation.md` régénéré (palier de 150 D
  daté du 1er avril 2015 par le modèle, au lieu du 1er janvier) ; le rendu de
  `prestations_sociales/_non_contributives` (fr, ar) et la figure `fig_pnafn_allocation` sont laissés
  à la session du chantier PNAFN (fichiers modifiés non commités dans l'arbre principal).
- [ ] **Leçon (25/12)** : #83 fusionnée avant la fin de ses contrôles (`--admin` sur « pending ») ;
  main en échec jusqu'à #84 (dérive de `data/instantane-tables.yml` : après tout changement du modèle
  lu par un tableau, lancer `ppg-tables --capturer` puis `ppg-tables` ; et la recette refuse le mot
  « openfisca » même dans un commentaire HTML d'un chapitre). Toujours attendre les contrôles.
- [x] (25/12, core #116) `ppg-tables --capturer` échouait à capturer l'arbre du modèle (`from socle.inventaire`,
  reliquat du renommage en ppg_core ; aussi dans les squelettes de ppg-scaffold) : corrigé.
- [x] **Pivot `population-ins-cnat` périmé** (ppg-verify-all, 25/12) : faux positif — les valeurs 2021 et 2024
  signalées sont les lignes des éditions antérieures (`retenu = non`), la ligne retenue porte déjà l'édition
  2021-2025. Série déclarée et ignorée dans `pivots.lock.yml` (comme `cnat-pib-nominal`) ; `ppg-pivots --etat` : tout à jour.
- [x] **MOD-17 (tranché 25/12 ~13 h : option A ; openfisca-tunisia #586 = 0.201.2, séries datées 17/03/1985)** : `regimes_speciaux/deputes` daté du 17/03/1985
  confirmé (loi 85-16, JORT n° 21 du 15/03/1985 pp. 375-377 : pas de clause d'effet, droit commun).
  `gouvernement_deputes_gouverneurs` n'est lu par aucune formule mais porte seul le gouvernement (loi
  83-31) et les gouverneurs (loi 88-16). Options : A garder ; B restreindre/renommer
  `gouvernement_gouverneurs` (recommandé, après sourçage JORT des taux) ; C supprimer. Les notes
  « non chargé (#473) » du backlog d'audit du modèle sont périmées.
- [x] **Reports MOD-17** (25/12 soir, juriste ; openfisca-tunisia #588 = 0.201.4) : LF 2026 art. 102 lu
  (JORT 148/2025 p. 4257 ar : pension 30/60/90 % de tous les éléments de la منحة النيابية ; art. 5 nouveau
  13,25 %/20,5 % ; effet 13/03/2023, art. 103) ; 83-31 (JORT 23/1983 p. 808), 88-16 (JORT 20/1988 p. 427),
  2007-43 (p. 2198 : employeur au 1er janvier 2007-2009, et non juillet), DL 2011-48 (p. 844, hors 85-16),
  2005-54 et 2015-39 (extensions de champ, sans taux) vérifiés. Série salarié commune aux trois lois :
  clé unique gardée (départ 27/03/1983), pas de scission.
- [ ] **Reports MOD-17, reliquat** : LF 2002 art. 85 (p. 4260), valeurs 0,137/0,142 et +2 points employeur
  de 2019 (loi 2019-37 : atteint-elle les régimes spéciaux ?) ; supplément semestriel de 83-31 art. 3 (OCR
  « $ % ») à relire à l'image ; loi 85-16 d'origine (art. 3) non relue ; date de publication de 88-16
  (22 ou 25/03/1988) ; art. 3 nouveau non porté en paramètre dans `deputes/`.
- [x] **Dispositif IS** (25/12 soir) : `dispositifs/is.yml`, taux de droit commun 1990-2024 et minimum
  d'impôt régime normal 2006, 2013 (lus au JORT). Désaccord trouvé : minimum 0,2 % daté 2014 dans le modèle,
  2013 par la loi (LF 2014 art. 48 § 4, p. 3680) → corrigé par openfisca-tunisia #588.
- [x] **IS, reliquat** (25/12 nuit, juriste ; openfisca-tunisia #590) : minimum 1990-2005 = une seule
  réécriture, loi 97-88 art. 46 (JORT 104/1997 p. 2439 : 0,5 % plafonné à 1 000/2 000 D, 100 D sans CA ;
  effet 1/1/1998, art. 90) — étape `is-minimum-1998`, chronologie seulement (régime de plafond absent du
  modèle) ; planchers 2011 (loi 2010-58 art. 38, p. 3474 ; art. 50, p. 3477) ; plancher réduit 300 D 2014
  (art. 48 § 2, p. 3680 ; le § 4 ne vise que le 0,2 % ; art. 95 p. 3699) → **décision « minimum réduit
  2014 » levée : 2014 confirmé** ; taux 10 % (1990), 35 % (1990), PME 20 % (2018, supprimé 2021), 40 %
  (2024) saisis. Accord 102/102 (IS + TVA + IRPP + CNRPS). Pages corrigées dans le modèle (3680, 4271,
  3430-3431, 3431).
- [ ] **IS, reports** : intitulés arabes de is.yml FAITS le 25/12 nuit (sommaires des éditions arabes, documentaliste ;
  2024-48 lu par le juriste ; « code annexé » traduit, non imprimé tel quel) ; LF 2001-2005 relues seulement par filiation du code et catalogue
  (couche texte chiffrée) ; origine des tirets du 10 % ajoutés 1990-2016 et texte supprimant le tiret
  « exportation » (loi 2006-80 art. 5) ; pages LF 2019 art. 14/18 (4529/4531) non vues à l'image ; modèle :
  minimum d'impôt 1990-2005 (plafond) non représenté ; plus-value optionnelle non mesurée .
  **Lot du 26/12 (juriste, lecture à l'image)** : LF 2019 (loi 2018-56) art. 14 = p. 4528-4529 (et non 4529
  seule), art. 18 = p. 4531 (effet 1/1/2021), art. 16 § 3 p. 4530 (minimum 0,2 %/0,1 %) ; LF 2025 (loi 2024-48)
  art. 37 = p. 3430-3432 (§ 1 p. 3430-3431, § 2 40 % p. 3431, § 16 effet p. 3432) → notes du modèle corrigées
  (openfisca-tunisia #596) et `is.yml` complété ; loi 2006-80 art. 5 § 1 (p. 4301) AJOUTE le tiret
  « exportation » au 10 % (bénéfices dès 2008). Reports : texte qui RETIRE ce tiret (LF 2009-2018, art. 49 § I)
  non trouvé ; éditions arabes des LF 2019 et 2025 non relues ; `jort_cache.db` sans pages pour 2018-56.
- [x] **Dispositif TVA** (25/12 soir) : `dispositifs/tva.yml`, taux normal, réduit, intermédiaire, majoré
  1988-2018 lus au JORT ; accord 66/66 après openfisca-tunisia #589 (0.201.5 : entrée 2002 du taux
  intermédiaire, simple codification par la loi 2001-123, passée en note). Reliquat : fascicule 2001 (couche
  texte chiffrée) décodé (juriste, 25/12 nuit) : aucun article ne modifie l'art. 7 (art. 40 : internet à
  10 %, chiffre lu au catalogue, p. 3178 à voir à l'image) ; FTS des titres du catalogue 1988-2017 : aucune
  autre modification des taux généraux (seulement des déplacements de produits entre tableaux et des taux
  par produit) ; preuve partielle : OCR non fait de 88-145 art. 23-26, 89-115 art. 28-29, 92-122 art. 83-84
  et 109, 93-125 art. 51, 94-127 art. 86, 95-109 art. 36-40, décret 93-2090 ; recherche sur titres seulement ;
  taux nuls et tableaux A/B/B bis/C non saisis ; nuance d'effet 2018 (art. 67 § 2-3) absente du modèle.
- [x] **Régimes spéciaux 2019-2020** (openfisca-tunisia #589) : loi 2019-37 art. 4 (JORT 35/2019 p. 1314 — et non 1313, relu
  par le juriste le 25/12 nuit) limitée aux art. 9 et 13 de la loi 85-12 → paliers 13,7/14,2 % salarié et 22,5 % employeur retirés
  du nœud gouvernement/députés/gouverneurs. LF 2002 art. 85 (JORT 104/2001 p. 4260), 83-31 art. 3 (supplément
  5 % par semestre au-delà de 2 ans, p. 808) et 85-16 art. 3 d'origine (30/60/90 %, p. 376) vérifiés.
- [x] **Décisions tranchées par l'utilisateur (25/12 soir, « je suis tes recos »)** — (1) remplacée par la décision 1A du 26/12 (lecture en points) ; (2) et (3) faits :
  (1) RSNA quote-part → **B**, lecture littérale (fraction × taux global), après relecture des décrets
  97-555 et de 2003 ; puis corriger le modèle et sortir le brouillon vers `dispositifs/` ;
  (2) crédit d'impôt en arabe → **B**, aligner le chapitre sur « الاعتماد الجبائي » (loi 87-48), après
  lecture de l'art. 27 de la LF 1983, éd. arabe ; (3) pensionnés CNRPS 1973 → **A**, garder 2 %.
  → (2) FAIT le 26/12 (LF 1983 art. 27-28, LF 1988 art. 29, LF 1989 art. 60 lus en arabe à l'OCR ; voir
  resolution-todo-irpp.md) ; (3) appliqué (rien à changer) ; (1) reste à faire.
- [x] **Dispositif cotisations (RSNA, pensions)** (FAIT : tunisia #99, `dispositifs/rsna-pensions.yml`) — décision 1 finalement A (26/12, après relecture) : le brouillon peut passer dans `dispositifs/` avec la lecture en points (valeurs du modèle), la lettre de l'art. 5 b exposée en note ; brouillon
  `dispositifs/rsna-pensions.yml` (ex-brouillon, 26/12 ; 1960, 1974, 1988, 1994, 1997, 2003 lus au JORT). Désaccord
  d'interprétation avec le modèle sur la quote-part (art. 5 b du décret 74-499) : le modèle la lit en points de
  salaire (partage 5/18 – 13/18), le texte en fraction × taux global ; écarts dès 1997 (employeur 7,0139 % contre
  6,5625 % ; 2003 : 7,7639 % contre 7,2125 %, salarié 4,7361 % contre 4,5625 %). Reliquat : date d'effet de
  1997 (loi 97-4, décret 97-555) indécidable ; art. 64 du décret 74-499 non relu ; lois modifiant l'art. 41 de
  la loi 60-30 avant 1997 non relues ; décrets 2001-779, 97-1927, 90-1455 non lus.
- [x] **Dispositif CNRPS régime général** (25/12 nuit, juriste ; openfisca-tunisia #590) : `dispositifs/cnrps.yml`,
  retenue de l'affilié et contribution de l'employeur 1959-2020, tous paliers relus au JORT (59-18, 74-101,
  85-12, 94-71, 2001-123 art. 85, 2007-43 : salarié juillet / employeur janvier, DL 2011-48, 2019-37 art. 4
  p. **1314** et non 1313). Accord 100 % (valeurs, dates, textes après normalisation des références
  employeur du modèle). Reports : éditions arabes non lues ; intitulés arabes lus au sommaire pour 2007-43,
  DL 2011-48, 2019-37, repris du modèle (marqués) pour 59-18, 74-101, 85-12, 94-71, 2001-123 ;
  « 7 % » de 74-101 art. 39 à relire à 200 dpi ; dates 1959/1975 conventionnelles ; 85-12 : 12 ou 13/09/1985
  (décret de 1883 sur l'entrée en vigueur non lu) ; chapitre ou page non branché sur ce dispositif.
- [x] **CNRPS hors retraite** (25/12 nuit, juriste ; openfisca-tunisia #592 = 0.201.7, références seulement) :
  `cnrps.yml` étendu — prévoyance/maladie employeur et affilié (décret 73-91 art. 14, 16, 18, effet 1/4/1973 ;
  décret 2007-1406 art. 4 : employeur 2/3/4 % juillet 2007-2009, affilié 1,88/2,75 % 2008-2009, pas de palier
  2007), pensionnés (art. 13 : 1/2/3/4 % 2007-2010), capital-décès (74-572 art. 7 : 1 % et 0,5 % ; 93-308 :
  taux inchangés, assiette élargie, effet 1/7/1993 — et non 1/1/1993 dans le modèle, corrigé). Accord 116/116.
- [ ] **CNRPS hors retraite, reports** : pensionnés 2 % en 1973 (art. 15 du décret 73-91) saisis en lecture
  littérale, portée incertaine (régime facultatif ?) — **gardés (décision A du 25/12)** ; capital-décès 1974 : aucune date
  d'effet (1/6/1974 = convention) ; non lus : circulaire PM n° 12/1993, décrets 2007-1366 et 2007-1367, loi
  2017-47, décret gouvernemental 2021-318, décret du 12/04/1951 ; régime facultatif (art. 5 et 14 du décret
  2007-1406 : actifs 4 → 2,75 %, pensionnés 3 → 4 %) non modélisé ; aucun palier après 2010 trouvé (recherche
  catalogue seulement) ; sommaires arabes de 1973, 1974, 1993 non lus.
- [x] **Dispositif CNSS hors pensions** (26/12, juriste ; openfisca-tunisia #593 = 0.201.8, références seulement) :
  `dispositifs/cnss.yml` — majoration patronale 0,5 % (loi 74-101 art. 57, JORT n° 80/1974 p. 2919, image : accord),
  AT (décret 95-538 art. 1-2, p. 690-691), protection sociale 0,4 % (loi 96-101 art. 5, p. 2320 ; maintenu par
  2002-24), taux global 13/5 (loi 97-4), assurance maladie 5,32/6,04/6,75 % (décret 2007-1406 art. 6, JORT n° 49/2007
  p. 2158-2159, OCR). Accord : valeur 122/124, date 123/123, texte 119/121 (planchers réécrits). Écarts restants :
  maladie 1997 (3,4306/1,3194 : aucun texte, indécidable) ; citation de la protection sociale (2002-24 contre 60-30).
- [ ] **Taux par branche imprimés par la CNSS** (documentaliste, 26/12 ; piste de l'utilisateur) — sources
  secondaires (rang 2), lues en couche texte, images non revues :
  (a) CNSS, *Rétrospective financière (Ressources – Emplois) 1990-2004*, p. 5-8
  (`tunisia-data/data/raw/caisses/cnss/retrospective/cnss_retrospective_financiere_1990-2004.pdf`, fiche
  `sources/cnss-retrospective-financiere-1990-2004.md`) : 01/10/1996-31/12/2002 (loi 97-4) PF 2,9611/1,1389 (4,10),
  AS 4,5139/1,7361 (6,25), pensions 7,0139/4,4861 (11,50), AT 0,7222/0,2778, PST 0,2889/0,1111, FSE 0,5 ; dès le
  01/01/2003 PF 2,2111/0,8889 (3,10), pensions 7,7639/4,7361 (12,50), le reste inchangé ;
  (b) CNSS, *Annuaire statistique 2013* (fr), p. imprimée 303 (PDF p. 340), et *Annuaire 2010* (ar), p. 205
  (« بداية من غرة جويلية 2010 ») : maternité 0,6139/0,2361, décès 0,4694/0,1806, soins 4,0006/2,7494 (6,75),
  total 16,57/9,18/25,75.
  → CONFIRME toutes les valeurs du modèle (y compris le déplacement de 0,0278 famille → pensions de 2003, désormais
  sourcé par la CNSS) et la lecture en points (décision 1A). À FAIRE : (1) citer ces publications dans les
  références du modèle (famille, maternité, décès, AT, PST, pensions) ; (2) DATE : la CNSS applique les taux de la
  loi 97-4 au **01/10/1996** (le modèle et le guide : 04/02/1997, publication) — l'art. 2 de la loi ne date que la
  réduction conventionnelle ; à trancher (texte d'abord ; la CNSS comme indice) ; (3) FAMILLE 1996-2002 : 4,10
  (2,9611/1,1389) imprimé par la CNSS, absent du modèle (qui ne commence qu'en 2003) ; (4) maladie 2003-2006 et
  2007-2009 : tableaux non retrouvés ; ventilation de l'AS avant 2003 non imprimée.
  **26/12 : annuaire 2006 (fr, scan local `annuaire2006fr_scan.pdf`, PDF p. 162 = p. imprimée 123, page pivotée
  de 90°, lue à l'image)** « Taux de cotisations patronales & ouvrières » 2006, régime général : PF 2,2111/0,8889,
  AS 4,5139/1,7361 (6,25, non ventilées), pensions 7,7639/4,7361, ATMP 0,7222/0,2778, PST 0,2889/0,1111, FSE 0,5 ;
  total 16/7,75 → taux de 2003 inchangés en 2006, conformes au modèle ; maladie/maternité/décès toujours non
  ventilés. Annuaires 2007-2009 : introuvables en ligne (CDX Wayback de cnss.tn : seuls 2010, 2013, 2017) →
  exemplaire papier à demander (comme la Rétrospective) → brouillon prêt, NON ENVOYÉ, pour notre contact juriste au CRES (nom hors git : elle ne doit pas être citée sans son accord ;
  référente législation et données sociales) : brouillon du 26/12 dans le carnet de relations (hors git)
  (la page des taux seulement ; vérifié : jamais reçus d'elle ; à joindre au fil du 27/11, à sa réponse ou avec la
  relance du 12/01 ; envoi soumis à l'accord de l'utilisateur). Repère : l'OCR échoue si la page n'est pas redressée
  (pages pivotées de 90° ou 180° dans ce scan).
- [ ] **CNSS hors pensions, reports** (piste de l'utilisateur, 26/12 : les annuaires statistiques précisent généralement les taux par branche — recherche en cours) : aucun texte ne partage entre employeur et salarié les parts prélevées sur
  le taux global (clé 13/18 du modèle = calcul) ; ventilation famille, maternité, décès : aucun texte trouvé
  (décision du conseil d'administration de la CNSS ? arrêté non recensé ?) ; AT : le décret 95-538 ne crée
  aucune cotisation salariée, alors que le modèle porte 0,2778 % salarié (tranché : décision 4A) ; décret 2007-1406
  art. 6 : seconde lecture possible (supplément total 1,29 puis 2,00 au salarié, employeur ramené à 0).
  **Lus le 26/12 (documentaliste, note versée dans `docs/notes/note-cnss-reports-2026-12-26.md`)** : décret 95-538 art. 28 (p. 693)
  « entre en vigueur à compter du 1er janvier 1995 » → versé à `dispositifs/cnss.yml` ; art. 2 « taux de cotisations
  des employeurs » (ar. concordant) : vise les taux sectoriels nets du point, ne dit pas sur quelle part le point
  est pris ; loi 94-28 art. 15 (cotisation AT à la charge de l'employeur), art. 16 (« part de prélèvement … sur les
  cotisations au titre des régimes de sécurité sociale » = base du point), art. 91 et 94 (interdiction des retenues
  sur salaire pour les risques à la charge de l'employeur). → la décision 4A n'est PAS remise en cause : le point
  est un prélèvement sur des cotisations payées par les deux parties (art. 16) ; les art. 15, 91, 94 visent la
  cotisation AT propre (taux sectoriel), que le modèle laisse bien à l'employeur. Options si l'on rouvre : (A)
  statu quo 13/18 sur le point ; (B) point entier à l'employeur (lecture de l'art. 15 étendue au point). Reco A
  maintenue (rien de nouveau ne tranche ; la CNSS imprime 0,7222/0,2778). Loi 2004-71 art. 15 (p. 2229) : 6,75 %,
  4 % employeur / 2,75 % salarié, concorde. Loi 88-38 : ne touche pas l'art. 41 (taux) → retirée des candidats
  « taux » (intérêt : allocations familiales, 3 enfants, plafond 122 D, 1/1/1989). Décret 90-548 : pêcheurs
  (loi 81-6), 7,5/4,5/3 % par branche, hors RSNA (précédent de ventilation réglementaire seulement).
  Restent : OCR arabe de 94-28 (art. 15, 16, 91), 2004-71, 88-38, 90-548 ; loi 81-6 art. 30 ; décret 2007-1366.
- [x] **DÉCISION 5 TRANCHÉE le 26/12 : B, APPLIQUÉE le 26/12** (tous les paliers de la loi 97-4 au 01/10/1996 : openfisca-tunisia #597 = 0.201.12, clés rsna/* 1997-02-04 → 1996-10-01, `official_journal_date` gardée, notes « date inférée », tests ; guide #103 : cnss.yml (cnss-1997) et rsna-pensions.yml (cot-1997, statut annonce → verifie), instantanés et tables avec 0.201.13 ; accord inchangé 135/137, 136/136, 129/131 ; besoin contributif « paie 1997 » levé) — (ancien libellé) date des taux de la loi 97-4** (RSNA : pensions, maladie, maternité,
  décès, famille, AT ; modèle et guide : 04/02/1997, publication ; CNSS : 01/10/1996). Faits : loi 97-4 art. 2, lu
  en français (JORT n° 10/1997 p. 155) et en arabe (Ja01097 p. 155, OCR 300 dpi, concordant : « تنطبق أحكام الفقرة
  الثانية من الفصل 41 … والخاصة بالتخفيض بنقطتين من نسبة الاشتراك المحمولة على كاهل المؤجر ابتداء من غرة أكتوبر
  1996 ») : seule la réduction conventionnelle de deux points (§ 2) est datée, au 01/10/1996 ; aucune date pour
  les 13/5 du § 1. Art. 3 : abroge les art. 39 à 42 de la loi 88-145 (LF 1989 ; non lus). La CNSS (Rétrospective
  p. 8) applique tout le barème « à partir du 01.10.96 ». Le modèle date déjà la réduction au 01/10/1996
  (`reduction_conventionnelle.yaml`) : d'octobre 1996 à février 1997 il retranche donc deux points d'un taux de
  13 % qu'il n'applique pas encore (test `reduction_conventionnelle.yaml`, période 1996-10). Options : (A) garder
  le 04/02/1997 — date certaine, aucune inférence ; incohérence interne d'oct. 1996 à fév. 1997 ; (B) tous les
  paliers de la loi 97-4 au 01/10/1996 — la réduction « du taux de cotisation prévu au présent article »
  présuppose ce taux à la date où elle joue, concorde avec la CNSS et supprime l'incohérence ; mais c'est une
  inférence (aucun texte ne date le § 1) ; la protection sociale (loi 96-101) garde sa propre date (22/11/1996) ;
  (C) reporter aussi la réduction au 04/02/1997 — contraire à la lettre de l'art. 2 : écartée. **Recommandation :
  B** (modèle et guide, note « date inférée de l'art. 2 et de la pratique de la CNSS »). Ce qui ferait changer :
  un texte d'application (décret 97-1645 sur les conditions de la réduction, circulaire) datant autrement le § 1.
  Art. 39-42 de la loi 88-145 (LF 1989, JORT n° 87/1988 p. 1797-1798, OCR 250 dpi, lus le 26/12) : ils ne
  touchent pas le taux global ; art. 39 « abattement des cotisations patronales de sécurité sociale égal à 2 % des
  salaires déclarés » pour les employeurs des **industries manufacturières** assurant un régime contractuel
  d'assurance maladie, effet au premier jour du trimestre suivant la demande ; art. 40 : leurs salariés perdent
  les soins de la loi 60-30 ; art. 41 : prestations au moins égales ; art. 42 : décret d'application. La loi 97-4
  (art. 3 les abroge) généralise donc à tous les secteurs un abattement qui existait depuis 1989. REPORT modèle :
  `reduction_conventionnelle` ne commence qu'au 01/10/1996 ; l'abattement 1989-1996 (industries
  manufacturières, sur option) n'est pas modélisé (variable de secteur absente ?).
- [x] **CNSS citée dans le modèle ; AT 1995-1997 ; famille 1997-2002** (26/12, openfisca-tunisia #595 = 0.201.10) :
  les références du secteur privé ne pointent que vers le JORT (test `test_toutes_les_references_du_secteur_prive_
  pointent_vers_le_jort`) → Rétrospective et annuaires 2010/2013 cités dans la `documentation` (rang 2, confirmation)
  des branches famille, maternité, décès, AT, PST, pensions. AT : du 01/01/1995 à la loi 97-4, le point est partagé
  à la clé du taux global d'alors (15/20 : 0,75 / 0,25, imprimé par la CNSS), non à la clé 13/18 (application de la
  décision 4A ; valeur changée). Famille : palier 1997-2002 ajouté (2,9611 / 1,1389), daté 01/10/1996 depuis
  la décision 5 (#597). Reports : famille et assurances sociales AVANT 1997 (la CNSS imprime PF 1974-1996 et le total AS
  4,6875 / 1,5625, que le modèle ne sait pas répartir en maladie/maternité/décès) ; art. 39-42 de la loi 88-145.
- [x] **DÉCISION 1 TRANCHÉE le 26/12 : A** (lecture en points gardée ; motivation versée au modèle, openfisca-tunisia #594) — (ancien libellé : DÉCISION À REPRENDRE, RSNA quote-part) — fait nouveau du 26/12 : relecture faite (97-555 : seulement
  l'art. 9 ; 2003-1212 fr et ar : « 7,25/20e de la masse » / « 7,25 من 20 من جملة مساهمات ») → indécidable par les
  textes, lecture littérale seule appuyée sur un texte. MAIS les autres branches sont fixées EN POINTS de salaire
  (maladie « 4,75 % prélevé sur le taux global », AT « un point », protection sociale « 0,4 % à prélever sur le
  taux global »), et les points du modèle totalisent 18 = taux global. B appliqué aux seules pensions ferait
  tomber le total sous les 18 % de la loi 97-4 et sous les taux publiés par la CNSS. Options : (A) garder la
  lecture en points (modèle inchangé ; guide note la lettre du décret) ; (B1) littérale pour les pensions seules
  (total < 18 %, contraire à la loi 97-4) ; (B2) littérale pour les pensions et l'écart (0,725 point en 2003)
  reporté sur la branche famille, résiduelle et sans texte (totaux préservés). Recommandation : **A pour le
  modèle** (cohérence avec les branches fixées en points et avec le taux global), le guide exposant la lettre de
  l'art. 5 b et les deux lectures ; B2 si l'on tient à la lettre jusque dans la ventilation. Rien n'a été
  modifié dans le modèle en attendant.
- [x] **DÉCISION 4 TRANCHÉE le 26/12 : A** (convention documentée dans le modèle, #594) — cotisation AT salariée du modèle (0,2778 % depuis 1995, 0,7222 % employeur) :
  le décret 95-538 transfère « un point » du régime général sans le partager. (A) garder (clé 13/18 appliquée
  au point, comme les autres branches) ; (B) tout mettre à l'employeur. Reco A tant qu'aucun texte ne tranche
  (le point vient d'un taux global payé par les deux parties) ; à noter comme convention dans le modèle.
- [x] (25/12, core #80) **Pour le core (session roadmap / socle)** : `act_ids` lit un faux acte « loi 105 » dans « loi de
  finances pour l'année 2017, JORT n° 105 » (fenêtre de 60 caractères après « loi » qui franchit
  « JORT n° »). Sans effet ici (symétrique), mais peut créer des désaccords de texte ailleurs.
- [ ] **Arbre principal de tunisia** (constaté 25/12) : fichiers modifiés non commités, d'une autre
  session ou orphelins — education/figdata/fig_educ_{scolaire,superieur}_montants.*,
  fiscalite/figdata/fig_commerce_exterieur_regime.*, fig_tva_rendement.csv,
  prestations_sociales/figdata/fig_pnafn_allocation.*, non suivis : site/fr/education/tn,
  fiscalite/figdata/fig_depenses_fiscales.*. Non touchés ; à rattacher à leur session ou à décider.

## Transversal (26/12, priorités de l'auteur via roadmap)

- [x] openfisca-tunisia #598 (0.201.13) : `tests/test_years.py` (gabarit du socle, conventions/tests-modeles.md :
  1997, 2010, 2015, 2021, 2024, 2026 × 11 régimes). Le balayage 1990-2026 a trouvé et corrigé 3 plantages : IRPP
  pour toute année < 2004 (`abattement_pour_salaire_minimum` absent avant la loi 2004-90), frais de crèche 1990-1994,
  Amen social janvier-mai 2020. Import `AbstractSurveyScenario` → openfisca_policy.
- [x] Branches fusionnées supprimées (47 distantes, 30 locales ; restent 23 locales non fusionnées, à l'accord).
- [x] ceq-tunisie #83 : dossier de configuration ~/.config/openfisca-data-manager (ou
  $OPENFISCA_DATA_MANAGER_CONFIG_DIR), ancien openfisca-survey-manager lu en repli ; 4 tests ; docs et page générée.
- [ ] Avant la prochaine version d'openfisca-tunisia : comparateur de cas types d'openfisca-policy-app v0.16.1
  (`python -m openfisca_policy_app.comparer snapshot` avant/après dans l'environnement du lab tunisia, puis `compare`).
- [x] Liens (ppg-check-links, 26/12, après core#196) : 3 951 ok, 28 limités (403), 14 absents, 37 certificats, 20
  injoignables. Corrigé : décret 93-2090 (alcools), JORT n° 80/1993 → `Jo08093.pdf` / `Ja08093.pdf` (forme à 2 chiffres
  d'année avant 2000).
- [ ] Liens absents restants (404) : pist.tn ne sert pas les fascicules JORT 71/2017, 74/2018, 63/2019, 99/2019,
  142/2022, 108/2023 (le catalogue local les a ; clés decret2017-985, decret2018-747, decret2019-654,
  decret-gouv-2019-1130-rentes-atmp, decret-loi2022-78, decret2023-592) : relancer plus tard, sinon une copie
  Wayback ; liens morts : latunisiemedicale (benabdelaziz2018-financement), OCDE 1963116.pdf (ocde-2002-noe-handbook),
  4 captures Wayback 404 (steg-grille-2008-09-01, minfin-resultats-provisoires-2017-01, minfin-budget-transport-2014,
  minfin-rapport-budget-2014). Recherche de remplacement = collecte, ralentie : à faire en période balisée.
- [x] SHA256SUMS de ~/data/ceq-tunisie : exempté de la règle Q83 (Q85 c, 26/12) ; gardés, rien à faire.
- [x] ppg-core monté (#104) ; `ppg-sanity --no-network` du 26/12 : catalog-caches-plan = faux positif (pas de
  catalog.yml à la racine ; transmis à core) ; 603 renvois « l. N » dans les backlogs hérités : laissés (roadmap,
  priorité basse) ; 0 « annonce », 1 « a_reconstituer » (IRPP avant 1956).
- [ ] backlog-edition-ar.md renvoie par numéros de ligne (contrôle 7) : à signaler au chantier de l'édition arabe.
- [ ] Contrôles de cote-divoire (consignes-controles.md), suite : bibliographie (22 pages sans clé @, surtout pages
  de service), liens des registres, statuts « annonce », intégrité ~/data. ppg-verify-all du 26/12 : seul échec
  « contribute » (corrigé dans #103) et pytest absent du venv du worktree (non pertinent).
- Gelés (ralentissement des collectes) : lots juriste CNRPS, TVA, lot 3 IRPP, IS.

## Séries longues du PIB (Q87 a, décision de l'auteur du 26/12, tous pays ; sans urgence)

- [ ] Affichage : toutes les séries du PIB ensemble, en ne gardant que les séries rétropolées (bases officielles de
  l'INS et leurs rétropolations), sans raccord ; les écarts sur les années communes vont en note (modèle : senegal #100).
  EDEN, WDI et WEO sont montrés en comparaison.
- [ ] Ratios au PIB : série de normalisation choisie par période (la base officielle la plus récente qui couvre
  l'année), ruptures marquées, aucun coefficient calculé. Exception : un relevé documentaire garde le PIB du même
  document. Point de départ : `figures-denominateurs.csv`, ppg-check-denominators, note
  en-attente-revision-pib-ins-2026-12-09.md.
  - [x] Constat (26/12) : la variante `accolee` de `pib-courant-enchaine` EST déjà la série de normalisation
    (base INS la plus récente par année ; WDI « base non dite » avant 1992). Le dénominateur commun
    (`denominateurs-depenses-etat-pib`, 68 figures ; `masse-salariale-ratios` ; `compensation-*`) prenait le PIB du
    ministère en 1986-2009 et 2025 : il ne différait de l'INS qu'en 2002-2004 (− 2,1 à − 3,2 %), 2007-2009
    (− 0,03 à + 0,35 %) et 2025 (+ 0,57 %).
  - [x] tunisia-data #200 (fusionnée ; pas de CI dans ce dépôt, tests locaux verts sauf
    `test_scan_tables.py::test_pilote_page_13`, qui échoue aussi sur main) : `masse_salariale.pib_retenu` = base INS
    la plus récente (2015 > 1997 > 1983), ministère seulement en 1990-1991 ; propagé (masse salariale, irpp-ratios
    `pib_cnat_MDT`, compensation, dénominateurs, LF) ; catalogue FR, fiches, tests.
  - [x] Branche `pib-normalisation-q87` de tunisia (FAITE le 26/12 : prose FR/AR, rendu fr+ar, figdata contrôlés —
    hors 1985, 2002-2004, 2007-2009, 2025 aucun écart > 0,5 % ; TVA 2023-2024 : 0,05 %, passage du PIB du ministère
    au PIB de l'INS —, appels `figure_tabs` des 9 figures CNSS repointés de `irpp-ratios` vers
    `denominateurs-depenses-etat-pib`, `figures-denominateurs.csv` sans « manquant », golden recapturé, verify-all
    vert). Historique : caches
    rafraîchis (10 séries + 4 caveats du catalog.snapshot) ; 20 modules de figures fr/ar passés de
    `irpp-ratios.pib_minfin_MDT` à `denominateurs-depenses-etat-pib.pib_MDT` (caisses, cotisations, allocations
    familiales, RSNA, tva_regimes ; libellé « PIB retenu (MD) » / « الناتج المحلي الإجمالي المعتمد (م.د) »).
    RESTE : (a) la prose FR qui dit « PIB que retient le ministère des Finances » ou décrit l'ancienne règle :
    caisses/_comptes_longue_periode.qmd (l. 39, 108, 165, 279, 345), cotisations_sociales/_bilan.qmd:111,
    prestations_sociales/_prestations_familiales.qmd (512, 539, 552), _logement_social.qmd:644,
    retraites/_secteur_prive.qmd:828, fiscalite/_tva.qmd:1180, remunerations_publiques/index.qmd:99 (chiffres :
    2002-2004 11,20 ; 11,22 ; 10,95 %, 2025 13,56 %), entreprises_publiques/_recettes.qmd:116 ; puis les mêmes
    passages en AR (terminologue) ; (b) rendre les volumes touchés un par un (plafond mémoire), comparer les figdata
    (seules les années 2002-2004, 2007-2009, 2025 doivent bouger), régénérer `figures-denominateurs.csv`,
    golden si besoin ; (c) PR, CI, fusion.
  - [ ] Entrées de légende devenues mortes (s'affichent seulement si un segment « non rattaché » existe, ce
    qui n'arrive plus dans les séries de normalisation) : `lg_non_rattachee` de fiscalite/figures/droits_douane.py,
    branches `non rattach` d'agriculture.py, compensation.py, credits_incitations.py, entreprises_publiques.py,
    masse_salariale.py (`v_nr`, `r_propre`) ; à retirer lors d'un nettoyage (garder celles des figures multi-bases :
    tva.py, rendement_bases.py, timbre_enregistrement.py, logement.py, annexe_budget.py pour le déficit publié).
  - [ ] Info (roadmap, 26/12) : règle commune des modèles — REVENUS = entrées de l'injecteur d'enquête ; IMPÔTS
    INDIRECTS = cadre CEQ (exemple openfisca-cote-d-ivoire 2.4.0, #123) ; à appliquer quand on touche à
    test_years ou aux revenus d'openfisca-tunisia, sans urgence.
  - [ ] (27/12) Nettoyage des légendes mortes REPORTÉ au prochain rendu de ces volumes : toucher les modules purge
    le gel de cinq volumes (dont fiscalité) pour du code qui ne s'affiche jamais.
  - [x] (27/12) S1314 CORRIGÉ : tunisia-data #204 (bases par édition, valeurs inchangées, 3 segments 2001-2004 /
    2005-2014 / 2015-2025), #205 (caveats_ar) ; figure du guide : tunisia #114 (trois segments, solde au PIB de même
    base et même édition ; 2004 : 0,40 → 0,44 %). Reports tunisia-data : la note dit 37 lignes reconstituées, le script
    33 ; aucune concordance 1983/1997 (2005-2008) ; note INS du 15/08/2021 sur le changement de base à lire pour la
    quasi-identité 1997/2015 (« non établie »).
  - [x] (27/12) ARBITRÉ (comptable national, vérifié à la page) : le libellé « base 1983 » est FAUX pour 9 éditions
    sur 13. Éditions 2001-2005 à 2004-2008 en base 1983 (couverture, en-têtes ; S1314 de 2004-2008 p. 68) ;
    2005-2009 à 2013-2017 en base 1997 (couverture ; préface de 2005-2009 p. 3, SCN93). Cause :
    `base_edition` de tunisia-data `scripts/extract_cnat_s1314.py` (1983 pour toute édition avant 2015). Correction
    lancée dans tunisia-data (agent, 27/12) ; ensuite, pour la figure : PIB de même base disponible pour chaque
    segment (1983 jusqu'à 2008, 1997 de 2005 à 2017), rien ne manque pour 2010-2014.
  - [x] (question d'origine) Avant l'exception documentaire de S.1314 ci-dessous, arbitrer (comptable national) le libellé de base
    de la série `ins-comptes-organismes-securite-sociale` : « base 1983 » pour les éditions 2001-2005 à 2013-2017,
    alors que `pib-courant-par-base` met les mêmes éditions des comptes de la nation en base 1997 (1997-2017) et
    n'a de PIB en base 1983 que jusqu'en 2009 : soit le tableau S1314 de ces éditions est resté en base 1983 (le
    dire, et le PIB de même base manque pour 2010-2014), soit le libellé est faux dans tunisia-data.
  - [ ] Figure S.1314 des caisses (`s1314_organismes_2001_2025.py`, vue « solde_pib ») : le solde des comptes
    de l'INS est en base 1983 pour 2001-2014, le PIB retenu en base 1997 puis 2015 ; la légende le dit
    désormais. Mieux : appliquer l'exception documentaire (PIB de la même édition et de la même base que le
    solde, série `pib-courant-par-base`) ; la figure ne marque pas non plus la rupture de 2010 du PIB.
  - [x] tunisia-data #201 (fusionnée, 26/12) : caveats publiés sans noms de colonnes ni chemins (la recette
    refusait `segment_pib`, `etat_norme`, « Voir docs/… » dans l'onglet Sources) ; `caveats_ar` de
    masse-salariale-ratios, denominateurs-depenses-etat-pib et compensation-parts alignés sur la règle Q87 a
    (à faire relire par le terminologue). Reste : d'autres caveats du catalogue portent des noms de colonnes entre
    accents graves (compensation-prevu-realise, energie-*, etc.) : la recette les refusera dès qu'une page les
    affichera ; règle à tenir dans tunisia-data : un caveat est lu par le public.
    Lot 2 FAIT (27/12, tunisia-data #202) : 65 séries réécrites (contrôle : aucun chiffre perdu, un seul rétabli à
    la main ; renvois docs/… retirés quand la série a une fiche ; accents graves retirés aussi de perimetre et
    unite). Lot 3 FAIT (27/12, tunisia-data #203) : 108 séries, plus aucun accent grave ni « docs/ » dans caveats,
    perimetre, unite. Restes : noms de colonnes sans accent grave (« colonne segment / statut / sous_ligne »,
    « colonne mesure », familles de protectorat-recettes-articles, codes Banque mondiale GC.XPN…, NY.GDP…) et chemins
    « sources/ » sans accent grave : balayage plus large (mots contenant « _ ») ; caveats_ar à faire reprendre par le
    terminologue (renvois docs/ : ins-comptes-organismes-securite-sociale et -editions, croissances-revenus-prix) ;
    deux reformulations à relire (ins-menages-recensements, cnss-pyramide-dinars-reperes, déduite des noms de
    colonnes). (Historique : RESTAIENT 57 séries : conventions collectives (grilles), CNSS (pyramides, rétrospective, résultat,
    produits-charges), BCT (balance des paiements 1964-1996, résumé budgétaire), finances locales (CPSCL, BM,
    interieur-article), entreprises publiques et STEG, commerce extérieur par régime, protectorat, smig-smag,
    smig-48h, gbo-avantages, dette-exterieure-echeancier-creanciers, education-boursiers, finances-publiques-indicateurs.
  - [ ] tunisia-data : `irpp_sur_pib_pct` reste sur le PIB du ministère (aucun lecteur dans les repères).
  - [ ] Avant 1992 : aucune base INS dans l'entrepôt (PIB du ministère 1986-1991 « base 1983 présumée », WDI
    avant). Piste : séries SCN 1968 plus anciennes de l'UNdata pour la Tunisie (comme Sénégal et Côte d'Ivoire,
    lecteur core-uemoa) — recherche de données, ralentie.
- [x] **DÉCISION TRANCHÉE le 27/12 : A, APPLIQUÉE le 28/12** (tunisia #117 : 3e vue = série accolée seule et ses deux
  taux faux ; seconde vue de @fig-pib-volume (indice nominal enchaîné) retirée ; `_g_nominal` lu base par base dans
  `pib-croissance-par-base`, écart max 0,013 point à l'ancien calcul ; prose fr (pas d'annexe PIB en ar) ; golden
  recapturé. Indice de VOLUME enchaîné : gardé comme illustration, décision de l'auteur du 27/12, « je suis tes recos ») — (ancien libellé) affichage de l'annexe PIB : la @fig-pib-bases montre une série « enchaînée » (indice
  construit par le guide, croissance des bases raccordée aux jonctions), et `annexe_dette._g_nominal` en tire la
  croissance nominale du r − g. Q87 a dit « sans raccord ». Options : (A) retirer la vue enchaînée et calculer g
  base par base (taux de la base la plus récente qui porte l'année et la précédente, sans indice) ; + conforme à
  Q87 a, − perd l'illustration et réécrit ~2 paragraphes ; (B) garder la vue comme illustration, déjà dite
  « construction du guide, ne sert de dénominateur à aucun ratio » ; + aucun travail, − écart à la lettre de Q87 a.
  Recommandation : A (Sénégal a écarté toute série raccordée de l'affichage) ; changerait si l'auteur tient Q87 a
  pour limité aux niveaux. Vérifier aussi que le WEO figure parmi les comparaisons (WDI et UNdata y sont).
- Info (INF-09) : la copie ~/data/policy-guides-sources/tunisia/legislation-pdfs reste sur la branche
  catalogue-provenance jusqu'à la fusion par l'auteur (PR tricoteuses tunisian-tax-pdfs-data#1) : ne pas la
  repasser sur main avant (sinon Jo07178.pdf redevient un fichier de zéros).

## Manques de métadonnées du modèle par degré de confiance (roadmap et core, 26/12 ; core #225, #228, #229)

- [x] Audit (core 0fb2aec) : A 0, B 6 122, C 8 003 ; `fix --tier B` propose 677 écritures (417 au nœud,
  260 à la racine). Sondage de 136 cas (≥ 20 %, ≥ 30 par type ; juriste, 26/12) :
  - « référence du dossier à la racine » : 48 faux sur 52. Les grilles `fonction_publique/**/indemnite_specifique_mensuelle`
    reçoivent les décrets-cadres 97-1832 et 2007-268, qui ne fixent pas ces indemnités. Le type n'est PAS appliqué ;
    règles proposées à core (clés de date = dates du fichier ; pas d'héritage entre fichiers de nature différente) ;
  - « référence du fichier au nœud » : 1 faux sur 55 décidés, 29 indécidables. Appliqué le seul groupe textile
    (avenant n° 8, JORT 2002 ; 54 justes sur 54), notes propres à une case retirées : openfisca-tunisia #599.
- [x] Reste B (core #240, f9317ae : B 157, 156 insertions au nœud) : sondage À L'IMAGE de 36 cas (bâtiment JORT 86/1996,
  assurances JORT 1983, 1989, 1990) : 36 justes sur 36, valeurs du modèle retrouvées. Appliqué : openfisca-tunisia #600
  (0.201.15), notes réduites au fascicule et aux mentions de la grille (le modèle exige une note « JORT n° » ; script
  /tmp/notes_b.py, suggestion d'intersection des notes remontée à core). 0.201.14 (#599, textile) publiée.
- [ ] C (20 533 après #240, qui a reclassé en C les B douteux) : par domaine, en commençant par les paramètres cités par le guide (juriste, lots bornés).
  - [x] Lot 1 (27/12) : les 65 paramètres en C hors grilles (énergie, accises, IRPP, CSS, cotisations maladie,
    plafond SS, PNAFN, prix subventionnés, retraite ; 114 manques). Juriste en deux lots, résultats rejouables dans
    `docs/notes/tier-c/` (CSV + script d'application). 42 références lues (sondage refait à l'image : décret
    2007-1406 art. 10, JORT 49/2007 p. 2161 ; arrêtés du 19 mai 2020, JORT 45 p. 1097) et 16 dates conventionnelles
    des prix subventionnés (tableau du ministère du Commerce déjà cité) appliquées : openfisca-tunisia #601
    (0.201.16) ; C 22 749 → 22 691 (décompte de core main au 27/12 ; les 20 533 de f9317ae comptaient autrement).
  - [x] Lot 2, écarts : openfisca-tunisia #602 (0.201.17, fusionnée) : affaires culturelles (2019-433, 3 tranches
    2019-2021), animateurs culturels (2012-3084, p. 3216), surveillants généraux (2013-2524, p. 1983). Reports du
    modeliste : surveillants, valeurs du modèle au 06/05/2014 supérieures de 50 à 60 DT au texte de 2013 (principal
    673 c. 623, principal hors classe 693 c. 633, général 623 c. 573), décret 2014-1463 non relu ; pas de texte pour
    « en chef principal » (807) ni les éméritus ; affaires culturelles, majoration de l'art. 5 (décret 2019-209)
    absente des valeurs 2019-2022 ; références nouvelles en liste mêlées aux anciennes en titre seul.
    Les 27 ISM « probables » du lot 2 (0 en début de série puis valeurs réelles) restent en C : le décret de
    concordance ne fixe pas le 0 ; 3 cas sur 3 lus le contredisent : lire les régimes de rémunération de ces corps.
  - [x] Écarts (a) et (b) du lot 1 : openfisca-tunisia #603 (0.201.18, fusionnée) : minimums de la CSS au 2022-01-01
    (DL 2022-79 art. 22, JORT 141/2022 p. 3559) ; barème à trois points `taux_is_35_pc/bareme_trois_points` (LF 2020
    art. 39 §2, p. 4435), avec test. Reports : ces paramètres de la CSS des entreprises ne sont lus par aucune
    formule ; dates 2018 (LF 2018, LF 2019 art. 87-88) non relues ; note arabe de `taux_is_10_pc` non relue.
  - [x] Écarts (c) et (d) du lot 1 (juriste puis modeliste, 27/12 ; openfisca-tunisia #605, 0.201.20, métadonnées) :
    (c) PNAFN INDÉCIDABLE : circulaire n° 12 du 27 mai 2011 lue (OCR arabe) sans montant mensuel ; circulaire n° 3
    absente du corpus ; rien au JORT 2009-2012 ; notes « Indécidable (D) » aux 2010-07-01 et 2011-07-01 (Banque
    mondiale : 56,7 en 2010). Reports : relire à l'image le seuil 555 ou 585 D de la circulaire n° 12 ; retrouver la
    circulaire n° 3 (social.gov.tn). (d) RSA : art. 50 de la loi 81-6 vérifié à l'image (JORT n° 9 du 13/02/1981,
    p. 270) : « trois ou cinq dernières années », la plus avantageuse ; le modèle a 10 ans. Note datée ajoutée, valeur
    inchangée : la formule du salaire de référence RSA est inachevée (`n` non défini), `regimes/rsa.py` n'est branché
    nulle part, et `periode_remplacement_base` sert de seuil d'annuités dans `pension_generique`.
  - [x] REFONTE RSA : FAIT, openfisca-tunisia #620 (0.201.35, 28/12) : variable d'entrée `rsa_coefficient_multiplicateur`,
    paramètres `retraite/rsa/coefficient_multiplicateur/*` et `salaire_reference/jours_annuels_smag`, taux, éligibilité
    (>= 60), pension sans minimum ; 24 tests rsa verts. Reports : arabe des art. 18, 49-50 en OCR seulement ; art. 45
    (trimestres assimilés) supposés dans `rsa_duree_assurance` ; coefficient 1 par défaut si aucun trimestre (ajout du
    modeliste, à confirmer) ; paramètres de coefficients lus par aucune formule (référence légale) ; test_sous_ensembles
    en erreur numba `partition(float32)` (préexistant) ; textes 2008-2025 modifiant la loi 81-6 non recherchés aux
    visas ; circulaire CNSS sur la pondération du coefficient et la date du SMAG à trouver. Base légale (juriste, 28/12, `docs/notes/tier-c/rsa-loi-81-6-resultats.md`) : art. 18
    assiette forfaitaire SMAG × 45 j/trimestre × coefficient de qualification 1 / 1,5 (probable, « 1/5 » imprimé) / 2 ;
    art. 48 âge ≥ 60 et 40 trimestres ; art. 49 40 % + 0,5 %/trimestre, plafond 80 % ; art. 50 SMAG × 300 j × coefficient
    moyen 3 ou 5 ans ; rectificatif p. 844 et lois 89-73, 95-102, 96-66, 97-61, 2007-43 ne touchent pas ces articles ;
    pension minimale 0,4 SMAG sans texte (régime ordinaire) ; « 180 jours » = 4 × 45 j de l'assiette, pas une base
    de salaire. Hypothèses du modèle (texte muet) : coefficient moyen pondéré par trimestres, SMAG de l'année
    d'ouverture.  Texte d'origine : réécrire le salaire de référence annuel (SMAG × 300 jours × coefficient
    moyen des 3 ou 5 dernières années, la plus avantageuse), séparer le seuil d'annuités en paramètre propre,
    brancher `regimes/rsa.py` ; test du choix 3/5 ans ; vérifier l'art. 50 après 1997.
  - [ ] (texte d'origine) Écarts (c) et (d) du lot 1 restent (texte ci-dessous). Écarts du lot 1 (modeliste, chacun avec son test) : (a) CSS, minimums de 400/500 D datés du 1er janvier 2023
    alors qu'ils visent les déclarations de 2023, donc les revenus 2022, comme les taux de l'article 22 du DL 2022-79
    (datés 2022-01-01) ; (b) CSS au taux de 35 % en 2019 : 3 points pour certaines entreprises (LF 2020 art. 39),
    le modèle n'a que les 2 points des « autres sociétés » ; (c) PNAFN, allocation : paliers de juillet 2010 et
    juillet 2011 dans le modèle, janvier et avril 2011 dans la série de la Banque mondiale (source secondaire) ; lire
    les circulaires conjointes n° 12 et n° 3 du 27 mai 2011 ; (d) RSA, période de remplacement de 10 ans : l'art. 50
    de la loi 81-6 dirait 3 ou 5 ans (OCR non concluant, à relire à l'image).
  - [ ] Restes du lot 1 (indécidables et probables, détail dans les CSV) : FTE électricité et gaz, accises de la LF
    2024, tarif STEG 2014, forfaits BIC, plafond SS de 6 SMIG (loi 60-30 non lue), plafond logement 200 000 D en
    2016, abattement pensions (loi 2025-17 art. 56 : JORT 2025 absent du corpus local), `smig_ext`, RSA pension
    minimale, mères de 3 enfants avant 1989, prix du pain 1980-1983 (null conventionnel), farine 0,0 en 2025
    (marqueur de donnée manquante ?), dates réelles des hausses sucre/lait/semoule 2020-2022.
  - [ ] Lots suivants : grilles `marche_travail` (14 151, conventions collectives) et `fonction_publique` (8 484),
    par sous-dossier ; le plus souvent des dates de valeur sans entrée datée dans une référence déjà citée : faire
    d'abord trancher par core si une règle « même avenant, toutes les dates qu'il fixe » peut passer en B.
    Constat (27/12) : chaque grille porte dans son `index.yaml` une référence DATÉE à chacune de ses dates
    (textile agents au mois : avenants 5 à 18, 1994-2026, JORT et page) ; l'audit ne compte pas cet héritage, d'où
    ~13 200 C. Proposé à core (intercom, 27/12) : couvrir une date par l'index ancêtre de même date, ou type B
    explicite. Attendre core avant de lancer un juriste sur ces grilles.
    FAIT : core #243 (option 1, couverture par l'index ancêtre de même date) ; ppg-core monté ici. Décompte sur
    openfisca-tunisia master (avec #601) : C 22 691 → 9 491. Restent : 951 « no reference » de marche_travail, tous
    sous un index daté (alignement demandé à core, 27/12) ; fonction_publique 5 450 « no reference » (36 corps, aucun
    index référencé : douanes 538, affaires étrangères 320, ouvriers de l'État 250, corps administratif commun
    193…) et 3 034 dates (enseignants du primaire, surveillants généraux…) : lots du juriste par corps, à venir.
    Les 3 034 dates se ramènent à 35 couples (corps, date) : lot 2 du juriste lancé le 27/12
    (`docs/notes/tier-c/` à son retour).
    RENDU (27/12, `docs/notes/tier-c/lot2-resultats.csv`) : 30 probables, 3 écarts, 2 indécidables, 0 vérifié.
    27 des 30 probables sont des ISM à 0 en début de série, datées par un décret de CONCORDANCE qui ne fixe aucune
    indemnité : les citer comme référence du 0 serait faux ; leur sort suit la DÉCISION « 0 nominal » ci-dessous
    (ne pas relancer de juriste pour « lire les valeurs » de ces 27). Les 3 écarts contredisent le 0 par des valeurs
    lues : affaires culturelles (2019-433, JORT 41/2019 p. 1518 : 708,375 → 795 en 4 tranches 2019-2022),
    animateurs culturels (2012-3084, JORT 98/2012 p. 3215-3217 : 424,5 à 682), surveillants généraux (2013-2524,
    JORT 51/2013 p. 1982-1983 : 573 à 717) → correction du modèle (modeliste, 0.201.17). Restent à lire : 3
    `traitement_de_base` (grille de niveaux du décret 2007-268, JORT 14/2007 p. 500-503) et 2 indécidables
    (lycées 2015-09-04 ; maîtres auxiliaires 2013-01-01, décret 2012-2973).
    Conséquence pour la décision : 3 cas sur 3 lus contredisent le 0 ; l'option A (marquer D) laisserait des 0
    faux ; B s'impose au moins pour les corps des décrets de régime de 2012-2019.
- [x] Tier C, lot 9 (28/12, MOD-27, `docs/notes/tier-c/lot9-resultats.csv`) : openfisca-tunisia #617 (0.201.32) :
  **C 312 → 13** (résumé de l'audit ; le détail ne liste que 2 C : forfait.yaml de bic/reel et bic/simpl, sans
  référence). traitement_de_base référencé (concordance + grille D. 2007-268, JORT 14/2007 p. 500-501) : lycées
  (D. gouv. 2015-1165), surveillants généraux (D. 2014-1462), infirmier principal (D. 2011-920). Notes D : primaire
  2013, Cour des comptes 2000, règlements municipaux 2000. Reports :
  - [x] Reports du lot 9 lus (lot 10, 28/12, juriste, `docs/notes/tier-c/lot10-resultats.csv` et `lot10-notes.md`) :
    primaire 2013 écart confirmé (aucune grille après 2007-268 : maître et maître d'application gardent 2007 ; maître
    principal A3, professeur principal A1, PPHC et professeur émérite A1) ; Cour des comptes et règlements municipaux :
    classement conforme (D. 2000-507 p. 629, 2000-1122 p. 1322), 0 initial « probable » ; échelons ≥ 3 : 0 écart ;
    infirmier principal : baisse −8,25 D sur les échelons 1-24, échelon 25 nouveau (641). Correction : modeliste,
    openfisca-tunisia #619 (0.201.34, 28/12), fusionnée.
  - [x] Reports du lot 10 lus (lot 11, 28/12, `docs/notes/tier-c/lot11-resultats.csv` et `lot11-notes.md`) →
    openfisca-tunisia #621 (0.201.36) : règlements municipaux en 3 tranches (2000-06-02, 2000-07-01, 2001-07-01 ;
    D. 99-2186, 2000-1032, 2001-819) ; Cour des comptes : base relevée par le D. 93-2582 (JORT 3/1994 p. 28) et
    tranches 1999-2001 (D. 99-2427, 2000-1207, 2001-854), 2004-2025 décalées de 95/86/72/56/45/40 D (probable) ;
    référence 2002-3023 → 2002-2824 ; maître principal : grille 2007 A3 posée au 2007-04-01 (grade existant, D.
    2003-2432). Notes D : 488,5 / 508,5 (général, en chef : chiffres des greffes judiciaires, aucun texte de la Cour).
  - [ ] Reports du lot 11 : Cour des comptes 2002-2025 décret par décret (2002-2824, 2003-1757, 2004-1613, 2005-3164,
    2006-460/2103, 2008-4064, 2009-2144, 2010-1752, 2012-2961, 2014-2598 ; tranches probablement lissées) ; même
    contrôle des dates pour les règlements municipaux après 2001 ; greffes judiciaires et tribunal administratif :
    même sous-évaluation probable (D. 94-194) ; taux 1995 greffier adjoint et huissier à lire à l'image (D. 93-2582) ;
    grille 1997 (D. 97-1832), D. 99-1634, date d'effet de 2003-2432 ; maître d'application principal avant 2013 (A3,
    échelons 1-19 ↔ niveaux 7-25) ; création de professeur principal, hors classe, émérite (statuts 2003-2430, 2013).
  - [x] **Lot 12 FAIT (28/12)** : openfisca-tunisia #622 (0.201.37) : 6 893 ISM (303 fichiers) à cumul exact par
    catégorie reçoivent les crans 2022-10-01 et 2024-01-01 (D. 2022-797 art. 2, JORT 120/2022 p. 2965), valeur 2025
    inchangée ; catégorie déduite du cumul (recoupée par les sauts 2020 quand ils existent). Dates 2020 du modèle
    conformes (2019-1133 au 1/1/2020, 2020-767 au 1/8/2020). Deploy prévenu (hausse attendue des ISM 2022-2024).
  - [x] **Lot 13 FAIT (28/12)** : openfisca-tunisia #623 (0.201.38). Notes : `docs/notes/tier-c/lot13-notes.md`,
    `lot13-resultats.csv`, `lot13-modeliste.md`. Barème établi : D. 2019-209 (JORT 20/2019 p. 733, arabe seul),
    1/3/2019 : 90/90/80/75/70 ; 2019-1133 (JORT 100/2019 p. 4284), versé au 1/1/2020 : 90/90/90/80/65 (et non
    80/65 pour A3/B) ; 2020-767 (JORT 94/2020 p. 2079), 1/8/2020 : 90/90/75/70/70 ; tableau de 2022-797 en p. 2966.
    Les décrets visent une liste fermée d'indemnités (art. 1), pas des corps : 2020-767 omet 8 indemnités
    (informatique, architecture, urbanisme, géologie…), et 2022-797 omet les opérations foncières et la rédaction.
    Appliqué : 643 blocs 2025 étalés en 6 dates ; bibliothèques (186) ; 2 948 paramètres (25 corps) qui n'avaient
    que 2022-797, complétés ; inspection du travail (166) : bloc 2022-11-08 remplacé par 3 crans.
  - [ ] Reports du lot 13 :
    - 315 A1 à « +40 au 1/7/2019, +50 au 1/1/2020 » : choisir une convention de date, avec ou sans rappel
      (circulaire à chercher) ;
    - 1 118 ISM non nulles sans date après 2019 (primaire 255, service social 161, conciliation 61, conservation
      foncière 186, rédacteurs 103) : à prolonger avec les hausses (probable) ;
    - 5 135 ISM à 0,0 (« indécidable ») : bases à lire dans les décrets de rémunération des 7 corps administratifs ;
    - décrets 2020-73…143 (clauses de cumul, ~1 766 ISM) ; contrôle économique (136 : « enquêtes » ou
      « recherches » économiques ?) ; EPS et jeunesse et sports (114, dernière valeur au 1/3/2019) ; D. 2019-922 ;
      D. 2011-4836 ;
    - motif de l'omission des 8 indemnités dans 2020-767 ; lien du JORT 20/2019 en version française, non vérifié.
  - [x] **Lot 14 FAIT (28/12)** (reports du lot 11) : openfisca-tunisia #624 (0.201.39). Notes :
    `docs/notes/tier-c/lot14-notes.md`, `lot14-resultats.csv`, `lot14-modeliste.md`.
    - Greffes de la Cour des comptes et des juridictions judiciaires : tranches du 1er juillet de 2002 à 2010, plus
      le 2006-01-01 (13 décrets lus, dont 2007-1792).
    - D. 2012-2961 et 2012-2964 : +35 au 1/7/2012 et +35 au 1/1/2013 pour les 8 grades.
    - D. 2014-2598 et 2014-1715 : hausse datée du 1/1/2014 (lecture A).
    - Judiciaire relevé de 95/86/72/56/45/40 D à partir de 2002-07-01.
    - Règlements municipaux : tranches annuelles dé-lissées.
    - D. 94-194 : taux 1995 identiques à ceux du D. 93-2582. Lacune close.
  - [x] **Lot 15 FAIT (28/12)** (reports du lot 13) : openfisca-tunisia #625 (0.201.40), 1 754 paramètres. Notes :
    `docs/notes/tier-c/lot15-notes.md`, `lot15-resultats.csv`, `lot15-modeliste.md`.
    - Crans généraux sur les indemnités listées sans date après 2019 :
      - primaire et service social : 4 décrets ;
      - conservation foncière et rédacteurs : sans 797 ;
      - conseillers des services publics : sans 767.
    - Inspecteur principal de la vie scolaire : D. 2012-2971.
    - D. 2020-73, 80-83, 127-130, 141-143 : quatre tranches au lieu du total au 2021-07-01. Crans 209/1133/767 ajoutés
      (aucune clause d'exclusion, cumul par défaut).
    - Exclus : conciliation (corps intégré, D. 2010-2768), contrôleurs municipaux (corps supprimé, D. 2012-518),
      vétérinaires (indemnité non listée).
  - [x] **Lot 16 FAIT (28/12)** : openfisca-tunisia #626 (0.201.41), 842 paramètres. Notes :
    `docs/notes/tier-c/lot16-notes.md`, `lot16-resultats.csv`, `lot16-modeliste.md`.
    - Décrets de majoration 2020-141, 142, 100, 101, 114 et 85 : quatre tranches posées (pagination française du
      JORT 16 : p. 547-548).
    - Géologues : crans 209 et 1133 ajoutés.
    - Chercheurs agricoles : corps supprimé par le D. 2015-709 (JORT 11/2015 p. 403, intégré au supérieur agricole) ;
      série arrêtée au 2015-02-06 (`value: null`). Aucune formule ne lit ce paramètre ; deploy est prévenu.
    - Greffes du tribunal administratif : D. 93-151, relevés par le D. 93-2306 au 1/7 de 1993, 1994 et 1995 ;
      tranches 2002-2010 ; 2012-2960 ; 2014-2597 en lecture A ; relèvement de +35 à +165 jusqu'en 2025.
  - [ ] Reports du lot 16 :
    - pharmaciens (D. 2020-84) : correspondance des grades au statut D. 2019-771 ;
    - D. 2020-79 (ingénieurs formateurs en agriculture et pêche) : aucun fichier dans le modèle ;
    - D. 2015-14 (indemnité de permanence, 70 puis 30 D) : absente du modèle ;
    - supérieur agricole : saut de 2021-07-01 sans décret propre ; chercheurs d'EPST sans fichier ;
    - administrateurs généraux et en chef du tribunal administratif : niveaux 2004-2008, dé-lissage de 2007 et 2010 ;
    - lecture A ou B des D. 2014-2597 et 2014-2598 : le juriste penche pour B (probable), sans pièce externe ;
    - doublon des dossiers dentistes (`medecins_dentistes_sante_publique`) à fusionner ; conseillers des services
      publics, échelon 2 ;
    - D. 96-1908 art. 1 ; éditions arabes des D. 2020-100 et 101 ; rectificatifs des JORT 2020.
  - [x] **Lot 17 FAIT (28/12)** : openfisca-tunisia #627 (0.201.42), tunisia #141. Note :
    `docs/notes/tier-c/lot17-modeliste.md`. 161 ISM de deux corps éteints arrêtées (`value: null`) : agents de
    conciliation (61) au 2010-10-29 (D. 2010-2768, JORT 87/2010 p. 2986) ; contrôleurs des règlements municipaux
    (100) au 2012-06-08 (D. 2012-518, JORT 45/2012 p. 1376). Dates de publication, probable. Aucune formule ne lit
    ces paramètres. Deploy prévenu.
  - [x] Reports du lot 17 : traités par le lot 18 (dates d'effet, `traitement_de_base` arrêtés).
  - [x] **Lot 18 FAIT (28/12)** (reports des lots 14 et 17) : openfisca-tunisia #628 (0.201.43), 23 fichiers. Notes :
    `docs/notes/tier-c/lot18-notes.md`, `lot18-resultats.csv`, `lot18-modeliste.md`.
    - Conciliation : effet de l'intégration au **2010-07-01** (D. 2010-2768 art. 24, JORT 87/2010 p. 2986,
      établi) ; ISM et `traitement_de_base` arrêtés à cette date ; tranches 2008 et 2009 posées (590/636 ;
      général 600/646), bloc 683/693 retiré.
    - Règlements municipaux : `traitement_de_base` arrêté au 2012-06-08 (D. 2012-518 sans clause d'effet :
      probable) ; D. 2013-3829 sans effet sur la date. Inspecteur : tranche du 1/7/2004 oubliée par le modèle
      (D. 2004-1934, +29), d'où le « −29 D » ; tranches 2004-2011 posées. A/C/S : 2007-01-01 → 2007-07-01
      (D. 2007-1942), tranche 2008-07-01 ajoutée (D. 2008-4066).
    - Greffes judiciaires : niveaux 1999-08-06 relevés (D. 96-1912, 97-900, 98-1425, 99-2311 ; modèle trop bas de
      55 à 126 D), tranche 2000-07-01 ajoutée (D. 2000-1452), 2001-01-01 → 2001-07-01 (D. 2001-1149), AG/AEC
      datés (D. 2000-2452). Page de D. 94-194 : p. 190.
  - [ ] Reports du lot 18 :
    - cran +76 du 2011-02-01 et D. 2011-1262 (règlements municipaux) non relus ; D. 2002-2837 et 2003-1219 ;
    - pages à confirmer à l'image : art. 2 des D. 2008-4066 et 2008-4069, art. 2 du D. 2000-2452 ;
    - [x] valeurs de `inspection_du_travail_et_de_conciliation` après 2010 : traitées (lot 19) ;
    - niveaux 1993-1998 des greffes judiciaires (hors champ du modèle) et avant 1993 (D. 92-850) ;
    - D. 98-1425 absent du catalogue `jort_cache.db` (lacune de collecte) ; `official_journal_date` des
      nouvelles références non renseignée ; notes « niveau 1996-2001 à reprendre » des greffes, obsolètes.
  - [x] **Lot 19 FAIT (28/12)** (reports des lots 15 et 18) : openfisca-tunisia #629 (0.201.44), 19 fichiers.
    Notes : `docs/notes/tier-c/lot19-notes.md`, `lot19-resultats.csv`, `lot19-modeliste.md`.
    - Contrôle économique (6 grades) : base D. 2013-3114 conforme ; crans D. gouv. 2016-1, 2019-209, 1133, 767
      ajoutés ; 2025 : IG 999,5 → 1 539,5. Indemnité « de recherches économiques » (« enquêtes » dans la version
      française de 2013-3114 seulement).
    - EPS et jeunesse et sports (5 grades) : D. 2014-2438 au 2014-07-11 (publication, probable), D. 2016-153 sans
      changement de montant ; crans 2016-1, 1133, 767, 797 ajoutés.
    - Inspection du travail et de conciliation (4 grades) : série 2010-07-01 → 2025 (D. 2010-2770, 2011-3314,
      2012-2968, 2014-1779, puis crans généraux ; IG 502 → 1 623) ; traitement de base daté du 2010-07-01.
  - [x] **Lot 20 FAIT (29/12)** : openfisca-tunisia #630 (0.201.45). D. gouv. 2016-1 appliqué à 274 fichiers ISM,
    54 corps : 5 crans et relèvement cumulé des valeurs 2019-2025 ; lycées et anglais-informatique : art. 2 seul
    (non-cumul de l'art. 4 avec D. 2015-1162). 2 424 couples grade × année sur 2 740 bougent de plus de 10 %
    (jusqu'à +78 %). Notes : `docs/notes/tier-c/lot20-notes.md`, `lot20-resultats.csv`, `lot20-modeliste.md`
    (tableau avant/après par corps et par année), `lot20-modeliste-tableau.csv`, `lot20-verification.md` (aucune
    source indépendante trouvée), `lot20-primaire.md` (D. 2015-522 et 2019-215 : grades supérieurs seulement ;
    lecture du primaire confirmée). Feu vert et règle de vérification : roadmap, 28/12.
  - [x] **Lot 21 FAIT (29/12)** (reports des lots 19 et 20) : openfisca-tunisia #631 (0.201.46), 48 fichiers.
    Notes : `docs/notes/tier-c/lot21-notes.md`, `lot21-resultats.csv` (335 lignes), `lot21-modeliste.md`.
    - Primaire : D. 2014-3774 (JORT 85/2014 p. 2795) = paramètre distinct (30/60/90 D en janvier 2015-2017, tous
      grades, cumul avec 2016-1 probable ; 1er janvier retenu), non branché (aucune formule ne lit les ISM de
      grade) ; ISM du primaire relibellée « sujétions pédagogiques » (D. 2013-2227) ; maître principal 459,5 en A3 ;
      maître d'application principal 541,5 ; A1 +100 (et non +90) en 2022-2025 (D. 2022-797 art. 2) ; 4 grades
      nouveaux (D. gouv. 2015-522 : 693/623 ; 2019-215 : 1 187/1 083, lus comme valeurs finales de mars 2019).
    - Travailleurs sociaux (6 grades) : D. gouv. 2018-529 (JORT 50/2018 p. 2808), +75 D au 1/1/2018 et au 1/1/2019.
    - Jeunesse et sports (27 grades) : D. gouv. 2019-958 au 2019-03-01 (et non 2019-11-01), +170/+160 ; bases
      D. 2014-2438 ; classes exceptionnelles de 2016-153 corrigées par 2018-842 (977/833 au 26/1/2016) ; EPS école
      primaire 953/883 (et non 713).
  - [x] **Lot 22 FAIT (29/12)** (reports du lot 21) : openfisca-tunisia #632 (0.201.47). Notes :
    `docs/notes/tier-c/lot22-notes.md`, `lot22-resultats.csv` (281 lignes), `lot22-modeliste.md`.
    - Service social : 6 grades reclassés chez les travailleurs sociaux par D. 2013-304 (art. 32, p. 379) : séries
      arrêtées au 2013-01-22 (`value: null`, publication faute de clause d'effet : probable), valeurs 2016-2025 du
      lot 20 retirées ; animatrice sociale gardée (D. 99-2359, art. 34-35), série complète posée (15 dates).
    - Travailleurs sociaux : D. 2014-1780 (JORT 42/2014 p. 1347, au 1/4/2014) et D. gouv. 2015-462 (JORT 51/2015,
      +50 D au 1/1/2015) ajoutés ; valeurs suivantes relevées de 185 à 261 D (cumul probable).
    - Primaire : traitement de base des 4 grades de 2015-521 / 2019-214 (grille D. 97-1832 modifié) ; documentation
      A1 des 3 professeurs (les `traitement_de_base` l'étaient déjà) ; « maître » intégré par D. gouv. 2015-520
      art. 4 : séries arrêtées au 2015-09-01 (jour probable).
    - Jeunesse et sports : D. gouv. 2019-956/957 sans montant ; crans 2016-2018 toujours indécidables.
  - [x] **Lot 23 FAIT (29/12)** : openfisca-tunisia #633 (0.201.48). D. gouv. 2015-462 du 24/6/2015 (« au titre de
    2014 », JORT 51 du 26/6/2015, arabe seul ; art. 1 p. 1625 : +50 D à compter du 1/1/2015 ; liste fermée de 41
    indemnités p. 1626-1627, mêmes libellés que 2016-1 ; art. 2 p. 1627 : non-cumul limité aux technologies de la
    communication). 304 fichiers ISM, 60 corps, 75 591 couples relus sans écart ; 2 grades « classe exceptionnelle »
    du secondaire à 833/977 (D. gouv. 2017-990, JORT 73 p. 3114). Contrôle grille indépendante : 0/3, aucune
    contradiction → mention « non confirmée ». Notes : `docs/notes/tier-c/lot23-notes.md`, `lot23-resultats.csv`
    (3 597 lignes), `lot23-verification.md`, `lot23-modeliste.md`. Guide corrigé (date d'effet) : tunisia #148 (fusionnée, golden recapturé).
  - [ ] Reports du lot 23 :
    - [x] **lot 23 bis FAIT (29/12)** : openfisca-tunisia #634 (0.201.49) : échelons 21-25 (hors classe, principal
      hors classe, secondaire émérite) et 17-25 (principal émérite) de `enseignants_lycees`, créés par D. gouv.
      2015-1165 (ISM de D. gouv. 2015-1164, JORT 71 du 4/9/2015), relevés de +50 D aux 9 dates (216 valeurs,
      alignées sur l'échelon 1) ; contrôle indépendant : rien trouvé, aucune contradiction. Notes :
      `lot23b-notes.md`, `lot23b-resultats.csv`, `lot23b-modeliste.md`. Reports : D. 2000-948 à lire par OCR
      (échelons des hors classe avant 2015) ; circulaire d'effet de 2015-1164/1165 (publication retenue) ;
    - [x] **lot 24 FAIT (29/12)** : openfisca-tunisia #635 (0.201.50), 31 fichiers, 3 053 valeurs relues sans écart.
      Notes : `lot24-notes.md`, `lot24-resultats.csv` (385 lignes), `lot24-modeliste.md`.
      - Conseillers des services publics : D. gouv. 2017-813 (JORT 54 du 7/7/2017, p. 2351 : 966/1 220/1 396/1 766 D,
        publication retenue) = base D. 2014-61 + 160 (2015-462 et 2016-1 jusqu'au 1/7/2016) ; crans 2015-2018 datés,
        +320 / +690 (échelons 13+) à partir du 2019-03-01 (cumul des crans 2017-2018 probable ; lecture contraire :
        baisse de 110 D en juillet 2017). Presse du 29/4/2020 confirmant les montants. D. 2015-2720 : autre corps.
      - Animateurs culturels : D. 2017-69 intègre déjà 2015-462 ; tranche +35 du 1/1/2013 et crans 2017-2018 posés ;
        palier du 2017-01-06 (signature) posé au 2017-01-01 (effet de 2016-1), publication 17/1/2017 en référence.
      - Jeunesse et sports : barème 2019-958 intègre les crans antérieurs ; dates 2016-01-01, 2017-01-01 posées ;
        classes exceptionnelles 833 → 893 au 2016-01-26.
      - Inspection pédagogique : indécidable (base de 2001, chaîne 2002-2013 absente), rien posé (traité au lot 25).
    - [x] **lot 25 FAIT (29/12)** : openfisca-tunisia #636 (0.201.51), 36 fichiers, 4 878 valeurs relues sans écart.
      Notes : `lot25a-notes.md`, `lot25a-resultats.csv` (210 lignes), `lot25b-notes.md`, `lot25b-resultats.csv`
      (200 lignes), `lot25-modeliste.md`.
      - Inspection pédagogique : chaîne 2002-2018 établie texte par texte, dont le **transfert de 408 D (A1) au
        traitement de base au 1/4/2007** (D. 2007-267, art. 1-2, JORT 14 du 16/2/2007, p. 499) ; barème de
        D. gouv. 2017-347 / 349 (JORT 20, p. 778, vérifié à l'image) = cliché au 1/7/2016 (1 248 / 994 / 829 + 160 =
        1 408 / 1 154 / 989) ; 1 658 = rang nouveau « expert » (non créé) ; inspecteur général −90 D dès 2019,
        inspecteurs +160 D (crans 2017-2018, probable).
      - Conseillers des services publics : chaîne 1998-2013 (17 paliers et transfert), niveaux probables (remontée
        depuis D. 2014-61, chaîne d'avant 1998 non fermée).
      - Animateurs culturels : 4 grades de D. gouv. 2017-67 (853 / 943 / 967 / 1 087 D, grille D. 2007-268) ; grades
        hors classe à 25 échelons au 17/1/2017 ; D. 2017-69 existe en français (p. 306-308 ; arabe p. 233-234).
      - Jeunesse et sports : ISM distincte (D. 2014-2149, 2015-1229, 2015-2719, 2015-2720, 2019-759) posée en
        paramètre distinct `indemnite_specifique_mensuelle_distincte` (3 régimes uniformes), sans variable.
  - [ ] **Transversal : transfert de D. 2007-267** (A1 408, A2 340, A3 297, B 232, C 189,25, D 170 D intégrés au
    traitement de base au 1/4/2007, art. 1-2, JORT 14 du 16/2/2007, p. 499 ; 51 décrets visés, aucune exclusion) :
    lot ouvert par roadmap (29/12). Notes : `tier-c/d2007-267-notes.md`, `-correspondance.csv` (36 corps, classe,
    catégorie), `-echantillon.csv` (10 grades), `-ism-avant-2007.csv` (158 fichiers), `-pr-a-modeliste.md`.
    Constat : aucune 1re valeur après 2007 n'est un barème absolu net du transfert ; les textes de 2007, 2008-2010
    et 2012 sont des majorations : chaînes surévaluées de M (probable ; identité exacte au lot 25 pour l'inspection).
    - [x] **PR a** : openfisca-tunisia #637 (0.201.52), 40 fichiers : 6 corps à paliers annuels exacts (conciliation,
      règlements municipaux, greffes ×3, maîtres auxiliaires) et échantillon (analyste, architecte, conseiller
      éducatif, etc.) ; contrôle 23 629 valeurs, 0 écart.
    - [x] **Contrôle de la thèse** (demande de roadmap) : `d2007-267-b-notes.md` (tête). EPS et J&S contre le barème
      absolu D. 2014-2438 : chaîne sans M trop haute de 253 / 314 D (lecture écartée), avec M trop basse de 87 / 94 D
      (cran de 2011 probable, non trouvé : ordre des crans 2011 des autres corps, +91 A1 / +79 A2). Animateurs :
      indécidable (chaîne culture 2005-2012 absente). Thèse renforcée, non établie ; aucun barème absolu postérieur
      à 2007 trouvé pour les 20 corps CRAN_TERME.
    - [~] **PR b** : openfisca-tunisia #638 (0.201.53), 5 grades (risque de contagion : infirmier, infirmier major,
      technicien supérieur, TS major, TS principal) ; T3 = D. 2007-1673, JORT 56 du 13/7/2007, p. 2359 (relue : A1
      31, A2 28, A3 24,5, B 20) ; 2 000 valeurs, 0 écart. Reste : T3 des 14 autres corps CRAN_TERME ; cran 2011 des
      EPS (y compris en arabe) ; refaire le test pour l'éducation (D. 2012-2973 contre D. gouv. 2017-347) ;
      `ppg-align` sur ces grades. Constat annexe : technologues, +230/180/130 au 1/12/2012 (D. 2013-1473) absent
      du modèle (indemnité distincte ou oubli ?) ; barèmes absolus 2009 (D. 2009-910, 911, 1972) sur des indemnités
      non visées ;
    - [x] **PR T3** (29/12) : openfisca-tunisia #640 (0.201.55), 75 grades de 18 corps CRAN_TERME (analyste,
      architecte, conseiller éducatif : déjà en PR a, recoupés sans écart) ; T3 lues pour 78 grades, toutes des
      majorations au 1/5 ou au 1/7/2007 (`tier-c/d2007-267-t3.csv`, `-t3-notes.md`, `-pr-t3-modeliste.md`) ;
      33 883 valeurs, 0 écart. Médecin major : barème D. 2011-1093 (2011-08-03) laissé (net ou non du transfert :
      indécidable). Reports : T1/T2 2005-2006 non lues (saut au 2007-04-01 pour les corps sans palier T2, ex.
      délégué adjoint 472 → 159,5) ; dates « 2010-12-31 » (CPF, délégués, psychologues, rédacteurs) ; 4 grades du
      décret absents du modèle (ingénieur divisionnaire, analyste principal, mécanographe, médecin spécialiste
      major) ; rattachement du supérieur agricole au D. 2007-1038 (probable) ; `ppg-align`.
    - [x] **PR EPS** (29/12) : openfisca-tunisia #641 (0.201.56). Cran 2011 trouvé : +56 (A2) / +62 (A1) au
      1/5/2011 (D. 2011-3344, JORT 85, arabe seul, p. 2648 ; éducation : D. 2011-3319, p. 2612), puis +35 +35
      (D. 2012-2986). Chaîne 1995-2013 refaite texte par texte (base 1995 : D. 93-2506 / 93-2358 ; tranches
      1996-2010 ; −M au 2007-04-01) : base du modèle exacte. Résidu non expliqué au barème D. 2014-2438
      (= D. 2013-667 art. 3, nouveau régime avec reclassement) : +31 (A2) / +32 (A1), identique pour l'éducation
      (test 2012-2973 / 2013-667 : réfuté au même résidu ; D. gouv. 2017-347 ne vise que l'inspection) ; laissé en
      saut au 2014-07-11, noté. Maîtres auxiliaires : cran 2011 posé (+56/45/38/27). Notes : `tier-c/d2007-267-eps-*`,
      `-education-*`, `-base1995-2010-*`, `-pr-eps-modeliste.md`. Reports : entrée en vigueur de D. 2014-2438 et
      2013-667 ; D. 2013-666 et piste M' = 309/376 ; dates 2008-05 / 2009-05 « à confirmer » ; D. 2011-4836
      (métiers du sport) ; conseillers éducatifs : crans 2011 (D. 2011-3320) et 2012 manquants ; primaire,
      surveillants (D. 2011-3318, 3321) ; professeur technique 636 au 2013 contre 573 (D. 2013-667) ; édition arabe
      du guide : le transfert y est dit (régime indiciaire, glossaire), ni crans 2011 ni barème EPS : rien à reporter.
    - [x] **PR c** (29/12) : openfisca-tunisia #642 (0.201.57), 21 grades A1 (contrôle général ×3, pharmaciens 5,
      vétérinaires 4 ; pharmacien biologiste déjà en PR a) : −408 dès la 1re valeur après 2007 (2010-12-31 ou
      2013-01-01), aucun palier 2007-04-01 ; 6 532 valeurs, 0 écart (`tier-c/d2007-267-pr-c-modeliste.md`). Reports :
      paliers 2000-2012 à reconstituer (globaux 1996-2012, nature lue aux libellés seulement) ; `ppg-align`.
    - [x] **Technologues** (29/12) : openfisca-tunisia #643 (0.201.58). Le fichier ISM du corps porte l'IPET
      (D. 2001-2591 art. 2), documenté ; cran IPET 1/5/2011 +80/75/69 (D. 2011-3327, JORT 85, p. 2470) posé et
      reporté ; tranches IPET 2008-2010 datées (D. 2008-4093, 2009-3217, 2010-1673). Indemnité spécifique
      (art. 1) : nouveau paramètre `indemnite_specifique_technologues`, sans variable (D. 2001-2591, 2009-911,
      2013-1473 ; 2013-12 et 2014-07 probables, lecture cumulée). Notes : `tier-c/technologues-*`. Reports :
      tranches 2002-2008 de l'indemnité spécifique (8 décrets listés) ; cumul ou non de 2013-1473 ; transfert
      2007-267 imputé à l'IPET (probable : 408 > indemnité spécifique) ; avance D. 2008-229 ; T1/T2 IPET 2005-2006 ;
      D. 2013-4509 (retenue pour retraite ?).
    - exceptions justifiées : cadres techniques (barème absolu D. gouv. 2019-1241, période 2000-2019 à
      reconstituer), service social (D. 2010-2743, nature indécidable), 12 grades « ISM < M » (chaînes de 1999) ;
    - reports : conciliateurs (valeur avant = 2004, tranches 2005-2006 absentes : palier 2007-04-01 de 44 D bas) ;
      Cour des comptes (dates des tranches après 2001 « à contrôler ») ; tranches 2005-2006 non lues (tous corps) ;
      grille annexée de D. 2007-268 (images) ; ouvriers ; répartition du plafond en cas de cumul d'indemnités ;
      visa indirect (maîtres auxiliaires, civils de l'enseignement supérieur militaire) à confirmer ;
    - core : `qa_tout.PRECIS` relatif (RACINE.parent.parent) fait échouer `test_invariants_du_depot` hors
      ~/projets (worktree /tmp) : à rendre robuste.
  - [ ] Reports du lot 25, suite (29/12 soir) : Q349 tranchée b (IPVS = alias de l'inspecteur principal, probable).
    Fait : openfisca-tunisia #644 (0.201.59, fusionnée ; 1 748 valeurs, 0 écart ; `tier-c/lot25-reports-pr-modeliste.md`) : IPVS alias ; conseillers échelon 1 = chaîne des échelons 2-5 ;
    échelons 21-25 du principal hors classe des animateurs avant le 2017-01-17 supprimés. Points 3-4 lus
    (`tier-c/lot25-reports-p34-notes.md`, `-attendu.csv`) : +35 de 2013 des animateurs sans texte (aucune correction) ;
    échelons 21-25 = échelon 20 (établi) ; date des 4 nouveaux grades : publication (17 ou 18/1/2017, loi 93-64 non
    lue) ; D. 2015-2719 : lecture A probable ; ISM distincte J&S maintenue à 240 D après 2019 (aucun texte contraire) ;
    arrêtés de postes non trouvés. Reports : grade « inspecteur général expert » à créer ; cadres des métiers du sport
    (60/110/190/240, lecture A) ; conseillers avant 1998 et anomalie 2020-01-01.
  - [ ] Reports du lot 25 (juriste 29/12, points 1-2 traités, 3-4 non : `tier-c/lot25-reports-notes.md`,
    `-attendu.csv`, 38 lignes) :
    - constats : inspecteur principal de la vie scolaire abrogé en 2017 (D. gouv. 2017-296 art. 21), valeurs ≥ 2019
      du modèle (1 005…) sans texte ; choix à faire : clore au 2017-03-10 ou alias de l'inspecteur principal (reco
      juriste) ; rang « expert » 1 658 D créé par 2017-296, à créer (grade) ; concordance 2017-348 établie
      (p. 956-958) ; pages du point 1 confirmées (couche texte) ; D. 2002-2850 p. 2581 (catalogue à corriger) ;
      conseillers : échelon 1 absent de D. 2014-61 (omission probable : suivre les échelons 2-5 ; 806 figé faux) ;
      chaîne avant 1998 non fermée (manque 196-284 D, textes 1991-1995 à lire) ; anomalie 2020-01-01 (échelon 2
      1 306 contre échelon 5 1 420) ;
    - inspection : sort de l'inspecteur principal de la vie scolaire après 2017 (valeurs ≥ 2019 incohérentes avec la
      chaîne) ; concordance D. gouv. 2017-348 ; rang « expert » 1 658 D ; pages à confirmer à l'image (D. 2000-1198,
      2005-3212, 2007-1664, 2008-4099, 2010-525) ; catalogue : D. 2002-2850 en p. 2581, non 2580 ;
    - conseillers : fermer la chaîne avant 1998 (D. 90-1000, tranches 1990-1996) ; échelon 1 après le 1/4/2014 ;
    - animateurs : texte du +35 de 2013 propre au corps non trouvé ; 4 nouveaux grades au 2017-01-17 contre palier
      2017-01-01 des anciens (à harmoniser ?) ; échelons 21-25 des hors classe = échelon 20 (probable) ;
    - J&S : arrêtés des postes ouvrant droit à l'ISM distincte ; date d'effet de 2015-2719 ; sort après 10/2019 ;
      cadres des métiers du sport non posés ; variable à créer si le modèle sert ces cas.
  - [ ] Reports du lot 24 :
    - [x] (lot 25) inspection pédagogique : reconstituer la chaîne ISM 2001-2014 (valeur 720 du 2015-01-01 sur base périmée),
      puis barèmes D. gouv. 2017-347 / 2017-349 (989, 1 154, 1 408, 1 658 D) ;
    - [x] (lot 25, niveaux probables) conseillers des services publics : ISM à 0 avant 2014-04-01 (faux), chaîne 1998-2014 à reconstituer ;
    - [x] (lot 25) 4 grades d'animateurs culturels absents (853, 943, 967, 1 087 D) ; indemnités distinctes D. 2014-2149,
      2015-1229, 2015-2719, 2015-2720 (EPS jeunesse et sports, +150 D) non modélisées ;
    - dates d'effet de 2017-813, 2017-69, 2017-347/349 (circulaire) ; pagination arabe de 2017-69, 347, 349 ;
    - balayage des PDF 2018-2019 citant 2015-462 inachevé ; catalogue : titre « au titre de 2015 » erroné (2014) ;
      pages de la clé `decret2015-462` (1320-1325 contre 1621-1627 en arabe) à vérifier ;
    - contrôle : grille p. 26 du recueil Bououni (mars 2015) à lire à l'image ; bulletins de paie de maîtres ou
      professeurs.
  - [ ] Reports du lot 22 :
    - [x] **D. gouv. 2015-462** : traité (lot 23) ;
    - jeunesse et sports : un ajustement par crans 2016-1 existe mais n'est pas unique ; alerte sur les corps du
      primaire des lots 20-21 si ce schéma (valeur 2019 fixée en bloc) valait aussi pour eux ;
    - D. 2019-209 (relevés A3) à relire ; base 2011 et tranche du 1/7/2012 du service social ; maître de l'éducation
      manuelle et technique (indécidable) ; sort des maîtres restants après 9/2015 ;
    - `label_ar` corrompus des échelons du professeur hors classe émérite (ISM, lot 21) : PR à part, vérifier les
      autres grades ; dispositif « service social » des repères à réconcilier avec ces dates ;
    - lien pist.tn du JORT 50/2018 en 404 ; page de D. 2012-2967 (p. 3133) à reconfirmer.
  - [x] Reports du lot 21 (traités au lot 22, sauf jeunesse et sports et relecture de 2019-1133 / 2020-767) :
    - [x] `service_social_administrations_publiques` : doublon des travailleurs sociaux depuis D. 2013-304 ;
    - jeunesse et sports : crans 2016-2018 indécidables (total 2019-958 de +260/+240 non décomposable), non posés ;
      [x] statut D. gouv. 2019-956 et concordance 2019-957 lus (sans montant) ;
    - [x] primaire : traitement de base des 4 nouveaux grades, sort du « maître », catégorie A1 ; reste : relire
      2019-1133 et 2020-767 pour ces chaînes ;
    - libellé arabe de D. 2013-2227 non relu (extraction illisible) ; liens pist.tn non rouverts un à un.
  - [ ] Reports du lot 20 :
    - corps exclus ou à instruire : 29 corps à 0 nominal (indemnité de gestion et d'exécution non modélisée),
      animateurs culturels, inspection pédagogique, CIOSU, agrégés ; [x] enseignants jeunesse et sports (lot 21) ; `cadres_techniques_administration` (base de 1999 jusqu'en 2020) ;
    - nature de l'ISM non relue : infirmiers et techniciens supérieurs de la santé (D. 96-1910 absent du corpus),
      médecins et pharmaciens, maîtres auxiliaires, conservation foncière, enseignants-chercheurs agricoles ;
    - [x] primaire : D. 2014-3774, grades de D. 2015-522 et 2019-215 : traités (lot 21) ;
    - [x] D. 2018-529 : traité (lot 21) ; reste : lien pist.tn et `official_journal_date` du JORT 2/2016.
  - [x] Reports du lot 19 :
    - [x] **D. gouv. 2016-1** : traité (lot 20) ;
    - EPS et JS : baisse 756 → 573 entre 2010 et 2014 inexpliquée, tranches 2012-2013 (D. 2012-2986/2987, +35/+35)
      non posées (indécidable) ;
    - [x] (lot 21, sauf crans 2016-1 indécidables) `personnels_enseignants_jeunesse_sports` : 2014-2438, 2016-153 et 2016-1 absents ; date 2019-11-01 contre
      2019-03-01 (D. 2019-209) ;
    - pages : D. 2019-209 (arabe seul), D. 2013-3112 art. 15 ; catalogue : D. 2011-3314, 2014-1779, 2016-1 sans
      pages ni titre français.
  - [ ] Reports du lot 15 :
    - [x] contrôle économique ; EPS et jeunesse et sports : traités (lot 19) ;
    - tableaux à lire : D. 2020-141 (contrôleur et adjoint), 2020-142 (maître-assistant et assistant), 2020-100 et
      2020-101 (arabe) ;
    - D. 2020-114 et 2020-79 absents du modèle ; D. 2020-84 et 85 (plein temps hospitalo-sanitaire) ;
    - chercheurs agricoles : sauts inexpliqués au 2021-07-01 ; enseignants du supérieur agricole (D. 2020-142 ?) ;
    - [x] séries de la conciliation et des contrôleurs municipaux arrêtées (lots 17 et 18) ;
    - catégories des grades à vérifier au statut (professeur émérite du primaire classé A2) ; périmètre du service
      social (liste de 1133 contre D. 2012-2967) ;
    - inspecteur principal de la vie scolaire : page 3135 à confirmer ; relèvement de 2017 des grades voisins ;
      D. 2012-2983 et 2012-2984.
  - [ ] Reports du lot 14 :
    - lecture A ou B de 2014-2598 (3 crans cumulés ?) : chercher une note CNRPS, une fiche de paie ou le texte arabe ;
    - [x] judiciaire avant 2002-07-01 : traité (lot 18) ;
    - AG/AEC : base de la Cour des comptes introuvable ; 508,5/488,5 datés du 2001-07-01 (lot 18) ;
    - tribunal administratif : non traité (sous-évalué, rien avant 2004-10-22) ;
    - [x] inspecteur des règlements municipaux (−29 D en 2004) et municipaux 2007-2008 : traités (lot 18) ;
    - date d'effet de 2003-2432 et de 2004-1327 (2004-1327 : publication 2004-06-15, probable, lot 18) ; page de 94-194 : p. 190 (lot 18) ;
    - les greffes n'ont rien entre 2016 et 2022 : le lot 13 y a posé 209/1133/767, sur une catégorie déduite du cran
      797. À recouper par grade.
  - [x] (texte d'origine) Reports du lot 12 : 643 ISM à saut 2025 non conforme (465, 570, 540, 400, 435 : chaînes de décrets type
    2019-433+…+2022-797) ; 315 A1 à +50 seul au 1/1/2020 (3e tranche sans cumul) ; 372 sauts de 28,875 au 1/1/2020
    (autre décret) ; ~4 000 ISM sans entrée 2020 (ex. greffes du tribunal administratif) : 2019-1133 et 2020-767
    s'y appliquent-ils ? ; pages de 2019-1133 (p. 4282-4283) et 2020-767 à lire page à page.
  - [x] (texte d'origine du lot 12) D. 2022-797 posé en bloc au 2025-01-01 dans les indemnités spécifiques mensuelles
    (cumul A1 +300, A2 +270, A3 +220, B +210, C/D +195) au lieu de trois crans (1/10/2022, 1/1/2024, 1/1/2025 :
    A1 100, A2 90, A3 73/73/74, B 70, C/D 65) ; D. 2019-1133 (1/1/2020 : 90/90/80/65) et 2020-767 (1/8/2020 :
    90/75/70/70) à confronter ; ils ne touchent pas le traitement de base. Pages de 2020-767 à vérifier (catalogue
    « 1072-1078 », pied de page 2078).
  - [x] Écart résumé/détail de `ppg-explorer audit` : traité par core (11 titres de dossier dans le CSV des titres).
- [x] **Tier C soldé (28/12)** : openfisca-tunisia #618 (0.201.33) : 11 `index.yaml` de dossiers, `bic/{reel,simpl}/forfait`
  fictifs retirés, référence de `taux_plafond_partiel` datée du 1/1/1990 (loi 89-114 art. 2, JORT 88/1989 p. 2142,
  OCR). Audit (core main) : titres 2478/2478, **A 0, B 0, C 0**. Le verrou de ppg-core de ce dépôt avait 193 commits
  de retard (C 7 489 avec l'ancien socle) : monté dans cette PR. Leçon (répétée) : #618 fusionnée alors que les
  `test-yaml` étaient encore en file ; attendre `gh pr checks` sans « pending/queued » avant `gh pr merge`.
- [x] Tier C, décompte (openfisca-tunisia après #616, 0.201.31, 27/12 fin d'après-midi) : **C 312** : primaire
  2013-06-07 (98), lycées 2015-09-04 (76), surveillants généraux 2014-05-06 (40) — grades restés sans référence après
  le lot 8 —, greffes de la Cour des comptes 2000-03-14 (36), contrôleurs des règlements municipaux 2000-06-02 (25),
  infirmiers 2011-07-12 (24), BIC sans référence (2, paire mal classée : 0 « sans objet »).
  Lot 8 (27/12, `docs/notes/tier-c/lot8-resultats.csv`, 13 couples, 43 grades : 12 vérifiés, 11 zéros faux, 3 zéros
  justes, 2 écarts, 15 indécidables) → openfisca-tunisia #616 (0.201.31) : références (primaire D. 2013-2227 ; maîtres
  auxiliaires D. 2012-2973, +35 ; lycées D. gouv. 2015-1164 ; surveillants généraux D. 2014-1463) ; maître
  d'application (et éducation manuelle) 471 → 471,5 ; corps technique commun 0 → 385/338,5/292/231/193,75 au
  23/4/1999 (D. 99-823 art. 3, JORT 33 p. 620 ; tient jusqu'en 2020, majorations 2000-2012 non converties) ; Cour des
  comptes : référence D. 2000-2452 (greffes judiciaires) retirée au 1/1/2001 pour 2 grades ; notes D (dentistes,
  infirmiers, langue anglaise, chercheurs agricoles, formation santé). Reports : maître d'application principal
  541 → 541,5 (D. 2013-2227, hors lot) ; 6 autres grades de la Cour des comptes citant à tort D. 2000-2452 ; valeurs
  après 2013 des maîtres d'application ; chercheurs agricoles : corps supprimé en 2015 (D. 2015-709) mais valeurs
  2021-2025 ; séries 1999-2019 du corps technique ; dentistes (D. 91-237, majorations 1996-2001) ; formation santé
  (OCR D. 81-1531, 82-523, 82-1685) ; décret de l'indemnité des infirmiers ; référence D. 2020-142 à revoir.
  Après #615 : C 961 (950 dans fonction_publique, 13 couples : `docs/notes/tier-c/lot8-paires.csv`) ; après #614 :
  C 1 122.
  Décompte précédent (core e511fa9, openfisca-tunisia après #607, 27/12) : A 0, B 1, C 2 310, D 5 758 ; avant
  (core d5f72e4+, openfisca-tunisia b71b7e11) : A 0, B 1, C 3 134, D 5 065
  (palier D de core #252). C restants : ISM de fonction_publique (27 couples du lot 2 et 3 corps sans référence,
  385 « no reference »), plus ~60 hors grilles (accises sans référence, forfaits BIC, cotisations maladie RSA/RSAA
  2007-2011, PNAFN 1987-2014, smig_ext, plafond SS, farine, pain 1980, bonification militaire CNRPS, RSA pension
  minimale).
  Lot 3 du juriste (27/12, `docs/notes/tier-c/lot3-resultats.csv`, 9 corps, partiel) : 3 vérifiés, 5 écarts,
  4 probables, 3 indécidables. Application des vérifiés (bibliothèques 2019-436 en 4 paliers, sport 2009-2972,
  géologues 2000-1440, administrateur général de classe supérieure 2021-59) : openfisca-tunisia #606 (0.201.21,
  30 fichiers). Relecture à l'image : géologue général 586 (et non 386, erreur d'OCR du juriste ; le modèle était
  juste) ; divisionnaire 398 (art. 7, p. 1631) référencé. Reports : AGCS, **TRANCHÉ le 27/12 (auteur) : date de
  valeur 25/02/2020** (décret gouv. 2021-59, JORT 8/2021 p. 166), appliqué dans openfisca-tunisia #607 (0.201.22) ; sport et géologues, clauses d'effet non lues (dates du modèle = dates des
  décrets). Restent : les 0
  sont FAUX pour corps administratif commun (indemnité de gestion et d'exécution, décret 82-505, depuis 1982 ; IGE A1
  au 01/08/2006 : 689,5 / 650 / 611), surveillance socio-éducative (ISP depuis le décret 85-707 ; textes 2002-329,
  2003-2233, 2016-44 non lus ; le modèle cite à tort 2013-2527), primaire (ISP depuis 82-1687, 84-26 ; 2003-2431 non
  lu), sport avant 2009-10-05 (et grades « manager » à 0 alors que l'art. 9 leur donne l'IGE ; aucun palier entre
  2011 (410) et 2025 (950) : 2011-4836, 2022-797 non lus) ; indécidables : médecins dentistes (indemnité de
  plein-temps 99-2139, 2001-320), cadres techniques (99-823), formation santé (81-1531, taux non trouvé).
  Lacune : JORT 2001-2003, couche texte décalée et sans chiffres (OCR : /tmp/tierc/ocr.sh, à verser au socle ?).
  Corps restants non traités : 21 couples du lot 2.
  Lot 4 du juriste (27/12, `docs/notes/tier-c/lot4-resultats.csv`, partiel) : IGE du corps administratif commun,
  ancrage A1 au 01/08/2006 (D. 2006-2183, JORT 66 p. 2396, et non 2395) et majorations lues (2007-1671, 2009-2145,
  2012-2959 : deux tranches de +35, 2019-1133, 2020-767 ; 2008-4047 et 2010-1973 probables). Total au 28/02/2020
  non reconstitué (manquent 2011, 2013-2018, D. 2019-209 absent de la couche texte du JORT 20/2019, totaux A2 à D) :
  openfisca-tunisia #607 (0.201.22) marque D les 0 des huit grades, note datée citant l'ancrage, valeurs inchangées.
  Surveillance socio-éducative : le surveillant suit la catégorie B (+80, +70) ; 459,5 au 2013-06-25 indécidable.
  Primaire : rien de lu. Reports : OCR JORT 2001-2003, D. 2016-44, D. 2019-209, totaux IGE A2 à D, décrets du primaire
  (2003-2431 et antérieurs) ; contrôle A1 : chaîne depuis 689,5 jusqu'à l'ancrage AGCS 1432.
  Lot 5 du juriste (28/12, `docs/notes/tier-c/lot5-resultats.csv`, 22 couples « probables » du lot 2) : 6 zero_faux
  (4 vérifiés : inspection pédagogique jeunesse et sports, D. 2002-107 ; dentistes hospitalo-sanitaires, D. 2010-1983 ;
  hospitalo-universitaires, D. 2008-4071 ; délégués à la protection de l'enfance, D. 2005-3192 ; 2 probables :
  comité général d'inspection du travail, dentistes HU), 16 indécidables, 0 zéro juste → openfisca-tunisia #608
  (0.201.23) : notes D datées sur 23 fichiers, valeurs inchangées. Reports : 14 couples de 1998-2001 non traités
  (chercheurs agricoles, conseillers des services publics, enseignants d'anglais/informatique, technologues,
  secondaire technique, maîtres principaux EPS, vétérinaires et pharmaciens HU, inspection pédagogique, professeur
  hors classe jeunesse/sports…) ; totaux aux dates (tranches 2003-2009) ; D. 2014-2861 (comité général) ; D. 96-1136
  (délégués) ; pages du catalogue fausses pour 2020-635 (1875, non 1813) et 2010-2770 (2989, non 2988).
  Lot 6 (27/12, `docs/notes/tier-c/lot6-resultats.csv`, 14 couples 1998-2001) : 6 zero_faux (1 vérifié :
  conseillers des services publics, D. 96-1991 ; 5 probables, décrets identifiés au catalogue, pages non lues),
  3 zero_juste probables (non appliqués), 5 indécidables → openfisca-tunisia #609 (0.201.24) : notes D sur 18
  fichiers. Reports : OCR page à page (D. 93-316, 81-979, 99-2266, 2011-1093, 83-1217 art. 15, 2000-2490/2491,
  2001-2351/2352, 2000-2452, 2004-1327) ; nature de l'indemnité des chercheurs agricoles et vétérinaires HU ; le
  modèle cite D. 2000-2452 (greffes judiciaires) pour la Cour des comptes.
  Lot H (27/12, `docs/notes/tier-c/lotH-resultats.csv`, 16 cas sur 54 hors grilles) : cotisations maladie RSA/RSAA
  2007-2011 (D. 2007-1406 art. 7 et 8, 13 dates) et abattement pensions 2028-2029 (LF 2026 art. 56) référencés,
  smig_ext D → openfisca-tunisia #610 (0.201.25). Les 38 restants (plafond SS, PNAFN, CNRPS, RSA pension
  minimale, BIC forfait, logement, accises, énergie, farine, pain) : lots H2 et H3 ci-dessous.
  Lots H2-H3 (27/12, `docs/notes/tier-c/lotH2-resultats.csv`, `lotH3-resultats.csv` ; H3 reprend 9 cas de H2) :
  openfisca-tunisia #611 (0.201.26). Forfait BIC re-daté (acc 1997, forfait 1999, fin au 1/1/2011 ; non lus par le
  modèle) ; références : plafonds PNAFN supprimés (arrêtés du 19/05/2020), taxe FTE (LF 2024 art. 51), 8 accises
  (LF 2018 art. 45), logement 200 000 D (LFC 2015 art. 26) ; notes D : PNAFN 1987-2014, plafond SS, farine, STEG
  2014, vapotage, œufs, RSA pension minimale, bonus militaire CNRPS, mères de 3 enfants, pain 1980-1983 (laissé non
  établi : absence au catalogue ≠ absence de texte ; BCT 80 millimes en 1980).
  Lot 7 (27/12, d'après les constats des lots 3-4) : openfisca-tunisia #612 (0.201.27) : notes D datées sur 31 fichiers
  (instituteurs 1999, surveillance socio-éducative 2000, métiers du sport 2008, bibliothèques 1999), valeurs inchangées.
  - [x] **RSA (MOD-25, openfisca-tunisia #614, 0.201.29)** : CONSTAT : `periode_remplacement_base`
    (10 ans) n'est pas la fenêtre du salaire de référence mais le seuil du barème d'annuités (4 %/an puis 2 %/an),
    conforme à l'art. 49 de la loi 81-6 (40 trimestres) ; seule sa documentation était fausse. La règle de l'art. 50
    (moyenne des 3 ou 5 dernières années, la plus avantageuse) va dans une `rsa_salaire_de_reference` calquée sur
    le RSNA (`regimes/rsna.py`, formula_1974_01_01). Fait : paramètres `retraite/rsa/salaire_reference/` (3 et 5
    ans), année d'ouverture exclue (aligné sur le RSNA, sans texte propre), 2 tests. Reports (REFONTE RSA) : l'art. 50
    définit le salaire de référence comme SMAG × 300 jours × coefficient multiplicateur moyen des cotisations des 3
    ou 5 dernières années (non modélisé : moyenne des salaires de base à la place) ; `rsa_pension` toujours cassée ;
    base de 180 jours sans texte ; rectificatif JORT 26/1981 p. 844 non lu ; tests Python de tests_pension en erreur
    numba (`partition(float32)`) en local, préexistants.
  - [x] **Accises (MOD-26, 27/12)** : `docs/notes/tier-c/mod26-resultats.csv` (43 lignes : 25 conformes, 3 dates
    fausses, 2 taux faux, 1 absent du texte, 10 positions non modélisées, 2 indécidables) → openfisca-tunisia #613
    (0.201.28) : maassel 135 % (2018-2020) puis 10 %, recharges de vapotage 10 % dès le 1/1/2021 (LF 2021 art. 22,
    JORT 128 du 25/12/2020 p. 3131, lu ; art. 42), confiture retirée, dates 2024 → 2018 (alcool, cosmétiques).
  - [ ] Accises, reports : positions non modélisées (tabac chauffé 50 % en 2021, 24.01 40 %, 19.05 10 % en 2018
    supprimée en 2019, Ex 21.03, Ex 21.06, 33.02, 48.13, biens de luxe) — demandent des produits nouveaux ;
    bières et vins (LF 2021 art. 20) non confrontés ; `autre_tabac`/`nefa` à 135 % après 2021 par déduction ;
    rattachements probables (`the_infusion`, after-shave 33.07 ?) ; œufs 25 % toujours sans texte ; LF 2022-2024 lues
    en traduction française seulement. Aucune variable ne lit encore les listes d'accises.
  - [x] **Forfait BIC (MOD-28 + TXT-22, 27/12)** : LF 1993 art. 101 lu à l'OCR (JORT 88 du 31/12/1992 p. 1676) :
    dix tranches de 3 000 D, 15 à 700 D ; LF 2006 art. 44 (p. 3601) ne change que la première (25 D) → #613
    (0.201.28), doublon 18 000 supprimé. Plafonds du régime (art. 102 rectifié, JORT 33/1993 p. 579 : 20 000 D
    services, 30 000 D production) en note. Reports : annexe II d'origine (1990-1992) non lue (valeurs 1990 notées D) ;
    aucune variable ne lit le barème.
  - [x] Plafond SS tranché (TXT-22 c, 30/12, `txt22c-notes.md`, `-resultats.csv`) : « 6 SMIG » = D. 74-499 art. 18
    (JORT 30/1974, p. 917, à l'image), plafond des salaires de référence de la pension, effet au 1/1/1974 ; pas de
    plafond d'assiette (art. 9 : 3,75 % sans plafond) ; 1960-1973 : aucun plafond de cotisation trouvé ; loi 57-73
    art. 27 (JORT 43/1957, p. 588, OCR) : plafond en francs des rentes AT. → openfisca-tunisia #645 (0.201.60).
    Reports : lois 61-9, 63-26, 64-31, 70-34, 75-82 et loi 60-33 (plafond d'assiette ?) ; rectificatif JORT 39/1974
    p. 1252 ; plafond d'assiette CNSS après 1974 ; jort_cache.db de ~/data vide (catalogue utilisé :
    ~/projets/PDFs-legislation-tunisie/jort_cache.db).
  - [x] Suite TXT-22 d (30/12, `txt22d-notes.md`, `-resultats.csv`) : loi 60-33 (JORT 57/1960, p. 1616) = loi-cadre,
    renvoi au décret, aucun plafond ; rectificatif du D. 74-499 (JORT 39/1974, p. 1252) ne touche ni l'art. 18 ni
    l'art. 9 ; loi 70-34 art. 16 et loi 63-26 art. 24 : plafond des indemnités journalières (renvoi à la loi 57-73
    art. 27), prestations ; loi 63-26 art. 13 : allocations familiales sous condition de 52,5 D par trimestre. Aucun
    plafond d'assiette 1960-1975 (probable) ; modèle #645 confirmé, rien à changer. D. 99-2266 : déjà lu (TXT-22 b).
    Lecture à l'image (OCR bloqué : ppg-long en attente de créneau). Reports : lois 61-9, 64-31, 75-82 ; arrêtés
    29/3/1961 et 16/8/1961 ; loi 60-30 art. 42 et 90 ; plafond d'assiette après 1975 (LF 1975, JORT 80/1974).
- [x] **Q365 a fait (30/12)** : `jort_cache.db` et `jort_texte.db` liés (cp -al, mêmes inodes, quick_check ok,
  79 790 textes) dans `~/data/policy-guides-sources/tunisia/jort-catalogue/` ; MANIFEST : machine-config #8 ;
  `JORT_DB` et `JORT_CACHE_DB` dans `~/.bashrc` (copie `.bashrc.bak-2026-12-30`) et `env` du serveur `jort-tunisie`
  de `~/.pi/agent/mcp.json` (copie `.bak-2026-12-30`) ; tunisia-data #207 (`catalogue.py` lit `JORT_DB`) ; fichier
  vide de legislation-pdfs supprimé (accord consigné) ; `jort_api stats` répond sur le nouveau chemin.
  - [ ] 04/01 (rappel de roadmap, après la passe restic A) : supprimer l'ancien chemin
    (`~/projets/PDFs-legislation-tunisie/jort_cache.db`, `jort_texte.db`, -shm, -wal) après contrôle des inodes, et
    `PDFs-legislation-tunisie/data/jort_cache.db` (vide).
- [x] (proposition) **Hygiène : catalogue JORT** (signalé à TXT-22 c, 30/12 ; accord à soumettre par roadmap, rien écrit dans ~/data).
  Faits : `~/data/policy-guides-sources/tunisia/legislation-pdfs/jort_cache.db` est vide (0 octet, créé le 26/12 à
  08:11, non suivi par git : probablement une ouverture SQLite sur un mauvais chemin) ; le catalogue réel (247 Mo,
  tables `textes`, `fascicules_anciens`, `keywords`, FTS) est `~/projets/PDFs-legislation-tunisie/jort_cache.db`,
  gitignoré dans ce dépôt de code, lu par `jort_api` (`src/jort_api/db.py` : variable `JORT_DB`, sinon le fichier du
  dépôt) ; à côté, `jort_texte.db` (1,1 Go). ~/projets n'est pas sauvegardé par restic ; ~/data l'est.
  `ppg-where` : `policy-guides-sources/tunisia` (corpus, écrivains ppg-corpus, ppg-collect, ppg-capture, jort ;
  sauvegardé) ; `…/legislation-pdfs` (dépôt git à remote tricoteuses, écrivain git).
  Proposition (reco) : déplacer les deux bases par `ppg-move` (liens physiques, comme Mali et Sénégal, Q188 a) vers
  `~/data/policy-guides-sources/tunisia/jort-catalogue/` (`jort_cache.db`, `jort_texte.db`), déclaré au MANIFEST
  (nature sources, forme corpus, écrivains [jort, ppg-move], sauvegardé) ; `JORT_DB` pointé dessus pour jort_api et le
  serveur MCP jort ; ancien chemin gardé jusqu'à la passe A restic ; supprimer le fichier vide de legislation-pdfs
  (suppression : accord requis). Pour : catalogue sauvegardé, hors du dépôt git de 105 Go à remote externe, un seul
  chemin pour tous. Contre : un réglage `JORT_DB` à poser partout. Autre option : le laisser dans le dépôt de code et
  seulement supprimer le fichier vide (rien à régler, mais catalogue non sauvegardé). Ce qui ferait changer : que
  le dépôt tricoteuses veuille versionner le catalogue lui-même (il ne le fait pas aujourd'hui).
  - [x] (historique) Plafond SS (TXT-22, `txt22-resultats.csv`) : loi 60-30 art. 40-41 (JORT 57/1960 p. 1605, lu à l'image) :
    cotisations sur « l'ensemble des salaires », sans plafond ; le « 6 SMIG » du modèle n'a pas de base dans cette
    loi ; art. 88 renvoie à l'art. 27 de la loi 57-73 (JORT 43/1957, non lu) pour les indemnités en espèces.
  - [x] Lots 6 et 4 relus (TXT-22 b, `txt22b-resultats.csv`, 12 vérifiés) : 0 faux à montants lus — technologues
    150/305/415 D dès le 9/2/1993 (D. 93-316), pharmaciens HU (D. 81-979, 776/732/400 D dès 1981), vétérinaires HU
    (D. 83-1217 art. 15, renvoi), inspection pédagogique (D. 2001-2351/2352 au 1/10/2001), professeurs hors classe
    jeunesse et sports 570/451 D (D. 2000-2491, contredit le « zero_juste » du lot 6), greffes judiciaires 444,5/424,5 D
    dès le 26/7/1999 (D. 2000-2452) ; 0 juste : spécialiste major (D. 2011-1093), inspecteur des règlements
    municipaux (probable) ; D. 2019-209 : IGE +90/80/75/70 D au 1/3/2019 (et non 1/4) ; D. 2016-44 sans montant.
    → appliqué : openfisca-tunisia #615 (0.201.30) : valeurs insérées (technologues 1993, inspection pédagogique
    1/10/2001, prof hors classe JS 15/9/2000, greffes 26/7/1999), spécialiste major redaté au 1/1/2011, IGE au
    1/3/2019 pour 2 grades de surveillants ; HU et vétérinaires : note D (indemnité de non-clientèle). Reports
    nouveaux : inspection pédagogique, majorations 2002-2016 absentes (969/795/670 D tiennent jusqu'en 2017 ;
    inspecteur principal de la vie scolaire : 795 D sans valeur postérieure, jusqu'à aujourd'hui) ; greffes, tranche
    de +32 D au 1/7/2000 non reprise ; technologues, 0 du 29/2/2000 gardé (D. 2000-251 non lu). Reports : D. 99-2266 autres grades, D. 2000-251, 2000-1900 ;
    montants pharmaciens HU au 11/2/2000 ; relecture à l'image D. 2000-2490 art. 14 et D. 2000-2452 ; couche texte
    JORT 1999-2004 corrompue (décalage de 29 sur les codes : OCR obligatoire).
  - [ ] Reports de lecture : arrêtés de
    prix de la farine 2023-2025 ; arrêté STEG 2014 ; plafonds logement avant 2016 (LF 1999 art. 46, LF 2010 art. 39) ;
    seuils FTE (100 kWh, 30 m³).
- [x] TRANCHÉ (auteur, Q121 a, 26/12 21 h) : option A. openfisca-tunisia #604 (0.201.19) : note datée « Indécidable
  (D) » à la racine des 220 fichiers, sans référence ; aucune formule ne lit `fonction_publique`, donc aucun corps ne
  passe en b à ce titre. Marqueur D proposé à core (intercom, 27/12) pour que l'audit le compte. Texte de la question :
- [x] DÉCISION (auteur ou modeliste, 27/12) — indemnités spécifiques à 0 « nominal » : 220 fichiers
  `fonction_publique/**/indemnite_specifique_mensuelle.yaml` portent des 0 dont la documentation dit « aucune
  indemnité spécifique n'est définie dans le régime indiciaire de ce corps […] les indemnités relèvent de décrets
  séparés » ; ce sont l'essentiel des 5 450 « no reference ». Options : (A) les marquer D (indécidable/sans objet)
  par une note dans le modèle, sans référence inventée ; + rapide, honnête, sort ces cas de C ; − un 0 reste dans le
  modèle là où le droit verse peut-être une indemnité (décrets propres au corps) ; (B) chercher pour chaque corps
  le décret de l'indemnité spécifique et remplacer les 0 par les vraies valeurs ; + exact ; − ~65 corps, des
  semaines de juriste et des valeurs à saisir ; (C) retirer ces paramètres et laisser la variable sans indemnité ;
  − change le modèle et ses formules. Recommandation : A maintenant, puis B corps par corps pour ceux que cite le
  volume « rémunérations publiques » ; changerait si le volume affiche déjà ces indemnités comme nulles.
