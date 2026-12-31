# Backlog — édition arabe (RTL) multi-book

État : montage AR en miroir du FR terminé (11 volumes rendus, assemblés dans site/_site/ar).
Git laissé prêt, non committé.

## Reports / lacunes

- [x] **26/12 — citations introuvables au rendu (FR et AR, antérieur à Q87 a)** — FAIT (27/12) : les sept clés citées par
  les figdata (`ins-estimation-population-2022/2023/2024`, entrées écrites d'après la fiche tunisia-data
  `sources/ins-population-estimations.md` et la couverture des PDF ; `ins-rgph-2004-vol1`, `-2014-vol1`, `-2014-chiffres`,
  `-2024-bilan-demographique`, recopiées du volume cadre / finances_locales) sont au fonds commun
  `site/{fr,ar}/references.json` ; contrôle : toute clé `sources:` des sidecars figdata a une entrée. Reste le thème
  rtl.scss / legendes.scss ci-dessous. Énoncé d'origine : : `ins-estimation-population-2022/2023/2024`,
  `ins-rgph-2024-bilan-demographique`, `ins-rgph-2014-vol1` (« Citeproc: citation … not found ») ; elles viennent des
  lignes « # sources » des figdata (séries tunisia-data de population : remunerations_publiques fig_ministeres et
  fig_categories_statutaires, marche_travail, prestations_sociales _non_contributives) et manquent à la
  bibliographie du site. Ajouter les entrées (bibliographie partagée de core #203) ou les retirer du catalogue.
  Aussi : « Theme file not found: rtl.scss / legendes.scss » (5 volumes AR), à purger avec le point 3 ci-dessous.

- **24/12 — modules ar resynchronisés depuis fr** (décision D4, branche `edition-ar-resync`) : 28 modules de figures
  recopiés, têtes des blocs de figure portées (détail : backlog-sections-a-completer.md, D4). Règle pour la suite :
  un module `site/ar/<v>/figures/*.py` identique à fr se recopie ; seuls `marche_travail/figures/fne_budget.py` et
  `prestations_sociales/figures/logement_previsions.py` portent des chaînes arabes propres (à reporter à la main).
  Reste : `fiscalite/_patrimoine_immobilier.qmd` (fig_pi_ipim) porte des onglets en dur, à traduire si fr change.

- **19/12 — Reports `report-agregats-constants-ar.md` et `report-controle-source-ar.md` appliqués** (non commité
  au moment d'écrire) :
  - Agrégats sans monnaie constante, 7 pages AR : timbre (module `timbre_enregistrement.py` recopié du FR, trois
    vues), `_logement_social` (figure `fig-log-previsions` **créée** en AR, jamais portée depuis 76a187cd ; module
    `figures/logement_previsions.py` ; ligne « prêts accordés (MD de 2025) » retirée), `_prestations_familiales`
    (vue en dinars de 2025 retirée, 0,62 % → 0,19 % du PIB), `_regime_statutaire_autonome` (crédits en part des
    rémunérations votées), `sante/_couverture` (DTS sans MD de 2025). Annexe budget de l'État et éducation : pas
    d'édition AR, rien à porter.
  - Classes `.controle-source` / `.tableau-prose` portées à parité du FR dans **tous** les volumes AR (balayage
    FR → AR par identifiant, ≈ 100 tableaux), sauf `tbl-mt-pe-fne-lf` (le FR l'a en provenance de la figure FNE,
    absente de l'AR). Cliquet `tableaux-bruts.lock.yml` consigné : 6 tableaux bruts dans 4 fichiers.
  - **Fait (19/12, suite)** : figure FNE portée en AR (`figures/fne_budget.py`, relevé copié dans
    `site/ar/marche_travail/releves/`, `tbl-mt-pe-fne-lf` classé `.controle-source`, cliquet 5) ; timbre : la prose
    FR et AR ne donne plus le rendement en dinars de 2025 (prévision 2001-2025, encaissements 2018-2023) ;
    `logement_previsions.py` AR lit sa copie `site/ar/prestations_sociales/releves/log-previsions.csv`.
    Lacune : la provenance de la série `budget-vote-realise` s'affiche en français dans la figure FNE AR (catalogue
    de séries, lot engendré). Termes : « على وجه الاحتياط », « الأعمدة المخطّطة », « غير مرسومة ».
  - Relecture arabophone : « مجمّع » (agrégat, absent du glossaire), « اعتمادات مجمّعة », « إيرادات الدولة الجملية
    المنجزة », « البسط مُصادق عليه والمقام مُنجز », « تهشير » (hachures), « والمردود مجمّع: يُقرأ كنسبة، لا بالدينار القار ».

- **18/12 — Inventaire du français resté visible dans l'AR rendu** (désormais `ppg-translate check --render
  --csv F`, sur `site/_site/ar` ; hors code, bibliographie, glossaires, navigation). `ppg-translate check` dit
  « 0 bloc non traduit » : **angle mort** — il ne voit ni les cellules de tableaux, ni les chaînes Python
  (`caption=`, `note_lecture=`), ni le contenu engendré depuis les données. Constat : **3 584 éléments dans
  37 pages** : 3 331 `td`, 16 `th`, 237 `p`/`li` (162 uniques ; liste : `--csv`).
  - Prose (`p`/`li`) : surtout `marche_travail/_annexe_conventions` (62) et `_conventions` (32),
    `compensation/_electricite_gaz` (27), `_timbre_enregistrement` (18), `compensation/_transport` (16),
    `_produits_base` (15) ; notes de lecture des figures (`remunerations_publiques/index` l. 105-124, 143-156 :
    blocs `note_lecture` entiers, pas seulement les lignes déjà notées ; `fiscalite/_tva` l. 1040-1140).
  - Tableaux tenus à la main, colonnes 1-3 (date, nature, texte) en français : ≈ 95 lignes dans
    `_timbre_enregistrement` (530-539, 588-593, 651-666, 688-693, 713-723 — toute la table r-te-tua, pas la
    seule ligne 2020), `remunerations_publiques/_fonctions_politiques`, `marche_travail/_negociations`,
    `prestations_sociales/_autres_risques`.
  - Tableaux engendrés (`td`, l'essentiel) : `compensation/*` (≈ 2 200), `retraites/_secteur_prive` (196),
    `_tva` (155) : intitulés de textes (« Décret n° … fixant … ») et sources des onglets « Données », tirés
    des paramètres et CSV à libellés français → demande des libellés arabes dans les données (même problème
    que `vue-comptes` et les pages A1).
  - **Décision attendue** : ordre et moyens — (A) prose et tableaux à la main d'abord (redacteur, ≈ 260
    éléments), engendrés ensuite ; (B) d'abord l'outil au socle (`controle --rendu`) pour mesurer et bloquer
    les régressions, puis A ; (C) admettre le français des intitulés de textes engendrés (titres officiels
    FR), ne traduire que prose et sources. Recommandé : B puis A, C pour les intitulés JORT sans version
    arabe relevée.
  - **Décision utilisateur (18/12) : B puis A.** Fait, non commité :
    - B : socle `ppg-translate check --render [--csv F] [--seuil N]` (`src/socle/traduction/rendu.py`,
      clés `[traduction] rendu*`, `seuil_rendu` = -1 par défaut ; 6 tests ; 1 007 passed). Retrouve 3 586 / 37.
      Limites : cible latine = critère de ratio de mots-outils (listes fr/en/es/pt/it/de seulement) ; cellules
      de moins de 6 mots jamais signalées ; ruff : 7 erreurs antérieures (dont `terminologie.py` UP033, `cli.py`).
      Après le lot A et rendu des 6 volumes : **3 563 éléments (3 338 tableau, 225 prose) dans 36 pages**, tous
      engendrés ; golden recapturé (10 pages AR, texte de cellules seulement) ; ppg-verify-all OK.
    - A (sources AR écrites à la main) : `_timbre_enregistrement` (8 tableaux, ≈ 85 lignes), `_tva` et
      `remunerations_publiques/index` (légendes et notes de lecture), `_fonctions_politiques` (25 dates),
      `_impot_revenu` (3 lignes Source), `_regime_indiciaire`, `_negociations`, `_autres_risques`,
      `_secteur_prive` (colonne décret des tableaux de revalorisation), `_produits_base`, `_electricite_gaz`.
      Corrections au passage : mots corrompus (cyrillique « الحні », hébreu « الأجירים »), « juin » rendu جويلية
      (3 fois), `_negociations` l. 99 « 0,124 » → 0,224, l. 90 phrase fausse « تمت الترجمة لغاية المجموعة »
      retraduite, l. 97 « المُزالة » → « التي زيدت » ; **contresens « au plus tôt » = « في أقصى تقدير » (= au plus
      tard)** corrigé en « على أقرب تقدير » (19 occurrences : `_droits_douane`, `_timbre_enregistrement`,
      `_logement_social`, `_regime_statutaire_autonome`) ; laissé là où le FR dit « au plus tard » ou « au plus ».
      Parité inchangée sur tous les chapitres touchés.
  - **Reste : contenu engendré (≈ 3 300 éléments, aucun dans les .qmd AR).** Sources :
    - modules de figures copies identiques du FR (le registre de traduction les suit comme dépendances) :
      `compensation/figures/{tableaux,compensation,transcriptions,electricite,produits_base,transport}.py`,
      `fiscalite/figures/{timbre_montants,timbre_enregistrement,tva,tva_ecart,tva_regimes,droits_douane,
      depenses_fiscales_total}.py`, `figures/conventions.py`, `prestations_sociales/figures/assistance.py` :
      titres d'onglets « Sources », libellés de vues, notes « Dinars de 2025 … », légendes par défaut.
      → il faut un mécanisme de langue (paramètre `lang`/clé `ar`, ou arguments `caption=`/`note_lecture=`
      passés par la cellule AR), à faire FR et AR ensemble ; voir `figtools._lang()`.
    - données : `figdata/*.yml` / `*.csv.yml` (titre, champ, réserves, notes de monnaie),
      `data/seriescache/catalog.snapshot.yml` (`_salaire_minimum`, `_temps_travail`, `_regimes_incitation`
      FOPRODI/FONAPRA, `_patrimoine_immobilier` via `figtools_riche.py` du socle) ; tableaux instantanés
      `tables/droit_consommation_{specifiques_1988,alcools,petroliers}.md` ; intitulés de paramètres (liens
      parameters.tn.tax-benefit.org) ; notices `references.json` AR (décret 2026-63, titres de textes).
    - Choix C (intitulés officiels FR gardés faute de version arabe relevée) toujours à trancher pour ce lot.
  - **Relecture arabophone** : (ط.م.ب) / (أ.ط.م.ب) pour tep / ktep, « (محسوبة) », « دون اعتبار الأداءات »
    (hors taxes), « زيادة تُعتبر » (hausse assimilée), « المرسوم » dans `_secteur_prive` contre « الأمر » ailleurs
    (à harmoniser), mise en place التركيز / إرساء (à harmoniser), constat معاينة, étape d'ensemble المرحلة
    الشاملة, fonds de concours الأموال المشاركة, n. r. « غ. م. », idem نفس القاعدة, « على أقرب تقدير ».

- **15/12 (non commité : git bloqué dans la session)** — défauts trouvés par les nouveaux contrôles du socle :
  - `finances_locales/_histoire` : ouverture de la chronologie « Loi organique des communes… 1985-2008 » remplacée
    par un titre `## … {#sec-fl-hist-modifs-communes}` (cause des 2 avertissements « fenced div » du rendu AR) →
    div rétablie, titre arabe en attribut ; « تاريخاً بتخاريخ » → « بتاريخ », « فريفري » → « فيفري » ; l. 304 :
    citation `[@r-fl-hist-2014-controle]` rendue au lien `[…](#r-fl-hist-2014-controle)`.
  - `fiscalite/_patrimoine_immobilier` l. 261 : clé `lf-2026` réécrite `lf-2025-17` par le modèle, localisateur
    traduit → `[@lf-2026, art. 48, 49 et 110, éd. ar. p. 4242 et 4258]`.
  - **23 notices FR copiées** dans les `references.json` AR (`ppg-translate notices --copy`) : elles manquaient
    (≈ 32 « citation not found » au rendu AR). Titres français : **à traduire / relever en arabe** (fascicule
    arabe) : decret2024-86, loi2018-56-lf2019-ar, dl63-8-snt, decret-1956-03-29-budget-annexe-monopoles,
    gatt-l559-1956, dgi-nc-15-2020/2021/2026, pnud-oit2022-bencheikh-informel, loi83-81-lfc1983, etc.
    (`git diff site/ar/**/references.json`).
  - Titres de chronologies repliables restés en français dans l'AR (ex. `_histoire` l. 204, 257, 275, 308, 357).
  - `controle` : exceptions « خدمة » bornées à leurs fichiers (`socle.toml`) ; `[publication]` déclare
    manifestes, optimiser, budget_ko et l'ajout `/qa/` (`assemble_extra`) : `ppg-deploy install` sans
    argument redonne le workflow à l'identique.
  - **DÉCISION ATTENDUE — localisateurs de citation dans l'AR.** Constat : 4 403 citations ont un localisateur
    de forme source (`[@k, art. 4, 42-43 et 94]` → rendu « (…, art. 4, 42-43 et 94) », français dans la page
    arabe) ; 642 ont un localisateur traduit après une virgule arabe (`[@k، الفصل 3]` → « (…، الفصل 3) », lu par
    Pandoc comme suffixe libre, échappe au contrôle `parite`). Options : (A) tout en forme source (règle
    actuelle des consignes ; convertir les 642 ; page AR avec « art. … et ») ; (B) tout en arabe après « ، »
    (lecture naturelle ; conversion mécanique art.→الفصل/الفصول, p./pp.→ص, et→و des 4 403, à relire ;
    changer consignes et `check_locators`) ; (C) forme source dans le texte, libellés traduits par le CSL arabe
    (le plus propre, mais Pandoc ne reconnaît pas « art. » comme libellé : à étudier). **Recommandation : B**
    (le lecteur arabophone d'abord), sauf si (C) s'avère faisable à bas coût.
    **Essai 16/12 (pandoc 3.4)** : en `lang: ar`, Pandoc ne lit que les termes CSL arabes (« § 3 » → « قسم 3 » ;
    « p. 12 » et « art. 4 » restent du suffixe libre ; « art. » n'est pas un localisateur CSL) : (C) par le seul CSL
    est impossible. Variante (C') : filtre Lua propre à l'AR (socle `assets/filtres/`) qui traduit au rendu les
    localisateurs de forme source (art.→الفصل/الفصول, p.→ص, et→و) ; les sources gardent la forme FR, cohérente avec
    `restore_locators` et le contrôle `parite` ; seules les 642 citations à localisateur arabe sont à ramener.
    **TRANCHÉ 16/12 : C'** (Mahdi). Fait : filtre socle `socle:localisateurs` (socle `8257130`, défaut de `ar`),
    déclaré dans `structure-ar.yml` ; environ 690 localisateurs arabes ramenés à la forme FR par `restore_locators`
    (un seul écart de numéros, corrigé au passage : `_patrimoine_immobilier` lf-1981 art. 9 → art. 26 p. 3278-3279,
    conforme au FR) ; **26 laissés en arabe** (suffixes de prose : « p. 22-25 : revue de… », « rapport annexé… »),
    traduits mot à mot par le filtre s'ils mêlent des termes de la table. Rendu AR : 13 806 citations, 18 portent
    encore « art./p./et » — tous dans des **titres de notices restés en français** (report « notices à titrer »).
  - Pré-existants relevés au rendu du 16/12 : renvois non résolus `?tbl-fl-hist-modifs-communes`
    (`_competences`, `_histoire`), `?sec-tva-en-brefبref` (`_tva`), `?sec-rtns-reforme-1989/1995/2002` et
    `?sec-rsna-anticipes` (`retraites/_secteur_prive`, `index`) ; « Theme file not found: rtl.scss / legendes.scss »
    sur les pages générales AR.

- **Second lot commité `929b01a`** (14/12, poussé) : 44 chapitres + corrections, rendu local AR+FR, recette OK,
  golden recapturé (346 pages) ; verrou socle `725b26e` (rendu vérifié avec lui). Reste : 5 chapitres
  (`compensation/_carburants`, `_incidence`, `sante/index`, `retraites/_secteur_prive` M, `_impot_revenu` par
  sections), relectures listées ci-dessous ; monter le verrou sur le socle ≥ `3201aa9` (gardes expressions).
  **Déploiement de `929b01a` en échec** : garde-fou golden en CI sur `ar/prestations_sociales/_non_contributives.html`
  (empreinte différente, mêmes titres et même nombre de cellules) alors que le rendu local est identique au golden.
  Cause non établie. Outil de diagnostic écrit au socle (`ppg-golden verify --detail`, `extraire`), pas encore
  commité (mêlé au travail d'une autre session dans `verification.py`).
  **Cause établie (14/12 soir, reproduite avec Quarto 1.11.9 en local)** : `1^[ير]^ سبتمبر` (ordinal « 1^er^ » traduit,
  18 occurrences dans `_non_contributives`). Le Pandoc de Quarto 1.11 (CI, non épinglé) y lit une note en ligne `^[…]`,
  celui de Quarto 1.6.39 (local) un exposant. Corrigé en « 1 سبتمبر ». Aussi corrigés : `1^جوان^`, `1^ماي^`… →
  « 1 جوان » (`marche_travail/_conventions`), et « 1^فبراير^ يناير » → « 1 جانفي » (`fiscalite/_patrimoine_immobilier`).
  **Restent pour la relecture** : ≈ 1 500 `1^er^` français laissés dans l'AR (surtout des tableaux : `_electricite_gaz`,
  `_tva`, `_secteur_prive`, `_regime_marche_controle`, `_annexe_conventions`), 45 `1^أول^`, quelques `0^e^`, `1^ر^`.
  Au socle : épingler Quarto dans le flux engendré et contrôler les exposants en parité (agent lancé).
  **Fait** : socle `a9b4c32` (`[publication] quarto_version`, artefact HTML en cas d'échec, parité « exposant traduit » et
  « notes en ligne ») ; 71 exposants arabes retirés (`_droits_douane` 1^أول^, `_matrice` 1^مج^, `_regime_statutaire_autonome`) ;
  CI épinglé sur Quarto 1.6.39 ; commit `56ba0a2`, **déploiement vert**. Le flux porte un ajout manuel (`/qa/`) à remettre
  après chaque `ppg-deploy install` (report au socle).
- **`fiscalite/_impot_revenu` traduit (14/12 soir, R complet, 253 k car.)** : aucun bloc non traduit, aucun interdit.
  Exposants corrigés à la main (1^أول^ → 1, « 1^أبريل^ 2017 » → « 1 أفريل 2017 »). La section Protectorat traduite à la
  main est remplacée par la traduction machine du FR actuel (vigne, décimes) : **à relire en priorité**. Restent
  3 liens de glossaire ajoutés par le modèle (`#g-regime-forfaitaire` ×4 contre 2, `-optionnel` ×3 contre 2,
  `#g-retenue-a-la-source` ×4 contre 3), non bloquants. Le modèle écrit les mois à l'égyptienne (يناير, أبريل) :
  l'harmonisation tunisienne (جانفي, أفريل…) est à faire, à ajouter aux consignes ou au glossaire.
  **Fait le jour même** : environ 620 mois égyptiens remplacés par les mois tunisiens dans 20 fichiers AR (perl, avec les
  préfixes و/ب/ل). Effet de bord corrigé : « جانفي/يناير » était devenu « جانفي/جانفي » (`_patrimoine_immobilier`
  et 6 autres fichiers), ramené à « جانفي » ; dans ces mêmes fichiers, « 1^er^ <mois> » devient « 1 <mois> ». La règle est
  ajoutée à `docs/traduction-consignes-ar.md`, et les 7 mois égyptiens sont en `termes_interdits` (socle.toml).
  Puis les 1 173 « 1^er^ <mois arabe> » des 25 fichiers AR → « 1 <mois> ». Restent les `1^er^ janvier` en français dans
  l'AR (≈ 90, intitulés de textes cités ?) et 31 exposants « à surveiller » (parité).
- **17/12** : texte justifié vérifié sur `ar/compensation` (RTL correct). Corrigé (non commité) : 13 références
  collées à « و » (`و@sec-…`, restées en clair au rendu, ex. légende du tableau 5.1 de `_produits_base`) dans
  10 fichiers, par un antijoncteur U+200C (le socle le fait désormais à la traduction : `detacher_references`) ;
  dans `fiscalite/_tva`, ancre `{#sec-tva-en-بref}` et renvoi `@sec-tva-en-brefبref` réparés, ancre
  `{#r-tva-forfaits-1991}` rétablie (le modèle avait recopié `r-tva-perimetre-1991`). `etat` : 0 ancre manquante.
  **Reste, à relire** : `ppg-translate parity --csv` donne **113 divergences bloquantes** (56 cibles de liens,
  30 numéros de textes absents « sous aucune écriture », 21 clés/renvois, 6 localisateurs « tableau « ب » »
  traduits) ; 20 dans `marche_travail/_annexe_conventions` (ancres `#cc-assurances-avenant*` inventées), 12
  `_tva`, 10 `_non_contributives`, 10 `_taxes_fonds_speciaux`. Les numéros de textes demandent un
  arabophone (omission ou autre graphie ?) ; les liens et clés sont réparables à la main fichier par fichier.
  **Décision (18/12)** : réparer liens, clés et localisateurs (FR fait foi) ; les 30 numéros de textes vont à
  un relecteur arabophone (bloquants jusque-là). Réparation lancée le 18/12 (sous-agent), à vérifier.
  **Fait (18/12, sous-agent)** : 113 → 35 divergences bloquantes restantes (29 fichiers `site/ar/**/*.qmd`
  modifiés, non commités). Reste bloquant : 28 **numéros de textes** (inchangé, relecteur arabophone) ; 6
  **localisateurs** `tableau « أ/ب »` (`_contributions_conjoncturelles`, `_taxes_fonds_speciaux`) : faux positifs
  du contrôle — le FR source cite lui-même la page en écriture arabe (JORT arabe), l'AR est déjà identique au
  FR, rien à corriger sans diverger du FR ; 1 **cible de lien** `../annexe-pib.html#sec-pib-ruptures`
  (`fiscalite/_tva`) : même cause que les 63 liens `annexe-pib` déjà traités plus haut (pas d'annexe PIB en AR,
  lien intentionnel vers le FR, chemin relatif légitimement différent). **Lacunes vues en passant** (hors
  périmètre du lot) : `retraites/index.qmd`, paragraphe « 1948 : agents de l'électricité, du gaz et des
  transports » entièrement absent de l'AR (remplacé par un TODO documentaliste obsolète) — traduit ici
  pour rétablir la citation `@loi98-37`, à relire ; `prestations_sociales/_soins.qmd` l. 117, date « 1er
  octobre 1973 » traduite par erreur en AR « 1 avril 1973 » (ancre retirée ; date corrigée « 1 أكتوبر 1973 » le
  18/12 après vérification). Vérifié (18/12) : clés AR = FR (parité), paragraphe 1948 et TODO identiques au FR.
  Faux positifs du contrôle (`tableau « أ »` présent dans le FR ; `_tva` lien de repli compté absent) : à corriger
  au socle (`ppg-translate parity`).
- **Lot C (14/12 après-midi)**, verrou socle `6f20428` (includes morts, dépendances de volume, purge du gel) :
  `compensation/_carburants`, `_incidence`, `sante/index` traduits (R) ; lien ajouté par le modèle sur « المنافع
  الاجتماعية » retiré de `sante/index`. `retraites/_secteur_prive` : M partiel, puis les 11 blocs non alignés
  vérifiés à la main par l'agent rédacteur (9 déjà reportés, 1 paragraphe traduit, TODO doublon et section en triple
  supprimés, خدمات العلاج → منافع العلاج), `recaler` fait. **`fiscalite/_impot_revenu` : non fait**. Le M laisse
  21 blocs non alignés, dont la section `sec-irpp-forfait` absente de la cible : écarté. Deux R refusés par la garde
  « source non traduite » : les mêmes 42 blocs (11 %, à partir de `sec-irpp-train-de-vie`, l. 654) restent en français
  dans les deux essais, ce qui est systématique et non aléatoire. Le troisième essai, avec le seuil à 0,2, a été coupé
  par le **plafond Google**. La section Protectorat manuelle de l'AR (125 lignes) est périmée face au FR (158 lignes,
  vigne et décimes `1c11dc4`) : une R complète est préférable, puis relecture de cette section. À reprendre quand le
  plafond le permettra. Seuil 0,2 le temps d'un passage, puis traduire à la main ou par `difference` les blocs
  restés en français ; ou corriger d'abord l'outil (réessai du seul morceau fautif, voir le backlog de traduction du socle).
  Relecture arabophone (agent rédacteur, `_secteur_prive`) : « يُعاد تأسيسه على سنة أساس جديدة » (rebasé),
  « يُمدَّد » (prolongé) ; décret rendu tantôt الأمر, tantôt المرسوم (sec-rsna-derives) ; 5 commentaires TODO
  traduits en arabe au lieu d'être gardés en français (sec-rsna-reformes, -reforme-1990, -equilibre, sec-rsaa, sec-rtte).
