# Backlog — édition arabe (RTL) multi-book

État : montage AR en miroir du FR terminé (11 volumes rendus, assemblés dans site/_site/ar).
Git laissé prêt, non committé.

## Reports / lacunes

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
- **Résumés d'accueil manquants (5 volumes)** : marche_travail, finances_locales, sante,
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
      `structure-ar.yml` de l'arbre exige ce socle : `socle-assembler` échoue avec le verrou actuel.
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
  - [x] **Outillage branché (2026-12-06, non commité)** : socle `socle-traduire`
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
  - [ ] Encadrés `passage-*` (18, `scripts/expliquer_residus.py` → `site/fr/encadres-comptes/`) :
    pas d'édition arabe ; à engendrer quand un chapitre AR les inclura (sections « passage »).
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
  - [ ] Socle : `socle-traduire` corrige les guillemets droits dans les chaînes des cellules, pas dans
    les attributs Quarto (`title="… "x" …"`) : à ajouter à la restitution (versé au
    `backlog-traduction.md` du socle le 2026-12-08).
  - [x] Pilote R `caisses/_comptes_longue_periode` (non commité) : 1 appel (26 298 jetons, sortie
    12 433), 43 358 car. FR → 38 571 car. AR. Il y avait 2 divergences de parité (liens `#g-cnss`,
    `#g-cnam` perdus), corrigées à la main ; parité 0 ; ancres FR toutes présentes ; code des
    8 cellules identique au FR, chaînes et commentaires mis à part ; volume rendu, recette OK.
    Relecture du terminologue : environ 50 retouches (القومية → الوطنية, التقني → الفني, الموازنة pour
    « bilan », fautes de frappe, 2 contresens).
  - [ ] Calibrer les consignes de `socle-traduire` d'après ce pilote :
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
  - [ ] Retirer `scripts/etat_traduction_ar.py` (doublon de `socle-traduire etat`) après accord.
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
    `comment-lire.qmd` → inclusion du gabarit (`socle-structurer --page comment-lire`,
    `_socle_rangement.md` au `.gitignore`), au choix ; `postes-comptables.csv` →
    `plan.Rattachement` puis `vues.py` / `sommaire_comptes.py` sur `vue_par_operation_md` ;
    `structure-fr.yml` : résumé du volume agriculture dit « partie IV », rangé en partie II.
  - [ ] `etat_traduction_ar.py` : candidat au socle avec l'outillage (commande de paire de langues).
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
  - [ ] Trancher « cotisation » au glossaire sur pièces : lire l'édition arabe des décrets n° 95-1166 (art. 10), 89-107 (art. 9), loi n° 2002-104 (art. 4), loi n° 60-30 (art. 42), décret n° 95-538 ; si le JORT dit اشتراك, garder les citations telles quelles et décider du terme courant. Reste aussi اشتراك dans des `tables/*.md` d'autres chapitres. À confirmer : « الصيد بالجرّ » (chalut), « الزراعة البستانية المكشوفة ».

- Période coloniale (A, suite, 11/12) : quatre paragraphes « poids sous le Protectorat » à porter dans `site/ar/`
  (douane `#sec-dd-antecedents`, impôt sur le revenu « L'héritage beylical et colonial », TVA « Avant 1955 : la taxe
  sur les transactions », droits de consommation « Sous le Protectorat : les monopoles ») ; valeurs lues par
  `site/fr/fiscalite/figures/protectorat_poids.py` ; relecture terminologue (mejba, El-Istitan, taxe sur les transactions).
