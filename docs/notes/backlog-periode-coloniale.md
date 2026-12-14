# Backlog — période coloniale (1881-1956) dans les repères Tunisie

Ouvert le 12/12/2026, à partir du recoupement des séries de Cogneau, Dupraz et Mesplé-Somps (JEH 2021) avec les comptes
publiés du Protectorat (travail fait dans `~/projets/sources-afrique-ouest`).

## Acquis (à ne pas refaire)

- **Licence** : D. Cogneau, mail du 08/12/2026 — reprise des séries sous CC BY-SA 4.0 en citant l'article JEH 2021
  (« Fiscal Capacity and Dualism in Colonial States ») et le dépôt openICPSR 133361, pour chaque série. Fichiers :
  `FrEmpirePubFin.xlsx`, `FrEmpirePersonnel.xlsx`, `FrEmpireMiliSub.dta` (dossier de données de la diffusion,
  `~/precis-diffusion-donnees/pieces-recues/2026-12-0{7,8}-cogneau/` ; copies dans `sources-afrique-ouest/corpus/cogneau/`).
- **Recoupement** (détail : `sources-afrique-ouest/docs/notes/cogneau-finances-coloniales.md`, § « Écarts avec les
  comptes publiés : Tunisie », et `backlog-cogneau-tunisie.md`) :
  - pas d'omission notable : impôts + monopoles de la série ≥ ch. I + II + III publiés, 1893-1935 (sauf 1924 −0,5 %,
    1925 −5,5 %) ; 190 couples année-composante sur 266 reconstitués à moins de 100 F près ;
  - **timbre et enregistrement rangés dans les monopoles** (≈ 2-10 % des impôts avant 1911, 11-25 % en 1911-1934,
    29 % en 1941 ; mutations dans les impôts jusqu'en 1903 ; chiffres vérifiés le 13/12 par deux relectures) (définition des auteurs : « various
    registration fees ») → leur `tax_revenue` sous-estime les impôts indirects ; corriger avant tout usage de structure ;
  - 1924-1925 tirées en partie du budget prévisionnel (JORT arabe) ; 1922, 1931 (en partie), 1941 : reclassements
    probables entre composantes (hypothèses) ; 1928 inexpliqué ; après 1946 la série dépasse le publié (+27 % en 1946, +30 % en 1947) ;
  - surplus côté monopoles non attribué : +1 à +5 M F (1915-1919), +9 à +16 M F (1920-1934), 1928 +61,6.
  - Note aux auteurs (version vérifiée du 13/12) = référence pour les chiffres, pas la note de travail
    (qui contenait des erreurs, p. ex. 1892).
- **Série publiée continue 1893-1955**, sourcée page par page (rapports annuels, règlements, SGT, Annuaires) :
  `sources-afrique-ouest/docs/notes/tunisie-recettes-publiees-1893-1955.csv` ; BCT 1958-1969 :
  `cogneau-ecarts-tunisie-1958-1970.csv`. Classeur de synthèse : `~/Downloads/cogneau-tunisie-recoupement.xlsx`.
- **Calendrier budgétaire** : exercices hégiriens (1891 = 1308, période normale) → année civile ; 1930 = 15 mois ;
  1931-32 = avril-mars ; 1932 = 9 mois (avril-décembre) ; 1933 : retour à l'année civile + période complémentaire ;
  1947-1955 : exercices à cheval (1948-49 = 15 mois) ; 1960 : gestion de 9 mois.
- Sources : annexe de `~/precis-diffusion-donnees/pieces-jointes/2026-12-11-cogneau/note-cogneau-tunisie-courte.md`
  (titres, années, pages imprimées).

## Emplacements possibles (repérés le 13/12, à proposer à l'humain avant d'écrire)

- **A. Sections « antécédents » existantes** des pages de fiscalité : `fiscalite/_timbre_enregistrement.qmd`
  `#sec-te-antecedents`, `_droits_douane.qmd` `#sec-dd-antecedents`, `_patrimoine_immobilier.qmd`
  `#sec-pi-antecedents` (+ `_tva.qmd` `#sec-tva-origine`). On y ajoute le Protectorat comme amont.
- **B. Page `series-longues.qmd`** (déjà : lois de règlement, recettes BCT, balance des paiements) : nouvelle
  section « Les recettes du Protectorat, 1893-1955 » + raccord BCT 1958-1969 (point 6). Identifiants stables à ne
  pas toucher (voir commentaire en tête de page).
- **C. Page dédiée** (p. ex. `periode-coloniale.qmd`) : synthèse et renvois ; risque de doublon avec A et B.
- Proposition par défaut : B pour la série + A pour chaque impôt ; C seulement si le volume l'exige.

## Décision (humain, session « période coloniale »)

- **B + A** retenus ; C écarté. B = section `{#sec-sl-protectorat}` de `series-longues.qmd`, avant
  `#sec-sl-reglement` (sources ; calendrier des exercices ; figure `fig-sl-protectorat` 1893-1955 ; raccord BCT
  1958-1969 `tbl-sl-raccord` ; encadré série Cogneau + correction timbre/enregistrement). A = amont Protectorat dans
  `#sec-te-antecedents` (d'abord), `#sec-dd-antecedents`, `_impot_revenu.qmd` l. 39 (ajouter `#sec-ir-antecedents`),
  nouvelle sous-section dans `_droits_consommation.qmd` (monopoles), `#sec-tva-origine` (taxe sur les transactions).
- **Données** : migrer de `sources-afrique-ouest` vers **`../../tunisia-data`** (modèle : entrée de catalogue
  `bct-ra-recettes-ordinaires` — saisies dans `sources/transcriptions/`, script `scripts/build_*.py`, sortie
  `data/processed/…`, entrée `catalog.yml`) les saisies `scripts/tunisie_*_saisies.csv`, `annuaire_tunisie_*`,
  `sgt_tunisie_*`, les scripts `cogneau_tunisie_*.py`, `cogneau_regles_tunisie.py`, `cogneau_recoupement_tunisie.py`,
  `tunisie_recettes_publiees_serie.py`, `tunisie_reglement_*`, et les CSV `docs/notes/cogneau-*tunisie*` +
  `tunisie-recettes-publiees-1893-1955.csv`, puis les retirer de `sources-afrique-ouest` (y laisser un renvoi).
  Reco : laisser dans `sources-afrique-ouest` l'extraction générique `cogneau_extraire.py` (tous territoires,
  sert l'Afrique de l'Ouest) ; `tunisia-data` lit le classeur Cogneau sous CC BY-SA. Les repères lisent la sortie
  via `site/fr/figures/series_longues.py`, comme la série BCT.

## État (point d'arrêt)

- Session « repères — période coloniale » ouverte puis passée en handoff avant toute écriture dans `site/` :
  backlog et note vérifiée relus ; repérage : `site/fr/series-longues.qmd` (235 lignes, sections
  `#sec-sl-reglement`, `#sec-sl-recettes`, `#sec-sl-bdp`) ; antécédents dans `fiscalite/_timbre_enregistrement.qmd`
  (794 l.), `_droits_douane.qmd` (897), `_patrimoine_immobilier.qmd` (707), `_tva.qmd` (1185).
- ~~Prochaine action : présenter les options A/B/C~~ → décision B + A (ci-dessus).
- **Migration faite** (horloge système : 2026-12-11), non commitée (git bloqué en écriture dans la session) :
  - tunisia-data : saisies `sources/transcriptions/protectorat/` (32), chaîne `scripts/protectorat/` (15 scripts +
    `cogneau_tunisie_extraire.py`) lancée par `scripts/build_protectorat_recettes.py`, sorties
    `data/processed/protectorat/` (18 CSV, dont la tranche Cogneau `cogneau-series-tunisie.csv`, CC BY-SA),
    **17 CSV reproduits octet pour octet** ; brut `data/raw/cogneau/FrEmpirePubFin.xlsx` et `data/raw/protectorat/`
    (corpus PDF 4,5 Go, déplacé de `corpus/cogneau/tunisie/`) ; fiche `sources/protectorat-finances-publiques.md` ;
    catalogue : `protectorat-recettes-publiees`, `protectorat-cogneau-series-tunisie`, `protectorat-ecarts-cogneau`,
    `protectorat-raccord-bct` (BCT 1958/59-1969 contre série ; l'exercice a/a+1 colle à l'année a+1 de la série),
    `protectorat-monopoles-cogneau` (colonne `TE_MF` = timbre et enregistrement) ; tests tunisia-data : 1 040 passés ;
    test `tests/test_protectorat_recettes.py` (rejeu complet en copie temporaire) ; notes `docs/notes/backlog-cogneau-tunisie.md`,
    `ebauche-tunisie-protectorat.md`, chaîne `docs/chaines/tunisie-reglements.md` ; `docs/notes/organisation-depots.md` § 4 et 7.
  - sources-afrique-ouest : 67 fichiers supprimés (non indexés), renvoi `docs/notes/renvoi-tunisie-vers-tunisia-data.md`,
    bandeau en tête de `cogneau-finances-coloniales.md`. Restent : `cogneau_extraire.py`, `cogneau_test.py`,
    `cogneau_ebauche_tunisie.py` (comparaison entre territoires), `engendrer_structure_tunisie.py` (hors données),
    entrées tunisiennes de `sources/registre.yml` (report : tri lors du passage aux fiches par source).
  - Clés de citation fixées dans le catalogue, à créer dans `site/fr/references.json` (étape B) :
    `rapport-situation-tunisie`, `rapports-activite-protectorat`, `jort-ar-budgets-1924-1927`,
    `douanes-tunisie-documents-statistiques`, `statistique-generale-tunisie`, `annuaire-statistique-tunisie-1940-1956`,
    `cogneau-dupraz-mesple-somps-2021`, `cogneau-dupraz-mesple-somps-2021-donnees`.
- Repères : cache rafraîchi (`data/seriescache/` : `protectorat-recettes-publiees`, `protectorat-raccord-bct`,
  `protectorat-monopoles-cogneau` + `catalog.snapshot.yml`, +142 lignes, ajouts seuls), via
  `figtools.set_entrepot(loaders.load, loaders.meta); figtools.refresh_cache(...)` (tunisia_data.loaders).
- Signalé à l'humain : horloge système au 2026-12-11 alors que ce backlog date des 12-13/12 ; dates de la migration
  écrites d'après l'horloge.
- **B fait (non commité)** : section `#sec-sl-protectorat` de `site/fr/series-longues.qmd` (avant `#sec-sl-reglement`) :
  sources, trois présentations, calendrier, figure `fig-sl-protectorat` (log, segments A/C/B, série Cogneau en tireté,
  années comblées en cercles vides), encadré Cogneau (CC BY-SA ; timbre et enregistrement : 9 exercices sur 14 à 1,5 MF
  près — 10 dans la note, qui prend le chapitre I de 1918 à la somme des articles ; reclassement dans les monopoles
  « plausible, non vérifié au détail »), `tbl-sl-raccord` (BCT 1958/59-1969, a/a+1 ; monopoles 1,45-1,72, 1,96 en 9 mois),
  tableau replié exercice par exercice. Fonctions : partie 5 de `site/fr/figures/series_longues.py` (aucun nombre en
  dur hors `SEUIL_TE_MF`, provenance republiée sans le chemin de la fiche). Identifiants stables ajoutés au commentaire
  de tête ; sous-titre et introduction élargis. 10 références ajoutées à `site/fr/references.json` (documentaliste) :
  les 8 clés du catalogue + `bct-ra-1959`, `bct-ra-1960`. Chiffres relus par un sous-agent (conformes ; ratio des
  monopoles corrigé ; fiche tunisia-data alignée sur la note : « réfutée » retiré). `socle-verifier-tout --sans-rendu` :
  tout vert après mise à jour de la seule entrée `fr/series-longues.html` de `golden/contenu.json`.