- **Suite du 14/12** : lot indexé commité `8cc8d32` (poussé) ; socle `bb57ae3` (troncature par blocs,
  audit). **Stratégie « banc d'essai »** (option A : outiller avant le lot suivant) :
  `../../socle-socio-fiscal/docs/notes/strategie-traduction-banc-tunisie.md`. Phase 1 (R1, R3, R4, garde
  « source non traduite », `--parallele`, `controle`) faite au socle (`a06918c`..`6f9160c`) ; `uv.lock` monté
  sur `6f9160c` et `socle.toml` paramétré (`liens_repli`, `seuil_non_traduit`, `termes_interdits`,
  `termes_a_surveiller`), non commités. Entrée glossaire `decime` (دسيم, syn. ديسيم) ajoutée.
  - `recaler` fait sur les 9 traductions manuelles (fiscalite index/_impot_societes, cotisations ×3,
    caisses ×4) : `etat` ne les reliste plus.
  - **Lot B** (`docs/notes/traduction-lot-2026-12-14-b.txt`, 48 entrées, `liste --parallele 3`) :
    44 écrits, 3 refus, 1 limite (plafond mensuel Google à nouveau atteint sur `sante/index`).
    Refus : `compensation/_carburants` (30 jetons de code altérés) et `_incidence` (15) — relancer
    (aléatoire) ou traduire à la main les cellules ; `retraites/_secteur_prive` (M, mise à jour partielle,
    registre non mis à jour). Restent aussi `sante/index` et `_impot_revenu` (exclu du lot : un mode R
    écraserait la section Protectorat traduite à la main ; à traiter par sections). `etat` : 97 traduits,
    3 relais.
  - Terminologue (sur les 53 chapitres déjà traduits) : ≈ 60 corrections خدمة → منفعة (surtout
    `_non_contributives`, `_prestations_familiales`, `retraites/_secteur_public`, titres « المنافع
    الاجتماعية »), 2 مساهمة → اشتراك, 9 paragraphes FR traduits dans `_tva`. Faux positifs : « prestations
    de services » (TVA), service militaire, durée des services, fin de service, service public. À relire :
    « الصرف » pour « service » (des prestations), « منافع العلاج » ; code Python de `_tva` (titres et notes
    en français, hors contrôle) ; مساهم restant (≈ 550, majoritairement « contribution » légitime) non
    épuisé ; contrôle à refaire sur les 44 nouveaux chapitres (`controle` : 37 interdits dans 17 chapitres,
    dont `_rupture_contrat`, `finances_locales/_notions`, `prestations_sociales/index`,
    `_fonctions_politiques`).
  - Rendu AR du lot B : dépendances manquantes corrigées à la main (non commité) : `figures/` copiés
    (agriculture, finances_locales, sante) et 5 modules AR périmés resynchronisés depuis FR
    (compensation, timbre_enregistrement, timbre_montants, logement, taux_equilibre) ; `compensation/releves/`
    copié ; 18 encadrés `encadres-comptes/passage-*.md` et `prestations_sociales/tables/circulaire_42_annexe_2.md`
    traduits (rédacteur ; figés, à reprendre si la source change → faire engendrer l'arabe par
    `scripts/expliquer_residus.py` ; le générateur de la circulaire 42 est absent du dépôt). `_impot_societes` AR :
    TODO remplacé par l'include. Termes douteux : اشتراكات محتسبة (D.122) vs « مساهمات » du gabarit de
    `compte-apu.qmd` ; tuteur officieux الكافل vs ولي.
  - Autres correctifs du rendu : expression `{python}` cassée (`_timbre_enregistrement` l. 52), `assert` traduit
    (`_tva` l. 85), `_nb(...)` ajoutés par le modèle (`_droits_douane` ×4, `_tva` ×1), lien `#g-tup` ajouté par le
    modèle (`_electricite_gaz`, retiré). Snapshots de tableaux absents en AR (page « Tableau non disponible »,
    recette « snapshot ») : 9 `.md` + 6 `.liens.yml` traduits (sante ×3, droits_douane ×4 dont annexes 1
    2013/2014, soins_assures_hopital) ; désignations douanières traduites sans le tarif arabe officiel →
    relecture arabophone ; les générateurs (`generate_douane_tables.py`, `generate_bareme_tables.py`) ne sont
    pas dans ce dépôt. Recette : liens morts `../annexe-pib.html` (pages sans édition AR, avertissement).
    **Fait (18/12, décision utilisateur, `72aa79f5`)** : 63 liens AR renvoyés à `../../fr/annexe-pib.html`
    (libellé « النسخة الفرنسية » sur les 46 qui nomment l'annexe), 0 lien mort au rendu. Reste : traduire
    l'annexe PIB au lot des annexes ; chaînes restées en français dans l'AR vues au passage
    (`remunerations_publiques/index.qmd` l. 118-124 et 156, `fiscalite/_tva.qmd` l. 1053 et 1131).
- **Session du 14/12 (édition arabe, option A : clore le lot indexé)** — état NON COMMITÉ :
  - Index : `local_site/` (rendu local, 2 130 fichiers, 283 Mo, « non suivi » selon `pivots.lock.yml`)
    retiré de l'index et ajouté à `.gitignore` ; `uv.lock` monté au socle `e44e783` (le mode
    `glossaire_annexe: par_volume` des `structure-*.yml` n'existe pas dans `a1dda9b`) ; les deux indexés.
  - **Piège de la reconstruction type CI** : `scripts/figtools.py::_lang()` déduit la langue du cwd
    (`-ar/` ou `/ar/` dans le chemin). Une copie dans `/tmp/ci-ar` rend donc **tout en arabe** (pages FR
    à onglets « الرسم البياني », golden en « prose perdue »). Reconstruire dans un dossier neutre
    (`/tmp/ci-lot`). Le golden de l'index n'est pas encore recapturé (voir relais de fin de session).
  - L'assemblage purge le gel de 32 pages FR et 15 AR (« donnée lue modifiée ») : la CI les re-rendra.
    Mieux : commiter les `_freeze` rafraîchis par un rendu local.
  - Traduit à la main (clé GEMINI présente dans `.env`, ignoré par git, mais non exportée : `ppg-translate` ne lit que l'environnement → `uv run --env-file .env ppg-translate …` ; travail dans l'arbre, **pas dans l'index**) :
    `ar/fiscalite/_impot_revenu.qmd` (héritage colonial + toute la section `#sec-irpp-foncier-protectorat`,
    vigne, décimes, Fonds viticole ; ancre `{#sec-irpp-agricole}` ajoutée au titre AR de la catégorie III ;
    `figures/protectorat_poids.py` copié de FR ; 23 notices FR copiées dans `site/ar/references.json`) ;
    mode « différence » par des rédacteurs : `cotisations_sociales/_maladie,_pensions,_regimes`,
    `caisses/_histoire,_statut_cadre,index,_etat_caisses`, `fiscalite/index,_impot_societes`.
    `ppg-translate diff` continue de les lister (base = archive) : recaler la base.
  - Termes JORT arabe relevés (terminologue, pièces dans `~/projets/PDFs-legislation-tunisie/PDFs/JORT/`) :
    décime = **دسيم** (décret 30/6/1956 art. 13, JORT ar n° 52 p. 1176-1177 ; « ديسيم » LF 1965 p. 1812) ;
    demi-décime = « زيادة خمسة في المائة » (LF 1968 art. 7, p. 2246 ; LF 1981 art. 38) ; Fonds viticole =
    **مال خاص بالكروم** (1956, p. 633-634), puis **صندوق غراسة الكروم** (1971, p. 412) ; surtaxe =
    **المعلوم الإضافي للأداء على الكروم** ; Office du vin = ديوان الخمر / ديوان الخمور ; valeur moyenne =
    قيمة متوسطة للخمر عند الإنتاج ; impôt sur les olives = الأداء على حبوب الزيتون ; impôt agricole =
    الأداء الفلاحي ; « Fiscalité agricole » = الجباية الفلاحية ; bénéfice net agricole = النتائج الفلاحية
    الصافية. **Glossaire** : `demi-decime` passé à « نصف دسيم » (synonymes « زيادة خمسة في المائة », ancien
    « نصف العشر الإضافي » ; fait 14/12, non commité) ; reste à ajouter une entrée `decime` « دسيم ». À confirmer à l'image : intertitre LF 1969 et LF 1971 art. 31 (OCR seul).
  - Termes posés sans pièce (à relire) : « الباتيندة » (patente), « قرض أداء » (crédit d'impôt, LF 1989
    art. 60), « الأداء الشخصي (الاستيطان) », « المعلوم على القيمة الكرائية ».
  - Liens AR vers des sections encore absentes : `../series-longues.html#sec-sl-protectorat` (section non
    traduite) ; `#sec-soins-histoire-1951`, `#sec-soins-histoire-1972` (`prestations_sociales/_soins`),
    `#sec-te-2026` (`_timbre_enregistrement`) ; pages sans édition AR : `entreprises_publiques/_transferts`,
    `_emploi_comptes`, `annexe-budget-etat`, `annexe-pib` ; encadré AR `passage-impots_courants` engendré (2026-12-14).
  - Harmonisations signalées par les rédacteurs : `libelles-comptes.csv` donne المساهمات الاجتماعية pour
    D.61 (contraire aux consignes) ; « السعر الجملي » → « النسبة الجملية للاشتراكات », « القطاع العمومي » →
    « القطاع العام » (volume cotisations) ; IS : « الحد الأدنى للضريبة » vs glossaire « الضريبة الدنيا »,
    « المادة » vs « الفصل », « سعر » vs « نسبة » ; glossaire « الأداءات المباشرة » vs consignes « الضرائب
    المباشرة ». Termes proposés : سندات التجهيز, منح الاستغلال, المداخيل الفنية, الحجز بعنوان الجراية,
    وزارة الحماية الاجتماعية.
  - `series-longues.qmd` : sections `#sec-sl-protectorat`, Cogneau et al., série reconstituée, raccord
    portées (rédacteur, cellules testées à part, pas de rendu complet ; 6 notices copiées dans
    `site/ar/references.json`). À trancher : « chapitre » du budget = « الفصل » dans
    `site/fr/figures/series_longues.py` (`_AR`, `LIB_PRES_AR`) mais « الباب » dans le texte ; « ت.س. » (RA)
    dans `md_raccord` ; colonne « source » et lettres A/C/B de `md_protectorat` restées en français ;
    à relire : مُكمِّش الأسعار, معاليم الدلالة, الأداءات والمحاصيل غير المباشرة.
  - **Report → socle** (`socle.glossaire.synchroniser_volume`, mode `par_volume`) : les `retenues` d'un
    volume AR ajoutent ses ancres propres à celles du volume FR, mais `rendre_qmd_volume` émet alors le
    lien de bascule `../../fr/<slug>/_glossaire.html#g-<id>` même si l'entrée n'existe pas côté FR →
    recette en ÉCHEC (« liens de glossaire morts »). Cas rencontré : `g-chiffre-affaires-imposable`
    (lien retiré du FR, resté dans `ar/fiscalite/_tva.qmd`) ; contourné en retirant le lien AR (aligné sur
    le FR, indexé). Correctif socle : bascule avec lien seulement pour les ids présents dans les ancres
    de l'édition de référence, sinon équivalent sans lien.
  - **Traduction machine (14/12, options 1 puis 2 choisies par l'humain)** : `ppg-translate` lancé
    avec `uv run --env-file .env --with google-genai` (l'extra `traduction` manque au `.venv`), 3 en
    parallèle. Pilote `_matrice` : 19 k car. → 10 k jetons en entrée, 6,6 k en sortie (≈ 0,02 $) ;
    consigne ajoutée (« prestation » = منفعة, jamais خدمة) dans `docs/traduction-consignes-ar.md`.
    **26 chapitres écrits** (rémunérations publiques ×5, `_droits_consommation`, `_tva`, prestations
    sociales ×5, retraites `_secteur_public` (M), agriculture `index`/`_etudes`, marché du travail ×9,
    compensation `_reformes`) ; registre `traduction-registre.csv` +25 lignes (8 colonnes, intact).
    **Arrêt : plafond mensuel de dépense du projet Google atteint** (429 « monthly spending cap ») →
    relever le plafond dans la console Google Cloud, puis relancer la liste
    `docs/notes/traduction-lot-restant-2026-12-14.txt` (49 entrées : 6 agriculture refusées à tort, voir
    ci-dessous ; `retraites/_secteur_prive` (M partiel) ; 9 arrêtées par le plafond ; 29 non lancées ;
    `_impot_revenu`). Script : `xargs -P3 -L1 /tmp/trad1.sh` (mode R/A/M → chapitre / chapitre
    --depuis-ancienne / difference) ; à recréer dans `scripts/` ou mieux au socle (`--parallele`).
  - **Défaut socle corrigé (non commité au socle)** : la garde de troncature comptait les lignes ; une
    source coupée à ~100 colonnes revient en paragraphes d'une ligne → 6 chapitres agriculture refusés à
    tort (« 104 lignes contre 216 »). `restitution.unites()` compte les blocs ; `chapitre.py`,
    `difference.py` ; test ajouté ; 154 tests verts. Le `.venv` du dépôt a le socle git `e44e783` :
    relancer avec `--with-editable ../../socle-socio-fiscal` ou monter le verrou après commit du socle.
  - **`--depuis-ancienne` dangereux** : sur `_impot_revenu` (1 914 lignes), le modèle a laissé
    135 lignes en français (morceau 4 : 48 k jetons de sortie) et remis « Fonds viticole » en français.
    Rétabli la version manuelle (sortie Gemini gardée dans `/tmp/ir-gemini-depuis-ancienne.qmd`),
    ligne du registre retirée. → socle : garde « texte source non traduit » (lignes sans arabe) à
    ajouter ; retraduire `_impot_revenu` en mode R par sections plutôt qu'en `--depuis-ancienne`.
  - Lignes restées en français (à relire, citations peut-être légitimes) : `_non_contributives` 14,
    `_tva` 8, `_autres_risques` 5, `retraites/_secteur_public` 3, marché du travail 1-2 par chapitre.
    Comptes « مساهم » élevés (rémunérations, retraites publiques, prestations) : vérifier cotisation
    vs contribution (loi 85-12) à la relecture. Rien de ceci n'est rendu ni indexé.
  - **Audit des outils de traduction** (agent opus) : `../../socle-socio-fiscal/docs/notes/audit-outils-traduction-2026-12-14.md`.
  - **Reste à traduire** (`ppg-translate status`, 14/12) : 59 pages-relais (volumes agriculture,
    marche_travail, compensation, finances_locales, sante sans traduction) ; chapitres R à retraduire :
    remunerations_publiques (5), fiscalite `_droits_consommation`, `_impot_revenu` (reste du chapitre),
    `_tva`, prestations_sociales (5) ; M : retraites `_secteur_prive`, `_secteur_public` ; 13 volumes FR
    seuls. Volume total ≈ 2 M caractères source : faisable avec la clé de `.env` (`uv run --env-file .env`), budget à décider par l'humain.

- **Section `#sec-sl-protectorat` de `series-longues` absente de l'édition arabe** (chantier période coloniale,
  2026-12-11) : la section FR est rédigée ; les libellés arabes des fonctions sont prêts dans
  `site/fr/figures/series_longues.py` (`_AR`, `LIB_PRES_AR`, `md_raccord`, `md_protectorat`), à relire par le
  terminologue, puis traduire la prose dans `site/ar/series-longues.qmd` (détail : `backlog-periode-coloniale.md`).
- **Reports de traduction du chantier période coloniale (2026-12-13)** : `_impot_revenu.qmd`, deux phrases nouvelles
  du paragraphe « Après l'indépendance » (LF 1971, fiscalité agricole ; LF 1989, art. 60) ; `series-longues.qmd`, phrase
  modifiée sur 1918 (« coquille de la *Statistique générale* au chapitre I… »), si la section y est traduite un jour
  (elle ne l'est pas encore).
- **Reports de traduction du chantier période coloniale (2026-12-13, vigne et décimes)** : `_impot_revenu.qmd`,
  phrases nouvelles à porter dans `site/ar/` : fin du § 1940-1955 (impôt sur la vigne, 160 → 260 F/hl en 1951, puis
  5 % de la valeur moyenne du vin par le décret du 31 mars 1955, art. 17) ; tête d'« Après l'indépendance » (décime du
  décret du 30 juin 1956, art. 13 ; arrêtés vigne du 16/07/1956 et du 07/12/1970) ; avant la LF 1971 (décime LF 1965,
  demi-décime LF 1968, décime LF 1969) ; après la LF 1971 (le demi-décime de 1968 subsiste : LF 1981 art. 38, LF 1984
  art. 49). Termes attestés : « الأداء على الكروم » (JO arabe 1955 n° 26, p. 591) ; « décime » : terme du JORT arabe
  à relever (terminologue) avant traduction. Ajouts du 13/12 (8e tour) : arrêté vigne du 17/12/1973 et Fonds viticole
  (décret du 29/03/1956, arrêtés 1956, 1971, 1973) après les arrêtés vigne ; LF 1971 art. 31 et LF 1978 art. 14 après
  la LF 1971 ; LF 1985 art. 16 (taux uniforme de 3 %) avant la LF 1987. « Fonds viticole » : terme arabe à relever.
- **Golden à recapturer au commit de ce lot (report du chantier période coloniale, 13/12)** : le golden de `main`
  (`1c11dc4`) reflète désormais l'arabe **commité** (sans اشتراك) et les glossaires produits par le socle `a1dda9b` ;
  au commit du lot indexé, recapturer le golden (reconstruction type CI) et monter le verrou du socle si `par_volume`
  l'exige, sinon le déploiement échouera de nouveau.
- **[fait 14/12, non commité, à relire par un arabophone]** résumés AR traduits des résumés FR de
  `structure-fr.yml` et posés dans `structure-ar.yml`. Ancien point : **Résumés d'accueil manquants (5 volumes)** : marche_travail, finances_locales, sante,
  compensation, agriculture n'ont pas de résumé arabe au précis (l'index AR n'en liste que 6).
  `structure-ar.yml` leur met `resume: ''`. À compléter si le précis AR fournit ces résumés.
- **Plan arabe aligné sur le plan par les comptes (lot D, 2026-12-05)** : `structure-ar.yml` a les
  9 parties du FR (titres et résumés du terminologue, `docs/notes/lot-d-titres-parties-ar.md`) ;
  les 13 volumes sans édition arabe sont listés à l'accueil avec un lien vers le FR
  (`edition: fr`, mention « (النسخة الفرنسية) », socle `Volume.edition`) ; sous-parties de
  `fiscalite` en arabe. Décisions : parties = أقسام, volumes = أجزاء ; الحسابات الوطنية partout ;
  pas de pages `dev-qa-*` arabes (pages internes). **À relire par un arabophone** : titres et
  résumés des parties, titres AR des 13 volumes FR, sous-parties de `fiscalite` (choix de الضرائب,
  forme du glossaire des comptes, plutôt que الأداءات du titre de la partie IV ; « الآليات
  المشتركة بين الضرائب » pour « les dispositifs qui traversent les impôts »).
- [x] **الحسابات القومية → الحسابات الوطنية** (2026-12-06) : `site/ar/remunerations_publiques/index.qmd`
  et libellés `ar` de 15 modules `figures/*.py` (fr et ar). **Reste**, hors de ce dépôt :
  `perimetre_ar`/réserves arabes du catalogue (`data/seriescache/catalog.snapshot.yml`, venu du
  `catalog.yml` de `tunisia-data`, visible dans `ar/retraites/_secteur_prive`) : à corriger dans
  `tunisia-data` (copie de travail occupée par une autre session le 06/12), puis reprendre le
  catalogue. Le `title-short` d'une notice (`references.json`, « تغيير سنة أساس الحسابات القومية »)
  est laissé : titre de document. **Complément (2026-12-06)** : quatre restes « للحسابات القومية »
  (forme avec لل, manquée par la première recherche) corrigés : `remunerations_publiques/index.qmd`,
  `prestations_sociales/_prestations_familiales.qmd` (cellule Python), `glossaire.yml` (2 définitions) ;
  laissé : « نظام الحسابات القومية لسنة 1993 » (titre de document). Volumes rerendus, golden identique.
- [x] **Libellés Quarto en arabe** (2026-12-06) : Quarto n'a pas de fichier de langue arabe ; tout
  restait en anglais (« Appendices », « Table of contents », et dans le texte 355 « Section » et 45
  « Chapter » des renvois croisés). Socle : `site.language` (recopié dans `language:` des
  `_quarto.yml`), test. `structure-ar.yml` : 40 libellés (section-title-*, toc, recherche, renvois).
  **À relire par un arabophone** ; choix : الفصل (chapitre ; ambigu avec « article » de loi au JORT),
  **الفقرة** pour « section » (أقسام étant réservé aux parties), الملحق, ملاحق.
- [x] Intertitre « Les parties » de l'accueil arabe → « الأقسام » (socle : `site.titre_parties`).
- **Lacunes du terminologue** (§ 5 de la note du lot D) : pas de source arabe des comptes
  nationaux ni du SCN 2008 au catalogue (demander au bibliographe) ; FBCF : glossaire
  « التكوين الخام لرأس المال الثابت » ≠ INS « إجمالي تكوين رأس المال الثابت » (l'INS fait foi) ;
  corpus JORT OCR restreint ; aucune `source_traduction` au glossaire.
- [x] **Pages de plan arabes** (2026-12-06) : `site/ar/plan-comptes.qmd` et `plan-thematique.qmd`,
  engendrées par `scripts/engendrer_plans.py` (désormais pour chaque édition qui a un
  `site/<lg>/parties.yml`) depuis `site/ar/parties.yml` (traduction du FR ; chapôs du plan A =
  résumés de `structure-ar.yml` ; titres du § 4 de la note du lot D : « المؤلَّف حسب الحسابات »).
  Volumes, annexes et pages sans édition arabe : lien vers le FR avec « (النسخة الفرنسية) ».
  Ajoutées aux `pages_generales` arabes ; l'objet de l'accueil arabe y renvoie. Tests
  (`test_plans_vues.py`). **À relire par un arabophone** (intro et chapôs du plan B, à-venir).
  Ponctuation du sélecteur : « عروض المؤلَّف : » garde l'espace française avant les deux-points.
- **`vue-comptes` arabe** : non faite (engendrée par `scripts/vues.py` depuis le registre des postes,
  libellés en français) ; le sélecteur arabe renvoie à la page française.
- **Pages A1 arabes** (`compte-apu`, `compte-secteurs`, `correspondance-comptes`, `sommaire-comptes`,
  `series-longues`) : non faites. Le précis n'en a que des pages-relais (« لم يُترجم بعد »), aucune
  traduction. Ampleur : ≈ 1 200 lignes FR, prose en grande partie dans des `print(f"…")` de
  cellules Python, tableaux engendrés depuis des CSV à libellés français (postes, opérations) ;
  traduire suppose des libellés arabes dans les registres (`postes-comptables.csv`…) et un
  vocabulaire des comptes encore « à vérifier » (§ 5 de la note du lot D : pas de SCN 2008 arabe au
  catalogue). Chantier à part : terminologue (libellés des opérations SCN) puis rédacteur.
  **Terminologue fait (2026-12-06)** : `docs/notes/termes-comptes-ar.md`, 166 libellés (86 vérifiés,
  69 probables, 11 à vérifier) + libellés d'état (tous à vérifier). Sources : annuaire INS
  2019-2023 bilingue (ch. 17), SCN 2008 arabe (version de travail ONU), MSFP 2014 arabe (PDF
  vérifiés en ligne).
  - **Questions A/B/C (القومي/الوطني des agrégats ; « brut » الإجمالي/الخام ; الأداءات/الضرائب)
    confiées à un relecteur arabophone** (l'humain ne tranche pas) : dossier avec contextes,
    sources, options et exemples dans **`docs/notes/relecture-ar-comptes.md`** (2026-12-06). En
    attendant, forme provisoire = proposition du terminologue, marquée dans la table (colonne
    `decision`). **`glossaire.yml` non aligné** tant que la relecture n'a pas répondu (entrées :
    `formation-brute-capital-fixe`, `valeur-ajoutee-brute`, `revenu-disponible-brut`,
    `revenu-national-disponible-brut`, `revenu-national-brut`, `impots-produits-nets-subventions`).
  - [x] **Notices** (2026-12-06) : `sna2008-ar` et `imfgfsm2014-ar` ajoutées à
    `site/ar/references.json` (URL, ISBN arabe et pages vérifiés sur les PDF). Pas de clé
    `ins-annuaire-2019-2023` : la notice `ins-annuaire` (déjà en ar) vise l'édition 2019-2023 ;
    citer `ins-annuaire` avec la page. Les notices vivent dans `site/<lg>/references.json`, pas au
    catalogue de `tunisia-data`. Le précis étant archivé, `test_identite_precis` admet désormais une
    liste d'ajouts propres aux repères (`AJOUTS_APRES_PRECIS`).
  - [x] **Table de traduction** (2026-12-06) : `site/ar/libelles-comptes.csv`, 153 lignes
    (comptes, côtés, colonnes, secteurs, 71 opérations des registres, agrégats, états ; clé =
    identifiant `operation`, libellé de compte, code de secteur ou `colonne:valeur`) ; test
    `tests/test_libelles_comptes_ar.py` (schéma, couverture complète des registres de comptes).
    74 vérifiés, 40 probables, 39 à vérifier ; 21 lignes en attente de la relecture (A, B, C).
    Engendrée une fois depuis la note ; **la table est désormais la source**, la note la justifie.
  - **Hors table (reports)** : vocabulaire de `correspondance-instruments.csv` (§ 8 de la note) et
    colonne `identite` (formules) ; à ajouter quand la page `correspondance-instruments` sera
    traduite.
  - **Doublon bibliographique** (FR) : `ins-annuaire` et `ins-annuaire-statistique` désignent la
    même publication (bibliographe).
  - **Reports du terminologue** : pas d'édition arabe des *Comptes de la nation* (INS) ;
    incohérences internes de l'INS (FBCF 4 formes, D.72, B.9f) ; non lus : annuaires antérieurs,
    glossaire ESCWA, lois 60-30, 83-112, 2004-71 et code des assurances en arabe.
  - **Prochaine étape** : rédacteur pour les pages A1 arabes, en lisant les libellés dans la table
    (peut commencer avant la relecture : seules 21 lignes changeraient).
  - **Rédaction lancée (2026-12-06)** : infrastructure posée — `scripts/libelles_comptes.py`
    (lecteur de la table : `Libelles`, `fr()` pour lire les registres de `site/fr/`), test
    `test_lecteur_des_pages`, `site/ar/_metadonnees-pages.yml` (lang/dir/csl/crossref/callouts arabes
    des pages rendues à l'unité, via `metadata-files:`), 5 pages ajoutées aux `pages_generales` de
    `structure-ar.yml`. Trois rédacteurs en cours : `compte-apu` ; `compte-secteurs` ;
    `correspondance-comptes` + `sommaire-comptes` + `series-longues`. Règle : tout terme A/B/C
    inséré depuis la table, jamais figé dans la prose.
  - [x] **Pages A1 arabes rédigées et rendues (2026-12-06)** : `site/ar/compte-apu.qmd`,
    `compte-secteurs.qmd`, `correspondance-comptes.qmd`, `sommaire-comptes.qmd`, `series-longues.qmd`
    (mêmes plans, ancres et citations que le FR ; libellés par `Libelles`, A/B/C insérés depuis la
    table, vérifié par recherche). `site/fr/figures/series_longues.py` : branche arabe (sortie FR
    identique, vérifiée). Table : + `statut:sans terme`, `controle:equilibre_compte`.
    `site/ar/references.json` : + `bct-ra-2024` (citée par les résidus ; ajoutée à
    `AJOUTS_APRES_PRECIS`). `parties.yml` arabe : lien des comptes reconstruits vers l'arabe, plans
    réengendrés. Rendu `--volumes .`, recette OK, golden 346, pytest 89 OK.
  - **Reports des pages A1** :
    - [x] **Figures arabes cassées** (fait 2026-12-06) : socle 8dcf171, `fig_text` = identité quand
      matplotlib met en forme le texte (détection `ft2font.__libraqm_version__`) ; test
      `tests/test_fig_text.py` du socle ; verrou des repères à jour ; 11 volumes arabes rerendus
      gel purgé (commit 0302250) ; contrôle visuel avant/après sur `fig_atmp_echelles`.
    - [x] **Libellés des postes** (fait 2026-12-06) : domaine `poste` dans
      `site/ar/libelles-comptes.csv` (43 lignes : 14 vérifié, 25 probable, 4 à vérifier), plutôt
      qu'une colonne arabe dans le registre français ; `Libelles.poste()` ; test
      `test_couverture_des_postes` (registre ↔ table, sans orphelin). Utilisés dans `compte-apu`
      (tableau des postes ; identifiants cités dans les natures de source → « libellé »),
      `compte-secteurs`, `sommaire-comptes` (plus aucun identifiant en `<code>` dans le rendu).
      **Questions du terminologue pour la relecture arabophone** : libellé officiel des titres
      budgétaires « moyens des services » (وسائل المصالح, non relu au JORT), « dépenses
      d'équipement » (نفقات التجهيز), « rémunérations publiques » ; intérêts : فوائض (table) ou فوائد
      (glossaire des finances locales) ; « منافع العلاج » pour les soins de l'assurance maladie ;
      intitulés arabes de la balance des paiements BCT (rémunération des salariés, transferts
      personnels). Termes attestés seulement par la rédaction des pages : نفقات التجهيز, إتاوة أنبوب
      الغاز, التحويلات الشخصية. Glossaire : `droits-de-douane` présent dans
      `site/ar/fiscalite/_glossaire.qmd` mais pas dans `glossaire.yml` (glossaire rendu périmé ?).
    - **Textes longs traduits dans `compte-apu.qmd`** (dictionnaires marqués « LIBELLÉ HORS TABLE ») :
      `nature_source` (24), `residu_nomme`, notes des contrôles, explications des résidus (gabarits ;
      un texte nouveau sans gabarit donne « — » et un avertissement). À verser dans un registre
      traduit, ou à tenir alignés avec le FR. Idem la liste `SOURCES` de `compte-secteurs.qmd`.
    - **compte-secteurs** : 4 libellés INS du TEE tronqués à la lecture, cités en français
      (`lang="fr"`) : garder ou remplacer par une mention neutre. F.7 `produits_derives` hors table
      (absent des données).
    - [x] **Abscisses décimales** de `fig_bdp` : années entières (`MaxNLocator`), FR et AR (0302250).
    - **Vocabulaire choisi par les rédacteurs, à joindre à la relecture arabophone** : recueil =
      المؤلَّف, poste = بند, résidu = الباقي, justesse = الدقّة, TEE = « الجدول الاقتصادي
      الإجمالي » (SCN arabe : « المتكامل » ?), gestion = تصرّف, exercice = دورة مالية, fonds de concours,
      comptes spéciaux du Trésor, péréquation/rachats/bonification (CNRPS), intitulés BCT ; titre
      « حساب الاستغلال » (à vérifier) en intertitre de `correspondance-comptes` et `sommaire-comptes`.
    - Renvois au FR faute d'édition arabe : annexes (comptes de la nation, budget, dette, PIB),
      `comment-constitue`, volumes sans édition arabe, chapitres arabes sans l'ancre visée
      (`sec-cot-pensions-comptes`, `sec-fst-serie`, `sec-ri-reperes-budgetaires`).
    - [x] Recette : `ar/series-longues` « que rien ne relie » : résolu (recette du 2026-12-06 : 0 page).
    - [x] **Site assemblé antérieur au fil d'Ariane** : fait le 2026-12-06 après 078c111 : pages
      générales arabes rerendues (`--volumes .`), FR rendu en entier (`--propre --optimiser`, 24
      volumes, 228 pages avec `socle-fil`) ; recette OK (346 pages, 0 sans lien vers l'accueil, 0 page
      que rien ne relie) ; golden recapturé (346 ; seul écart : `fr/index`, accueil enrichi par
      078c111, titres identiques) ; pytest 89 OK. Historique : (constaté le 2026-12-06) : `site/_site` date d'avant
      l'ajout de `_socle_fil.html` (aucun `socle-fil` dans les pages rendues) ; la recette signale
      120 pages « sans lien vers l'accueil » (les liens « Retour à l'accueil » ont été retirés).
      **Arabe fait** (volumes rerendus, réassemblé) : il reste 13 pages, internes FR (`dev-qa-*`).
      **FR à rerendre** une fois le chantier « structure » de l'autre session commité (voir
      ci-dessous).
    - [x] (rerendus avec le reste le 2026-12-06, à commiter avec ce rendu) **Rendus HTML de 4 pages générales arabes non commités** (`compte-apu`, `compte-secteurs`,
      `sommaire-comptes`, `series-longues` .html) : rerendus le 2026-12-06 avec les libellés des
      postes, mais l'arbre contient l'en-tête `_socle_accueil.html` de l'autre session ; à commiter
      avec son chantier ou au prochain rendu.
    - [x] **Chantier parallèle « structure »** : commité par l'autre session (socle e746b71, repères
      078c111, verrou sur e746b71) ; pytest 89 OK après `uv sync --all-extras`. Historique :
      **(autre session, non commité, 2026-12-06)** : socle
      (`structure.py`, `ressources.py`, `assets/plans/`, `test_socle.py`) et repères
      (`structure-*.yml` avec vues/menu/groupe, suppression de `site/*/parties.yml`,
      `scripts/engendrer_plans.py`, `site/accueil.html` ; `vues.py`, `qa_*`, `plan-*.qmd`, `index.qmd`,
      en-têtes `_socle_accueil.html`, `tests/test_plans_vues.py` en erreur de collecte).
      `structure-ar.yml` de l'arbre exige ce socle : `ppg-assemble` échoue avec le verrou actuel.
      Rendu arabe fait avec la version commitée du manifeste (`git show HEAD:structure-ar.yml`).
      Incident : deux premiers commits (`be61aae`, `5783fa3`) avaient emporté ces fichiers ; refaits
      sans eux (`52ca585`, `515e855`), ancienne version gardée sur la branche
      `sauvegarde-commits-melanges` (à supprimer après accord).
  Idem pour les autres pages générales FR sans édition arabe (`annexe-*`, `comment-*`,
  `correspondance-instruments`, `index-institutions`, `parcours-atmp`, `principes-structure`).
- [x] **Crossref non résolu** (fait 2026-12-06) : `ar/prestations_sociales/index` citait
  `@sec-prest-contributives`, défini dans `_contributives.qmd` hors chapitres. Comme le FR (section
  « Comment un droit s'ouvre » de `_matrice.qmd`), la traduction arabe existante est versée en
  section `##` à la fin de `ar/.../_matrice.qmd` ; `_contributives.qmd` supprimé. Texte arabe plus
  ancien que le FR (le FR a depuis ajouté l'article 34 de la loi 60-30, la loi 70-34, le renvoi à
  l'assistance) : à retraduire avec le reste du volume (ci-dessous).
- **Chapitres arabes traduits en retard sur le FR** (mesuré le 2026-12-06, hors 59 pages-relais) :
  265 ancres `sec-` du FR absentes de l'arabe, dans 21 chapitres. À distinguer : sous-sections non
  ancrées dans la traduction (ex. `fiscalite/_tva` : 35 ancres FR, 1 en arabe) et contenu FR
  postérieur à la traduction, notamment les sections « Dans les comptes » / « passage »
  (`*-comptes`, `*-passage` : cotisations_sociales, caisses, retraites, fiscalite, prestations
  familiales), vers lesquelles les pages A1 arabes renvoient donc au FR. Gros blocs :
  `prestations_sociales/_non_contributives` (40), `fiscalite/_tva` (34), `_impot_revenu` (31),
  `remunerations_publiques/_regime_indiciaire` (29), `_regime_statutaire_autonome` (27),
  `prestations_sociales/_autres_risques` (23). **Cadré le 2026-12-06** :
  `docs/notes/cadrage-retraduction-ar.md` (mesure `scripts/etat_traduction_ar.py`, détail
  `docs/notes/etat-traduction-ar.csv`) : 16 chapitres à retraduire (≈ 1,3 M car. FR), 12 à mettre à
  jour par différence (276 lignes FR), 13 à jour, 59 relais. Proposition : brancher au socle
  l'outillage de traduction du précis (heritage `precis-traduction`), pilotes `cotisations_sociales/_bilan`
  et `caisses/_comptes_longue_periode`, `fiscalite` après la réponse à la question C.
  - [x] **Décisions humaines (2026-12-06)** : modèle Gemini ; outillage du précis branché au socle
    avec mode différence.
  - [x] **Outillage branché (2026-12-06, non commité)** : socle `ppg-translate`
    (`etat`/`parite`/`chapitre`/`difference`, `src/socle/traduction/`, doc `docs/traduction.md`,
    reports dans `socle/docs/notes/backlog-traduction.md`) ; repères : `[traduction]` de
    `socle.toml`, `docs/traduction-consignes-ar.md`. Tests traduction 145 OK. À blanc sur
    `cotisations_sociales/_bilan` : 4 changements alignés, 4 140 car., 1 appel.
  - [x] Pilote M `cotisations_sociales/_bilan` (2026-12-06) : 1 appel (5 463 jetons), code restitué,
    parité 0, relu (6 retouches : الحسابات الوطنية, المؤجرين, المساهمات, accord, « من مشمولات »),
    volume rendu, recette OK ; registre `docs/notes/traduction-registre.csv` créé.
  - [x] **Encadrés « Dans les comptes » en arabe** (2026-12-06, non commité) :
    `reconstruire_comptes.py` engendre aussi `site/ar/encadres-comptes/` (43 postes, fonction
    `ecrire_encadres_ar`, libellés de `site/ar/libelles-comptes.csv`, KeyError si clé absente) ;
    test `TestEncadresArabes` (mêmes nombres que le FR, aucun mot latin) ; inclusion rétablie dans
    `ar/cotisations_sociales/_bilan`, volume rendu, recette OK, parité 0.
  - [ ] Phrases des encadrés arabes à relire (terminologue) : « تندرج هذه الآلية ضمن العملية »,
    « ويقدّر المؤلَّف هذه الآلية بـ… », « لا قطاع رئيسي », « استعمالات القطاعات ».
  - [x] Encadrés `passage-*` (18, `scripts/expliquer_residus.py` → `site/fr/encadres-comptes/`) :
    traduits à la main (2026-12-14, non commité) dans `site/ar/encadres-comptes/`, phrases reprises
    des gabarits `_GAB` de `site/ar/compte-apu.qmd` et libellés de `libelles-comptes.csv` ; include
    rétabli dans `ar/fiscalite/_impot_societes` (§ sec-is-passage, renvoi vers le FR retiré).
  - [ ] Engendrer ces 18 fragments AR dans `expliquer_residus.py` (comme `ecrire_encadres_ar`) : la
    traduction manuelle est à refaire à chaque changement de la source.
  - [ ] « cotisations imputées (D.122) » : اشتراكات محتسبة dans les fragments `passage-remuneration_salaries*`
    (consigne اشتراك), mais مساهمات محتسبة dans le gabarit de `compte-apu.qmd` : aligner l'un sur l'autre.
  - [ ] `prestations_sociales/tables/circulaire_42_annexe_2.md` traduit à la main (2026-12-14) depuis le
    FR engendré (script absent du dépôt) ; à confronter à l'édition arabe de la circulaire (JORT n° 89 du
    5 novembre 1996, p. 2540 s.) : tuteur officieux rendu الكافل / عقد الكفالة (le chapitre écrit
    « ولي أو وليّة ») ; « agent public » = عون عمومي pour les deux parents ; « pension de réversion » =
    جراية القرين الباقي على قيد الحياة ; les titres renvoient encore à l'édition française (JORT n° 94).
  - [x] `cotisations_sociales/_accidents_travail` (R, 2026-12-08, non commité) : 2 appels (le 1er
    rejeté : jetons de code intervertis, ≈ 32 000 jetons chacun), consignes calibrées du socle ;
    parité 0, 0 lien perdu, 0 ancre FR manquante, code identique au FR hors chaînes ; titre
    d'encadré cassé par des guillemets droits dans `title=` corrigé à la main ; notices
    `decret2002-583`, `decret2008-3707`, `decret2018-747` (recopiées du FR) ajoutées à
    `site/ar/references.json` et à `AJOUTS_APRES_PRECIS` ; relu par le terminologue ; volume rendu.
    `@sec-cot-at-travailleuses-agricoles` résolu.
  - [ ] Renvoi `@tbl-cot-avantages-exclus` (dans `ar/_accidents_travail`) non résolu tant que
    `ar/_assiette` n'est pas retraduit. Aussi en M : `_maladie`, `_pensions` (sections
    « comptes » / « passage »), `_assiette`, `_regimes`.
  - [ ] Recette du site en ÉCHEC sur « tiers non autorisés » (cdnjs, unpkg/itables) pour des pages AR
    que ce chantier ne touche pas (fiscalite, prestations, retraites) : déjà présent dans les rendus
    commités (itables dans `_bilan` et `_comptes_longue_periode`). À traiter : liste blanche ou
    itables en local (2026-12-08).
  - [ ] Socle : `ppg-translate` corrige les guillemets droits dans les chaînes des cellules, pas dans
    les attributs Quarto (`title="… "x" …"`) : à ajouter à la restitution (versé au
    `backlog-traduction.md` du socle le 2026-12-08).
  - [x] Pilote R `caisses/_comptes_longue_periode` (non commité) : 1 appel (26 298 jetons, sortie
    12 433), 43 358 car. FR → 38 571 car. AR. Il y avait 2 divergences de parité (liens `#g-cnss`,
    `#g-cnam` perdus), corrigées à la main ; parité 0 ; ancres FR toutes présentes ; code des
    8 cellules identique au FR, chaînes et commentaires mis à part ; volume rendu, recette OK.
    Relecture du terminologue : environ 50 retouches (القومية → الوطنية, التقني → الفني, الموازنة pour
    « bilan », fautes de frappe, 2 contresens).
  - [ ] Calibrer les consignes de `ppg-translate` d'après ce pilote :
    - le modèle développe un sigle lié au glossaire et perd le lien (`la [CNSS](#g-cnss)` donne
      « للـ صندوق … ») ;
    - il emploie الحسابات القومية au lieu de الوطنية, et التقني au lieu de الفني ;
    - il recopie des termes français entre parenthèses, par exemple « (lois de règlement) ».
    Versé au socle et corrigé le 2026-12-08 (non commité au socle) : règles du lien de glossaire
    et des parenthèses dans `consignes.md`, formes proscrites `a_eviter` (YAML, CSV `ar_a_eviter`,
    colonne « jamais », avertissement), diagnostics parenthèse latine et lien `#g-` perdu.
    Le `.venv` du dépôt a un socle antérieur : lancer avec `--with-editable ../../socle-socio-fiscal`.
  - [x] Glossaire (2026-12-08) : `charges-techniques` et `resultat-technique` reçoivent des synonymes FR nus
    et `a_eviter` (الأعباء/النتيجة التقنية) ; créés `produits-techniques` (المداخيل الفنية),
    `solde-technique` (الرصيد الفني), `comptes-nationaux` (الحسابات الوطنية, `a_eviter`
    الحسابات القومية ; synonymes FR « comptes de la nation », « comptabilité nationale ») et `bilan`
    (الموازنة ; terme FR « Bilan comptable », pas « Bilan » nu, qui imposerait الموازنة au sens
    d'« état des lieux » ; la règle contextuelle est dans les consignes) : tous **provisoires**, définitions arabes vides. `bilan` = الموازنة est attesté
    (loi n° 96-112 du 30/12/1996, art. 18 ; JORT n° 29 du 10/04/2018, microfinance) mais **sans clé
    de source** au dépôt : le bibliographe doit verser la loi 96-112 avant de renseigner
    `source_definition`/`source_traduction`. Les formes en ـفني restent non attestées.
  - [x] Règles الوطنية/القومية, الفني/التقني, الموازنة et الاستعمالات ajoutées à
    `docs/traduction-consignes-ar.md` (2026-12-08).
  - [x] **« Emplois » CNSS** (fait 2026-12-08, non commité) : domaine `cote` (ressources, emplois)
    ajouté à `terminologie_filtre` de `socle.toml` ; الاستخدامات → الاستعمالات dans
    `site/ar/caisses/_comptes_longue_periode.qmd` (28 formes, code des cellules compris), parité 0,
    rendu refait, plus aucune occurrence dans le HTML. Reste : confirmation du relecteur arabophone.
    Rappel du choix = **الاستعمالات** (INS, annuaire 2019-2023 p. 277, 287, table des
    comptes ; usage tunisien), contre الاستخدامات (SCN 2008 arabe p. 93, déjà variante de la table).
    Cause de la dérive : `terminologie_filtre` de `socle.toml` n'injecte pas le domaine `colonne`,
    où se trouve la ligne `emplois`. À faire : soit ajouter `colonne` au filtre (ou une ligne
    domaine `agregat`), soit retraduire ; et remplacer الاستخدامات par الاستعمالات dans
    `site/ar/caisses/_comptes_longue_periode.qmd` (16 occurrences, légendes de figures et code
    des cellules compris) — non fait ici. À confirmer par le relecteur arabophone.
  - [x] Encadrés arabes engendrés relus (2026-12-08) : « تندرج هذه الآلية ضمن العملية », « ويقدّر
    المؤلَّف هذه الآلية بـ », « لا قطاع رئيسي », « استعمالات القطاعات » corrects et cohérents avec le
    FR et la table ; aucune modification du script.
  - [ ] `_comptes_longue_periode` : passe de style à faire sur les notes de lecture longues, puis
    relecture humaine.
  - [x] Retirer `scripts/etat_traduction_ar.py` (doublon de `ppg-translate status`) : fait le 29/12 (accord de core).
  - [ ] Contrôle terminologique naïf (sans flexions, 698 écarts sur 41 chapitres) : à affiner.
  - [ ] CI de traduction ou local seulement : à décider.
  - [ ] En suspens : budget ; sort des 59 pages-relais ; relecteur des chapitres retraduits.
  - [ ] Clé `GEMINI_API_KEY` à définir localement (absente au 2026-12-06). Le précis ne l'a
    jamais eue en local : secret GitHub `benjello/precis-socio-fiscal-tunisie` (2026-04-19),
    illisible ; à recopier depuis Google AI Studio (aistudio.google.com/apikey) dans `.env`
    (ignoré par git) ou l'environnement.
    → 2026-12-06 : clé posée dans `.env` ; premier appel refusé « 402 RESOURCE_EXHAUSTED,
    prepayment credits are depleted » (projet AI Studio en prépaiement épuisé) : recharger ou
    changer de projet. Lancer avec `--with google-genai` (l'extra `traduction` n'est pas dans le venv).
  - [ ] Suites laissées par la session socle (walky `wt_jqpwlz7w3fdb`, 2026-12-06, socle `69a7fee`) :
    `structure-ar.yml` « Annexes » → « ملاحق », « Les comptes nationaux » → « الحسابات الوطنية »
    (laisser vides « Lire le recueil » et `titre_pages`) ; annoter les notes citant
    `engendrer_plans.py` (portage-precis.md, backlog-edition-ar.md, lot-d-titres-parties-ar.md) ;
    `comment-lire.qmd` → inclusion du gabarit (`ppg-structure --page comment-lire`,
    `_socle_rangement.md` au `.gitignore`), au choix ; `postes-comptables.csv` →
    `plan.Rattachement` puis `vues.py` / `sommaire_comptes.py` sur `vue_par_operation_md` ;
    `structure-fr.yml` : résumé du volume agriculture dit « partie IV », rangé en partie II.
  - [x] `etat_traduction_ar.py` : couvert par `ppg-translate status` ; candidat au socle avec l'outillage (commande de paire de langues).
- **Scrub OpenFisca** : `scripts/bascule_ar.py` rejoue le scrub de la bascule FR (commentaires
  TODO en français recopiés tels quels dans les .qmd AR) : `openfisca-tunisia#NNN`→`réf. interne`,
  `openfisca-tunisia X.Y`→`paramétrage interne`, URLs d'issues idem ; `legendes.html` prise dans
  la version FR déjà nettoyée. Seul `import openfisca_tables as ot` reste (cellule non échouée,
  0 au publié). Vérifié : 0 « openfisca » dans site/_site/ar.
- **fiscalite — données neutres** : precis/ar/fiscalite symlinke figures/tarifs vers le FR et ne
  contient pas les dossiers de séries tva/, timbre/, douane/, incitations/. `bascule_ar.py` hérite
  ces sous-dossiers de données du précis FR (langue-neutres). À surveiller si d'autres volumes
  acquièrent ce besoin.
- **Avertissements Quarto bénins** : « Unable to parse table from raw html block » (itables) et,
  pour cotisations_sociales, « problem with a fenced div » — présents côté précis, sans effet sur
  la sortie (output créé). À confirmer identiques au FR.

- [x] **Socle commité et poussé** (2026-12-06) : `SiteMeta.language` et `titre_parties` (socle
  9702b56), verrou des repères mis à jour, commit 337b969 (non poussé). Après `uv sync`, penser à
  `--all-extras` (sinon pandas manque et 2 tests échouent).

## Hors périmètre (confié à l'humain)
- Workflow de déploiement combiné fr+ar (support socle multi-langue en cours).
- [x] Push des repères : origin/main = 078c111 (constaté le 2026-12-06 à 16 h 30).
- Branche locale `sauvegarde-commits-melanges` : à supprimer après accord.

- 2026-12-08 — Décision « cotisation » : **مساهمة/المساهمات** (non اشتراك) pour le volume, tranchée par cohérence avec _bilan, _assiette, _regimes… (≈ 140 occurrences) ; usage mixte au JORT (« مساهمة الأعراف في النظام القانوني », mais اشتراكات aussi). `_accidents_travail` harmonisé et relu (≈ 60 retouches, dont 6 dates fausses du modèle). **Glossaire NON harmonisé** : la retouche du terminologue (اشتراك المضمون, الاشتراك الإضافي, قاعدة الاشتراك → مساهمة…, `a_eviter`, 25 blocs) a été annulée car elle réécrivait des citations de décrets («اشتراكات المضمونين», art. 42) sans lecture des textes arabes ; copie dans /tmp/glossaire-avant-revert.yml (temporaire).
  - [ ] **Pièces lues (juriste, 2026-12-08, OCR Tesseract `ara` des PDF JORT du corpus local)** :
    le JORT arabe dit **اشتراك/الاشتراكات** pour « cotisation », côté salarié comme côté employeur.
    95-1166 art. 10 « إشتراكات المضمونين » (JORT n° 55 du 11/07/1995, p. 1479) ; 89-107 art. 9
    « اشتراكات المضمونين » (JORT n° 4 du 17/01/1989, p. 98) ; 2002-104 art. 4 « اشتراكات المضمونين
    الاجتماعيين » (JORT n° 106 du 31/12/2002, p. 3839) ; 60-30 art. 41-43 « معلوم الاشتراك » (JORT
    n° 57, déc. 1960, page et jour illisibles) ; 95-538 « نسب اشتراكات أصحاب العمل » (JORT n° 30 du
    14/04/1995, p. PDF 7, **contre-vérifié**). مساهمة n'apparaît qu'en variante pour le décompte des
    trimestres (« المساهمات الفعلية », 95-1166 art. 17/23, 2002-104) et dans « مساهمة الأعراف ».
    L'hypothèse « اشتراك = salarié, مساهمة = employeur » est **infirmée**. Le choix مساهمة du
    2026-12-08 va donc **contre le JORT**. **Décision humaine** : (a) revenir à اشتراك dans tout le
    volume (_bilan, _assiette, _regimes, _accidents_travail… ≈ 140 occurrences ; on peut repartir
    de /tmp/glossaire-avant-revert.yml pour le glossaire), citations verbatim, مساهمة gardé en variante
    pour « المساهمات الفعلية » ; ou (b) garder مساهمة dans le volume avec une note.
    Pages : 95-1166 (base 1486-89, édition AR 1479-80) et 2002-104 (base 3187-90, édition AR
    3839-41) — **pas une erreur** : la base suit l'édition française (voir le bloc tunisia-data).
    « الصيد بالجرّ » et « الزراعة البستانية المكشوفة » ne sont pas
    attestés dans 95-538 (on y lit « الزراعات السقوية في الحقول »).
  - [x] **Décision (a) appliquée (2026-12-08, non commité)** au volume `cotisations_sociales`
    (chapitres, tables `.md`/`.liens.yml`) et à `glossaire.yml` (28 entrées, anciennes formes en
    `a_eviter`), par 4 terminologues, occurrence par occurrence contre le FR ; parité du volume :
    0 divergence nouvelle (`--compare-to` HEAD). **Règle retenue, sur pièces** : FR « cotisation »
    → اشتراك (CNSS : 60-30, 89-107, 95-538, 95-1166, 2002-104) ; FR « contribution » du secteur
    public → **مساهمة**, mot de la loi 85-12 (JORT n° 20 du 12/03/1985, p. 365-366 : art. 8
    « مساهمة يتحملها العون والمشغل », art. 9, 13, titre III « المساهمات ») ; contribution de l'État,
    CSS, participations → مساهمة ; les citations suivent le mot du texte cité (le décret 74-499,
    art. 5 b, dit « جملة مساهمات الأعراف والعملة », JORT n° 30 du 30/04/1974, p. 1009 : repris
    tel quel dans `_pensions`). **Constat** : les « citations » arabes des chapitres sont des
    traductions du FR, pas le texte du JORT (95-538 art. 3 rétabli dans `_accidents_travail` l. 74) ;
    les autres sont à confronter au JORT au fil de l'eau. Titres du volume et de la partie IV
    corrigés dans `structure-ar.yml` (accueil et plans régénérés). Instantanés de tables : la
    retouche d'en-tête est admise par `RETOUCHES_AR` de `tests/test_identite_precis.py` ; les copies
    identiques de `prestations_sociales` (cnrps_maladie, perte_emploi, prevoyance_pensionnes) et de
    `remunerations_publiques` (cnrps_retraite) ont reçu la même retouche, **volumes non re-rendus**.
  - [ ] Restes du chantier « cotisation » : (1) [fait 2026-12-08, voir plus bas] les `_glossaire.qmd` et infobulles des volumes AR
    sont des copies de l'ancien `build_glossary.py` du précis (sous-ensemble par volume), non
    régénérées par `ppg-structure` (pas de clé `glossaire:` dans `structure-ar.yml`) : le
    glossaire publié garde l'ancien terme tant que la régénération par volume n'est pas branchée ;
    (2) [fait] titres dans `structure-ar.yml` ; (3) « مساهمة
    الأعراف » des programmes d'emploi (glossaire : cides, contrat-emploi-formation,
    prise-en-charge-contribution-patronale) et « قاعدة المساهمة » (`_autres_branches` l. 83) à
    confronter au JORT ; (4) péréquation (loi 2001-123 art. 86, 97), contribution des retraités
    (décret 2007-1406) et art. 10 de la loi 85-12 : OCR à faire ; (5) `cnrps_employeur`
    (« Contribution ») vs `cnrps_maladie` (« Part » → اشتراك) : harmoniser le FR ? ; (6) [sans objet] pages
    de la base (85-12 359-365, 74-499 915-919) = édition FR ; 365-366 et 1009 = édition AR.
  - [x] **Glossaire par volume branché (2026-12-08, non commité)** : `glossaire: ../glossaire.yml`
    + `glossaire_annexe: par_volume` dans `structure-fr.yml` et `structure-ar.yml` ; le socle
    (`socle.glossaire.synchroniser_volume`, non commité) régénère `_glossaire.qmd` et infobulles de
    chaque volume à chaque `ppg-assemble`, même `--sans-rendu` : notions ancrées par le volume FR
    (`.qmd` + `tables/*.md`) et par le volume lui-même, bascule FR ⇄ AR (équivalent sans lien si
    l'autre édition du volume n'existe pas : cadre, consommation, echanges, investissement avaient
    des liens morts). `glossaire.yml` complété depuis le précis : 985 champs `source_definition` /
    `source_traduction` et 198 entrées manquantes (fiscalité surtout ; 866 entrées). Sortie
    identique à l'ancien `build_glossary.py` à l'en-tête près, hors notions modifiées dans les
    repères. **Attention** : le venv des repères prend le socle sur git ; tant que le socle n'est pas
    poussé et le verrou mis à jour, rendre avec `uv run --with-editable ../../socle-socio-fiscal
    ppg-assemble …` (sinon l'ancien socle ignore `glossaire_annexe` et écrit le glossaire complet
    dans chaque volume). Volumes AR rendus avec le nouveau socle : cotisations_sociales, retraites,
    caisses, prestations_sociales, remunerations_publiques, fiscalite (seul avertissement : le connu
    `@tbl-cot-avantages-exclus`). **Volumes FR non re-rendus** (glossaires FR régénérés).
  - [x] **« cotisation » → اشتراك étendu aux autres volumes (2026-12-08, non commité)**, par
    6 terminologues, occurrence par occurrence contre le FR : retraites (_secteur_public ≈ 47 lignes,
    _secteur_prive ≈ 70, index 9), caisses (22), prestations_sociales (20), remunerations_publiques
    (11), fiscalite/index (7). Parité globale : 0 nouvelle (`--compare-to HEAD`), tests 90 OK. Tables
    relues : leurs مساهمة rendent toutes « contribution » ou « non contributive » (rien à changer).
    Consigne ajoutée dans `docs/traduction-consignes-ar.md` (مساهمة proscrit pour « cotisation »).
  - [ ] Cas douteux laissés par les terminologues, à trancher : fiscalite/_impot_revenu l. 92-100
    « cotisation effective » (CPE, impôt) rendue المساهمة الفعلية ; remunerations_publiques/
    _regime_indiciaire l. 175, 219 « retenue pour pension » rendue اشتراك (اقتطاع ?) et l. 169
    « la contribution » (loi 85-12) ; caisses/_etat_caisses l. 29 (« sa contribution » à côté de
    « التي تدفع الاشتراكات ») et _histoire l. 50 (المساهمين = « tributaires », المنخرطين ?) ;
    prestations_sociales/_autres_risques l. 146 « frais d'adhésion de 0,5 % » (مساهمة) et titre de
    figure l. 152 ; retraites/index l. 221 « remboursement des contributions » ; retraites/
    _secteur_public l. 219, 755 « péréquation cotisée » ; liens « Cotisations sociales » restés en
    français dans ar/retraites/_secteur_public l. 221, 230, 264.
  - [x] **Citations confrontées au JORT arabe (juriste, 2026-12-08, lecture des pages en image)** et
    remplacées par le texte du JORT dans les chapitres AR (non commité) : _secteur_public (LF 2002 =
    loi 2001-123 art. 86, JORT n° 104 du 28/12/2001 p. 4962 ; loi 2007-43 art. 2, JORT n° 51 du
    26/06/2007 p. 2255 ; loi 85-12 art. 10, 11, 36, JORT n° 20 du 12/03/1985 p. 365-368 ; décret
    2007-2009 art. 2 et 8, JORT n° 65 du 14/08/2007 p. 2932-2934 ; décret 88-1442 art. 3, JORT n° 54
    de 1988 p. 1126 : **الاشتراكات** au secteur public), _secteur_prive (décret 82-1359 art. 19,
    JORT n° 66 de 1982 p. 2369 : « شارك » ; décret 96-1797 art. 1, JORT n° 82 du 11/10/1996 p. 2315 :
    الإشتراكات ; décret 2002-916 art. 22, JORT n° 35 du 30/04/2002 p. 1213 : فترات الاشتراك),
    caisses/_comptes_regimes (loi 60-30 art. 10, 22, 23, JORT n° 57 de 1960 p. 1939-1940 :
    اشتراكات, معلوم الاشتراك ; décret 76-3 art. 12-13, JORT n° 1 de 1976 p. 5 : اشتراكات ; loi 86-86
    art. 21, JORT n° 49 de 1986 p. 978 : المساهمات), fiscalite (loi 88-145 art. 35, JORT n° 87 de
    1988 p. 1774 : « المساهمة الراجعة لصندوق النهوض بالمسكن » ; code IRPP/IS art. 11 II, JORT n° 1
    de 1990 p. 4 : « الإسهامات المضافة »). Localisateur corrigé en FR et en AR :
    `[@loi2007-43, art. 2 (art. 37 nouveau)]`. Parité 0 nouvelle, tests 90 OK, rendus AR
    (retraites, caisses, fiscalite) et FR (retraites) refaits. Volumes FR tous re-rendus (glossaires) : seuls avertissements, préexistants, les renvois `@sec-rsna-anticipes`, `@sec-rtns-reforme-*` vers des titres `.unnumbered` de retraites/_secteur_prive. Comptes rendus : /tmp/ocr (temporaire).
  - [x] **Suites a, c, f traitées (juriste + application, 2026-12-08, 2e session, non commité)** ;
    (b) et (e) : voir le bloc « Tranché et appliqué ». (a) **Rien à corriger** : l'édition FR (JORT
    n° 66/1982, p. 2194 FR) dit bien « … auxquels l'assuré a cotisé au cours de l'ensemble de sa
    carrière » ; c'est l'AR qui dit « شارك » (note de divergence possible, non faite). (c) Loi 60-30 :
    aucune loi modificative repérée (61-9 … 2007-51) ne touche les art. 10, 22, 23 ; art. 22-23
    valables ; art. 10 « abrogé et remplacé par le décret 2000-1902 » selon un consolidé non officiel
    (humanforcetunisie.com) → citation étiquetée « (rédaction de 1960) » / « (في صيغته لسنة 1960) »
    dans caisses/_comptes_regimes FR et AR (le localisateur reste en forme source, règle de
    parité). Code IRPP/IS art. 11 II : FR 1990 = FR 2025 ; termes « الربح الصافي », « الإسهامات
    المضافة » gardés. (f) Décret 91-550 (JORT n° 29/1991, p. 936 FR, p. 652 AR) : le JO FR imprime
    bien « 91-111 » (TODO levé) ; l'édition AR vise la loi 89-115 art. 35 et pas la LF 1991 →
    paragraphe des visas réécrit en FR et en AR (_droits_consommation). Parité 0 nouvelle, tests
    90 OK, rendus AR (caisses, fiscalite, prestations_sociales, retraites, remunerations_publiques,
    compensation) et FR (caisses, fiscalite) sans avertissement.
  - [ ] Restes des suites : (1) **[fait 2026-12-08, 3e session, non commité]** l. 85 réécrite avec le
    texte du JORT AR (n° 1 du 02/01/1990, p. 4, fascicule Ja00190.pdf, OCR 400 dpi relu à l'image) :
    art. 11 I (« يضبط الربح الصافي … التفويت في عنصر ما من الأصول »), II et définition des
    « الأصول الصافية », cités en entier ; parité 0 nouvelle, rendu AR fiscalite propre.
    Ancien constat : la « citation » de l'art. 11 II
    était une traduction du FR (« الفرق بين … مطروحًا منها … ومضافًا إليها ») ; texte AR en vigueur
    (édition DGELF 2021, via jibaya.tn, source tierce) : « يتكون الربح الصافي من الفارق بين قيمة الأصول
    الصافية عند ختم وافتتاح الفترة … بعد طرح الإسهامات المضافة وزيادة ما سحبه المستغل أو الشركاء »
    (passages élidés) → recopier intégralement depuis le JORT AR n° 1/1990 p. 4 (ou la version
    DGELF), puis remplacer ; (2) fondement du remplacement de l'art. 10 de la loi 60-30 par le
    décret 2000-1902 à établir (texte AR de l'art. 10 après 2000 non relu) ; lois modificatives de
    60-30 postérieures à 2007 non recherchées ; 63-26 et 70-34 lues par OCR partiel ; (3) visas
    de 91-551 non confrontés au JORT AR ; date « 5 février 1991 » non confirmée à l'image en FR ;
    (4) pages AR de 60-30 (≈ 1939-1940) et de 98-91 non revérifiées.
  - Historique — Suites des citations : (a) le FR de _secteur_prive l. 1128 cite le décret 82-1359 art. 19
    entre guillemets (« moyenne pondérée des revenus forfaitaires… a cotisé ») alors que le JORT dit
    « معدل المداخيل التقديرية التي شارك على أساسها المضمون خلال كل فترة نشاطه » : citation FR à
    revoir sur le JORT français ; (b) la loi 85-12 dit « المرتب », les chapitres AR « الأجر » : à
    harmoniser dans le volume retraites (secteur public) ; (c) 60-30 lue dans sa version de 1960
    (modifications des art. 10, 22, 23 non vérifiées) ; code IRPP/IS lu en version 1990 (« الربح
    الصافي » ; version en vigueur à vérifier) ; (d) le secteur public mêle les mots au JORT
    (85-12, 86-86 : مساهمة ; 88-1442 : اشتراكات ; 2002-916 art. 22 اشتراك mais art. 24, 26
    المساهمات) : la règle « contribution du secteur public → مساهمة » tient pour la loi 85-12 ;
    (e) titres « تنظير الجرايات باشتراك » (_secteur_public l. 219) : le JORT (2001-123) dit
    المساهمات — revenir à « بمساهمة » ? ; (f) citation du décret 91-550 dans _droits_consommation non
    contrôlée.
  - [x] **tunisia-data** (`jort_cache.db`) : **fausse alerte (vérifié 2026-12-08)**. La colonne `pages`
    suit la pagination de l'**édition française** ; les pages « réelles » ci-dessous sont celles de
    l'**édition arabe** (paginations distinctes). Contrôle par OCR des PDF FR : loi 2001-123 en tête
    de la p. 4251 (Jo1042001.pdf, vue 3) ; loi 2007-43 p. 2198 (Jo0512007.pdf, vue 6). Rien à
    corriger dans la base. Piste éventuelle (PDFs-legislation-tunisie) : une colonne `pages_ar`.
    Règle : une citation de l'édition arabe donne la page AR, une citation FR la page de la base.
    Relevé (base FR → édition AR) :
    85-12 359-365 → 365-368 ; 2001-123 4251-4261 → 4961-4963 ; 2007-43 2198-2199 → 2254-2255 ;
    2007-2009 2764-2766 → 2932-2934 ; 88-1442 1140 → 1126 ; 82-1359 2192-2195 → 2367-2370 ;
    96-1797 2021 → 2315 ; 2002-916 1058-1061 → 1210-1214 ; 60-30 1602-1613 → ≈ 1937-1940 ;
    88-145 1793-1805 → 1774 (art. 35) ; s'ajoutent 95-1166, 2002-104, 74-499 (blocs plus haut).
    Corrects : 76-3, 86-86, code IRPP/IS 1990.
  - [x] **Tranché et appliqué (2026-12-08, 2e session, non commité)** : « contributif » → « قائم/قائمة
    على الاشتراكات », « non contributif » → « غير قائم على الاشتراكات » (terminologue : 27 lignes,
    glossaire.yml 4 entrées, glossaires régénérés dont compensation ; plus aucun مساهماتي dans site/ar).
    AFNC : aucun nom officiel au JORT AR (décret-loi 2022-8 art. 11 bis, JORT n° 13 du 02/02/2022
    p. 339 AR : « منحة عائلية » ; arrêté du 01/04/2022, JORT n° 38 p. 983 AR) → « المنحة العائلية غير
    القائمة على الاشتراكات » (retouche admise dans `RETOUCHES_AR`). Suites (b) et (e) faites dans
    retraites/_secteur_public (AR) : الأجر → المرتب (pension et assiette, 85-12 ; « مرتب التصفية »),
    « تنظير … بمساهمة » (l. 219, 753, 755, 1055). Parité 0 nouvelle, tests 90 OK.
  - [ ] Restes : (1) `_regime_marche_controle` l. 13 « النطاق المساهماتي » (périmètre actionnarial) →
    « نطاق ملكية رأس المال » : à valider par un arabophone ; (2) **[fait 2026-12-08, 3e session, non
    commité]** « أجر التصفية » → « مرتب التصفية » : le JORT AR de la loi 85-12 (n° 20 de 1985, OCR
    du fascicule Ja02085.pdf, p. 368) dit « المرتب الأخير » (art. 36) et « المرتب الذي تقع على أساسه
    تصفية الجراية » (art. 38) — ni أجر ni la forme courte, qui reste une abréviation fidèle ;
    remplacé dans glossaire.yml (3 définitions) et remunerations_publiques/index l. 23 ; glossaire
    AR des retraites régénéré ; plus aucun « أجر التصفية » dans site/ar. Parité 0 nouvelle, tests
    90 OK, rendus AR retraites et remunerations_publiques sans avertissement ; (3) _secteur_public l. 326 (paraphrase du
    décret 85-980, الأجر laissé) à confronter au JORT ; (4) pas d'`a_eviter` pour المساهماتية.
  - Historique de la décision (juriste 2026-12-08 : **aucun
    adjectif attesté au JORT** ; loi organique 2019-10 muette ; tournure d'usage « قائمة على
    الاشتراكات / غير قائمة على الاشتراكات », source non officielle, à préférer à un néologisme)
    (المساهماتية : prestations_sociales
    surtout, retraites/_secteur_public l. 206, 753, 1055, caisses/index l. 24,
    remunerations_publiques/_regime_marche_controle l. 13). Les volumes agriculture, compensation,
    finances_locales, marche_travail n'ont de مساهم* que dans des tables (« contribution »).
  - [x] `cotisations_sociales/_assiette` en mode M : **fait (2026-12-08, 4e session, non commité)**.
    La clé est dans `.env` (`set -a; . ./.env`) ; il faut `uv run --with google-genai`. 3 blocs,
    7 514 jetons. Relu et corrigé à la main : citation de l'art. 42 (nouveau) recopiée du JORT AR de
    la loi 95-101 (n° 96 du 01/12/1995, p. ≈ 2333 AR, Ja09695.pdf vue 3, lu à l'image : « تضبط
    الإشتراكات … على قاعدة مجموع عناصر الأجور والرواتب والمنح … » ; « وتعفى كليا أو جزئيا … بمقتضى
    أمر ») ; fautes du modèle (« أراوين », « التكوين الرسكي », « كرّاس », « غرامات القاضي ») ;
    dates des cellules en arabe ; « يناير » → « جانفي ». Parité 0 nouvelle, tests 90 OK, rendu AR
    cotisations_sociales propre. Reste : FR « dommages-intérêts judiciaires » rendu par
    « التعويضات المحكوم بها قضائيًا » sans lecture de l'édition AR des décrets 96-341, 99-1011,
    2003-1098, 2008-173 (TODO du chapitre).
  - [ ] Trancher « cotisation » au glossaire sur pièces : lire l'édition arabe des décrets n° 95-1166 (art. 10), 89-107 (art. 9), loi n° 2002-104 (art. 4), loi n° 60-30 (art. 42), décret n° 95-538 ; si le JORT dit اشتراك, garder les citations telles quelles et décider du terme courant. Reste aussi اشتراك dans des `tables/*.md` d'autres chapitres. À confirmer : « الصيد بالجرّ » (chalut), « الزراعة البستانية المكشوفة ».
  - [ ] (2026-12-08, 3e session) Lien `partage.tunisie.tricoteuses.fr/…/1985/ar/Ja02085.pdf` renvoyé par
    le MCP jort-tunisie : téléchargement vide (0 octet) ; le PDF local de PDFs-legislation-tunisie a
    servi. À signaler au dépôt qui sert le partage.
  - [x] **(2026-12-08, 4e session, non commité) Décret 85-980 confronté au JORT AR** (n° 59 du
    16-20/08/1985, pp. 1039-1041 AR — FR 1030-1033 ; fascicule local Ja05985.pdf, vues 9-11, OCR
    400 dpi relu à l'image). retraites/_secteur_public (AR) : l. 312 citations de l'art. 10 et
    « ابتداء من اول اكتوبر 1985 » recopiées ; l. 324 « مساهمات المشغل » « ابتداء من اول اكتوبر
    1988 » ; l. 326 réécrite sur le texte (art. 3, 4 et 8 cités ; art. 5 « خطة وظيفية مماثلة »,
    « كاهية مدير », « معتمد أول / معتمد » ; art. 9 « المنحة التعويضية »). Constat : le décret dit
    « مساهمات العون والمشغل » (مساهمة pour les deux parts, « المشغل » et non « المؤجر »).
    À trancher par le rédacteur FR : art. 9 « indemnité différentielle » (FR) vs « المنحة التعويضية »
    (AR, = compensatrice) — vérifier l'édition FR du JORT.
  - [x] **(2026-12-08, 4e session, non commité) Visas de 91-551 confrontés** (JORT n° 29 du
    30/04/1991, pp. 652-653 AR, 936-937 FR ; Ja02991.pdf vues 4-5, Jo02991.pdf vue 5, lu à l'image) :
    l'édition AR vise « القانون عدد 111 لسنة 1990 … وخاصة على الفصل 38 منه » (bon numéro), la FR
    « loi n° 91-111 » (coquille) ; art. 2 « 5 février 1991 » confirmé en FR et en AR. Phrase ajoutée
    en FR et en AR (fiscalite/_droits_consommation). Reste : la table l. 281 (AR) donne la page FR
    936-937 — règle « citation AR → page AR » à appliquer si la table vise l'édition AR.
    Parité 0 nouvelle, tests 90 OK, rendus AR retraites, AR et FR fiscalite sans avertissement.
  - [x] **(2026-12-08, 4e session) Art. 10 de la loi 60-30 et décret 2000-1902** (juriste, lu à
    l'image) : **aucun « abrogé et remplacé »** — le consolidé humanforcetunisie.com est sans
    fondement. Décret 2000-1902 du 24/08/2000 (JORT n° 71 du 05/09/2000, pp. 2074-2077 FR,
    2266-2269 AR) : pas d'habilitation expresse ; art. 3 reprend l'art. 10, 4° ; art. 15 l'approbation
    (art. 27 de la loi) ; art. 19 n'abroge que les dispositions réglementaires contraires. Aucune loi
    modificative (16 relevées, dernière 2007-51) ne touche l'art. 10 → libellé « (rédaction de 1960) »
    et « reprend » du chapitre caisses/_comptes_regimes justes (rien à changer en FR). AR : point du
    JORT rétabli dans la citation (« حسب النظام. وكذلك ») ; « المادة » → « الفصل » (l. 40, 51).
    Lacunes : puce de la ventilation à l'art. 3 AR du décret (p. 2267) illisible à l'OCR ; date AR
    du décret (« 4 » ou « 24 أوت ») ; lois 61-9 à 88-38 vues par OCR partiel seulement.

- Période coloniale (A, suite, 11/12) : quatre paragraphes « poids sous le Protectorat » à porter dans `site/ar/`
  (douane `#sec-dd-antecedents`, impôt sur le revenu « L'héritage beylical et colonial », TVA « Avant 1955 : la taxe
  sur les transactions », droits de consommation « Sous le Protectorat : les monopoles ») ; valeurs lues par
  `site/fr/fiscalite/figures/protectorat_poids.py` ; relecture terminologue (mejba, El-Istitan, taxe sur les transactions).
- Période coloniale (point 5, commit `4c8e659`) : sous-section `#sec-irpp-foncier-protectorat` de
  `site/fr/fiscalite/_impot_revenu.qmd` (« La fiscalité agricole et foncière, du Protectorat à l'indépendance »,
  valeurs lues par `foncier()` de `protectorat_poids.py`) et phrase de renvoi dans
  `site/fr/finances_locales/_impots_immeubles.qmd` (§ origines) à porter dans `site/ar/` ; termes validés par relecture
  humaine : achour (العشر), canoun (القانون). Termes attestés dans les textes arabes (lus à l'image) :
  canoun des mradjas « قانون المراجع », mradjas du Cap-Bon et de Sfax « مراجع الوطن القبلي », « مراجع صفاقس », achour
  « أداء العشر », khodor de Djerba « أداء الخضر بجربة », canoun des oliviers et des dattiers « أداء القانون على الزياتين
  والنخيل » (décret du 28 décembre 1926, al-Raïd 1926 n° 105, p. 2) ; « قانون الزيتون », « قانون النخيل »,
  « قانون الأشجار المثمرة », « الأداء على مزارع الخضر », « الأداء على الحبوب والبقول », « الأداء على الكروم »,
  « الأداء على الحيوان » (loi n° 58-45, JORT arabe 1958 n° 25) ; impôt agricole « الأداء الفلاحي » (loi n° 62-71,
  art. 1, JORT arabe 1962 n° 64). Sans entrée au glossaire (`glossaire.yml`, autre chantier).

## Reversé du backlog du socle (D20, 20/12/2026 ; source : socle-socio-fiscal/docs/notes/a-reverser-aux-guides-2026-12-20.md)

#### 3. Purger les copies périmées d'habillage et de CSL (socle L. 1312 + L. 1324, fusionnées) — cible `docs/notes/backlog-edition-ar.md` (qui cite déjà `legendes.html`) ou un backlog transverse du guide


- [ ] À reverser. Mesure A4 (20/12, `git ls-files`) : 36 `legendes.html`, 25 `insecables.lua`, 11 `rtl.scss`,
  37 `.csl` suivis (sans `disambiguate-add-year-suffix`). Recoupe le lot A1 (`ppg-doctor` : contrôle des copies
  périmées et `--fix`) et D17 (`rtl.scss` du socle).

Textes complets (socle, inchangés) :

> - [ ] Tunisie : purger les copies périmées (36 `legendes.html`, 25 `insecables.lua`, 11 `rtl.scss`)
>       — dépend de `structure.py` (autre session en cours) ; déjà à l'audit 2026-12-06 § 2.

> ## Relevé du 2026-12-14 (Jordanie, suffixes d'année CSL)
>
> - [ ] Recopier les CSL du socle (`precis.csl`, `precis-en.csl`, `precis-ar.csl`, depuis 9ed099e :
>       `disambiguate-add-year-suffix="true"`) dans les copies `site/<lang>/<vol>/precis*.csl` des autres
>       dépôts-pays (Jordanie faite : 086adbb), ou les supprimer si le pays rend via `csl_pour_langue`.

## Relecture de sens de l'arabe (SOC-07b, SOC-07c, 28/12)

Les PR #138 (dates) et #139 (fond) sont faites. Leurs rapports : `docs/notes/soc07b-dates-ar-rapport.txt` et
`docs/notes/soc07c-ar-fond-rapport.txt`. `ppg-translate parite --meaning` en donne l'état : meaning-date 0,
meaning-date-graphie 0, meaning-date-presence 22 lignes, toutes des faux positifs triés.

- [ ] meaning-nombre (285 lignes) : tri complet. L'échantillon de 20 en a donné 3 vraies erreurs, soit ≈ 40 lignes
  estimées.
- [ ] meaning-montant (122 lignes) et meaning-numero-texte (95 lignes) : non ouverts.
- [ ] Notes « [كذا …] » et « [هكذا بالنص …] » laissées par le traducteur : les relever toutes. Une seule est
  légitime, « 3 ملغ [كذا] », qui recopie le « [sic] » du français.
- [ ] Faux positifs du détecteur, à remonter à core :
  - jours coordonnés ;
  - intervalles ;
  - mois sans jour ;
  - extraits tronqués à 300 caractères ;
  - nombres écrits en lettres ;
  - sous-catégories « A2 / أ 2 ».
- [ ] Doubles noms de mois orientaux ramenés au nom tunisien du JORT : choix de cohérence, réversible, signalé
  à roadmap.

## Glossaire : statuts contre issues (signalé par roadmap, 29/12)
- [ ] 3 termes « valide » dans `glossaire.yml` alors que les issues tunisia #7-#10 restent ouvertes ; deux formes
  divergent (n° 19 et 25 de `~/rendus-brouillons/relecture-ar/tunisie.md`). À aligner au prochain passage du
  terminologue (non prioritaire).

## Passe de style sobre du noyau français (GUI-69, étape 7)
- [ ] Le français de 12 chapitres du noyau a reçu une passe de style (ponctuation des incises, « l'essentiel »
  remplacé, sans changement de sens, de chiffre ni de citation) : fiscalite/_impot_revenu, _tva, _tva_tableaux ;
  retraites/_secteur_prive, _secteur_public ; compensation/_produits_base, _electricite_gaz, _carburants,
  _incidence ; cotisations_sociales/_taux_global ; prestations_sociales/_non_contributives,
  _prestations_familiales, _autres_risques. L'arabe n'est pas touché ; pas de retraduction nécessaire (forme
  seulement), à reprendre seulement si la traduction suit la ponctuation du français.
