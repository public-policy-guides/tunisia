# Backlog — sections à compléter ou créer (chantier ouvert le 2026-12-20)

Inventaire de départ (structure-fr.yml + site/fr/*) : 17 chapitres « ébauche » ; 3 volumes réduits à leur
présentation (consommation, investissement, echanges) ; volume « Tourisme et services » annoncé ;
chapitres monolithes industrie/_industrie (28 k mots), energie/_energie (27 k), logement/_habitat (17 k) ;
chapitres « Rapports et études » vides (agriculture, energie, industrie, logement) ; 237 TODO en fiscalite.

## Décisions (utilisateur, 2026-12-20 : « je suis tes recos »)

- Ordre : lot 1 synthese d'abord ; lots parallèles avec sous-agents.
- Découper les monolithes industrie/energie/logement (option B1).
- Tourisme et services : reporté, mention « à venir » conservée.
- TODO : lot dédié, en commençant par fiscalite.

## Lots

1. **Synthèse** (_apu, _prelevements, _soldes_dette, _depense_fonction, _redistribution, _recoupements, _etat_art) — livré (PR #58, 22/12) ; `_depense_fonction` et `_redistribution` restent en ébauche.
2. **Energie / industrie / logement** : plan fait ; découpage industrie et logement fait (non commité, 22/12) ; énergie faite ; livré ensemble (PR #60, 22/12). Reports : purger `energie/_freeze/_energie` orphelin, recapturer le golden, `ppg-verify-all` complet.
3. **Cadre** (_monnaie_credit, _comptabilite_nationale, _regions) — livré (PR #57, 22/12).
4. **Investissement, consommation, echanges** — livré (PR #61, #62, #63, fusionnées le 23/12) : chapitres rédigés, 4 figures par volume, onglets % du PIB, relevés, notes des sources. Reports dans `backlog-{investissement,consommation,echanges}.md`.

### Après fusion des lots (23/12)
- Socle monté (b383349 : graduations d'années + tri des abscisses, socle #5 ; inventaire des dénominateurs des figures, socle #6).
- Décision (utilisateur, 23/12, reco suivie) : **versionner `figures-denominateurs.csv`** (à vérifier : stable d'un rendu à l'autre).
- `_freeze` fr purgé et ré-exécuté en entier pour remplir l'inventaire (sauvegarde : `/tmp/freeze-fr-sauvegarde-2026-12-23.tgz`) ;
  `energie/_freeze/_energie` orphelin supprimé. Ensuite : `ppg-verify-all`, golden, `ppg-check-figures` → figures « manquant » volume par volume.
- Report socle : `figures_denominateurs.collecter` fait lire-modifier-écrire sans verrou ; avec `--jobs N` une ligne peut se perdre
  (rattrapée en `non_inventoriee` par `ppg-check-figures`). Poser un verrou (`fcntl.flock`) sur le CSV. → FAIT (socle #8).
- PR #64 (socle b383349, rendu complet, golden) ; socle #8 fusionné (calibrage du classeur : « dinars de AAAA » = constant,
  ylabels tous en % / indice = taux, part de l'État cherchée par fragment, figure sans libellé = a_juger, libellés par vue,
  `ppg-check-figures --reclasser`, verrou). Premier inventaire (ancien classeur) : manquant 475, ok 103, sans_objet 63, a_juger 20.
- Corrigés au passage : 9 postes d'échanges → `_reste_du_monde` (postes-comptables.csv) ; tableau des transferts d'industrie
  engendré ; 3 références citées par des glossaires sans être dans le references.json du volume (ins-cres-bad-2013-subventions
  → consommation, loi-avantages-fiscaux-2017 → echanges, loi75-35 → synthese) ; images périmées fig_cnss_* de ar/cotisations_sociales.
- Report socle : les glossaires de volume (ppg-structure) reprennent des termes qui citent des références absentes du volume ;
  ppg-structure devrait copier la référence ou le signaler.
- **Décisions de règle (utilisateur, 23/12 : « je suis tes recos »)** :
  (a) fiches d'entreprises publiques (89 figures fig_ep_*_fiches/_budget/_va) : exiger % du PIB (+ part de l'État) pour les
  comptes d'une seule entreprise, ou les exempter (raison : comptes d'entité) sauf les transferts du budget (part de l'État) ?
  (b) « % du total des charges / payé / des ressources de la CNSS » : dénominateur de structure accepté à la place de part_etat ?
  (≤ 3 figures concernées).
  → TRANCHÉ : (a) exempter les fiches d'entreprise (`fig.denominateur_exempt = "comptes d'entité"`), SAUF les figures de
  transferts du budget, qui gardent la part de l'État ; (b) accepter « % du total des charges / payé / des ressources » comme
  dénominateur de structure (changement du classeur dans le socle) ; (c) supprimer `_demo_figure_onglets.qmd`.
- Inventaire après socle #8 (5026aad, rendu complet fr+ar, gels purgés) : manquant 333 (fr 237, ar 96), ok 150, sans_objet 161,
  a_juger 20 ; ppg-verify-all OK ; golden inchangé. ar : 42 `manquant:constant` contre 21 en fr → vérifier si une tournure
  arabe de la monnaie constante échappe encore au classeur (socle).
- Images orphelines retirées (31 fichiers, antérieures au rendu du 23/12, slug non cité ou déplacé par le découpage).
  Restent `non_inventoriee` : images fig_ep_* écrites par entreprises_publiques mais affichées en énergie/industrie
  (module partagé grandes_entreprises.py), fig_ep_carte_graphe (image statique) et `_demo_figure_onglets.qmd` (fr et ar, hors
  manifeste) → SUPPRIMÉ le 23/12 (décision c).
- **23/12 après-midi** : socle #20 (dénominateur de structure — décision b ; monnaie constante en millimes et tournures
  arabes « بدينار سنة 2025 »), #22 (`--reclasser` garde la nature et l'exigence de part de l'État établies au rendu : la
  légende n'est pas stockée), #23 (`figtools.vues_rapportees` + `set_denominateurs` : vues « % du PIB / des dépenses de
  l'État / de la population » en un appel). Reclassement : manquant 287, ok 196. Décision (a) appliquée dans
  `grandes_entreprises.figure()` (slugs `_fiches/_budget/_va` exemptés « comptes d'entité ») ; rendu des 4 volumes EP lancé.
- Après rendu EP (23/12 midi) : exempt 88, manquant 199. Socle #24 (xlabel des barh), #26 (séries de dénominateurs
  ignorées pour juger la nature ; « envois de fonds » non budgétaire). Corrigés (non commités, rendu en cours) : synthese,
  cadre, consommation, agriculture, transport, sante, environnement. Restent à instruire (fr) : caisses (4), cotisations (3),
  retraites (9 : pension_minimale et ratio_demographique mal classés — montant individuel / taux), prestations (4),
  rémunérations (5), finances locales (3), compensation, fiscalite, education, marche_travail ; puis l'édition ar.
- **23/12 après-midi (2)** : petits volumes rendus et commités (PR #64). Socle #28 (`fig.denominateur_series` : série
  citée par UNE figure comme seul dénominateur, p. ex. `irpp-ratios` pour son PIB — son titre « ratios au budget » rendait
  budgétaires les comptes des caisses ; « pour 1 000 … »/« ‰ »/« لكل ألف » = taux ; « ٪ » arabe = %) et #29
  (`fig.denominateur_nature` : nature déclarée par l'auteur quand les unités des séries mêlent agrégats et montants
  individuels ; `"taux"` pour un rapport actifs/pensionnés). `figtools` : dénominateur `recettes_etat` (appelable sur
  `budget-recettes-totales`, pour ne pas retirer la série des figures du budget qui la tracent).
  Corrigés (rendu lancé, /tmp/rendu/six.log) : caisses (css_cnrps % PIB ; tableau A en % des recettes de l'État ;
  S1314 transferts en % des dépenses ; CNSS post-2004 `denominateur_series`), cotisations (CNSS cotisations et
  pensions/cotisations en % PIB ; ATMP déclarés exemptés — rapportés aux salariés dans fig-atmp-frequence),
  finances locales (FCCL, CPSCL, dépenses des communes en % PIB et des dépenses de l'État), prestations (crédits Amen
  social en % des dépenses ; plafond ÷ SMIG exempté — rapport sans unité ; allocataires déclarés `effectif`),
  rémunérations (salaire moyen en dinars de 2025 ; augmentations et salaires par catégorie exemptés — compagnes `_reel`),
  retraites (planchers, limite de calcul, niveaux CNRPS : vue en dinars de 2025 ; ratios actifs/pensionnés = taux).
  Restent : `part_population` (lacune population), D2 (synthese soldes, cadre endettement), ar (copies plus anciennes des
  modules : à resynchroniser depuis fr), compensation, fiscalite, education, marche_travail, entreprises publiques (29).
- **23/12 nuit — annexes racine fr** (rendu /tmp/rendu/annexes.log) : socle #32 (`fig.denominateur_budgetaire =
  False` : agrégat déclaré non budgétaire, p. ex. « recettes/dépenses » de la balance des paiements). `figtools` :
  dénominateur `pib_long` (PIB courant publié accolé base par base, 1961-, `pib-courant-enchaine` « accolee »).
  annexe-budget-etat : recettes fiscales + composition en % des recettes de l'État ; missions exécutées, missions
  votées, chapitres en % des dépenses / du budget et du PIB ; service de la dette en % PIB ; recettes totales en % PIB
  et en % des dépenses hors dette (taux de couverture) ; série longue des dépenses exemptée (dénominateur lui-même ;
  % PIB = fig-bud-pib). annexe-comptes-nation : TOF et TRE en % PIB. annexe-dette-publique : échéancier (service
  réalisé, encours) en % du PIB en dollars (PIB ÷ cours moyen `change-dinar` — approximation pour un encours),
  effet de change, dette intérieure/extérieure, garanties en % PIB ; mur d'échéances par créancier exempté (années
  projetées). series-longues : lois de règlement (gestions calendaires 1961-) et recettes BCT en % de `pib_long`
  (exemptées pour la part de l'État : recettes et paiements de l'État eux-mêmes), balance des paiements en % PIB et
  non budgétaire, Protectorat exempté (pas de PIB en francs). a_juger : frises exemptées ; cours de change `taux` ;
  diplômés, licenciements, médecins conventionnés `effectif` ; parkings `montant_individuel`.
  (D4, décision) édition ar : resynchroniser les modules ar depuis fr (copie + reprise des traductions arabes
  propres à ar) ou porter figure par figure les seules vues rapportées. Reco : copie des modules fr (ils portent
  déjà leurs libellés ar) puis diff des qmd ar ; changerait si des modules ar ont des corrections absentes de fr.
  Reste fr après ce lot : part_etat des figures de dette et de soldes (TOF, dette ×4, inflation_canaux, cadre
  endettement, synthèse soldes) = **D2** ; part_population (lacune série). ar : chantier à part (backlog-edition-ar).
- **24/12** : socle monté 6435d9d → d340bbb (#33 glossaire local des pages générales, #35 `gdp_share` /
  `gdp_by_base`, #36 zigzag) ; inventaire inchangé sauf `fig_ep_carte_graphe` (repli PNG du graphe OJS, hors
  `figure_tabs`, signalé `non_inventoriee` par le socle à jour) → inscrit `exempt` (schéma de réseau) depuis
  `preparer_graphe`. Glossaire : 4 définitions disaient encore « ce précis » (renommage « le guide » de 781828bcd non
  porté dans `glossaire.yml`) → corrigées dans la source et les annexes engendrées ; à confirmer au prochain rendu
  complet. Piste : `gdp_by_base` (#35) pour les % PIB de séries longues à cheval sur deux bases.
- **23/12 soir** : lot des 6 volumes rendu et commité (f11ded4b1, PR #64) ; S1314 : légendes en clés brutes
  corrigées ; décompositions du taux d'équilibre (retraites) déclarées `taux` ; 2 PNG orphelins de retraites retirés.
  Lot 3 (rendu /tmp/rendu/lot3.log) :
  compensation (vues % PIB des décompositions par produit / bénéficiaire, % dépenses de l'État des carburants et du
  transport ; dénominateurs du module = PIB et dépenses de `compensation-parts`, ceux de la figure longue période ;
  exemptions motivées des lectures de lois de finances, prévu/réalisé, prix à quelques dates, incidence 2010, trafic
  en voyageurs ; taxe unique déclarée `montant_individuel` ; gaz en ktep exempté), entreprises publiques (transferts
  aux grandes entreprises et RFR/SRT en % PIB et % dépenses ; `EXEMPTS_ENTITE` étendu à `_comptes`, `_rapports`,
  `_groupe` ; cotées : CAC, résultats, capital, engagements BNA = comptes d'entité), énergie (FBCF en % du PIB de la
  même base via `pib-courant-par-base` ; transferts STIR-STEG rapportés), VA de l'énergie, de l'industrie et du
  logement exemptées (rapportées au total des VA, dénominateur propre), fiscalité (FST en % du PIB, épargne en % PIB
  et des recettes de l'État ; TVA crédit/restitutions exemptée : 4 documents 2009-2014, rapportée aux recettes de
  TVA), éducation (gestion et rémunérations en % du PIB), marché du travail (salaire d'entrée des conventions en dinars
  de l'année de base ; dotations emploi rapportées ; rapports SMAG/SMIG = taux).
  Nouvelle catégorie d'exemption : **dénombrements d'entités** (entreprises, textes agréés, délégations, affaires de
  la CDF, entités par contrôleur) — `effectif` mais pas des personnes, la part de la population n'a pas de sens.
  Lot 3 rendu et commité (f2ed7352d) ; socle #31 (`figure_escalier(denominateur_nature=…)`) monté (fe95bc7) pour les
  timbres ; barèmes CPE et successions = taux ; carte des secteurs des EP = dénombrement. PNG orphelins retirés.
  **Reste fr** : 13 `part_population` (lacune de série) et 19 figures des annexes racine — annexe-budget-etat
  (missions_execute, recettes, recettes_totales, serie, service_dette), annexe-comptes-nation (cn_tof, cn_tre),
  annexe-dette-publique (echeancier, echeancier_creanciers, effet_change, garanties_encours, inflation_canaux,
  interieure), series-longues (sl_bdp, sl_recettes, sl_reglement), cadre_endettement_etat, synthese_soldes_budget ;
  plusieurs dépendent de D2 (dette, solde : % du PIB suffit ?). a_juger fr : 10 (frises, parkings, etc.).
  `fig_ep_carte_graphe` non inventoriée : image statique d'un schéma, normal.
  Lacunes : (a) figdata de l'éducation (écrit par `fig_educ_depense_donnees.py`) sans colonne % PIB : l'onglet
  Données ne montre pas la nouvelle vue ; (b) TVA et VA exemptées par jugement (à revoir si l'on veut le % PIB
  partout) ; (c) ar non resynchronisé.
- Piège : `uv run` sans `--all-extras` re-synchronise le venv SANS jupyter (le rendu échoue, nbformat absent). Toujours
  `uv run --all-extras …` tant qu'un rendu tourne.
- Lacune : aucune série de population dans le cache (pivot `population-ins-cnat` épinglé sans série) → les 40
  `manquant:part_population` fr attendent la série (agent data, tunisia-data).
- **Décisions tranchées par l'utilisateur le 24/12 (« je suis tes recos »)** :
  (D1) `_freeze` versionné : `[publication] freeze = "tracked"` déclaré dans `socle.toml` (ppg-doctor ne le signale plus).
  (D2) dette et solde lus en % du PIB seulement : socle #43 (c534bee) retire « déficit »/« dette » de
  `_AGREGAT_BUDGETAIRE` (le « service de la dette » reste une dépense) ; `fig_synthese_soldes_budget` porte
  `denominateur_budgetaire = False` (sa légende dit « budget »). Rendu `.`, cadre, synthese : les 8 figures D2 passent
  `ok` ; inventaire fr : manquant = 16 `part_population` seulement.
  (D3) exemptions par jugement (TVA crédit/restitutions, VA des branches, dénombrements d'entités) : gardées.
  (D4) édition ar resynchronisée (branche `edition-ar-resync`) : 28 modules `site/ar/*/figures/*.py` recopiés de fr
  (aucune chaîne arabe propre à ar perdue, vérifié par script) ; `fne_budget.py` et `logement_previsions.py` gardés
  (traductions ar à jour de fr, 19/12) ; têtes des blocs de figure des qmd ar portées depuis fr (code seul, options
  `#|`, légendes et notes ar gardées ; script /tmp/arsync/port.py), dont `series-longues.qmd` (tables ar
  `donnees_*` gardées), GHED (santé) et sinistres AT-MP à la main. Socle #45 (3884065) : « % de la ligne » /
  « من سطر » = structure. Rendu ar (11 volumes + pages générales) : inventaire manquant 28 = `part_population`
  seulement (fr 16, ar 12), a_juger 0.
- **24/12 (bis) — part_population levée** : série `ins-population-estimations` étendue dans tunisia-data (#194 :
  Comptes de la nation 2001-2005 → 2011-2015 et 2015-2020 « base 2015 », Annuaire statistique 1995-2001, valeurs
  recontrôlées par script contre `pdftotext`) et versée au cache ; `figtools.population_habitants()` (INS, milieu
  d'année, 1995-2025 ; Comptes de la nation, édition la plus récente ; avant 2001 Annuaire au 1er juillet) et
  `figtools.part_population()`. Socle #50 : « pour 100 000 habitants » / « لكل 100 ألف ساكن » = part de la population
  (densité). 27 figures (fr 16, ar 11) ont leur vue « En % de la population » ou « Pour 100 000 habitants »
  (médecins conventionnés, diplômés du supérieur, licenciements 1998-2001) ou nomment leur population de référence
  (« population étudiante », « population scolaire du premier cycle public », « population occupée »).
  `fig_nc_beneficiaires` (fr, ar) **exemptée** : allocataires « individus ou familles » et ménages, aucune ligne en
  personnes (rattachée par analogie à D3, dénombrements non personnes). Réserves lecteur de la série
  (`data/reserves-lecteur.yml`). Inventaire : manquant 0, a_juger 0 (ok 304, exempt 186, sans_objet 175).
- Reports (population) : (a) figdata de l'éducation (écrits par `fig_educ_depense_donnees.py`) sans les nouvelles
  vues : l'onglet Données ne les montre pas (autre session sur ces fichiers) ; (b) nombre de ménages (INS) absent du
  cache → dénominateur vrai de `fig_nc_beneficiaires` ; (c) population par âge (0-5, 6-18 ans) pour les allocations
  d'enfants ; population 2026 absente (points 2026 sans valeur) ; (d) annuaires 1998-2002 → 2019-2023 non lus pour
  la population au 1er juillet ; avant 1995 rien ; (e) `caveats_ar` amont de la série dit encore « العائلتان »
  (corrigé dans tunisia-data #195 ; au prochain rafraîchissement du cache de la série, RETIRER le remplacement `caveats_ar` de `data/reserves-lecteur.yml`, devenu introuvable) ; (f) faux `part_etat` du classifieur sur
  « de l'État » + « % » (rémunérations) ; (g) table de `depenses_sante` : libellés en dur en français (colonnes
  mixtes en ar) ; (h) acceptance locale : « actifs manquants » des pages générales, artefact d'un `_site` partiel
  (pages générales non rendues dans le worktree).
- **24/12 (ter) — (b) FAIT, exemption de `fig_nc_beneficiaires` levée** : série `ins-menages-recensements`
  (tunisia-data #196 : ménages aux RGPH 1975, 1994, 2004, 2014, 2024, toutes lectures, une retenue par recensement ;
  écart 1994 signalé ; contrôle par les accroissements imprimés du Bilan 2024) ; socle #57 (« % des ménages » = part
  d'une population de référence) ; tunisia #72 : `figtools.menages_annuels()` (interpolation géométrique entre
  recensements, option (ii) tranchée par l'utilisateur le 24/12, marquée « interpolé » ; aucune extrapolation),
  `part_menages()`, troisième vue « En % des ménages » (décomptes de ménages de la Banque mondiale seulement ; les
  allocataires du ministère, individus ou familles, ne sont pas rapportés). Inventaire : ok fr et ar.
- **24/12 (quater) — interpolation RETIRÉE** (décision de l'utilisateur : « on retire l'interpolation des ménages ») :
  `figtools.menages_annuels()` supprimée, dénominateur « menages » = années de recensement seulement ; vue « En %
  des ménages » réduite au seul décompte de novembre 2024 (367 550 / 3 472 188 = 10,6 %) ; notes de lecture fr+ar
  et onglet Données ajustés ; golden recapturé (1 page). Ne pas rouvrir.
- Reports (ménages) : (i) TRANCHÉ par l'utilisateur le 24/12 : AUCUNE EXTRAPOLATION (« on ne crée pas de données ») ; les décomptes de 2025-2026 restent sans dénominateur, ce qui n'est pas satisfaisant mais assumé ; ne pas rouvrir. (ii) 1984 non lu (graphique du Bilan en image ; chercher
  le volume du RGPH 1984). (iii) légendes des documents de la Banque mondiale en français dans la figure ar (déjà le
  cas des deux premières vues). (iv) ménages des enquêtes budget EBCNV non versés.
5. **Rapports et études** — EN ATTENTE des fiches eco-*.md.
D. **TODO fiscalite** : triage fait ; notes livrées (PR « notes TODO fiscalité », 22/12) ; IRPP lots 1 et 2 résolus et intégrés dans `_impot_revenu.qmd` fr+ar (24/12) ; reports dans `backlog-irpp.md` (« TODO source… lots 1 et 2 »).

## Reports et lacunes (versés par les sous-agents)

### Triage TODO fiscalite (2026-12-20)
- Fait : `docs/notes/todo-fiscalite.csv` (235 TODO), `todo-fiscalite-synthese.md`, script `scripts/extraire_todos_fiscalite.py`.
  Répartition : source 155, donnees 55, verification 19, redaction 4, modele 1, obsolete 1.
- Classement heuristique, non relu TODO par TODO (frontière source/verification/donnees).
- Suites lancées : tableaux engendrés (~30 TODO « remplacer par un tableau engendré » → `tableaux-engendres-fiscalite.csv`) ;
  sources des 31 TODO de `_impot_revenu.qmd` (juriste → `resolution-todo-irpp.md`).
### Cadre, lot 3 (2026-12-20) — fait
- Rédigés : `_monnaie_credit` (~1 560 mots, rupture 2001 établie : M2 ancien > nouveau de 11,6 %), `_comptabilite_nationale`
  (~1 210), `_regions` (~1 510) ; `_population` et `index` retouchés ; 8 références dans `cadre/references.json` ; 5 figures ;
  relevés dans `cadre/releves/`. Rendu OK. Correction : tableau IV-1-A du BSF 234 en p. 16 (et non p. 15).
- Reports : prolonger M2/M3 à 2025 après correction de l'entrepôt (agent data-cadre) ; créer les fiches
  `rech-cadre-comptes-avant-1983` et `rech-cadre-pib-regional-recent` (ancres déjà posées) ; glossaire : masse monétaire,
  créances sur l'économie, grande région, principe de résidence, gouvernorat (aucun lien `#g-` posé).
- Lacunes : contreparties hors 2003-2024 et crédit par secteur ; endettement de l'État avant 2020 ; écart 3,0 MD PIB 2016 ;
  population par gouvernorat avant 2024 ; comptes avant 1983.

### Synthèse, lot 1 (2026-12-20) — fait en partie
- Rédigés : `_apu` (1 829 mots), `_prelevements` (1 353), `_soldes_dette` (1 361), `_recoupements` (1 028), `_etat_art` (182) ;
  module `synthese/figures/synthese.py` (5 figures) ; index mis à jour. Rendu du volume OK. Contrôle ponctuel : D.1 S13 2023 = 22 945,6 = CSV.
- Restent en ébauche : `_depense_fonction` (pas de ventilation par fonction établie), `_redistribution` (CEQ 2017 à relever) →
  recherche lancée (`sources-synthese-depense-redistribution.md`).
- Reports : lancer `ppg-structure` (glossaire du volume, liens `#g-`) ; tableau de passage déficit budgétaire → besoin de
  financement (écart −488 à +3 175 MD inexpliqué) ; compte financier APU par instrument (TOF à rattacher aux sous-secteurs) ;
  bases 1983/1997 non reprises ; recoupements à étendre (contenu de « droits et impôts sur les importations », dépenses
  d'équipement ≠ FBCF, droits de consommation, cotisations/prestations vs comptes des caisses) ; fiche économiste redistribution.

### Tableaux engendrés fiscalite, passe 1 (2026-12-20) — `docs/notes/tableaux-engendres-fiscalite.csv`
- 30 occurrences : 11 `parametre_absent` (primes des régimes d'incitation, tarif douanier, forfait pré-2011, actes de sociétés,
  timbre 1969-1990), 19 `partiel` (paramètre seulement depuis 1993/la réforme, ou registre narratif). Aucun remplacement :
  la génération passe par `scripts/*.py` (hors périmètre en passe 1). TODO clos `_impot_revenu.qmd:299` retiré.
- Décision (reco suivie) : autoriser l'extension des scripts ; passe 2 lancée sur `_timbre_enregistrement` 577, 597, 380.
- Reports : lien mort `docs/notes/backlog-modele.md` cité à `_impot_revenu.qmd:974` ; paramètre « actes de sociétés » absent
  du modèle (droits_enregistrement) ; verdicts `partiel` non vérifiés valeur par valeur.

### Sources TODO IRPP, lot 1 (2026-12-20) — `docs/notes/resolution-todo-irpp.md`
- Résolus : L. 455, 518, 562, 681, 708/810/1806 (plafonnement art. 12 bis loi 89-114 : 45 % LF 1997, 60 % dès 1999, 45 % en 2017),
  718, 1315, 1635. Partiels/indécidables : 154, 290, 1175, 1207, 1442 (OCR), 1593. Lot 2 fait le 24/12 (même note), intégré ; reports dans `backlog-irpp.md`.
- **Modèle openfisca-tunisia** : paramètre du plafonnement « 45 % à partir de 2020 » probablement faux (45 % dès 2017),
  à corriger par le modéliste APRÈS vérification de la loi 2017-8 art. 23.
- À intégrer dans `_impot_revenu.qmd` après la fin de l'agent tableaux-fiscalite (éviter les éditions concurrentes).
- Reports : pages JORT à confirmer à l'image (p. 2579, p. 2440) ; LF 2019 art. 16 (arabe seul) ; notes communes de barèmes agricoles
  manquantes (revenus 2004, 2006, 2007 hors céréales, 2014-2016, 2018, 2022, n° 15/2026) ; art. 61 et 76 LF 1998 ;
  URL jibaya.tn non vérifiées ; clés bibliographiques proposées non contrôlées.

### Plan de découpage energie/industrie/logement (2026-12-20) — `docs/notes/plan-decoupage-energie-industrie-logement.md`
- Arbitrages tranchés selon les recos de l'architecte (garder les ouvertures ; STEG/renouvelables séparés ;
  SNCPA et AFI séparées ; logement en 2 chapitres ; créer logement/_institutions ; « coût et rapport » → _depense). Exécution lancée.
- Reports : textes de création de l'ANME et des ministères de tutelle (documentaliste) ; fiche économique renouvelables.
- Lacunes : garanties de l'État seulement en agrégats ; transferts par entreprise arrêtés en 2022 et sans AFH, SPROLS, SNIT,
  ETAP, SNDP, SOTRAPIL, CTF, CPG, GCT, Ciments d'Oum El Kélil (AFH/SPROLS/SNIT imprimés par la source : à extraire) ;
  aucune série de dépense par ministère ; double compte possible « ministère Industrie et Énergie » vs STIR/STEG.
- Après découpage : nouveau gel `_freeze`, recapture du golden.

### Sources du volume cadre (2026-12-20) — `docs/notes/sources-volume-cadre.md`
- M2/M3 2025 = valeur d'août (décembre : M3 146 951 670, M2 136 431 218, BSF 234) → correction lancée dans tunisia-data.
- Rupture 2001 de M2/M3 (deux séries accolées) ; `bct-bsf` existe déjà (TODO périmé).
- Crédit à l'économie 2003-2024 et 2 PDF INS régionaux à cataloguer (lancé) ; clé `sources:` de dette-etat-interieur-exterieur (lancé).
- Reports non lancés : population par gouvernorat 2004 et 2014 + table gouvernorat → région ; écart de 3 MD sur PIB 2016 ;
  renvois morts vers `docs/notes/annexe-pib.md` ; avant 1988 (OCR) ; pas de ventilation sectorielle du crédit ;
  pas de PIB régional en base 2015 ; avant 1983 indécidable (piste : « Budget économique » du Plan) ; termes AR du glossaire.

- Reste : sources de `_timbre_enregistrement` (18), `_droits_douane` (22), `_patrimoine_immobilier` (21), autres chapitres.


## 24/12 — lien de langue, sommaire-comptes, Pages rétablie

- FAIT : `sommaire-comptes.csv` régénéré (10 lignes) ; socle 2b30144, lien vers l'autre édition au pied des volumes
  fr+ar, rendu complet recommité (#67) ; golden : 28 pages recapturées (dérive antérieure, contenu seulement accru,
  Pages rouge depuis #64) ; jargon de la recette sur `fr/series-longues.html` levé par `data/reserves-lecteur.yml`
  (entrée `pib-courant-enchaine`, #68). Pages VERTE (run 51431400120).
- REPORT (tunisia-data, sa session) : les `caveats`/`perimetre` de `pib-courant-enchaine` dans `catalog.yml` gardent
  identifiants et chemins ; la réécriture lecteur vit ici, à reprendre si le texte amont change
  (`scripts/reserves_lecteur.py` échoue alors).
- REPORT : avertissement non bloquant de la recette, 19 liens .html morts sur 14 pages (ar → pages fr absentes).