- Fichiers à commiter (repères) : `site/fr/series-longues.qmd`, `site/fr/series-longues.html`,
  `site/fr/figures/series_longues.py`, `site/fr/references.json`, `site/fr/_fig/fig_sl_protectorat.png`,
  `site/fr/figdata/fig_sl_protectorat.csv{,.yml}`, `golden/contenu.json`, `data/seriescache/protectorat-*.csv`,
  `data/seriescache/catalog.snapshot.yml`, ce backlog. tunisia-data : en plus de la migration,
  `sources/protectorat-finances-publiques.md` (§ Précautions). `local_site/` et `site/ar/series-longues.html` :
  artefacts de rendu, à ne pas commiter avec ce lot.
- **Reports de B** :
  - édition arabe : la section n'est pas dans `site/ar/series-longues.qmd` (libellés arabes prêts dans `_AR`,
    `LIB_PRES_AR`, `md_raccord`, `md_protectorat` ; relecture terminologue à faire) → `backlog-edition-ar.md` ;
  - références (documentaliste) : licence CC BY-SA non relue sur openICPSR (HTTP 403) ; `tunisie-commerce-1913/1917.pdf`
    sans ligne dans `capture.txt` (origine bnsp déduite) ; arks SGT 1927, 1929, 1936 et Annuaires 1947-1956 (sauf 1955)
    non contrôlés ; pas d'extrait local de la SGT 1939 ; `capture.txt` cite les anciennes URL Odyssée (404) → à mettre
    à jour dans tunisia-data ; éditeur de la SGT et URL du JORT arabe non lus ;
  - `source_ligne` du catalogue (`protectorat-recettes-publiees`) n'énumère ni le JORT arabe ni les Douanes.
- **A, étape 1 faite (non commitée)** : paragraphe « Le poids sous le Protectorat » dans `#sec-te-antecedents`
  (`site/fr/fiscalite/_timbre_enregistrement.qmd`) : timbre et enregistrement au chapitre II ; 14 exercices 1915-1934 ;
  2,9 MF (1915) à 73,2 MF (1931, exercice avril 1931-mars 1932) ; 10 à 20 % des recettes fiscales publiées (ch. I et II) ;
  renvoi à `../series-longues.html#sec-sl-protectorat` ; série Cogneau citée. Valeurs lues par `protectorat()` (fin de
  `site/fr/fiscalite/figures/timbre_enregistrement.py`, séries `protectorat-monopoles-cogneau` et
  `protectorat-recettes-publiees`), aucun nombre en dur. Relu par un sous-agent (recalcul depuis les saisies : conforme).
  `socle-verifier-tout --sans-rendu` : OK (golden inchangé). Fichiers : les deux ci-dessus (+ `_site/` rendu local,
  à ne pas commiter sauf usage du dépôt). Nuance non exploitée : 1918, chapitre I imprimé 13,50 MF contre 18,50 MF en
  somme d'articles (n'affecte pas les bornes).
