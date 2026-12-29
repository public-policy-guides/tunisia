# Backlog — édition arabe (`site-ar/`)

État : édition arabe RTL créée dans `site-ar/`, en miroir de `site/`, pour les 3 volumes FR
(fiscalité, retraites, caisses). Build OK par
`uv run --no-sync ppg-render --root . --site site-ar --lang ar --strict` :
références OK (996 admissibles), 0 citation `[?]`, 0 mention interdite, 26 pages publiées,
glossaire + infobulles régénérés en arabe, `precis-ar.csl` sélectionnée. Les 60 tables
`site-ar/tables/*.md` sont byte-identiques à `precis/ar/{fiscalite,retraites}/tables/` (60/60).

Contenu recopié verbatim du précis (`precis/ar/<vol>/`) : chapitres `_*.qmd` + `index.qmd`
(renommés `index.qmd`, `_retraites_index.qmd`, `_caisses_index.qmd` comme en FR), tables, et
`_encadre_caisses.qmd` (inclus par `_retraites_index.qmd`).

## Chapitres arabes basculés, par volume

- **Fiscalité** : `index` + 12 chapitres. Traduits : `index`, `_impot_revenu`, `_impot_societes`,
  `_tva`, `_droits_consommation`. Pages-relais (stubs « non traduit ») : `_impot_fortune`,
  `_contributions_conjoncturelles`, `_patrimoine_immobilier`, `_timbre_enregistrement`,
  `_droits_douane`, `_taxes_fonds_speciaux`, `_regimes_incitation`, `_depenses_fiscales`,
  `_tva_tableaux`.
- **Retraites** : traduits `_retraites_index`, `_secteur_public`, `_secteur_prive` ; stub
  `_regard_banque_mondiale`.
- **Caisses** : tous traduits (`_caisses_index`, `_histoire`, `_statut_cadre`, `_comptes_regimes`,
  `_etat_caisses`, `_comptes_longue_periode`, `_chronologie`).

## Scrubbing des mentions interdites (comme en FR)

Les chapitres AR embarquent les mêmes fragments **français** (code `echo:false`, commentaires
HTML, notes éditoriales) que le précis FR. Le garde-fou socle refuse « openfisca ». Scrub mirroir
du FR (prose + commentaires HTML, jamais le contenu arabe) : `openfisca-tunisia` → `le paramétrage
interne` / `réf. interne` dans `_impot_revenu`, `_secteur_prive`, `_secteur_public`,
`_etat_caisses`. Les `import openfisca_tables` (code non publié) sont laissés tels quels, comme en FR.

## Reports / lacunes

1. **Socle non publié requis.** Le build AR exige le socle local (commit `7a78aad`,
   « rendu multilingue générique + CSL arabe »). Le `uv.lock` épingle le remote git à `6df043c`
   (sans la feature) : `uv run` seul retombe sur l'ancien socle (CSL `precis.csl`, pas de
   `--lang`). Contournement employé : `uv pip install -e ../../socle-socio-fiscal` puis
   `uv run --no-sync …`. **À faire par l'humain** : pousser le commit socle, puis `uv lock`.
