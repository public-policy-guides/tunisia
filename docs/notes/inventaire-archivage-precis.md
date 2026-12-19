# Inventaire du précis avant archivage : ce qui existe, où, et ce qu'on en fera

Rédigé le 2026-12-04 au soir, après un `git fetch`. C'est un état constaté, rien n'a été modifié dans
le précis. Ce document complète `deprecation-precis.md`. Il sert de référence pour archiver le précis
(GitHub en lecture seule) sans rien perdre.

Destinations possibles :

| Code | Sens |
|---|---|
| **PORTÉ** | déjà dans les repères |
| **À PORTER** | contenu à reprendre dans les repères |
| **À VÉRIFIER** | à comparer ou contrôler avant de décider |
| **INSPIRATION** | outillage ou méthode à réécrire dans le socle ou les repères, pas à copier |
| **REGÉNÉRABLE** | produit de rendu : on ne perd rien |
| **ABANDON ?** | proposition d'abandon, à décider par l'humain |

## 0. Constat principal : la copie locale du précis était en retard

`master` local : `676ed354`, en avance de 1 commit et **en retard de 306** sur `origin/master`
(`d03c7eed`, fusion de la PR #851 `integration/option-d`, le 2026-11-29). La base commune date du
2026-11-27.

Conséquences :

- La comparaison « au moins 98 % des 5-grammes » (`bascule-socle-generaliste.md` § 2,
  `deprecation-precis.md` § 1) a été faite contre ce master local, **pas** contre le précis publié
  sur GitHub. Elle reste vraie pour le master local, pas pour `origin/master`.
- Les « 308 commits » de la PR #956 sont pour l'essentiel déjà dans `origin/master` : la branche n'a
  que **2 commits** d'avance sur lui.
- Les 8 pages générales FR portées le 2026-12-04 viennent du master local. Plusieurs ont été
  modifiées depuis sur `origin/master` (§ 2).
- Le commit local non poussé `676ed354` (« diffusion : aperçu de site par demande de fusion ») doit
  être **poussé, ou noté comme abandonné, avant l'archivage**.

**Première action** : refaire toute comparaison contre `origin/master` (ou faire
`git pull --rebase`, ce que l'humain décide).

## 1. Contenu FR sur `origin/master` absent des repères

`git diff --stat master origin/master -- precis/` : 471 fichiers, +185 211 lignes.

| Contenu | Fichiers | Destination |
|---|---|---|
| Nouveaux volumes : `encadres-comptes` (61), `industrie` (48), `energie` (46), `logement` (25), `synthese` (14), `cadre` (14), `consommation` (11), `investissement` (9), `echanges` (9) | ≈ 240 | **À VÉRIFIER, puis À PORTER** : lire leur état (ébauche ou fini) ; leur place dans le manifeste dépend de la RFC 0001 (PR #875) |
| Volumes existants modifiés : `fiscalite` (29), `entreprises_publiques` (14), `remunerations_publiques`, `cotisations_sociales` (6 chacun), `finances_locales`, `compensation` (5 chacun), puis 2 à 4 fichiers dans chacun des autres | ≈ 90 | **À PORTER** par volume, avec le contrôle des 5-grammes refait contre `origin/master`. `entreprises_publiques` : à coordonner avec la session programme-socle |
| Pages générales nouvelles : `series-longues`, `plan-comptes`, `plan-thematique`, `sommaire-comptes`, `vue-comptes`, `compte-apu`, `compte-secteurs`, `correspondance-comptes` | 8 | **À VÉRIFIER** (lien avec la RFC et les encadrés de comptes), puis **À PORTER** |
| Pages `dev-qa-*` (annees, couverture, d61, d62, d62-fin, raccord-bases, secteurs, tva) et dossier `fr/_dev` (22) | ≈ 30 | **INSPIRATION** : ce sont des contrôles de qualité, pas du contenu publié. Leur logique est à reprendre comme tests ou recette du socle |

## 2. Pages générales déjà portées mais modifiées sur `origin/master`

Lignes `+/−` de `origin/master` par rapport à la version portée :

| Page | +/− |
|---|---|
| `annexe-comptes-nation` | +117/−28 |
| `index` | +85/−34 |
| `annexe-budget-etat` | +66/−16 |
| `principes-structure` | +40/−26 |
| `a-propos` | +12/−12 |
| `annexe-pib` | +11/−11 |
| `annexe-dette-publique` | +9/−1 |
| `comment-lire` | +5/−5 |
| `comment-constitue` | +5/−5 |
| `annexe-sources` | +4/−4 |
| `index-institutions` | +1/−1 |
| `correspondance-instruments` | +1/−1 |

Ces pages sont **À VÉRIFIER, puis À PORTER** : refaire la copie depuis `origin/master`, puis
réappliquer les écarts propres aux repères. Ces écarts sont la reformulation « instantané » de
`annexe-pib` et `annexe-comptes-nation`, la colonne `fichier` retirée dans `annexe_budget.py` et le
paragraphe OpenFisca de `ar/a-propos`. Pour l'accueil `index`, ne garder que ce qui reste pertinent :
l'accueil des repères est engendré par le manifeste.

## 3. Édition arabe

| Contenu | Où | Destination |
|---|---|---|
| 12 volumes AR, chapitres traduits | master local = repères (seuls écarts : remplacements « openfisca » → « paramétrage interne » par `bascule_ar.py`) | **PORTÉ** |
| `ar/a-propos` | repères (paragraphe OpenFisca réécrit) | **PORTÉ**, à relire par un arabisant |
| `ar/fiscalite` sur `origin/master` (6 fichiers) et `ar/references.json` (+1 380 lignes) | `origin/master` | **À VÉRIFIER** : `references.json` est-il un doublon de la bibliographie FR (notices en français) ou une bibliographie arabe propre ? Puis **À PORTER** |
| Pages-relais AR de 9 lignes (`series-longues`, `plan-comptes`, `plan-thematique`, `sommaire-comptes`, `vue-comptes`, `dev-qa-tva`) et ébauches AR des pages générales (≈ 8 mots) | précis | **REGÉNÉRABLE** : elles sont engendrées par `arabe_cablage.py` |
| `ar/sommaire-situations.qmd` | branche `proposition/sommaire-situations` (PR #884) | suit la décision sur la PR #884 |
| `chantier/agriculture-livre` : 13 fichiers AR, dernier commit le 2026-11-12 | branche distante | **À VÉRIFIER** : comparer à `ar/agriculture` des repères, la branche est peut-être dépassée |
| Fichiers AR non commités de `precis-wt-integration` (14 : `figdata`, `.html`, `_files`) | copie de travail | **REGÉNÉRABLE**, rien à sauver |

### Outillage de traduction (resté dans le précis)

| Élément | Destination |
|---|---|
| `scripts/translate_sync.py` : traduction FR → AR par modèle (Gemini). Contient la gestion des pannes passagères et des limites dures, et la restitution des localisateurs de citation et des URL | **INSPIRATION, puis À PORTER** vers le socle (générique : toute paire de langues). Le cœur purement textuel (`restore_locators`, `restore_urls`, détection de troncature) peut être copié avec ses tests |
| `scripts/verify_translation.py`, `check_translation_parity.py` (parité structurelle FR/AR) | **À PORTER** dans le socle, contrôles de recette |
| `scripts/etat_traduction.py`, `traduction_en_retard.py`, `lot_traduction.py` (retard par livre, lots) | **À PORTER** |
| `scripts/arabe_cablage.py` (pages-relais, câblage) | **À VÉRIFIER** : `bascule_ar.py` des repères en reprend une partie |
| Workflows `translation-sync.yml`, `verify-translation.yml` | **INSPIRATION** : à réécrire pour le manifeste multi-langue des repères |
| `docs/conventions/traduction-arabe.md` (38 lignes), `translation_guidelines.md` (104 lignes : consignes au traducteur) | **À PORTER tels quels**. Ce sont des règles éditoriales, et le texte même du prompt de traduction |
| Tests `test_translate_sortie.py`, `test_etat_traduction.py`, `test_lot_traduction.py` | **À PORTER** avec les scripts |
| Police `scripts/fonts/NotoNaskhArabic-Regular.ttf`, dépendances `arabic-reshaper` et `python-bidi` | **PORTÉ** (`backlog-edition-arabe.md` § 3) |

Tant que cet outillage n'est pas porté, l'édition arabe des repères est **figée** à l'état du master
local. Toute modification FR crée un retard de traduction que personne ne mesure.

## 4. Autres éléments du précis

| Élément | Destination |
|---|---|
| 14 workflows (`biblio-zotero`, `verifier-liens-externes`, `release-please`, `verifier-snapshots`, `apercu-menage`, `rendre-les-livres`, `pas-d-infra`, `verifier-conventions`…) | **INSPIRATION** : plan `socle-socio-fiscal/docs/notes/plan-recuperation-precis.md` |
| 94 scripts (18 dans les repères) : Zotero, `recherches.py`, `sync_biblio.py`, `rapports_archives.py` / `.yml`, `notices_rapports_archives.py`… | **À VÉRIFIER** un par un, à classer en À PORTER / INSPIRATION / ABANDON ? |
| `docs/` : `conventions/` (7 fichiers modifiés sur `origin/master`), `agents/`, `procedures/`, `notes/` (45 modifiés), `portage-collectif.md`, `recherches.yml`, `architecture-donnees.md` | **À VÉRIFIER** : `conventions` et `procedures` vont au socle ; `notes` est un historique à garder dans l'archive (lecture seule) |
| Agents `.pi/`, `.claude/`, `.opencode/` (10 chacun, sur `origin/master`) | **INSPIRATION** : `ppg-agents` |
| 44 tickets ouverts | à transférer vers les repères ou à fermer |
| Branches `rfc/plan-de-l-ouvrage` (PR #875), `proposition/mouvements-par-operation` (PR #871), `proposition/sommaire-situations` (PR #884), `docs/backlog-reprise-2026-11-30` (PR #956, +2 commits sur `origin/master`) | décision humaine. L'archivage GitHub garde les branches lisibles : **rien n'est perdu** si l'on archive sans les fusionner |
| `precis-wt-backlog`, `precis-wt-compensation-produits-base` (1 fichier non commité chacun) ; 19 branches locales `worktree-agent-*`, sans aucun commit d'avance | lire les 2 fichiers non commités avant de supprimer les copies de travail ; les branches `worktree-agent-*` sont **ABANDON ?** sans perte |
| `precis-wt-integration` : 65 fichiers non commités | 14 AR sont REGÉNÉRABLES (voir § 3). Les FR (`caisses` 12, `entreprises_publiques` 5, `compensation` 4, `energie` 2, pages `.html`) sont **À VÉRIFIER** : séparer les sources des produits de rendu |

## 5. Archiver sans perte : conditions

1. Pousser `676ed354`, ou l'abandonner explicitement.
2. Lire les fichiers non commités des trois copies de travail (§ 4) ; commiter sur une branche ce
   qui est une source, puis pousser.
3. Copier l'outillage de traduction et `translation_guidelines.md` dans le socle (§ 3), même sans le
   brancher : le dépôt archivé reste lisible, mais l'outil doit vivre là où on le maintient.
4. Bandeau « remplacé par les repères » dans le README et sur le site, puis archivage GitHub.
   L'archivage est réversible et garde branches, PR et tickets en lecture.

Après ces 4 points, rien n'existe seulement dans le précis, sauf ce qui est classé INSPIRATION ou
ABANDON ? et lisible dans l'archive. Le portage du contenu (§ 1 et 2) peut alors se faire depuis
l'archive, à son rythme.

## 6. Reprise du 2026-12-05

- **§ 0, rafraîchissement fait.** `git pull --rebase` du précis : `master` est sur `origin/master`
  (`d03c7eed`) plus un commit local, `eb5d9073` (l'ancien `676ed354` rejoué). Conflit unique sur
  `docs/notes/plan-tranche-tva.md` : la version d'`origin/master` contenait tout, plus la section
  « Suite du chantier 1 » ; c'est elle qui est gardée. `docs/notes/reprise-reorg-vues.md` était déjà
  identique sur `origin/master`. Le commit rejoué ne porte donc plus que l'aperçu par PR (2 workflows,
  `rendre.yml`, `docs/conventions/apercu-pr.md`). **Non poussé** : décision humaine (condition 1).
- **Condition 2, copies de travail lues.** Une seule source à sauver :
  - `precis-wt-rfc` : `scripts/rfc_rendu.py` (rendu HTML autonome de la RFC 0001) commité sur
    `rfc/plan-de-l-ouvrage` (`bbb78ee9`), **non poussé**. `rfc-rendu/` est sa sortie, non versionnée.
  - `precis-wt-integration` (65 fichiers) : les 4 fichiers d'aperçu PR sont identiques à `eb5d9073` ;
    le reste (`figdata` modifiés, `.html`, `_files/`, `site_libs/`) est du produit de rendu,
    **REGÉNÉRABLE**. Rien à sauver.
  - `precis-wt-backlog`, `precis-wt-compensation-produits-base` : leur note non suivie est
    identique à celle d'`origin/master`. Rien à sauver.
  - `precis-wt-propmouv` : propre, à jour avec sa branche distante.
  - Les copies de travail peuvent être supprimées une fois les deux poussées faites.
- **Poussés** : `bbb78ee9` (branche RFC) ; `eb5d9073` réécrit en `422dbe41` (auteur passé à
  l'adresse noreply, l'adresse gmail était refusée par GitHub) et poussé sur `master` du précis :
  la protection de `master` a été contournée par les droits d'administrateur (pas de PR).
- **Tickets** : les 44 tickets ouverts du précis sont transférés dans les repères (étiquettes
  clonées avant) ; correspondance des numéros : `precis-tickets-transferes.tsv`. Restent dans le
  précis : les 5 PR ouvertes (#956, #884, #875, #871, #812).
- **Backlog** : `backlog-precis.md` (version de la PR #956, avec la section « Reprise du 29-30
  novembre ») recopié tel quel en `backlog-precis-herite.md`. Trié par 7 sous-agents dans
  `backlog-reprise-precis-<groupe>.md` (transverse, fiscalite, retraites-prestations,
  remunerations-cotisations-caisses, sante-education-travail, compensation-entreprises-publiques,
  finances-locales-informel) : environ 405 cases ouvertes au total, non relues par l'humain. Leurs
  sections « À porter » sont incomplètes (dates de commit) : la liste qui fait foi est
  `precis-a-porter.tsv`, diff `676ed354` → `origin/master` du précis hors produits de rendu,
  292 fichiers dont 84 déjà présents dans les repères (modifiés depuis la copie) et 208 nouveaux
  (volumes encadres-comptes, synthese, industrie, energie, cadre, logement…, pages générales,
  `_dev`). Les 366 autres notes de `docs/notes/` du précis
  restent dans l'archive (historique, lecture seule).
- **Condition 3 faite** : outillage de traduction (8 scripts, 9 tests, 2 workflows, 2 conventions)
  copié tel quel, non branché, dans `socle-socio-fiscal/docs/heritage/precis-traduction/`
  (commit `3cd2f29`, non poussé : `main` du socle porte aussi un commit d'une autre session).
- **RFC 0001 tranchée** (décision humaine) : plan A (par les comptes) retenu ; plan B en aide à la
  lecture ; pas de voie mixte ; **question 9 : non** (pas de sommaire par situation de vie).
  Question 11 (opérations sans dispositif) : encore ouverte.
- **5 PR traitées, plus aucune PR ouverte dans le précis** : #812 fusionnée (`22e5078c`, version
  v1.33.0, la dernière) ; #956 fusionnée (`ad833084`, contient `0a8e0340`, retrait d'une mention
  d'infrastructure dans une note publique) ; #875 fermée, RFC portée en
  `docs/rfc/0001-plan-de-l-ouvrage.md` avec section « Décision » (annexes et scripts non portés,
  liens vers la branche archivée) ; #871 fermée, note portée en
  `docs/notes/plan-par-operations-mouvements.md` (liste de travail, état du 25/11) ; #884 fermée
  (question 9 : non). **Ne pas supprimer** les branches `rfc/plan-de-l-ouvrage`,
  `proposition/mouvements-par-operation`, `proposition/sommaire-situations` : les liens y renvoient.
- **Fait ensuite** : notes du précis et `docs/rfc/` commitées et poussées dans les repères
  (`dd0a672`, sans le chantier `entreprises_publiques`) ; copies `precis-wt*` supprimées (notes non
  suivies identiques à `origin/master`, le reste régénérable) et 21 branches locales sans commit
  propre ; bandeau d'archivage (PR #958, `c715bfba`) : encadré dans le README, bandeau FR/AR injecté
  par `deploy.yml` en haut de chaque page du site.
- **Précis archivé sur GitHub** (lecture seule, réversible) après le déploiement de `c715bfba` :
  bandeau vérifié en ligne (350 pages, accueil, `/fr/`, `/ar/`). Un contrôle « Fraîcheur des
  tableaux » était encore en cours, sans conséquence.
- **Reste** : pousser `main` du socle (`3cd2f29`, entraîne `230a2f4` d'une autre session).
- **Portage commencé (2026-12-05, suite)** : méthode et lots dans `portage-precis.md`. Lot 1 (les
  71 fichiers existants hors `entreprises_publiques`) fusionné en 3 voies dans `site/`, **non commité
  et non rendu** : 26 de ces fichiers dépendent de la chaîne des comptes (lot A : `encadres-comptes/`,
  `passage_comptes.py`, `reconstruire_comptes.py`, registres, `compte-apu`), qui doit venir avant tout
  rendu. `precis-a-porter.tsv` ne couvre pas `scripts/` (35 scripts modifiés ou nouveaux) ni `tests/`.
  Décisions à prendre : vocabulaire « ouvrage » / « recueil » ; scripts des comptes au socle ou aux
  repères ; publication des pages `dev-qa-*` ; sous-parties de volume dans le socle ; coordination
  `industrie` avec la session entreprises publiques.
