# Backlog repris du précis — remunerations-cotisations-caisses

> **ARCHIVÉ (GUI-09, 27/12/2026).** Lacunes de source suivies dans les chapitres (`<!-- TODO (documentaliste) -->`) ;
> entrées encore utiles reversées dans `backlog-reprises-precis-gui09.md`. Ne plus alimenter ce fichier.

> **Correctif du 2026-12-05.** La section « À porter depuis le précis » de ce fichier est incomplète : l'agent s'est fié aux dates de commit. La liste qui fait foi est `precis-a-porter.tsv` (diff `676ed354` → `origin/master` du précis : 84 fichiers modifiés de volumes déjà portés, 208 fichiers nouveaux).


Source : `docs/notes/backlog-precis-herite.md`, lignes 1491-2219 (Rémunérations publiques ;
Cotisations sociales ; Les caisses de sécurité sociale). Trié le 2026-12-05. Les numéros de
ticket repères viennent de `docs/notes/precis-tickets-transferes.tsv` (aucun des tickets #1-#44
du précis n'est cité nommément dans cette plage : aucune conversion de numéro n'a été nécessaire).

## Ouvert

### Rémunérations publiques — dirigeants d'entreprises publiques

- [ ] Liste de la catégorie exceptionnelle (art. 2, décret n° 2015-2217) et arrêtés de classement :
  aucun texte identifié, probablement non publiés, à demander à la Présidence du gouvernement ou
  à la DG tutelle des EP (hérité l. 1504).
- [ ] Décret n° 2006-242 et modificatifs (2009-188, 2010-24, 2010-215), décret n° 2009-187 :
  absents de l'index, probablement non publiés ; date du 2006-242 incertaine (2 ou 12 octobre) ;
  fascicules 2006-2010 non parcourus en entier (hérité l. 1508).
- [ ] Circulaire n° 04 du 10 mars 2021 (dirigeants EP) : introuvable en ligne, à obtenir hors JORT
  (hérité l. 1522).
- [ ] Liste nominative des « banques publiques » (décrets n° 2013-4953 et 2015-968) : non établie,
  à obtenir (hérité l. 1523).
- [ ] Montants des dirigeants EP en dinars constants de 2015 : colonne à ajouter ; aucune
  revalorisation trouvée depuis 2015 ; effectifs par catégorie et coût budgétaire : aucune source
  (hérité l. 1529-1531).
- [ ] Zotero : sept notices de dirigeants EP à verser ou corriger (hérité l. 1533).
- [ ] Visa « décret n° 78-588 » (coquille probable dans la circulaire n° 78-45) et décret
  n° 75-524 du 1er août 1975 (abrogé par le 78-885) : régime à lire (hérité l. 1520).

### Régime indiciaire

- [ ] Grille des traitements de base : transcrite à l'image (décrets n° 97-1832 et 2007-268) mais
  pas encore engendrée en paramètres (25 niveaux par sous-catégorie) (hérité l. 1545).
- [ ] Grille depuis le 1er avril 2007 (Q3) : aucun texte postérieur cité, aucune recherche
  formelle menée pour confirmer qu'elle est inchangée (hérité l. 1551).
- [ ] Dates d'effet des lois n° 83-112 et n° 97-83 à vérifier, fascicule de 1983 à relire
  (hérité l. 1556).
- [ ] Classement du régime 2016 comme étape ou rupture (Q0) : reste à trancher par l'architecte
  (hérité l. 1560).
- [ ] Fiches de recherche `r-epa-regime-propre` et `r-indemnite-residence` : une seule passe par
  titres faite le 8 octobre 2026, plein texte non parcouru (hérité l. 1563).
- [ ] Hypothèse de reclassement d'ouvriers en catégorie D (2024, ~13 500 agents) non attribuée à
  une source : à documenter avant de l'affirmer (hérité l. 1568).
- [ ] Code des collectivités locales : lecture de l'édition arabe sur le régime des élus/agents
  encore à faire, sans conclure par simple recherche de mots (hérité l. 1573 et l. 1836).
- [ ] Outillage des tableaux d'augmentations (`tbl-ri-ige-textes`, `tbl-ri-augmentations-textes`) :
  toujours faits main, à remplacer par un rendu généré depuis `scripts/augmentations.py`
  (hérité l. 1576).
- [ ] Partition en trois tableaux de la grille : vérifier à l'annexe du décret n° 97-1832 que la
  grille de 1998 l'a déjà (hérité l. 1581).
- [ ] Date du 1er février 1959 de `tbl-cnrps-retraite` : antérieure à la loi n° 59-18, qui n'énonce
  pas de date d'effet pour son art. 5 (hérité l. 1584).

