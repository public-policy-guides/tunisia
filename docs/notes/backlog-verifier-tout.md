# Backlog — `ppg-verify-all` au vert (2026-12-10)

Commande : `uv run ppg-verify-all` depuis la racine du dépôt (environnement du dépôt). Lancée avec
`uv run --project ../../socle-socio-fiscal …`, l'assemblage échoue faute de `nbformat` dans
l'environnement du socle : ce n'est pas une panne du dépôt.

## Fait

- [x] **`references_coherentes` : 18 → 0.**
  - 17 divergences (9 clés arabes : `lf-1978`, `loi68-8`, `lfc-2008`, `lfc-2014`, `loi82-71`,
    `lfc-2016`, `lfc-2017`, `lfc-2018`, `lfc-2019`) sont héritées du précis, qui les tolérait dans
    `scripts/references_tolerances.yml` (déclarées le 2026-11-01). Les notices arabes des repères
    devant rester identiques à celles du précis (`tests/test_identite_precis.py`), le fichier a été
    repris tel quel à la racine, sous le nom attendu par le socle : `references_tolerances.yml`.
  - `bct-ra-2024` (ajout des repères, `site/ar/references.json`, hors contrôle d'identité) : la
    notice racine renvoyait au rapport en français. Elle est alignée sur celle du volume compensation
    (édition arabe, `RA_2024_ar.pdf`, HTTP 200 le 2026-12-10). Le total 11 479,5 cité par les
    résidus de `compte-apu` y est relevé p. 83 du PDF arabe.
- [x] **`jargon_depouillement` : 1 → 0.** `site/fr/retraites/_secteur_prive.qmd` (note de lecture de
  `fig_rsna_taux_equilibre`) : « pour lesquelles aucune donnée n'a été retrouvée » devient « qu'aucune
  des deux sources ne couvre ». L'annexe de la Banque mondiale couvre 1980 et 1985-1991 ; la série de
  la caisse commence en 2000.

## Reports

- [ ] **Édition arabe, même tournure** : `site/ar/retraites/_secteur_prive.qmd` l. 691, « التي لم يتم
  العثور على بيانات لها ». À reprendre d'après le nouveau français par la session de l'édition arabe :
  le fichier est en cours chez elle (non commité le 2026-12-10). Le contrôle de jargon ne lit que le
  français.
- [x] **9 tolérances arabes levées** (2026-12-10 ; décision du même jour : le précis est archivé,
  les repères divergent, `tests/test_identite_precis.py` retiré, remplacé par
  `tests/test_dispositif_irpp.py`). Les 20 notices arabes des 9 clés (`site/ar/**/references.json`)
  sont unifiées d'après le fascicule arabe : recueil « الرائد الرسمي للجمهورية التونسية », adresse
  `…A/Ja….pdf`, pagination de l'édition arabe relevée sur le sommaire et les pages du fascicule
  (`PDFs-legislation-tunisie/PDFs/JORT/<année>/ar/`) : `lf-1978` 3845-3868, `loi68-8` 297-299
  (titre arabe « قانون عدد 8 لسنة 1968 … يتعلق بتنظيم دائرة المحاسبات », n° 11), `lfc-2008`
  4653-4665, `lfc-2014` 2183-2232, `loi82-71` 1869, `lfc-2016` 51-64, `lfc-2017` 3931-3940,
  `lfc-2018` 5180-5188, `lfc-2019` 4540-4548 (tableaux budgétaires compris). Le catalogue JORT
  donne la même pagination pour les deux langues : il n'est pas fiable pour l'édition arabe.
  `references_tolerances.yml` supprimé ; `ppg-check-references` passe sans tolérance.
- [ ] **Pour la session de l'édition arabe** : les retouches `RETOUCHES_AR` de l'ancien
  `test_identite_precis.py` ont disparu avec lui ; plus aucun contrôle de recopie verbatim. Les
  notes des 9 notices disent que leurs pages citées en texte sont celles de l'édition française.
- [x] **Recette, budget de page dépassé** (vu le 2026-12-10, limite 1 800 ko) : `fr/energie/_energie`
  2 440 ko, `fr/entreprises_publiques/_offices` 2 530, `_secteur_financier` 4 054, `_transports` 3 106,
  `fr/industrie/_industrie` 2 352. Diagnostic et correctifs (socle, **non commités**, éprouvés dans
  une copie /tmp/socle-essai) :
  1. **Style en ligne répété** sur chaque cellule des tableaux interactifs (itables) : 0,8 à 1 Mo
     par page. Nouvelle étape `styles_itables` de `socle.optimisation` (une règle CSS, rendu
     identique). Seule, elle fait passer `_energie` à 1 714 ko, `_offices` à 1 675, `_industrie` à 1 628.
  2. **Sur-citation** : une figure tracée pour une société citait toutes les sources du relevé
     (toutes sociétés) ; « L'opinion des commissaires aux comptes » de chaque banque citait 267
     documents (SOTRAPIL, Tunisair…), répétés dans la ligne Source, l'onglet Sources et la
     bibliographie. `figtools_riche.figure_tabs_md` ne cite plus que les clés de la colonne
     `source` des données affichées (`sources_restreintes_a`). Avec 1 et 2 : `_secteur_financier`
     1 904 ko (5 898 → 1 400 citations), `_transports` 1 834 ko.
  3. **Reste** ≈ 2 à 6 % au-dessus de la limite pour ces deux pages : contenu réel (≈ 0,9 Mo de
     tableaux de données). Décision humaine (2026-12-10) : les admettre à 2 000 ko par une limite
     propre à la page. Socle : `[recette] budget_pages` (motif fnmatch → ko) dans `socle.toml`, lu
     par `ppg-acceptance` (`recette.py`, testé). Repères : `socle.toml` porte les deux pages à 2 000.
  Socle commité et poussé (a1dda9b), `uv.lock` relevé. Reste à re-rendre les pages à figures sourcées (le `_freeze`
  ne s'invalide pas sur un changement de module) — attention aux SVG de ces volumes, modifiés par
  d'autres sessions.
- [x] **Golden, contenu modifié** : 11 pages `fr/*/_glossaire.html` et 4 chapitres `fr/fiscalite/`
  (`_impot_revenu`, `_impot_societes`, `_timbre_enregistrement`, `_tva`). Cela suit les modifications
  en cours de `glossaire.yml` (+7 014 lignes, non commité) et le barème IRPP (8d61a00). Régénérer
  le golden une fois ces travaux commités, pas avant.

## Clôture (2026-12-10)

- Re-rendu (accord de l'humain) : `_freeze` des 5 pages purgé, puis `ppg-assemble --volumes
  energie,entreprises_publiques,industrie --optimiser`. Poids : `_energie` 1 159 ko, `_offices` 1 388,
  `_industrie` 1 204, `_secteur_financier` 1 907, `_transports` 1 837. Recette ✓.
- Golden recapturé (346 pages, format 2), accord de l'humain avant le commit de `glossaire.yml` par
  les autres sessions : il fige l'état du glossaire non commité au 2026-12-10. La « prose perdue »
  signalée (`_energie`, `_industrie`, `_secteur_financier`) ne vient que des citations retirées : hors
  bibliographie, citations et onglets, le texte est identique au mot près à celui du 2026-12-08.
- `uv run ppg-verify-all --no-render` : **BILAN OK** (numérotation 6, non bloquant).
- [ ] Les `_freeze` et SVG re-rendus des volumes energie, entreprises_publiques et industrie restent
  non commités : ils se mêlent aux modifications en cours d'autres sessions, qui les committeront
  avec leur travail.
- [ ] Si `glossaire.yml` change encore avant d'être commité, recapturer le golden.

## Reversé du backlog du socle (D20, 20/12/2026 ; source : socle-socio-fiscal/docs/notes/a-reverser-aux-guides-2026-12-20.md)

#### 2. Divergences des `references.json`, puis `editorial_bloquant` (socle L. 938) — cible `docs/notes/backlog-verifier-tout.md`


- [ ] À reverser. Réécriture proposée par A4 : « 12 divergences (8 clés ar, 4 champs fr d'une clé) mesurées
  le 20/12 par `ppg-check-references --root tunisia` (et non 18), puis `[verifier] editorial_bloquant = true` dans
  `socle.toml` (absent au 20/12) ». **À rapprocher** de l'entrée cochée du guide (« `references_coherentes` :
  18 → 0 », par `references_tolerances.yml`) : la commande autonome compte encore 12 divergences ; vérifier si
  elle lit les tolérances avant de rouvrir.

Texte complet (socle, inchangé) :

> - [ ] **Tunisie** (session Tunisie) : 18 divergences entre `references.json` arabes
>   (`loi68-8`, `bct-ra-2024`, `lfc-2008`…`lfc-2019`, `loi82-71`, `lf-1978` : title, URL, page…) à
>   trancher, puis `[verifier] editorial_bloquant = true`. Backlog et jargon : 0 avec le nouveau socle.

## Contrôle CI non bloquant (signalé par la session policy-lab-deploy, 20/12/2026, chantier D11 du socle)

- [ ] `references` en échec dans l'étape « Contrôles du guide (ppg-verify-all --no-render) » du CI
  (run 50606320396) : « 2 nouvelle(s) référence(s) ; 76 ligne(s) connue(s), 5 baisse(s) à consigner ». Consigner
  les nouvelles références et les baisses (relancer `ppg-verify-all` en local pour la liste), puis vert. Même run :
  `editorial` passe mais compte `references_coherentes : 12`, `jargon_depouillement : 36` (cf. § 2 ci-dessus).
  Bloque le passage de l'étape en bloquant dans les huit guides : prévenir la session policy-lab-deploy une fois vert.
- [ ] D14 (socle `param_tables`) : les 6 tableaux `amen_*` du précis ne sont reproduits ni par le script tunisien
  (`openfisca_tables`) ni par le socle ; à régénérer ou retirer lors de la migration des générateurs du précis.

## Critères de palier (core#455, 30/12 ; `ppg-country criteria --online`)

- [x] Mesure du 30/12 : textes, statistiques, microdonnées, modèle, lab : déclaré 3 = proposé 3.
- [ ] Guide : proposé 2 (60/61 étapes vérifiées ; bandeaux de vérification absents). Bandeaux posés par la PR
  « bandeau-verification » (Q379 c : verification.yml vide, 254 chapitres × langue en premier jet) ; relancer
  `ppg-country criteria` après fusion ; l'étape non vérifiée (61e) reste à identifier.
- [ ] Explorateur : proposé 2, critère 3 (explorateur traduit) non mesuré par core : rien à faire.

## Niveau 2 du bandeau (Q395 a, tunisia #173, 30/12)

- [x] Plans de rattachement (6 dispositifs), registre `sources/citations-jo.yml` 50/50 vérifiées et conservées
  (sha256) ; niveau 2 (fr) : fiscalite/_impot_revenu 22/22, _impot_societes 11/11, _tva 5/5,
  retraites/_secteur_public 12/12.
- [ ] cotisations_sociales/_taux_global retenu par la concordance guide/modèle (14/16) : PST au 1996-11-22
  (guide : loi 2002-24 ; modèle : loi 60-30, même taux) ; maladie au 1996-10-01 (modèle 3,43 % / 1,32 %, dispositif
  cnss sans valeur). Aligner le dispositif cnss (`ppg-align`), puis relancer `ppg-verification --write`.
- [ ] Étape irpp « avant 1956 » (a_reconstituer, raison en commentaire) : lire au JOT les décrets du 23/12/1918
  (n° 103-104) et du 29/3/1945 (n° 32 et suivants), à l'image ou dans l'édition française (Gallica) ; aussi
  1919 et 1932 ; page JORT de la loi 89-114 art. 2. Seule cause du palier 2 du guide (`ppg-country criteria` : 60/61).
- [x] Éditions arabes (31/12, tunisia #176) : 6 plans docs/notes/<x>-ar-plan.yml ; ar au niveau 2 : avant 0, après 5
  (mêmes chapitres que fr). Reste : _taux_global fr et ar suivent le dispositif cnss (écart de valeur maladie 1996
  non bloquant, modèle annoté par openfisca-tunisia #648, 0.201.61).
- [ ] `.gitignore` : ligne canonique `**/_socle_*` (`ppg-doctor --fix`, conseil de core) à la place de la liste.

## GUI-69 : noyau redistribution sociofiscale (31/12, tunisia #179 et #178)

- [x] Socle : ppg-core 4db09db, thème clair/sombre, ppg-check-contrast 0 échec ; budget de
  correspondance-instruments porté à 3000 ko (seconde feuille de style embarquée).
- [x] Noyau déclaré (socle.toml, 22 chapitres) ; hors noyau « En préparation » (211 chapitres × langue).
- [x] Niveau 2 et plus dans le noyau : 8 → 14 chapitres × langue ; niveau 3 (chiffres concordants, Q435 b) : 0 → 14
  (_impot_revenu, _taux_global, _pensions, _secteur_public, _secteur_prive, _tva, _tva_tableaux ; fr et ar).
  11 source_checks (`gui69-source-checks-notes.md`), copies au corpus `tunisia/corpus/sources-secondaires/`.
- [x] Passe de style du noyau fr : densité 1,15 → 0,75 /1000 (`gui69-style-noyau-compte-rendu.md`) ; édition arabe
  non reprise.
- [x] Points pour les relecteurs envoyés à relations (`gui69-points-relecteurs.md`).
- [ ] 15 chapitres du noyau au niveau 1, faute de dispositif daté : _contributions_conjoncturelles, _assiette,
  _maladie, _accidents_travail, _autres_branches, _prelevements_salaires, prestations (3), _droits_consommation,
  compensation (4 : _carburants, _electricite_gaz, _produits_base, _incidence), synthese/_redistribution (incidence :
  règle de core à attendre).
- [x] (instruits le 31/12 : le guide a raison dans les deux cas, `gui69-desaccords-notes.md`) Désaccords relevés par le chercheur : CNRPS 2006-2009 (ITCEQ : employeur 8,2/8,8/9,4/10,0 % ; guide
  9,7/10,3/10,9/11,5 %) ; barème IRPP 2025 (Banque mondiale « 35 → 40 % au-delà de 50 000 D » ; guide 38 % puis
  40 % au-delà de 70 000 D) : à instruire au texte.
- [ ] `~/data/policy-guides-sources/tunisia/jort_cache.db` : fichier vide (0 o, 25/12), pas créé par cette session ;
  signalé à roadmap.