- **Constat pour la suite de A** : les autres antécédents (douane, impôts directs, monopoles, taxe sur les transactions)
  demandent (1) des montants par article que le catalogue ne publie pas encore — les saisies existent dans
  `tunisia-data/sources/transcriptions/protectorat/` (articles du règlement : douane import, sortie, extraction
  phosphates et minerais, statistique douanière, medjba, achour, canoun, monopoles…, 1891-1934, recouvrements à
  dédoublonner entre fichiers) ; (2) l'histoire des textes (suppression de la medjba en 1913, taxe personnelle, taxe
  sur les transactions, union douanière), à établir au JORT par le juriste / documentaliste (aucune source vérifiée
  dans la note Cogneau, qui ne porte que sur les montants). Proposition : construire dans tunisia-data une série
  `protectorat-recettes-articles` (format long : exercice, chapitre, article, famille, montant, source paginée), test
  figé, puis un paragraphe de poids par section, lu par fonction, comme pour le timbre. **Validé par l'humain**
  (1 : série par article, oui ; 2 : juriste au JORT en parallèle pour l'histoire des textes).
- ~~Report : docstring de `cogneau_tunisie_monopoles.py` « hypothèse réfutée »~~ → aligné (« plausible, non vérifiée
  au détail »), non commité (tunisia-data).
- **Commits** : repères `163504b` (B + A étape 1), tunisia-data `7cd4533` (migration), sources-afrique-ouest
  `55f4392` (retrait).
- ~~Prochaine action : A, suite~~ → faite (session du 11/12, horloge système), commitée : tunisia-data `60c5ed6`, repères `83cd59b`.

### A, suite (commitée : tunisia-data `60c5ed6`, repères `83cd59b`)

- **tunisia-data** : série `protectorat-recettes-articles` (5 579 lignes, 65 exercices 1891 à 1955-56 ; un exercice =
  un document, priorité règlement > rapport le plus récent > Annuaire > SGT ; 1924 et 1935 au niveau du chapitre).
  Fichiers : `scripts/protectorat/tunisie_recettes_articles.py`, `scripts/protectorat/tunisie_recettes_familles.csv`
  (106 motifs ; ajout du motif 85 : prélèvements sur fonds de réserve hors medjba),
  `data/processed/protectorat/tunisie-recettes-articles-1891-1955{,-conflits,-controle}.csv`,
  `scripts/build_protectorat_recettes.py`, `catalog.yml`, `sources/protectorat-finances-publiques.md`,
  `tests/test_protectorat_recettes.py` (21 tests verts ; rejeu : les 18 sorties déjà versionnées inchangées).
- **Repères** : cache `data/seriescache/protectorat-recettes-articles.csv` + `catalog.snapshot.yml` (ajouts seuls) ;
  module `site/fr/fiscalite/figures/protectorat_poids.py` (douane, revenu, monopoles, transactions ; dénominateur
  « recettes fiscales, monopoles compris » = familles fiscales du titre I, hors droits de ports et retenues des
  débitants) ; paragraphes « Le poids sous le Protectorat » dans `_droits_douane.qmd` (+ régime de l'union d'après
  GATT L/559), `_impot_revenu.qmd` (« L'héritage beylical et colonial » ; phrase fausse « mejba abolie après 1864,
  puis réintroduite » retirée), `_tva.qmd` (« Avant 1955 : la taxe sur les transactions », d'après BEST n° 42),
  `_droits_consommation.qmd` (« Sous le Protectorat : les monopoles », d'après les visas du décret du 29 mars 1956) ;
  3 références ajoutées à `site/fr/references.json` (`gatt-l559-1956`, `best-1950-42-taxe-transactions`,
  `decret-1956-03-29-budget-annexe-monopoles`). Aucun nombre en dur. Chiffres relus par un sous-agent (14 valeurs
  recalculées depuis les saisies : conformes ; pages GATT et BEST, dénominateur et 3 formulations corrigés).
  `socle-verifier-tout --sans-rendu` : OK ; rendu local des 4 chapitres : OK (`_site/`, `_freeze/` : à ne pas commiter).
- **Commit** : par chemins explicites. `_droits_consommation.qmd` porte aussi un hunk d'un autre chantier (l. ~340,
  visas des décrets 91-550/551) : n'indexer que le hunk « Sous le Protectorat » (`git add -p` ou patch partiel).
- **Reports (A, suite)** :
  - série : 1916 « Droits de ports concédés » 10 675 113,02 (coquille du rapport 1924 ; 1 675 113,02 au rapport 1920),
    laissée telle quelle et portée aux conflits ; règlement arabe 1925 : articles qui ne bouclent pas sur les totaux des
    ch. II, III et V (saisie incomplète probable, à revoir à l'image) ; fin du ch. V absente pour 1916 et 1919-1923 ;
    conflits détectés par libellé seulement (rapprochement par numéro d'article à faire) ; corrections des autres
    scripts (1915, 1916) non reprises ; `retenues_debitants` et « Autres impôts directs » (1938-1946) : classement
    à revoir dans la table des familles (effet sous l'arrondi) ;
  - juriste (Gallica en 403) : décrets du 29 décembre 1913 (mejba → taxe personnelle) et du 24 décembre 1936
    (suppression de la taxe personnelle au 1er janvier 1937) connus seulement par `tunisia-data/docs/notes/
    ebauche-tunisie-protectorat.md` § 6, non relus ; décret du 25 juin 1948 : numéros d'articles divergents (26-33
    à l'image, 59-62 selon le BEST n° 30) et remplacement de la taxe de formalités non établi (les Annuaires la
    montrent jusqu'en 1955-56) ; lien entre la taxe sur les transactions et le décret du 29 décembre 1955 (JO arabe
    1955 n° 104, local, non lu) ; lois françaises des 19 juillet 1890, 19 juillet 1904, 30 mars 1928 (JORF non lu) ;
    textes de 1884, 1890, 1898, 1923 (patente), 1932 (CPE ; or la CPE figure au budget dès 1928 : texte antérieur à
    trouver), 1939 (alcools) non lus ; monopole du sel et du thé : texte fondateur introuvable ; décret du
    24 décembre 1936 (taxe de formalités) non lu ; `docs/recherches.yml` cité par les commentaires RECHERCHE absent ;
  - documentaliste : dates hégiriennes des visas du décret de 1956 à confirmer à l'image (p. 470) ; URL pist.tn
    déduite ; PDF GATT et BEST restés dans `/tmp/v` (non rangés dans tunisia-data) ; auteur de l'article du BEST ;
  - édition arabe : les 4 paragraphes ne sont pas dans `site/ar/` → `backlog-edition-ar.md` ;
  - foncier (canoun, achour, mradjas) : traité depuis, voir « À faire », point 5.

## À faire

- [x] **Déploiement débloqué (13/12, 23 h 40)** : commit `1c11dc4` (lot colonial + golden), run 49178268180 vert,
  site en ligne au niveau de `main` (« Fonds viticole » lu sur la page IRPP en ligne). Cause réelle de l'échec : le
  golden du 10/12 (`1a02deb`) avait été capturé sur une copie de travail contenant le **lot arabe non commité**
  (titres en اشتراك) ; s'y ajoutaient les glossaires et des entrées périmées (`fr/annexe-sources`,
  `entreprises_publiques/_autres_entreprises` et `_eau_communications`, dont la prose actuelle est identique au
  rendu local complet). Golden recapturé en entier (77 entrées) sur une reconstruction identique à la CI
  (`git archive HEAD` + lot, `socle-assembler` ×2, socle verrouillé `a1dda9b`). **Report → chantier édition
  arabe** : en commitant son lot indexé (glossaire par volume, اشتراك), recapturer le golden et monter le verrou
  du socle (≥ `e23e1ba`) si le mode `par_volume` l'exige.

Les points 1 à 7 de l'ancienne liste (emplacement, timbre-enregistrement, douane, impôt sur le revenu, monopoles et
taxe sur les transactions, série longue 1891-1955, références) sont faits : B et A, commits `163504b`, `83cd59b`
(repères) et `7cd4533`, `60c5ed6` (tunisia-data). Restent les reports listés plus haut, dont certains attendent une
décision humaine :

1. **Série** (tunisia-data) : revoir à l'image le règlement arabe de 1925 (ch. II, III et V) et la fin du ch. V
   (1916, 1919-1923) ; rapprocher les conflits par numéro d'article ; classer `retenues_debitants` et « Autres impôts
   directs ». La coquille de 1916 (droits de ports) reste dans les conflits sauf décision contraire.
   **Diagnostic 1925 (12/12)** : PDF = `PDFs-legislation-tunisie/PDFs/JORT/1927/ar/Ja22827.pdf` (n° 28 bis, 26 p. ; et
   non `Ja02827.pdf`, qui est le n° 28). Chaque ligne saisie est cohérente en interne (reste ant. + constaté = total ;
   total − réductions = net ; net − recouvré = reste) : l'écart vient de lignes manquantes ou de lignes entières mal
   lues. Écart total imprimé − somme des articles, par colonne : ch. II, constaté = total = net +1 240 929,92,
   recouvré +1 242 829,92, reste −1 900 (réductions et reste antérieur 0) ; ch. III, constaté = total = net = recouvré
   +2 471 680,30 (rien d'autre) ; ch. V, reste antérieur +1 011 010, constaté +19 215,58, net +1 030 215,58,
   recouvré +919 215,48, reste +111 000,10. Pistes : ch. II, art. 46 et 47 (p. 4 du PDF, bas de tableau) ; ch. III,
   art. 58 à 65bis (p. 5) ; ch. V, art. 78 (reste antérieur 2 358 862) et ordre des lignes, à comparer avec 1926 qui a
   d'autres numéros (68, 69, 72bis, 78a-b, 81, 103bis, 108bis). Scan très dégradé (encre traversante) : agrandir par
   colonne (`pdftoppm -scale-to 2400`, puis découpe PIL).
   **Relecture 1925 à l'image (12/12, agent extracteur-tableaux)** : tous les articles et les trois totaux des ch. II,
   III et V (PDF p. 3-7) concordent avec la saisie ; aucune correction, CSV inchangé, test OK (21 passed). Totaux
   confirmés par la récapitulation (p. 7) et par la SGT 1927/1929. Les écarts sont donc dans la publication : ch. II et
   V = erreurs d'addition probables (en 1926 aussi, les restes antérieurs des articles ne bouclent pas : ch. II 1 889 F,
   ch. V ~111 870 F) ; ch. III, +2 471 680,30 = probablement l'art. 58 (frappe des monnaies), imprimé vide (« ») ;
   montant à chercher dans une version française du règlement 1925 (absente de `PDFs/JORT/1927`). **Fait** (tunisia-data
   4c85366) : écarts déclarés dans `scripts/protectorat/tunisie_recettes_ecarts_expliques.csv`, statut « écart de la
   source » au contrôle (43 → 39 écarts en suspens), test figé. Lectures douteuses
   (≤ 100 F) : art. 19 recouvré (6 254 19x,23 ou 293,23), art. 46 total (,05/,15), art. 92 constaté (218/228 743,97),
   art. 85 reste ant. (41 187/41 787,78). Vu ailleurs : un article « 0 » au ch. V de la saisie 1926 (sans doute
   l'art. 70) ; IIe partie 1925, écart −11 013 sur le total (A) ; récapitulation 1925, somme des ch. I-V ≠ total imprimé.
   **Suite du 12/12 (tunisia-data, non commité à l'écriture ; 2 agents extracteur-tableaux, sondages à l'image en
   session)** : 39 → 19 écarts de contrôle.
   - **Fin du ch. V comblée** : 1916, 1919-1922 par le rapport 1923 (Gallica `bpt6k64763178` vue 204, p. 214-215 ;
     7 lignes, dont 1922 « Prélèvement sur le fonds des excédents disponibles » 6 800 000 et 1919 « Recouvrement…
     prêts de semences » 1 028 373,27) ; 1923 par le règlement arabe de 1923 (art. 113, recouvré 575 789,21 ; 0,50 F de
     défaut d'addition au rapport 1924, sous la tolérance). 1919, 1920, 1922, 1923 bouclent. Les p. 228-229 du rapport
     1924 manquent à la numérisation Gallica.
   - **Écarts déclarés « écart de la source »** (`scripts/protectorat/tunisie_recettes_ecarts_expliques.csv`, valeurs
     laissées telles qu'imprimées) : 1903 I (art. 4, f 2.539.483,56 pour 2.639.483,56), 1903 III (total imprimé +540),
     1904 III (art. 101, f 227.966,26 pour 527.966,26), 1914 II (art. 103, f 1.162.000 pour 1.662.000 : **vérifié à
     l'image en session**), 1915 I (art. 1, 3.914.371,22 pour 3.944.371,22), 1921 (remplacement militaire 927 620,20,
     même chiffre aux rapports 1922, 1923, 1924, contre « A reporter » : écart +599 950,20), 1916 (coquille des ports,
     +9 000 000). **Douteux** : 1905 I (−243 456,03, ch. III incomplet, déduit du rapport 1907) et 1905 II
     (−98 936,44, ligne omise non localisée) : à confirmer sur une autre copie.
   - Saisie 1926 : l'« article 0 » du ch. V (cotisations temporaires indigènes) est imprimé sans numéro (guillemet «,
     relu à l'image, PDF p. 5, entre les art. 67 et 68) : numéro vidé dans la saisie ; net nul, sans effet.
   - Test `tests/test_protectorat_recettes.py` : statuts 1914, 1919-1923 et nombre d'écarts (19) figés ; docstring et
     table `CHOIX` de `tunisie_recettes_articles.py` mises à jour. Reste à corriger hors de ce chantier : la docstring
     de `cogneau_tunisie_1915_1923.py` dit encore 1923 « aucune autre source ».
   - **Restent 19 écarts** : 1892 I +5 494 ; 1895 I +600 ; 1896 I +810 ; 1900 III −0,50 ; 1906 III +0,20 ; 1909 I −100 ;
     1910 (I/I −0,10, I/II −100 000, I/III +1, I/V +94 950, II +8 000) ; 1929 I/V et I −38 777,92 ;
     1934 I/II et I +100 000 ; 1934 III +59 976 350,75 (total imprimé partiel ?) ; 1950-51 I/I et I +577,4/577,6 MF.
   - **1925 IIe partie (12/12, agent extracteur-tableaux, non commité)** : l'écart −11 013 est dans le total de la
     section III (ch. II) ; art. 134-153 relus à l'image (PDF p. 8-9), conformes à la saisie ; excédent du total cohérent
     dans toutes les colonnes (reste ant. +10, constaté +11 013,10, réductions +10,10, recouvré +11 013) : ligne omise
     probable, déclarée « écart de la source » (`tunisie_recettes_ecarts_expliques.csv`) ; test : 17 écarts (une autre
     session a relu 1934 III en parallèle, saisie odyssee non commitée).
   - **Accès aux images** : `gallica.bnf.fr` renvoie 403 (Cloudflare) ; passer par l'API officielle
     `uv run --script ../../sources-afrique-ouest/scripts/gallica_openapi.py image <ark> <vue> …` (openapi.bnf.fr ; voir
     `tunisia-data/docs/chaines/tunisie-reglements.md`). Cache rendu durable le 12/12 : `~/.cache/gallica/` (325 Mo,
     ALTO + images de ~55 documents ; `/tmp/gallica` n'en est plus qu'un lien). Pistes non suivies : Google Books `s8URAAAAYAAJ` (année non vérifiée),
     miroir MEAE `bibliotheque-numerique.diplomatie.gouv.fr`.
   - **Suite du 13/12 (tunisia-data, non commité ; 2 agents extracteur-tableaux, 1929 et 1934 vérifiés à l'image en
     session)** : 19 → **1 écart**. Aucune valeur de saisie changée : toutes les lignes relues sont conformes à
     l'imprimé. 1934 III : total imprimé recodé en total de la IIe section (`T3-S2`), le titre III n'ayant pas de total
     général imprimé. Déclarés « écart de la source » dans `tunisie_recettes_ecarts_expliques.csv` : 1895 (Medjba) et
     1896 (Khodors), corrigés par la nomenclature 1902 ; 1900 III (art. 7, g) ; 1906 III (art. 113 § 2) ; 1909 I
     (art. 79 bis) ; 1910 I/I, I/II (−99 999,95), I/III, I/V (+94 950), II (+8 000), défauts d'addition non localisés,
     identiques au rapport 1911 pour I et II ; 1925 II (ligne omise probable, section III) ; 1929 V (art. 116 =
     répétition de l'art. 117, 163 600 attendus) ; 1934 II (art. 45 imprimé 36 854 170,28 pour 36 754 170,28) ;
     1950-51 I/I (+577,4 MF, Annuaire 1955 p. 157, non résorbable). Test : seul écart ouvert figé = 1892 I.
     **Reste** : 1892 I (+5 494,15 ; scan archive.org bitonal ; contre-source à chercher : rapport 1894 s'il reprend
     1892) ; 1905 I/II à confirmer sur une autre copie ; 1910 : rapport 1911 non relu pour III, V et IIe partie ;
     1934 p. 811 (0,04 F) non relue.
   - **Session suivante (après le relais du 13/12 ; tunisia-data et repères, non commité)** : **0 écart ouvert** (327 contrôles).
     - **1892 I résolu** : la copie Gallica en couleur du rapport 1893 (`bpt6k64604199` vues 118-119, p. 116-117) se lit
       nettement mieux que le scan archive.org. 4 erreurs de saisie corrigées : Medjba 4 726 845,19 → 4 726 345,19 ;
       Khodors 61 747,88 → 61 747,83 ; droits de ports 38 794,16 → 33 794,16 ; Habous 25 460,29 → 25 466,29. Reste
       +0,10 sous la tolérance. `cogneau_tunisie_1891_1893.py` (défaut 0,10) et le test sont mis à jour.
     - **1910** (agent extracteur-tableaux ; ligne de l'emprunt revérifiée à l'image en session) : le rapport 1911
       (`bpt6k6477149v` vues 206-214) reproduit les articles et les totaux des ch. III et V, et le total du ch. II
       (relu pour 9 articles seulement, vue 205 non relue). IIe partie : l'emprunt de 75 millions vaut 17 005 000 au
       rapport 1910 (vue 256) et 17 000 000 au rapport 1911 (vue 212). 5 000 F de l'écart de +8 000 viennent donc d'une
       coquille de 1910 ; 3 000 F restent non localisés. La valeur de 1910 est gardée ; les notes sont mises à jour.
       Piste : rapport 1912 ou compte définitif de 1910. L'agent signale hors périmètre, pour 1908 ch. V au rapport
       1911, un total de 2 899 065,02 en page contre 2 992 065,03 à la récapitulation (p. 241).
     - **1895** : total 24 735 312,50 relu à l'image (rapport 1897 vue 161, p. 157), de même que 1896 (24 378 431,46).
     - **1934 p. 811** (PDF 811-812, p. 804-805) : les 19 recouvrements sont conformes et chacun vaut prévision ±
       différence imprimée ; le total « en plus » boucle. Le total imprimé des recouvrements (127 752 029,34) est inférieur
       de 0,04 à la somme des lignes : défaut d'addition. Les centimes du total « en moins » sont coupés au pli.
     - **1923 douanes à l'importation** : la récapitulation du JORT (PDF p. 6) et la Statistique générale de la
       Tunisie 1925 (`bpt6k9105650k` vue 213, p. 189 ; tableau par chapitre 1915-1924) donnent le total du ch. II de 1923,
       89 680 807,68, identique au rapport 1924. L'écart porte donc sur la ventilation avec les articles de la p. 4
       manquante. Il reste indéterminé : Gallica n'a le JOT que pour 1883-1887, HathiTrust répond 403, et la Statistique
       générale ne donne que les totaux de chapitre (1922 = `bpt6k9105649x` ; 1923 et 1924 introuvables par `voisins`).
     - **Reste** : 1905 I/II (aucune autre copie) ; 1923 (p. 4 du n° 14 bis) ; 3 000 F de 1910 II ; défauts non
       localisés de 1910 II, III et V (rapport 1912 ?).
     - **Session du relais 13/12 bis (agent extracteur-tableaux ; chiffres décisifs vérifiés en session, à l'image ou
       par l'OCR)** : le rapport 1912 (`bpt6k6506085c`, vues 262-272, p. 284-305) reprend 1904-1912 ligne par ligne,
       selon la nomenclature de 1913.
       - **1910 localisé.** Alcool 1 253 656,51 (vue 263, à l'image) contre ,56. Le total du ch. II est trop fort
         de 100 000, reportés depuis le ch. V : phosphates 678 613,80 (vue 263, à l'image) contre 673 613,80, et eau
         potable des municipalités 28 381,40 (vue 268) contre 28 331,40. IIe partie : routes 21 483,20 (vue 271)
         contre 24 483,20, soit les 3 000 F ; deux lignes à ±5 F se compensent.
       - **1905 comble.** Art. 106, Sahel en eau potable : imprimé « » » au règlement, il vaut 98 936,44 aux
         rapports 1910 (vue 258) et 1912 (vue 272). Ch. III : rapport 1912, vue 265 (ports concédés 252 256,03,
         Journal officiel 6 618,75).
       - **1923 non résolu.** Aucune source par article : le rapport 1925 ne détaille pas 1923, et la Statistique
         générale 1925 ne donne que les totaux. La SG 1923-1924 est absente de Gallica (on passe de
         `bpt6k9105649x`, édition 1922, à l'édition 1925).
       - **Effet sur la série.** Aucune valeur n'est changée, puisque la série garde le document retenu ; seules
         les notes de `tunisie_recettes_ecarts_expliques.csv` (1905 I et II, 1910 I/II, I/V, II) sont complétées.
         1905 II est une ligne absente de la série (saut du 105 au 107). Variante corrigée et comblement : voir
         « Décisions humaines instruites » (D3, D4).
       - **Hors périmètre (non traité).** Rapport 1912, colonne 1910 : total de la Ire partie inférieur de 3 000 à la
         somme de ses chapitres. Rapport 1911, 1908 ch. V : 2 899 065,02 en page contre 2 992 065,03 à la
         récapitulation.
     - **Reste du point 1** : 1923 douanes à l'importation (seule piste : un autre exemplaire du JORT n° 14 bis de
       1925, hors IORT et Gallica).
       **Vérifié le 13/12 (session ter)** : le catalogue JORT n'a aucun fascicule français pour 1925. Le seul autre
       fascicule du 17/02/1925, `Ja01425` (n° 14 ordinaire, 12 p., SHA 2f26c560…), a été vu à l'image : du texte
       courant, sans tableau, donc pas le règlement. Pour 1923, le conflit reste diagnostiqué « indéterminé » (série : rapport 1924, dont le total boucle). Le point 1 est
       clos tant qu'on n'a pas d'exemplaire physique (Archives nationales de Tunisie, BnF en salle, CADN Nantes).
       Tunisia-data `6eda88a`, repères `b89c87c`.
   - **Décisions humaines instruites (13/12)** (chiffres vérifiés dans `data/seriescache/protectorat-recettes-articles.csv`
     et `site/fr/fiscalite/figures/protectorat_poids.py`) :
     - **D1. `retenues_debitants`** (retenues sur les remises des débitants, affectées à la Société de prévoyance des
       fonctionnaires et à la caisse de secours ; décret du 16 décembre 1890, caisse de secours du 16 juillet 1909 ;
       exercices 1905-1934, 29 exercices) : de 0,24 à 1,34 % du titre I, au plus 5,2 % de la famille monopoles.
       Laissé en `monopoles`. Pour le statu quo : le document range ces lignes au chapitre des monopoles, et la série
       suit le classement du document. Pour le passage en `autres` : c'est un prélèvement à affectation sociale (une
       cotisation), pas un produit du monopole. Effet sur repères : nul, car `HORS_FISCAL` (`protectorat_poids.py`)
       l'exclut déjà du dénominateur fiscal et de `PRODUITS_MONOPOLES`. Recommandation : statu quo dans la série, et
       documenter l'exclusion déjà faite.
     - **D2. « Autres impots directs »** (Annuaire 1947, 1938-1946, 3 exercices, 0,4 à 10,9 MF) : de 0,05 à 0,22 % du
       titre I, laissé en `autres/autres_directs`. Pour le statu quo : aucun détail dans le document, le ranger
       ailleurs serait une conjecture. Contre : la famille `autres` n'est pas dans `FISCALES`, si bien que ces impôts
       sortent du total fiscal de repères ; le biais est de 0,2 point au plus (l'ancienne mention disait « effet sous
       l'arrondi »). Alternative : créer une famille « directs_non_ventiles », comptée dans le fiscal. Recommandation :
       statu quo, avec une note. Le lien avec le foncier manquant de 1938-1946 (point 5 c) n'est pas établi.
     - **D3. Variante corrigée** pour les cas où le document retenu est fautif ; la série garde la valeur imprimée
       (valeurs lues, jamais corrigées). Cas avec une correction lue à l'image dans un autre document : 1916 droits de
       ports concédés, 10 675 113,02 imprimés contre 1 675 113,02 au rapport 1920 (+9 MF, soit 12,3 % du titre I) ; ce
       poste est en `douane/maritime`, donc hors du fiscal de repères, mais il fausse tout total brut. Autres cas : 1903
       art. 4, 1915 taxe personnelle × 2, 1895 Medjba (600 F), 1905 I (−243 456), 1910 (I/II −100 000, I/V +94 950,
       II +8 000). Cas sans correction possible : 1921 ch. V (+599 950), 1925 (−4,63 MF, dont art. 58, monnaies,
       imprimé vide), 1950-51 ch. I (+577,4 MF, 2,5 % du titre I, sans ligne identifiable). Pour la variante : les
       totaux bouclent, et les utilisateurs de totaux bruts ne sont pas trompés (1916 surtout). Contre : la série cesse
       d'être « valeurs lues seulement » ; il faudrait deux colonnes et une source par correction ; le gain est nul
       pour les mesures actuelles de repères. Recommandation intermédiaire : ne pas toucher `montant_F` ; ajouter des
       colonnes facultatives `montant_corrige_F` et `source_correction`, remplies uniquement quand la bonne valeur est
       lue à l'image dans un autre document ; ne rien remplir pour 1921, 1925 et 1950-51.
     - **D4. 1905, art. 106** (Sahel, eau potable) : imprimé « » » au règlement ; il vaut 98 936,44 aux rapports 1910
       (vue 258) et 1912 (vue 272), et l'écart 1905 II (−98 936,44) s'annule exactement. Pour : un précédent existe, la
       fin du ch. V 1916-1923 comblée depuis le rapport 1924 ; la valeur est lue à l'image, deux fois, et le total
       boucle. Contre : on mélange deux documents dans un même exercice, alors que la ligne est vide dans le document
       retenu. Recommandation : combler, avec une source explicite, par cohérence avec le précédent ; ce cas peut aussi
       entrer dans la colonne de D3.
     - **Décisions prises par l'humain le 13/12 : recommandations suivies (D1 et D2 statu quo ; D3 voie intermédiaire ; D4 comblé).**
       **Appliqué (non commité) :**
       - **D4.** `tunisie_reglement_1905_saisies.csv`, art. 106 : colonne f_recouvrements = 98 936,44, note « COMBLÉ … » ;
         colonnes b, c et e vides (non lues). Ligne 1905 II retirée de `tunisie_recettes_ecarts_expliques.csv` : la section
         boucle, le contrôle 1905,II passe en « boucle ».
       - **D3.** `tunisie_recettes_articles.py` écrit `montant_corrige_F` et `source_correction`, remplies depuis les
         conflits diagnostiqués `impression_retenue` (4 lignes : 1895 Medjba, 1903 achour des céréales, 1915 taxe
         personnelle, 1916 droits de ports concédés) ; `montant_F` inchangé ; la chaîne échoue si une correction ne trouve
         pas sa ligne. Test `test_variante_corrigee_et_1905_comble` (23 tests OK). Notice `catalog.yml` (caveats) et fiche
         `sources/protectorat-finances-publiques.md` (§ Précautions) mises à jour ; la « lacune » de la fin du ch. V,
         périmée, est complétée.
       - **Repères.** Instantané `data/seriescache/protectorat-recettes-articles.csv` et `catalog.snapshot.yml`
         rafraîchis ; mesures de `protectorat_poids.py` identiques à 4 décimales. `socle-verifier-tout --sans-rendu` :
         tout vert sauf `references` (3 fichiers de `local_site/` d'autres chantiers).
       - **Reste (reports de D3)** : document retenu fautif mais non versé dans la colonne, faute d'appariement ligne à
         ligne vérifié : 1910 (alcool, phosphates, eau potable, routes ; rapports 1910 et 1912) et 1905 I (ch. III, ports
         concédés 252 256,03 contre art. 33 = 8 800). À ajouter par une table manuelle de corrections, si on le souhaite.
         **Décision humaine (13/12, suite) : statu quo** (les deux cas restent expliqués en note, hors colonne corrigée).
   - **Revue des remarques sur Cogneau (13/12, œil neuf)** :
     - **1950-51, ch. I.** Note de l'écart expliqué et note de `cogneau_recoupement_tunisie.py` harmonisées en une
       hypothèse non confirmée : salaires (1 291,8, hors tendance entre 540,9 et 947,9 ; à 714,4 le chapitre boucle, sans
       être une coquille simple) ; vigne (317,8 contre 92,9 et 105,2), aussi hors tendance ; Cogneau et al. : total des
       directs à +0,5 % du total imprimé et à −12,3 % de la somme des postes, impôts « modernes » exacts en 1948-49 et
       1951-52, inférieurs de 624,0 (ils désignent les salaires sans fermer le chapitre). Effet sur repères nul (foncier
       1950-51 : 3,78 % ; 3,88 % si corrigé ; ni minimum ni maximum).
     - **Pré-1947.** Les recoupements avec Cogneau prennent les totaux de chapitre, pas les articles fautifs : 1916, 1921,
       1925, 1905 et 1910 ne changent aucune remarque ; la règle « constates » de 1916 n'emploie pas le 10,7 MF erroné.
     - **1918, ch. I : coquille de la SGT**, relue à l'image. Les SGT 1925 (p. 189, f213 ; p. 204, f768) et 1927 (p. 202,
       f230 et f754) impriment 13.502.378,93, non 18 ; le total général imprimé, 115.996.425,65, ne boucle qu'avec
       18.502.378,93 (règlement de 1918) : pas une erreur d'OCR. Phrase de `site/fr/series-longues.qmd` devenue « 1918 à une
       coquille de la *Statistique générale* au chapitre I, que démentent le règlement de l'exercice et le total général de
       la *Statistique générale* elle-même », sans nombre en dur.
       **Reports** : section absente de `site/ar` (déjà au `backlog-edition-ar.md`) ; `golden/contenu.json` de
       `fr/series-longues.html` à mettre à jour au prochain rendu.
       **Question ouverte (humain, cohérence avec D3)** : porter la correction 18,50 dans la série publiée
       (`protectorat-recettes-publiees`, colonne corrigée) ? Pour : 1918 retrouvé dans le recoupement
       timbre-enregistrement (10 exercices sur 14 au lieu de 9). Contre : figure et comptes du site changeraient (EC, TE).
       **Décision humaine (13/12, suite) : statu quo**, 18,50 non porté dans la série publiée.
   - **Conflits entre documents (13/12, tunisia-data, non commité ; agent controleur-tableaux, relecture à l'image)** :
     63 → **60 conflits, tous diagnostiqués**. La chaîne lit `scripts/protectorat/tunisie_recettes_conflits_diagnostic.csv`
     et ajoute les colonnes `diagnostic` et `preuve` au fichier des conflits ; les écarts ≤ 1 F sont étiquetés « centimes »
     sans relecture. Le test interdit un conflit sans diagnostic. Répartition : centimes 28, reclassement 22
     (dont les 20 de 1926 : même total du titre I, 338 677 500,69, entre le JORT 48 bis = `Ja24828` et l'Odyssée ;
     1900 art. 51 ; 1923 taxe personnelle, art. 1 bis au JORT), impression du document retenu 5 (déjà déclarés
     aux écarts expliqués : 1895 Medjba, 1903 art. 4, 1915 taxe personnelle × 2, 1916 droits de ports), impression de
     l'autre document 4 (1903 art. 11, 1904 et 1906 art. 14, 1918 art. 41). Saisies corrigées (rapports 1920 et 1924,
     chiffres abîmés) : 1913 sels 970 785,95 → 970 735,95 ; 1916 alcool 1 431 456,52 → 1 434 456,52 ; 1915 V art. 90
     516 200 → 516 300.
     **Reste** : 1923 douanes à l'importation (+10 465,65) indéterminé, car la p. 4 (fin du ch. II) et la p. 14 manquent au
     PDF `Ja21425` (autre exemplaire à chercher ; le catalogue MCP jort-tunisie, consulté, n'en connaît qu'un, de même
     SHA-256 que la copie locale, e2e9265d…, 21 p., n° 214 du 17/02/1925 : chercher hors IORT, p. ex. Gallica ou l'édition française) ; total de 1897 pour 1895 (24 735 312,50) non relu à l'image. → **session suivante** : 1895 relu ; 1923 cherché sans succès (voir « Session suivante »).
     **Variante corrigée** (5 cas où le document retenu est fautif) : voir « Décisions humaines instruites » (D3).
   - **Décisions humaines** (`retenues_debitants`, « Autres impots directs ») : voir « Décisions humaines instruites »
     (D1, D2).
2. **Juriste** — passe du 12/12 (agent juriste, vérifié à l'image en session sauf mention) :
   - **Fait** : décret du 29 décembre 1955 (14 joumada I 1375), JO arabe n° 104, p. 2576-2580 (`Ja10455.pdf`, p. 2576 =
     PDF 90) : art. 34 (p. 2580) abroge les art. 62 à 81 du décret du 23 mai 1949 (taxe sur les transactions), art. 35 :
     effet au 1er janvier 1956. Nouvelle entrée `decret-1955-12-29-taxe-production` (`site/fr/references.json`, sans URL :
     fascicule iort.tn, pas de copie pist.tn) ; phrase ajoutée dans `_tva.qmd` (« Avant 1955 »). Art. 18 (5 %) et 22
     (2,5 %) lus par le juriste seul.
   - **Fait** : décret du 25 juin 1948, art. 26 relu à l'image (JO arabe 1948 n° 55, p. 28) : « وفي مقابلة ذلك عوض معلوم
     الموجبات القمرقية المحدث بالأمر المؤرخ في 24 ديسمبر 1936 بمعلوم اطلق عليه نفس الاسم … حسب القيمة 1 في المائة » : la
     taxe de formalités de 1936 n'est pas supprimée mais remplacée par un droit **du même nom** (1 % ad valorem, chiffre
     peu net) ; le même article abolit la taxe de luxe et la taxe à la production (art. 82 à 102 du décret du
     30 décembre 1947) et d'autres droits. Cela explique sa présence aux Annuaires jusqu'en 1955-56 et sa durée jusqu'en
     1988 (`_droits_douane.qmd`, l. 39 : précision possible, non portée, fichier d'un autre chantier). Les « art. 59-62 »
     du BEST n° 30 restent inexpliqués (autres articles du même décret ?).
   - Décret du 24 décembre 1936 (JO arabe 1936 n° 104, `Ja10436.pdf`) : p. 2, art. 1 supprime la taxe personnelle
     (الاستيطان) et abroge les décrets des 20 et 29 décembre 1913, 30 décembre 1914, 24 décembre 1921 ; art. 27-28 (p. 5)
     créent le « أداء الموجبات القمرقية » (juriste seul ; taux non lu).
   - **Reste** : décret du 29 décembre 1913 (texte ; seul l'avis du 3 janvier 1914 le cite) ; lois françaises du
     19 juillet 1890, 19 juillet 1904, 30 mars 1928 (JORF non lu ; 1928 = union douanière partielle, cf. GATT L/559) ;
     textes de 1884, 1890, 1898, 1923, CPE d'avant 1932, 1939 ; Gallica et HathiTrust en 403 (Cloudflare).
3. **Documentaliste** — **fait** le 12/12 : p. 470 du JOT 1956 n° 26 lue à l'image (vérifiée en session) :
   « 4 djoumada I 1308 » (et non « 1 dioumada »), « 23 safar 1316 » ; 1308 confirmé par le calendrier ; URL pist.tn
   identique octet pour octet au scan local. Note de `decret-1956-03-29-budget-annexe-monopoles` corrigée. BEST n° 42 :
   aucun auteur attesté (note complétée). **Reste** : sommaire du n° 42 et table annuelle 1950 du BEST (BnF, IREMAM),
   catalogues SUDOC, WorldCat, Persée. Astuce : PDF Cinumed `Best/Pdf/AAAA-NNN-<id>.pdf`, identifiants séquentiels dans
   un numéro, énumérables (répertoire en 403) → à verser au guide de recherche de tunisia-data. (PDF GATT et BEST
   copiés le 11/12 dans `tunisia-data/data/raw/protectorat/` : `gatt-l559-1956.pdf`,
   `best-1950-42-taxe-transactions.pdf`, hors git.)
4. **Édition arabe** des 4 paragraphes → `backlog-edition-ar.md`.
5. **Foncier** — **fait** (option D) : sous-section `#sec-irpp-foncier-protectorat` de `_impot_revenu.qmd` (poids lus
   par `foncier()` de `protectorat_poids.py` ; lignée des textes jusqu'à la loi de finances pour 1987) ; renvoi depuis
   `finances_locales/_impots_immeubles.qmd` ; références ajoutées à `site/fr/references.json` :
   `fornacciari1954-impots-fonciers` (BEST n° 87, avril 1954), `loi-1958-114-impot-olives`,
   `loi-1962-71-impot-agricole` ; `lf-1987` (déjà dans `caisses/references.json`) fusionnée et alignée dans les deux
   fichiers (pages « 1611, 1630 »). Lois de 1958, 1962 et 1986 relues par OCR des fascicules pist.tn (image seule).
   Anomalie alfa 1951-52 levée : 1 483,1 MF imprimé à l'Annuaire 1955 p. 157, et la colonne boucle sur le total du
   chapitre I (5 703). Reports :
   - **Série** (tunisia-data) : (a) Annuaire 1955 p. 157, exercice 1950-51 : la somme des articles du chapitre I fait
     4 546,4 MF, le total imprimé 3 969 (écart 577,4 dans le document ; saisie conforme à l'image) ; (b) SGT 1939 p. 88,
     exercices 1936-1937 : le poste « Propriété non bâtie (canouns mradjas khodors achours vigne et bétail) » est
     classé `canoun` au lieu de `mixte` (contourné dans `foncier()` par le libellé) ; (c) 1938, 1945, 1946 (Annuaire
     1947, classement de 1947) : ni vigne ni maraîchères, alors que l'impôt sur la vigne date du décret du 21 mai 1931
     (selon la LF 1987, art. 17) et que les postes reparaissent en 1947 — classement à vérifier.
     **Session suivante (non commité)** : (a) déjà déclaré (écarts expliqués, 1950-51 I/I). (b) **fait** : règle
     « ^propriete non batie » passée de l'ordre 330 à 205, avant celle du canoun (`tunisie_recettes_familles.csv`) ;
     1936-1937 en `mixte`. (c) **vérifié** : l'Annuaire 1947 (p. 166, PDF p. 90) ne garde au ch. I que les canouns
     et le bétail. On y lit 15,9 MF en 1938 et 80,1 en 1945, contre 22,8 et 90,0 MF de « propriété non bâtie » à
     l'Annuaire 1940-1946. Le total général est pourtant le même (795,6 en 1938 ; 3 215,2 contre 3 215,3 en 1945) :
     le reste du foncier est porté hors du ch. I, dans des lignes non identifiées. Repères : `foncier()`
     (`protectorat_poids.py`) écarte désormais aussi 1938, 1945 et 1946 ; `apres_premier` passe de 1938 à 1947 et
     `apres_min` de 1,96 à 2,16 (« 2 % » dans les deux cas). Une phrase est ajoutée à `_impot_revenu.qmd` (« Pour
     les autres (1938, 1945 et 1946)… ») → à traduire pour l'édition arabe (`backlog-edition-ar.md`). Instantané
     `data/seriescache/protectorat-recettes-articles.csv` rafraîchi (`uv run --with-editable ../../tunisia-data`,
     `figtools.refresh_cache`) : 1892, `mixte` 1936-1937, fin du ch. V 1916-1923 ; aucune autre valeur citée ne
     change (comparaison avant/après de `douane`, `foncier`, `monopoles`, `revenu`, `transactions`).
     Question de la ligne de rangement (vigne, taxe de contrôle sur les céréales, mradjas, khodors en 1938-1946) :
     **relu à l'image** (Annuaire 1947 p. 166-167, PDF p. 90, ch. I à V et note). Aucune ligne ne les nomme. La
     note dit seulement « un nouveau classement des recettes a été introduit ». Le reste (6,9 MF en 1938, 9,9 en
     1945) ne peut se trouver que dans des lignes globales : « Autres impôts indirects » (ch. II : 9,8 / 17,1 / 13,5),
     ch. III « Taxes pour formalités, autorisations ou contrôles administratifs » (4,5 / 4,2 / 7,9), ou « Autres
     produits » (ch. IV). L'imputation n'est pas lisible, et la décision d'écarter ces 3 exercices est maintenue. La
     saisie (`annuaire_tunisie_1947_p166_saisies.csv`) est conforme à l'image (ch. III 1938 = 4,5 ; pdftotext lit
     4,0 à tort). Clos.
   - **Juriste** : textes d'avant 1956 connus par le seul BEST (Fornacciari 1954) — décrets du 22 janvier 1894 (ou
     22 décembre : la loi n° 62-71 écrit « 22 décembre 1894 (15 rejeb 1311) », or 15 rejeb 1311 tombe en janvier),
     2 et 9 juillet 1894, 3 juillet 1895, 17 novembre 1897, 8 décembre 1901, 28 octobre 1903, 31 décembre 1910,
     21 décembre 1918, 28 décembre 1926, 30 décembre 1927, 26 décembre 1935, décembre 1940 (19 selon la loi n° 62-71 et
     le BEST p. 42, 21 selon le BEST p. 40 : le texte écrit « Un décret de décembre 1940 »), 23 mai 1949 (art. 21-25), 25 mai 1950 ; seule
     l'édition arabe (al-Raïd) est locale, sans OCR. Origine beylicale de l'achour et du canoun non documentée ;
     texte de la fusion de Djerba (1900) non identifié. **Passe juriste du 12/12** (juriste seul, non relu à l'image) :
     décret du 4 octobre 1956 (28 safar 1376), JORT n° 81 du 9 octobre 1956, p. 1359-1360 (`Jo08156.pdf`, PDF 3-4) :
     contribution additionnelle au canoun des oliviers, 100 F par arbre, perçue par quarts sur 4 ans ; vise les décrets
     du 22 janvier 1894 (15 rejeb 1311, imprimé « 1391 ») et du 28 octobre 1903 (8 chaabane 1321, canoun à la dîme des
     huiles). Loi n° 84-84, art. 16 (JORT 1984 n° 79, p. 2952) : impôts sur la vigne, les céréales et les olives
     ramenés à 3 % ; vise le décret du 21 mai 1931 (art. 1), le décret du 23 mai 1949 (art. 21), la loi n° 58-114
     (art. 3). **Lus le 13/12 (OCR des fascicules locaux, puis image pour 1974 et 1988 ; vérifié en session)** :
     - **Loi n° 66-79, art. 13** (JORT 1966 n° 55, p. 1788, PDF 4) : nouvel art. 13 § 2 de la loi n° 62-71 ; délai de
       reprise de 3 ans pour les omissions partielles, 5 ans pour les omissions totales.
     - **Loi n° 68-41, art. 10** (n° 55, p. 1366-1367, PDF 4-5) : nouveaux art. 7 et 11 de la loi n° 62-71 ;
       livre-journal des assujettis, des intermédiaires et des acquéreurs, retenue à la source par l'acquéreur,
       déclaration d'existence, remise gracieuse des amendes.
     - **Décret n° 69-458 du 30 décembre 1969** (n° 57, p. 1518, PDF 20) : collecte de l'impôt agricole par retenue
       sur les marchés (régisseurs, adjudicataires des droits de marché, collecteurs agréés).
     - **Loi n° 70-66 (LF 1971), art. 11-23** (n° 58, p. 1456-1457, PDF 4-5), titre « Fiscalité agricole » :
       - vigne 6 % (décret du 21 mai 1931) ;
       - céréales 6 % pour le blé, l'orge, l'avoine et le riz, 4 % pour le lin, le maïs et le sorgho (décret du
         23 mai 1949) ;
       - olives 6 % à partir de la campagne 1971-72 (loi n° 58-114) ;
       - impôt agricole 3 %, avec un tarif par animal adulte (cheval, mulet, porc 0,420 D ; bovin 0,275 ;
         chameau 0,190 ; ovin 0,140 ; caprin 0,100) ;
       - art. 15 : déductibles de la patente ;
       - art. 16-23 : option pour l'impôt sur les bénéfices agricoles à compter du 1er janvier 1971, au taux de
         15 % (art. 21), les impôts sur les produits formant un acompte déductible reportable 5 ans (art. 20),
         avec un livre d'inventaire et un registre exigés (art. 19 et 23).
     - **Loi n° 74-101, art. 22** (n° 80, p. 2915, PDF 7, lu à l'image) : nouvel art. 9 de la loi n° 62-71,
       contentieux devant les commissions de conciliation et de taxation d'office (code de la patente, art. 59-63).
     - **Loi n° 75-83, art. 10** (n° 87, p. 2853, PDF 3) : nouvel art. 9 § II de la loi n° 62-71 (procédure,
       art. 58-63 du même code).
     - **Loi n° 88-145 (LF 1989), art. 60** (n° 87 des 30-31 décembre 1988, p. 1799, PDF 15, lu à l'image ; scan
       abîmé) : revenus agricoles « réalisés en 19·7 » exonérés de la CPE. L'alinéa 2 dit « l'année 1987 », donc
       1987 ; l'impôt payé à ce titre devient un crédit d'impôt.
     - 86-106 art. 17 : non relu ; déjà cité au site sous `lf-1987`. 84-84 art. 16 : reste lu par le juriste seul.
     - **Porté au site (non commité)** : `site/fr/fiscalite/_impot_revenu.qmd`, paragraphe « Après
       l'indépendance », deux phrases : LF 1971 (`@lf-1971`, art. 11 à 23) et LF 1989 (`@lf-1989`, art. 60).
       Entrée `lf-1989` ajoutée à `site/fr/references.json` (copie de `caisses/references.json`, pages alignées
       « 1799, 1808 » dans les deux fichiers, note complétée).
     - **Trouvés le 13/12 (agent juriste ; points marqués « vérifié » relus à l'image en session, le reste par le juriste seul)** :
       - **Décret du 19 décembre 1940** (20 dhou al-qi'da 1359, formule de clôture vérifiée), « أمر علي يتعلق بإحداث موارد
         جبائية جديدة », JO arabe n° 153 du 21/12/1940 (`1940/ar/Ja15340.pdf`, PDF 2-9) : la date est le 19, le 21 est
         celle du fascicule. 64 articles, effet au 1er janvier 1941 (art. 64). P. 4 (vérifié) : art. 11 abroge les décrets
         des 15 avril et 21 décembre 193? (année peu lisible) et l'art. 4 du décret du 2 janvier 1938 (réductions du
         canoun des oliviers ; le canoun demeure) ; art. 12 **supprime le canoun des mradjas** (abroge le décret du
         28 décembre 1926 et l'art. 2 du décret du 2 janvier 1938 ; restes de 1940 et antérieurs dus) ; art. 13 crée
         le **canoun des arbres fruitiers** (toute la Régence sauf Djerba ; 1 F agrumes, 0,50 F abricotier, pêcher, etc.,
         0,25 F amandier, figuier, caroubier ; oliviers et dattiers exclus). Art. 22 et 24 (juriste seul) : khodor partout
         sauf Djerba, 50 F/ha irrigué, 20 F/ha en sec.
       - **Décret du 23 mai 1949** (budget 1949-50), JO arabe n° 42 du 25/05/1949 (`1949/ar/Ja04249.pdf`), art. 21 au JO
         p. 1174 (PDF 11, vérifié) : **impôt sur les céréales et légumineuses** (الأداء على الحبوب والبقول) créé à
         **1,50 %** du prix de base, sur les produits achetés aux producteurs ou exportés (blé, orge, avoine, fèves,
         lentilles, lin, sorgho, etc.). Art. 22-24 : retenue par l'acheteur, sanctions, contrainte ; art. 25 abroge le
         décret du 26 décembre 1935 et ses modifications (juriste seul). Art. 19 (arbres fruitiers) et 20 (modifie
         l'art. 14 du décret de 1940) vus sur la même page. Pas de vigne aux art. 21-25.
       - **Décret du 25 mai 1950** (budget 1950-51), JO arabe n° 42 du 26/05/1950 (`1950/ar/Ja04250.pdf`, doubles
         pages), JO p. 1223 (PDF 9, vérifié) : art. 34, canoun des oliviers assis sur la récolte et non plus par pied,
         par étapes, avec le recensement des oliviers ; art. 35 modifie l'art. 1 du décret du 21 mai 1931 (impôt sur les
         vignes ; 160 F par hl de vin, juriste seul) ; art. 36 remplace l'art. 21 de 1949 : **2,50 %** blé, orge, avoine,
         **1,50 %** fèves, lentilles, lin, sorgho, etc. ; art. 37 taxe de 10 % sur l'alfa.
       - **Conséquence** : les 6 % et 4 % de la LF 1971 viennent d'un texte postérieur à 1950 (à chercher, 1951-1970).
         L'achour n'est dans aucun de ces trois textes (piste : décret du 26 décembre 1935, abrogé en 1949).
         **Porté au site (non commité)** : `_impot_revenu.qmd`, deux phrases (1940 après le décret de 1926 ; taux 1949-1950
         et assiette du canoun en 1950) ; 3 entrées `decret-1940-12-19-ressources-fiscales`, `decret-1949-05-23-budget`,
         `decret-1950-05-25-budget` dans `site/fr/references.json` (sans URL). Reports : édition arabe de ces deux phrases
         (à verser à `backlog-edition-ar.md`, fichier indexé par un autre chantier) ; intitulés exacts de 1949 et 1950
         non relus ; golden de `fr/fiscalite` au prochain rendu.
     - **Trouvés le 13/12, 2e passe juriste** (corpus `~/projets/PDFs-legislation-tunisie/PDFs/JORT/`, abrégé `…/` ;
       « vérifié » = relu à l'image en session) :
       - **Décret du 26 décembre 1935** (29 ramadan 1354), « أمر علي في إحداث معاليم جبائية جديدة وإبطال بعض أداءات
         دولية », Raïd n° 104 du 27/12/1935, p. 8-13 (`…/1935/ar/Ja10435.pdf`, PDF 6-11). P. 8 (PDF 6, vérifié) :
         art. 1, l'impôt spécial sur les exploitations de Djerba (décret de 1924) réduit de 20 % ; art. 2, **l'achour
         sur le blé et les légumineuses supprimé à compter de la récolte 1936** (« ابتداء من صابة سنة 1936 فإن أداء
         العشر الموظف على القمح والبقول قد ألغي »), abrogeant le décret du 31 décembre 1910 et ses modificatifs
         (1917-1932) et ceux des 21 mars 1919 et 27 mai 1924 ; restes de 1935 et antérieurs dus. Juriste seul :
         art. 17 (p. 10, PDF 8), « droit de contrôle » sur céréales et légumineuses (0,50 F/q orge, 1 F autres grains,
         1,25 F farine, 1,50 F un 4e produit illisible) à l'exportation, l'importation et la mouture ; effet au
         1er janvier 1936 (art. 34). C'est sans doute ce droit que l'art. 25 de 1949 abroge (déduction non relue).
       - **Loi n° 58-11 du 10 mars 1958** (18 chaabane 1377), JORT n° 20 des 11-14/03/1958, p. 246 (`…/1958/fr/Jo02058.pdf`,
         PDF 2, vérifié) : nouvel art. 21 du décret de 1949, impôt sur les céréales et graines de lin, **5 %** blé,
         orge, avoine ; **5 %** riz ; **3 %** lin, [maïs, marge rognée] et sorgho, hors décime de l'art. 13 du décret du
         30 juin 1956 ; art. 2, « légumineuses » remplacé par « graines de lin ». Puis **LF 1971 (loi n° 70-66),
         art. 12** : 6 % / 4 % (OCR, juriste) ; art. 11, vigne fixée à 6 %. Indice d'absence d'étape 1958-1971 :
         arrêté du 27/10/1970 (JORT n° 49, p. 1426, PDF 12) ne vise que 1949 « modifié par la loi n° 58-11 » (OCR).
         **Étapes 1951-1952 trouvées (13/12, 3e tour, relues à l'image ; repérage par OCR tesseract ara)** :
         - **Décret du 24 moharrem 1371 / 25 octobre 1951** « يتضمن تنقيح ميزان سنة 1951-1952 », JO arabe n° 86 du
           26/10/1951 (`…/1951/ar/Ja08651.pdf`), intitulé p. 1914 (PDF 6), art. 7-12 p. 1921 (PDF 13) : art. 9, céréales
           **2,50 % → 5 %** (blé, orge, avoine), **1,50 % → 3 %** (fèves, lentilles, lin, القطانية, maïs, jelbana, pois
           chiches) ; art. 8, **vigne 160 → 260 F/hl** ; art. 10 cultures maraîchères (2 000 F/ha irrigué, 600 F sec) ;
           art. 11 khodor de Djerba doublé ; art. 12 bétail. L'arrêté de 1956 écrit « 25 moharem » : le JO imprime 24.
         - **Décret du 9 dhou al-qa'da 1371 / 31 juillet 1952** (droit de douane sur le riz), JO arabe n° 67 du
           19/08/1952 (`…/1952/ar/Ja06752.pdf`), p. 1491-1492 (PDF 5-6) : art. 2, **riz 5 %**, 3 % pour les autres
           (fèves, lentilles, lin, القطانية الصفراء, sorgho, jelbana, pois chiches) ; art. 3, obligation des acheteurs
           étendue au riz. Il date le décret de 1950 du « 8 شعبان 1369 (27 ماي 1950) » : 27 probable coquille (25).
         - Donc la loi n° 58-11 **ne relève pas** les taux (5 %/3 % depuis 1951) : elle réécrit l'article et retire les
           légumineuses. Le palier vers 6 %/4 % est bien la LF 1971.
         **Porté au site (non commité)** : `_impot_revenu.qmd` (phrase 1951-1952 après celle de 1950 ; phrase 58-11
         corrigée « en gardant ses taux ») ; `references.json` : `decret-1951-10-25-budget-rectificatif`,
         `decret-1952-07-31-riz`, note de `decret-1950-05-25-budget` complétée (8 chaabane 1369).
         **Reste** : vigne 1951-1971 et décime de 1956 → **traité le 13/12, 5e tour** (ci-dessous) ; édition arabe de la phrase 1951-1952 → `backlog-edition-ar.md` ; golden
         `fr/fiscalite/_impot_revenu.html` au prochain assemblage. Phrase « Un décret de décembre 1940 scinde… » fusionnée
         (13/12) dans celle du décret de 1940 (impôt sur les cultures maraîchères attribué à Fornacciari).
         **Vigne 1951-1971 et décimes (13/12, 5e tour ; repérage OCR tesseract, puis tout ce qui suit relu à l'image
         sauf mention)** :
         - **Décret du 7 chaabane 1374 / 31 mars 1955** (budget ordinaire 1955-56), JO arabe n° 26 du 1er avril 1955
           (`…/1955/ar/Ja02655.pdf` ; **pas de JO français 1955 au corpus**), intitulé p. 588 (PDF 4), art. 17 p. 591
           (PDF 7) : modifie les art. 1-2-3-8 du décret du 21 mai 1931 ; art. 1 (nouveau) : « الاداء على الكروم » =
           **5 % de la valeur du vin à la production**, valeur moyenne fixée chaque année par arrêté du directeur des
           Finances (raisins : 2 hl de vin pour 3 hl). Fin du F/hl (160 → 260 F en 1951).
         - **Arrêtés annuels** (valeur moyenne, pas taux) : 16/07/1956, n° 62 p. 1074, **4 000 F/hl** (récolte 1956) ;
           05/09/1962, n° 47 p. 1098, **4,700 D/hl** ; 07/12/1970, n° 55 p. 1645, **3,814 / 3,964 / 4,260 D/hl** (récoltes
           1966-1967-1968). Celui de 1970 vise encore « en dernier lieu l'article 17 du décret du 31 mars 1955 » : taux
           de 5 % inchangé jusqu'à la LF 1971. Non lus : 1957 n° 11 p. 112 ; 1958 n° 72 p. 884 ; 1959 n° 47 p. 994 ; 1960
           n° 42 p. 1177 ; 1961 n° 39 p. 1233 ; 1963 n° 45 p. 1377 ; 1966 n° 36 p. 1277 ; 1967 n° 45 p. 1309 ; 1971 n° 24
           p. 663 (série des valeurs moyennes à compléter si utile).
         - **Décret du 30 juin 1956**, JOT n° 52 des 29-30 juin 1956, **art. 13 p. 886** (PDF 4) : impôts fonciers de
           l'exercice 1956-57 et suivants majorés d'un décime (canouns oliviers, palmiers, arbres fruitiers ; vigne ;
           céréales et légumineuses ; cultures maraîchères ; khodor ; bétail ; alfa).
         - **Décimes généraux** : LF 1965 art. 8 (1964 n° 66 p. 1568, décime au 1er janvier 1965) ; LF 1968 art. 7
           (1967 n° 55 p. 1648, demi-décime au 1er janvier 1968, « tarifs globaux ») ; LF 1969 art. 7 (1968 n° 55
           p. 1364, décime au 1er janvier 1969, « tarifs globaux ») : tous listent olives, impôt agricole, vigne, céréales.
         - **LF 1971 art. 11** (1970 n° 58 p. 1456, image) : vigne « fixé à 6 % ». La loi ne parle pas des décimes (OCR
           du fascicule : aucun « décime » ni « majoration » hors frais de poursuites) : **question ouverte**, le 6 % est-il
           un taux global absorbant les décimes de 1956-1969, ou s'y ajoutent-ils encore ? À chercher : instruction ou
           note de la DGI, LF 1972 et suivantes, ou budget voté (tableau A) pour voir si les décimes subsistent.
           **Réponse partielle (13/12, 6e tour)** : le **demi-décime de 1968 subsiste**. LF 1981 art. 38 (1980 n° 78
           pp. 3279-3280, PDF 9-10, image) : produit du demi-décime « appliqué aux tarifs globaux » (LF 1968 art. 7)
           transféré du titre 2 au titre 1 et à la CGC, dont la part vise olives, impôt agricole, **vigne**, céréales ;
           LF 1984 art. 49 (1983 n° 86 p. 3379, PDF 11, image) : mêmes quatre impôts, produit au budget ordinaire
           dès le 1er janvier 1984. Le 6 % de 1971 n'absorbe donc pas ce demi-décime. **Reste ouvert** : sort des
           décimes de 1956, 1965 et 1969 (aucune trace dans les LF 1972 et 1973 : OCR complet des pp. 1723-1734 de
           1971 n° 57 et 1855-1866 de 1972 n° 52 ; le tableau A n'isole pas les décimes). Piste : catalogue « décime »
           ne renvoie qu'aux LF 1965, 1968, 1969, 1981, 1984 ; vérifier la LF 1987 art. 17 (suppression) pour le sort
           des majorations. Porté au site : phrase après la LF 1971 (`_impot_revenu.qmd`), notes de `lf-1981` et
           `lf-1984` complétées. Édition arabe de la phrase → `backlog-edition-ar.md`.
           **Fait (13/12, 7e tour)** : reports d'édition arabe versés à `backlog-edition-ar.md` (bloc « vigne et
           décimes ») ; rendu complet (`uv run socle-verifier-tout`, depuis le venv du dépôt : celui du socle n'a pas
           `nbformat`) ; entrée `fr/fiscalite/_impot_revenu.html` seule mise à jour dans `golden/contenu.json`
           (renumérotation 2.1.2 → 2.1.6 due à `#sec-irpp-foncier-protectorat`). Écarts golden restants, hors chantier :
           `fr/annexe-sources.html` (titre « Autres / non rattaché (37) »), `fr/entreprises_publiques/_autres_entreprises`
           et `_eau_communications` (prose perdue) → à voir par leurs chantiers.
         - **Loi n° 62-71** : ne remplace pas l'impôt sur la vigne (LF 1965, 1968, 1969 et 1971 listent les deux à part ;
           LF 1971 art. 20 les range tous comme acompte de l'impôt sur les bénéfices agricoles).
         - **Porté au site (non commité)** : `_impot_revenu.qmd`, phrase vigne 1951/1955 (fin du § 1940-1955), phrases
           décime 1956 + arrêtés 1956/1970 (tête d'« Après l'indépendance ») et décimes 1965-1969 (avant la LF 1971) ;
           `references.json` : `decret-1955-03-31-budget`, `decret-1956-06-30-budget`, `arrete-1956-07-16-vigne`,
           `arrete-1970-12-07-vigne` ajoutés ; notes de `loi64-59-lf1965` (page → 1568), `loi67-57-lf1968` (page → 1648)
           et `lf-1969` complétées. Reports : édition arabe de ces phrases → `backlog-edition-ar.md` ; golden
           `fr/fiscalite` au prochain assemblage ; URL pist.tn des 3 fascicules contrôlées le 13/12 (206) ; JO français de 1955 absent de pist.tn (404), `decret-1955-03-31-budget` reste sans URL.
         **Fait (13/12, 8e tour ; tout relu à l'image)** :
         - **Sort des décimes** : LF 1987 art. 17 (1986 n° 78 p. 1611, PDF 3) supprime les quatre impôts (vigne, céréales,
           olives, impôt agricole) sans date d'effet propre ni mention des décimes. **Aucun texte trouvé** qui supprime
           à part les décimes de 1956, 1965 et 1969 (catalogue « décime » : LF 1965, 1968, 1969, 1981, 1984 seulement) :
           ils tombent de fait avec l'impôt en 1987 ; entre 1971 et 1987, leur maintien n'est attesté que pour le
           demi-décime de 1968. **Reste ouvert (faible priorité)** : instruction DGI ou rôle d'imposition montrant la
           liquidation effective (décimes 1956/1965/1969 sur le 6 %) ; non trouvée au JORT.
         **Fait (14/12, suite 12 ; OCR tesseract fra, montants relus à l'image)** : dernier passage au catalogue
         (« décimes », « majoration impôt vigne », « centimes additionnels », « impôt agricole », « tarifs globaux ») :
         rien de nouveau sur les décimes. Arrêtés annuels de valeur moyenne postérieurs à la LF 1971, visas lus :
         - 27/02/1978 (1978 n° 19 p. 627, PDF 13) : vise l'art. 1er du décret du 21/05/1931 « et notamment l'article 17
           du décret du 31 mars 1955 » ; valeur moyenne **6,900 D/hl** (récolte 1975) et **7,400 D/hl** (1976).
         - 22/08/1987 (1987 n° 60 p. 1043, PDF 7) : vise le décret de 1931 « notamment l'article 16 de la loi n° 84-84 »
           (LF 1985) ; **15,400 D/hl** pour la récolte **1986**. Indice (inférence, non écrit dans le texte) : la LF 1987
           art. 17 laisse liquider la récolte 1986.
         Aucun des deux ne vise les décimes : **question close côté JORT**, le sort des décimes de 1956/1965/1969 sur le
         6 % reste indéterminé (seule source possible : instruction DGI ou rôles, hors JORT). Site inchangé.
         Arrêtés non lus (valeur moyenne seulement, série à compléter si utile) : 26/11/1976 (récolte 1974, n° ? p. 2912) ;
         17/01/1979 (1977, p. 294) ; 24/01/1980 (1978, 1980 n° 11 p. 502) ; 31/01/1981 (1979, p. 208) ; 12/03/1982 (1980,
         p. 634) ; 18/02/1983 (1981, p. 504) ; 06/07/1984 (1982, p. 1555) ; 23/03/1985 (1983-1984, 1985 n° 26 p. 484) ;
         10/09/1986 (1984, 1986 n° 50 p. 1015).
         - **LF 1985 art. 16** (1984 n° 84-84, JORT n° 79 p. 2952, PDF 4) : vigne, céréales, olives « ramenés à un taux
           uniforme de 3 % » (vise l'art. 1er du décret du 21/05/1931, l'art. 21 du décret du 23/05/1949, l'art. 3 de
           la loi 58-114). Série du taux vigne : 160 F/hl → 260 F/hl (10/1951) → 5 % (31/03/1955) → 6 % (LF 1971) →
           3 % (LF 1985) → supprimé (LF 1987).
         - **Fonds viticole** : décret du 29/03/1956 (1956 n° 26 p. 472, PDF 4), surtaxe à taux annuel par arrêté commun
           Finances-Agriculture ; 15 F/hl récolte 1956 (arrêté 23/07/1956, n° 62 p. 1074) ; suspendue récoltes 1966-1968
           (arrêté 26/03/1971, 1971 n° 15 p. 361, PDF 7) ; 15 millimes/hl récoltes 1970-1971 (arrêté 27/12/1973, 1973
           n° 50 p. 2234, PDF 18) ; affectée à l'Office du vin au 1er/01/1971 (LF 1971 art. 31, p. 1458, PDF 6) ;
           supprimée à compter de la campagne 1975 (LF 1978 art. 14, 1977 n° 86 p. 3601, PDF 5 ; art. 15 supprime aussi
           la contribution au Fonds de soutien de la viticulture, loi 64-23). Arrêtés 1972-1974 (1975 n° 3 p. 98 ; 1976
           n° 10 p. 367 ; 1976 n° 72 p. 2852) non lus.
         - **Arrêté du 17/12/1973** (1973 n° 48 p. 2170, PDF 10) : valeurs moyennes 6,600 et 5,600 D/hl (récoltes 1970-1971) ;
           vise encore l'art. 17 du décret de 1955. Arrêtés suivants (catalogue, non lus) : 1974 n° 78 p. 2796 (1972) ;
           1976 n° 7 p. 269 (1973) ; 1976 n° 74 p. 2912 (1974) ; 1978 n° 19 p. 627 (1975-76) ; 1979 n° 7 p. 294 ;
           1980 n° 11 p. 502 ; 1981 n° 7 p. 208 ; 1982 n° 18 p. 634 ; 1983 n° 14 p. 504 ; 1984 n° 42 p. 1555 ;
           1985 n° 26 p. 484 ; 1986 n° 50 p. 1015 ; 1987 n° 60 p. 1043 (récolte 1986, dernière).
         - **Porté au site (non commité)** : `_impot_revenu.qmd` (arrêté 1973 et Fonds viticole après les arrêtés vigne ;
           LF 1971 art. 31 et LF 1978 art. 14 après la LF 1971 ; LF 1985 art. 16 avant la LF 1987) ; `references.json` :
           5 entrées (`decret-1956-03-29-fonds-viticole`, `arrete-1956-07-23-fonds-viticole`,
           `arrete-1971-03-26-fonds-viticole`, `arrete-1973-12-27-fonds-viticole`, `arrete-1973-12-17-vigne`), notes de
           `lf-1971`, `loi77-81-lf1978`, `loi84-84-lf1985` (page 2952 ajoutée), `lf-1987`, `arrete-1956-07-16-vigne`
           complétées. Reports : édition arabe → `backlog-edition-ar.md` ; golden `fr/fiscalite/_impot_revenu.html` à
           régénérer ; URL pist.tn des 5 fascicules contrôlées le 13/12 (206, application/pdf). Corpus : `…/<année>/fr/Jo<NN><AA>.pdf`.
       - **Djerba, décret du 30 mars 1900** (29 qa'da 1317), Raïd n° 29 du 12 hijja 1317 (« 29 mars الأعجمي و 11 أفريل »,
         donc 11 avril 1900), 1re page (`…/1900/ar/Ja02900.pdf`, PDF 1, double page, moitié gauche, vérifié sauf la
         date du 30 mars) : « في شأن استخلاص الأداء على الخضر وعلى عشر الزيوت والحبوب بجزيرة جربة » ; vise le décret
         du 11 chawwal 1316 (21 février 1899, recensement des propriétés de l'île) ; art. 1, khodor, dîme des huiles
         et dîme des grains assis dès 1900 sur le zmam issu du recensement de 1899. Le canoun des dattiers n'y
         figure pas (contredit la note Fornacciari de `references.json` : à corriger).
       - **Khodor de Djerba : 22 dhou al-hijja 1261 = 22 décembre 1845**. Le décret de 1900 (vérifié) vise « الأمر
         المؤرخ في 22 حجة 1261 وفي 22 دسمبر 1845 الصادر في توظيف أداء الخضر بجربة », comme celui de 1926. La loi
         n° 62-71 arabe, art. 14 (JORT arabe 1962, p. 1967, `…/1962/ar/Ja06462.pdf`, PDF 3, vérifié) écrit « 29 ذي
         الحجة 1261 (22 ديسمبر 1845) » : coquille sur le quantième. Même article : décret de 1940 daté « 19 ذي القعدة
         1359 », alors que sa formule de clôture lue porte le 20 (à trancher) ; décret du 21/12/1918 (17 rabi I 1337)
         « إحداث أداء على الحيوان ».
       - **Porté au site le 13/12 (non commité)** : `_impot_revenu.qmd`, puce khodor réécrite (1845, décret de 1900, dattiers
         attribués à Fornacciari seul), référence primaire ajoutée à la phrase de 1935, phrase loi n° 58-11 en tête
         d'« Après l'indépendance » ; 3 entrées `decret-1900-03-30-djerba`, `decret-1935-12-26-ressources-fiscales`,
         `loi-1958-11-impot-cereales` dans `site/fr/references.json` (sans URL). Reports : édition arabe de ces phrases
         → `backlog-edition-ar.md` (autre chantier) ; golden `fr/fiscalite` au prochain rendu ; date de clôture du
         décret de 1900 (30 mars) à relire ; phrase « Un décret de décembre 1940 scinde… » (fin du § 1919-1940)
         redondante avec la phrase de 1940 placée plus haut, à fusionner.
     - Non relu à l'image : décret du 4 octobre 1956 (contribution additionnelle au canoun). Décrets 1951-1952 : lus (voir plus haut).
     **Avancé** (lu à l'image, al-Raïd 1926 n° 105, p. 2, décret du 23 joumada II 1345 = 28 décembre 1926) : le
     décret de 1926 vise le canoun « des oliviers et dattiers » du 15 rejeb 1311 = **22 janvier 1894** (la date « 22
     décembre 1894 » de la loi n° 62-71 française est donc une coquille), le khodor de Djerba du 22 décembre 1845
     (22 dhou al-hijja 1261 ; la loi n° 62-71 arabe, art. 14, écrit 29 dhou al-hijja, à vérifier), les mradjas du
     Cap-Bon (1er chaâbane 1286 = 6 novembre 1869) et de Sfax (12 ramadan 1294 = 20 septembre 1877), et le décret du
     13 juillet 1899 sur le recouvrement des impôts directs. Il crée à compter du 1er janvier 1927 le « canoun des
     mradjas » sur tout le pays sauf Djerba (mradjas de 1869 et 1877 abrogés, art. 8). La loi n° 58-45 (JORT 1958
     n° 25, p. 323, OCR) est lue : art. 15 à 17, canoun des oliviers, des dattiers, des arbres fruitiers. PDF du Raïd rangé hors git :
     `tunisia-data/data/raw/protectorat/raid-1926-105-canoun-mradjas.pdf`.
   - **Édition arabe** de la sous-section → `backlog-edition-ar.md`.
   - Glossaire : achour, canoun, mradjas, khodor n'ont pas d'entrée (`glossaire.yml`, tenu par un autre chantier).

## Garde-fous

- Citer les sources publiées (page imprimée), pas le classeur ; données Cogneau : citer JEH 2021 + openICPSR 133361.
- Dépôt partagé : ~1 600 changements non commités d'autres sessions → ne commiter que ses propres chemins.
- `uv sync --all-extras` ; `socle-verifier-tout --sans-rendu` avant commit.

13/12/2026 — Nettoyage du backlog : D1-D4 portées (décisions prises, état appliqué), revue Cogneau et coquille SGT 1918 ajoutées, point juriste (OCR agricole) précisé ; 0 retrait, 1 resserré, 0 renvoyé ; question 1918 laissée à l'humain.
13/12/2026 — Nettoyage du backlog : point 5 « Juriste » : lois 66-79, 68-41, 70-66, 74-101, 75-83, 88-145 et décret 69-458 passés en « lus le 13/12 », OCR « en cours » retiré ; 0 retrait, 1 resserré, 0 renvoyé.