2. **figtools `lang()` — détection de l'édition.** `figtools.lang()` déduit la langue du cwd via
   la convention précis `precis/<lang>/`. Pour la convention reperes (un dossier par langue,
   `site-ar/`), j'ai patché la **copie locale** `site-ar/figtools.py` (`-ar/` → `ar`). À remonter
   dans `socle` (figtools générique devrait recevoir la langue explicitement, p. ex. via
   `ppg-render --lang` / variable d'env, plutôt que par heuristique de chemin).
3. **Dépendances figures arabes.** Les figures AR exigent `arabic-reshaper` et `python-bidi`
   (reshaping + bidi) et la police `site-ar/fonts/NotoNaskhArabic-Regular.ttf`. Deps ajoutées à
   l'extra `site` de `pyproject.toml` ; police copiée depuis `precis/scripts/fonts/`. Un shim
   `socle.figtools` devrait embarquer/déclarer ces éléments (candidat socle).
4. **Onglet « Base législative » incomplet en AR.** `figtools` lit `tables/<série>.liens.<lang>.yml`
   pour cet onglet ; ces YAML portent des chemins de paramètres du modèle (mention interdite) et
   n'ont donc **pas** été copiés (comme en FR). L'onglet arabe est donc sans contenu / dégradé
   (build non cassé). Même limite qu'en FR ; à traiter avec la base législative issue de
   `socle.dispositif`.
5. **Liens morts des pages-relais.** Les 10 stubs renvoient à `../../fr/<vol>/<chap>.html`
   (convention précis). Dans reperes, l'édition FR est à `site/` (livre combiné, autres noms de
   fichiers) : ces liens ne résolvent pas. Recopiés verbatim (fidélité) ; à recâbler si l'on veut
   un renvoi FR fonctionnel.
6. **figtools/openfisca_tables/tarifs/figures réutilisés depuis `site/`** (langue-agnostiques,
   scripts `.py` byte-identiques AR/FR dans le précis). Mêmes reports que le backlog fiscalité FR
   (shim socle à écrire pour `figure_tabs`, famille escalier, `write_figdata`, etc.).
7. **Glossaire.** `glossaire.yml` racine : champs `ar` ajoutés aux 90 entrées (insertion textuelle,
   FR préservé verbatim — 663 insertions, 0 suppression), tirés de `precis/glossaire.yml`. Le socle
   régénère `site-ar/_glossaire.qmd` + infobulles en arabe (`--lang ar`), repli FR si `ar` absent.

## Libellés arabes des paramètres (openfisca-tunisia #557) — relecture du 21/12/2026

Relecture de cohérence avec le glossaire, par 9 sous-agents (8 lots de libellés + les unités ; fichiers de travail
`~/projets/relecture-libelles-ar/lot_*_{corrige.csv,rapport.md}`, hors dépôt). Appliqué dans #557 (42d9877e) :
2 corrections (« industrie du cuir » صناعة الجلود ; « salaire de référence » RSAA sans المتوسط), 4 libellés validés
(arabe identique à un terme `valide` du glossaire), unité quintal دينار للقنطار. Règle retenue : un libellé composé
reste `provisoire` tant qu'il n'est pas attesté en entier ou relu par un arabophone (les promotions « contient un terme
du glossaire » proposées par 4 lots ont été écartées). Reste 1 378 `provisoire`.