### Masse salariale, PIB et séries

- [ ] Rupture du numérateur de la masse salariale en 1996 et 2000 : cause (dépenses reclassées)
  non identifiée ; marquage des ruptures sur `#fig-masse-salariale-ratios` à faire côté entrepôt
  (hérité l. 1589).
- [ ] Rapports extérieurs sur la masse salariale/PIB : base du PIB de la revue de dépenses
  publiques de la Banque mondiale (2020) non relevée ; part de 14,1 % en 2019 (Min Fin/presse) non
  tracée faute de source (hérité l. 1636).
- [ ] Catalogue de l'entrepôt : `ins-pib-base-2015-2010-2020` manque aux `sources` de
  `masse-salariale-ratios` ; `caveats` techniques à remplacer par un texte lecteur (hérité l. 1648).
- [ ] Autres volumes non conformes aux règles PIB-par-base (rendement fiscal, CNSS 1990-2004,
  retraites, finances locales) : non touchés, à reprendre (hérité l. 1653).
- [ ] Séries à construire/verser dans l'entrepôt : effectifs et masse salariale par régime,
  dépenses de défense, effectifs du secteur financier public, figures F1 (indemnité de
  magistrature), F2 (crédits votés), F3 (SIPRI), F4 (effectifs armées) ; substituer des sources
  tunisiennes officielles au FMI/Banque mondiale (hérité l. 1668-1672, l. 1829).

### Régime statutaire autonome et corps particuliers

- [ ] Section budgétaire : figure F2 à la place des tableaux, figures F3 (SIPRI) et F4 (IISS) ;
  totaux des tableaux C/ت des LF 2020-2026 encore à lire à l'image ; rapports sur le budget
  2015-2021 et 2026, et recrutements prévus 2023, à obtenir (hérité l. 1668-1676).
  → repères #11 (suivi dans backlog-precis-herite l. 2293, « régimes spéciaux du secteur public »).
- [ ] Textes de grilles/statuts encore à lire ou océriser : décrets n° 81-55, 81-56, 83-118,
  83-1191 (magistrature) ; décrets n° 2006-1155 à 1157, 1166, 1169 (statuts 2006) ; permanence de
  l'indemnité de magistrature entre 2002-2009 et après 2011 : aucun texte trouvé (hérité l. 1677).
- [ ] Diplomates/enseignants-chercheurs : arrêtés annuels de représentation par pays à obtenir ;
  sens des tranches de l'indemnité de recherche (280/280/290 D) non tranché par le texte, muet
  (hérité l. 1715, l. 1731).
- [ ] Emplois fonctionnels : procédure de retrait depuis l'abrogation de l'art. 9 du décret
  n° 2006-1245 — texte non identifié (hérité l. 1726).
- [ ] Taille du chapitre régime indiciaire : proche de 20 000 mots, prévoir un chapitre séparé
  « Recruter et faire partir » si le seuil de 25 000 est franchi (hérité l. 1749).

### Fonctions politiques

- [ ] Indemnité parlementaire : sort du décret n° 83-681 après abrogation du décret-loi n° 60-9 par
  la LF 1989 ; antécédents des gouverneurs 1957-1976 non recherchés (hérité l. 1741).
- [ ] Décret n° 2015-658 (indemnité, JORT n° 53 de 2015) : fichier local corrompu, à rechercher sur
  pist.tn (hérité l. 1743).
- [ ] Textes fixant l'indemnité des députés depuis 1989/ARP/assemblées 2022-2024, rémunération des
  membres du gouvernement, budget des missions « Assemblée » et « Présidence du gouvernement » :
  à obtenir (hérité l. 1744).

### Régime conventionnel et marché contrôlé

- [ ] Chapitres à étoffer : régime conventionnel public et marché contrôlé restent les plus
  courts du livre (hérité l. 1656).
- [ ] Sociétés d'assurance : liste des assureurs à capital public à obtenir (aucune source) ; bas
  de grille du 1er janvier 1989 illisible dans les deux éditions ; grilles entières (28) restant à
  lire à l'image ; 13 intitulés arabes d'avenants encore non relevés (hérité l. 1774-1786).
- [ ] Augmentations générales : décrets parallèles des autres corps (ingénieurs, enseignants,
  santé…) non relevés depuis 1996 ; montants de la commission supérieure EP 1991-2012 à obtenir
  hors JORT ; versement de la majoration IGE 2011 dans `augmentations-ige.csv` et
  `scripts/augmentations.py` encore en TODO modéliste (hérité l. 1806-1822).
