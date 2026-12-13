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
- **Données** : migrer de `sources-afrique-ouest` vers **`../tunisia-data`** (modèle : entrée de catalogue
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
     `uv run --script ../sources-afrique-ouest/scripts/gallica_openapi.py image <ark> <vue> …` (openapi.bnf.fr ; voir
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
         Ces cas s'ajoutent à la décision humaine sur la variante corrigée. 1905 II est une ligne absente de la
         série (saut du 105 au 107) : il faut décider si on la comble, comme la fin du ch. V en 1916-1923.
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
     **Décision à prendre** : la série garde la valeur retenue même dans les 5 cas où le document retenu est fautif
     (valeurs lues, jamais corrigées) ; faut-il publier une variante corrigée ?
   - **Décisions humaines** : `retenues_debitants` (retenues sur les remises des débitants, affectées à la Société de
     prévoyance des fonctionnaires et à la caisse de secours) laissé en `monopoles` (alternative : `autres`, car c'est
     une cotisation à affectation sociale) ; « Autres impots directs » (Annuaire 1947, 0,4 à 10,9 MF) laissé en
     `autres/autres_directs`, faute de détail. Effet sous l'arrondi dans les deux cas.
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
     `data/seriescache/protectorat-recettes-articles.csv` rafraîchi (`uv run --with-editable ../tunisia-data`,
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
     (art. 3). Loi n° 88-145, art. 60 (JORT n° 87, p. 1799, `Jo08788.pdf` PDF 15, scan abîmé) : revenus agricoles
     « réalisés en 19?7 » exonérés de CPE, impôt payé en crédit d'impôt (année à lire). Localisés, non lus : 66-79
     art. 13 (1966 n° 55 p. 1788) ; 68-41 art. 10-11 (n° 55 p. 1366-1367) ; décret 69-458 (n° 57 p. 1518) ; 70-66
     art. 11-23 (n° 58 p. 1456-1457) ; 74-101 art. 22 (n° 80 p. 2915) ; 75-83 art. 10 (n° 87 p. 2853) ; 86-106 art. 17
     (n° 78 p. 1611). Décembre 1940 : sommaires des JO arabes n° 153, 155-157 sans résultat ; restent n° 152, 154 et
     janvier 1941. Restent aussi : 23 mai 1949 art. 22-25, 25 mai 1950, Djerba 1900, khodor 22 ou 29 dhou al-hijja.
     Rien de tout cela n'est encore porté au site. Avant la passe, non lus : décret du
     4 octobre 1956 (contribution additionnelle au canoun), modifications de l'impôt agricole 1966-1975 (lois n° 66-79,
     68-41, 70-66, 74-101, 75-83 ; décret n° 69-458), loi n° 84-84 art. 16, LF 1989 (loi n° 88-145) art. 60 ; régime
     des revenus agricoles de 1987 à 1989 (CPE, contribution de solidarité) ; étendue des pages de la loi n° 86-106.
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