À trancher (glossaire, puis revalidation mécanique des lignes qui citent l'entrée) :
- Entrées `provisoire` qui bloquent beaucoup de lignes : `maladie-professionnelle` (source proposée : titre de la loi
  94-28 ; ~140 lignes `prelevements_sociaux.atmp*`), `tva`/`taux-reduit-tva`/`tableau-b-tva`, `plus-value-immobiliere`
  (incohérence : ligne CSV `valide`, entrée `provisoire`), `frais-professionnels`, `convention-collective-cadre`.
- Entrées à créer : `cotisation` (الاشتراك), `pension` (جراية), `prelevements-sociaux` (الاقتطاعات الاجتماعية), `ugtt`,
  `raci` (نظام الضمان الاجتماعي للفنانين والمبدعين والمثقفين), `stage` d'affiliation, `trimestre` (ثلاثي), `qintar`
  (قنطار), `kilowatt-heure` ; vérifier le doublon `rtfr` / `regime-bas-revenus`.
- `amg2` : نظام ou بطاقة العلاج بالتعريفة المنخفضة ? `score-eligibilite` : terme pour « décile de score » (عشير التنقيط).

Doutes pour un arabophone : `retraite.differentiel_petites_pensions.seuil` rendu par سقف (plafond) alors que le décret-loi
2020-30 fixe un seuil-cible ; « concessionnaires automobiles avec chauffeur » (وكلاء بيع السيارات) dans
`atmp_avant_transfert.location_de_voiture…` ; الأنترنات, الأنيزات, الفرموت ; actes médicaux
(`sante.tarifs_hospitaliers.malades_payants.forfaits_actes.*`) ; unités عُشير, يوم عطلة (ou عطلة رسمية), الأجر الموافق
للمؤشر 100, et les unités de base sans citation JORT.

## openfisca-json-model 5.2.0 (29/12/2026)

- [x] json-model 5.2.0 (npm, MR !17) admet `label_ar` / `short_label_ar` (paramètres, unités) : openfisca-tunisia #639
  (0.201.54) ne retire plus les libellés arabes pour DBnomics ; pour l'explorateur, retrait conditionnel (verrou < 5.2.0).
- [ ] LexImpact legislation-parameters-explorer!7 (branche `labels-ar`, ^5.2.0, portée par morocco) : à sa fusion, le
  retrait cesse de lui-même ; vérifier alors le job `deploy_parameters` (journal : « Libellés arabes gardés ») puis
  retirer `.github/strip-arabic-labels.sh` et l'étape conditionnelle.
- [ ] Branche `labels-ar-grilles` (ci-dessous) : à pousser après la relecture Q224 (choix des relecteurs le 05/01).

## Libellés arabes des grilles (lot 2, branche locale `labels-ar-grilles`) — 21/12/2026

Branche `labels-ar-grilles` d'openfisca-tunisia (worktree `~/projets/openfisca-tunisia-labels-ar`, commits aa92f659 +
43c0653e, empilée sur #557, NON poussée) : 32 441 `label_ar` provisoires (fonction publique 30 737, conventions
collectives 1 704), composés par `scripts/libelles_ar_grilles.py` depuis 744 unités (`scripts/libelles_ar_grilles.csv` :
629 grades, 115 titres ; colonne `motif` = fautes du français et doutes). Rapports des 4 traducteurs :
`~/projets/relecture-libelles-ar/lot2/fp_<k>_rapport.md`. Aucune unité `valide` : rien n'est confronté au JORT arabe.

À faire pour passer des unités en `valide` (relever l'édition arabe des statuts particuliers) :
- Noms de corps : intitulés officiels des décrets (ministères « jeunesse/enfance », « femme, famille, enfance et personnes
  âgées », corps administratifs de la chambre des députés, des conseils régionaux…).
- Grades douaniers (adjudant major وكيل أعلى, colonel major عميد, lieutenant major, général ; « échelle » السلم ?).
- Choix d'harmonisation à confirmer : « major » (grades civils) -> رئيس ; « divisionnaire » -> مقسم (مركزي réservé à
  « central ») ; « degré / ordre / grade » numéroté d'un grade -> من الصنف (الدرجة réservé à l'échelon) ; urbaniste متعمر
  (ou مخطط عمراني) ; huissier عدل منفذ (ou حاجب) ; conciliateur مصالح (ou موفّق) ; initiateur مرشد ; maître auxiliaire
  (معلم مساعد / مدرس مساعد / معلم نائب) ; préposé مأمور ; manager مسير.
- Conventions collectives (segments, `SEGMENTS`/`EXPRESSIONS` du script) : السلم (échelle), الصنف, الدرجة, التربص, الترسيم
  (confirmation), الأعوان المأجورون بالشهر/بالساعة, العملة العرضيون, رئيس فريق من المستوى N — à confronter aux arrêtés
  d'agrément en arabe (assurances, BTP, textile).
- Libellés français fautifs (générés) à corriger dans le modèle : « du corps des corps … », « en chefs », « emerites »,
  « santes publiques », « dapplications », « travails », « categories bs », « deuxiemes degres », « huissiers du tribunaux »…
  (liste complète : colonne `motif`).