- [ ] Convention bancaire : grille complète (34 lignes), indemnités de transport/représentation par
  date, tout avenant postérieur à 2022, convention de 1983 (OCR) : restent à lire/obtenir
  (hérité l. 1843).

### Vérifications transverses et lacunes PR #687

- [ ] Statuts approuvés des caisses sociales (décret présidentiel n° 2022-76, issue #13) : annexe
  absente du JORT (FR et AR), à chercher auprès des organismes ou dans un autre recueil
  (hérité l. 1848-1856).
- [ ] Décret d'application de la loi n° 2005-55 (art. 3, avantages anciens Premiers ministres) non
  identifié ; loi n° 2005-88 à lire (hérité l. 1874).
- [ ] Date exacte d'entrée en vigueur du décret n° 76-843 (fascicule couvrant plusieurs jours) : reste
  ouverte (hérité l. 1877-1879). L'effet du décret n° 2015-462 est établi : 1er janvier 2015 (art. 1er,
  JORT n° 51, éd. arabe, p. 1625), guide fr et ar corrigés (branche `guide-2015-462-date`).
- [ ] Clé `decret2015-462` (`references.json` fr et ar) : champ `page` « 1320-1325 » à vérifier sur
  le fascicule français (l'édition arabe place le texte pp. 1621-1627) ; l'intitulé arabe de la
  notice (« بعنوان سنة 2015 ») contredit le texte (« بعنوان سنة 2014 »).
- [ ] Numéro du décret imprimé « 85-908 »/« 85-909 » (liste des cadres mis à la retraite à 65 ans,
  JORT n° 54 de 1985) à confirmer à l'image (hérité l. 1882).

### Cotisations sociales

- [ ] Accidents du travail par activité : mis en réserve, le rattachement NAT61→NAT2009 des
  employeurs n'est pas fiable ; à reprendre quand une source publiée établira la classification
  (hérité l. 1886).
- [ ] TFP : taux 1957-1966 introuvable (fiche `r-tfp-decret-1957`) ; assiette avant 1989 ;
  exclusions handicapés/emploi à l'étranger sans texte ; aucune série de rendement (réalisations à
  chercher en lois de règlement et rapports DGI) (hérité l. 1916-1925).
- [ ] Huit liens internes du livre des caisses vers `cotisations_sociales/index.html#…` restent à
  corriger vers les nouvelles pages après la restructuration en chapitres (hérité l. 1937).
- [ ] 221 valeurs de 1999 (et quelques-unes de 2000) de la rétrospective CNSS 1990-2004, masquées
  par la reliure, restent à lire sur l'original papier ; figure en estimations hachurées en
  attendant (hérité l. 1953).
- [ ] Accidents du travail : financement sous la loi n° 57-73 — texte à obtenir (hérité l. 1957).
- [ ] AT — comité de veille (circulaire n° 20 du 19 décembre 2001) non identifié ; constats
  détaillés de la Cour des comptes sur le classement des employeurs retirés du texte, à reprendre
  si une source plus récente paraît (hérité l. 1976-1999).
- [ ] AT — caisse décidant la majoration/réduction depuis 2004 non établie par un texte ;
  convention de recouvrement CNSS/CNAM non identifiée ; organigrammes de la CNAM (décrets
  n° 2008-3707 et 2018-747) absents du JORT (hérité l. 1995-2003).
- [ ] AT — deux figures (`fig-atmp-declares`, `fig-atmp-frequence`) encore en instantané précis,
  à fusionner avec la série de l'entrepôt ; raccord aux statistiques CNAM 2021-2023 à faire
  (hérité l. 2005-2011).
- [ ] AT — pour le volume des caisses : recettes/dépenses/résultats du régime AT 2018-2022, avec
  une incohérence de dépenses 2021 (159,8 vs 222,3 MD) à éclaircir (hérité l. 2013-2019).
- [ ] AT — assiette : lois de finances de 1961 à 1994 non dépouillées pour l'art. 42 de la loi
  n° 60-30 ; aucune source administrative sur la pratique réelle des forfaits (hérité l. 2034-2035).
- [ ] Décret-loi n° 2024-4 (travailleuses agricoles) : décrets d'application (art. 19, 22, 33, 41)
  toujours non publiés au JORT n° 105 ; articulation avec le décret n° 2019-379 et la loi n° 81-6
  non réglée par un texte ; effectifs affiliés et dépenses du fonds non recherchés
  (hérité l. 2075-2080).
- [ ] Loi n° 65-17 (étudiants) : décret d'application antérieur à 1992 non identifié, cotisation
  1965-1992 inconnue, numéro de fascicule (32 ou 34) à trancher (hérité l. 2086-2088).
- [ ] À rechercher : assiette exacte du régime général, part historique des prestations familiales
  dans le taux global, cotisation maladie des agents publics avant 2007, ventilation des parts
  résiduelles entre risques (hérité l. 2091).
- [ ] Tableaux fait main classés B/C (assiettes, ventilation, montée en charge AMU, longue
  période) : attendent des PR openfisca-tunisia côté modèle (hérité l. 2098).
- [ ] Art. 41 de la loi n° 60-30 (taux de base) : lois de finances de 1961 à 1996 restent à
  dépouiller (hérité l. 2108).

### Les caisses de sécurité sociale

- [ ] Retours de lectrices (2 novembre 2026) : place du livre des caisses (partie II ou V), titre
  de la partie et du livre de la sécurité sociale encore en attente de réponse ; relance possible
  une seule fois (hérité l. 2129).
- [ ] Histoire des caisses : textes fondateurs antérieurs à 1956 (Société de prévoyance, caisse des
  ouvriers de l'État, caisses d'allocations familiales) hors corpus, JORT antérieur à 1956 introuvable
  (hérité l. 2133-2140).
- [ ] Partage du recouvrement de la cotisation maladie après la loi n° 2017-47 : reste à reporter
  dans `#tbl-caisses-carte` (hérité l. 2149).
- [ ] CSS : date à retenir pour le tableau daté (openfisca-tunisia#474/#475) encore en suspens
  (hérité l. 2159).
- [ ] Caisses — recettes/dépenses du régime AT/MP et des hôpitaux publics : base juridique du
  forfait Santé publique et de la facturation des compléments de soins (depuis 1996) non trouvée ;
  sens du sigle « C.A.O. » non élucidé ; séries CNSS 1990-2004 non prolongées après 2004
  (hérité l. 2187).
- [ ] Cadre comptable des caisses : couverture des déficits agricoles par la trésorerie CNSS,
  rapport complet de la Cour des comptes sur la CNRPS (2006), affectation du produit de la
  majoration de 1975 après 1988 — à obtenir hors JORT (hérité l. 2188-2214).

## À porter depuis le précis

Le précis (origin/master + 1 commit, postérieur au 27 novembre 2026) a ajouté dans les volumes
Cotisations sociales et Caisses une série de sections « Dans les comptes » rapprochant les
recettes des trois caisses (CNSS, CNRPS, CNAM) des cotisations sociales (D.61) des comptes de la
nation — ce qui répond, au moins partiellement, à l'« Étape 5 du plan, non faite » du livre des
caisses (hérité l. 2160). Absentes de `site/fr/...` des repères :

- `precis/fr/cotisations_sociales/_bilan.qmd` — section « Des cotisations encaissées au chiffre
  des comptes » (`#sec-cot-rendement-passage`) : écart CNSS+CNRPS+CNAM vs comptes de la nation en
  2020.
- `precis/fr/cotisations_sociales/_pensions.qmd` — section « Des recettes de la caisse au chiffre
  des comptes » (`#sec-cot-pensions-passage`) : passage recettes CNRPS → comptes de la nation,
  2021-2023 compris, et tableau `tbl-cot-pensions-passage-s1314`.
- `precis/fr/cotisations_sociales/_maladie.qmd` — section « Dans les comptes »
  (`#sec-cot-maladie-comptes`), recettes techniques CNAM.
- `precis/fr/cotisations_sociales/_prelevements_salaires.qmd` — sections « Dans les comptes »
  pour la TFP (`#sec-cot-tfp-comptes`) et le FOPROLOS (`#sec-cot-foprolos-comptes`) ; les deux
  sont encore à rédiger côté précis lui-même (aucune série de réalisations disponible).
- `precis/fr/caisses/_comptes_longue_periode.qmd` — passage des cotisations CNSS 2021-2023 au
  chiffre des comptes de la nation, avec renvoi vers `_pensions.qmd`.

Ces cinq fichiers appellent tous `../encadres-comptes/*.md` (dossier `encadres-comptes/` à
vérifier côté précis avant portage) et un script `scripts/passage_comptes.py` partagé.

## Déjà suivi / fait / outillage / obsolète

| Point | Classement | Justification | Ligne héritée |
|---|---|---|---|
| Fusion de la branche PIB (`annexe-pib`), snapshots `masse-salariale-ratios`/`-reconciliation`/`pib-courant-recouvrements`, liens `../annexe-pib.html` | FAIT-REPERES | `site/fr/annexe-pib.qmd` existe, liens résolus dans `remunerations_publiques/index.qmd` et `_regime_conventionnel.qmd` | l. 1610-1655 |
| Arabe `precis/ar/.../index.qmd` (PIB) non à jour | OBSOLETE | Sans objet : édition arabe du volume rémunérations publiques pas encore basculée dans les repères | l. 1630 |
| Helper figures dupliqué `masse_salariale.py`/`compensation.py` | OUTILLAGE | Relève de la fusion figtools → socle, déjà suivie dans `docs/notes/backlog-figtools-vers-socle.md` | l. 1631 |
| Glossaire cotisations sociales : 7+2 notions sans définition (assiette-cotisations, salaire-forfaitaire, etc.) | FAIT-REPERES | Les 9 ancres existent et sont définies dans `glossaire.yml` et `site/fr/cotisations_sociales/_glossaire.qmd` | l. 2049 |
| `_demo_figure_onglets.qmd` (remunerations) non basculé | DEJA-SUIVI | Noté « non basculé » dans `docs/notes/backlog-bascule-12-volumes.md` (hors livre) | l. 1655 (fiche `r-augmentations-ep-2013-2025`) |
| Version arabe des chapitres rémunérations/cotisations à traduire | OUTILLAGE | Traduction : infrastructure de bascule, suit le même chantier que `docs/notes/backlog-edition-arabe.md` (pas encore étendu à ces deux volumes) | l. 1577, 1587, 1739, 1925 |
| `precis/ar/cotisations_sociales/_quarto.yml` : `_prelevements_salaires.qmd` en commentaire | OUTILLAGE | Même chantier de traduction que ci-dessus | l. 1925 |
| Transitoire caisses (liens symboliques `figures/cnss_*.py`, entrées `references.json` arabes `loi59-45`/`loi86-86`/`loi2017-66-lf2018`) | OBSOLETE | À défaire seulement après une traduction arabe du livre caisses, non entreprise dans les repères | l. 2165-2178 |
| Bibliographie — collection Zotero « Caisses de sécurité sociale » à créer | OUTILLAGE | Workflow `biblio-zotero.yml` / `sync_biblio.py`, infrastructure du précis | l. 2179-2186 |
| Clés bibliographiques déjà rangées (cotisations, caisses, dirigeants EP, assurances) | FAIT-PRECIS (repris) | Travail de rangement bibliographique déjà clos au précis, recopié verbatim lors de la bascule (voir `backlog-bascule-caisses.md`) | l. 1533, 1758, 2179 |
| Deux points clos le 20 septembre (liste employeurs loi n° 95-56 ; indemnité familiale hors CNRPS) | FAIT-REPERES (hérité comme fait) | Le point est explicitement présenté comme déjà résolu dans le texte source | l. 1861 |
| Décret n° 2015-2217 (dirigeants EP), lecture et rédaction | FAIT-REPERES | Le chapitre `_regime_conventionnel.qmd` des repères porte la sous-section dirigeants (texte verbatim depuis le précis) | l. 1836 |

## Reports et lacunes de ce tri

- Les plages 1491-2219 ont été lues intégralement, mais la vérification dans les repères s'est
  faite par `grep` ciblé (noms de fichiers, ancres, identifiants de décrets) et comparaison
  `diff` fichier à fichier avec `precis/fr/...` — pas de relecture complète des chapitres des
  repères ni du précis.
- La comparaison précis/repères n'a porté que sur les fichiers `.qmd` des trois volumes
  (remunerations_publiques, cotisations_sociales, caisses) ; les `references.json`, `tables/`,
  `figures/*.py` et `data/seriescache/` n'ont pas été diffés — d'éventuels ajustements mineurs
  purement techniques (séries, paramètres) peuvent avoir échappé au tri.
- Aucun ticket du précis (#1-#44 du TSV) n'apparaît nommément dans cette plage de 1491-2219 ;
  la table de correspondance n'a donc pas pu être exploitée ici — à vérifier si d'autres groupes
  de tri y font davantage appel.
- Plusieurs points « à lire/à obtenir hors JORT » reposent sur l'hypothèse qu'aucune démarche
  n'a été engagée depuis la rédaction du précis (pist.tn, archives, organismes) ; cela n'a pas été
  revérifié par une recherche web dans le cadre de ce tri.
- Les items purement grammaticaux/cosmétiques du diff `precis/fr/.../index.qmd`,
  `_glossaire.qmd` (« précis » → « ouvrage ») n'ont pas été repris : ce sont des reformulations
  de la bascule reperes déjà réalisées, sans contenu à porter.
