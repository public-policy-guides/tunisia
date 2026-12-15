# Bascule des repères tunisiens sur le socle généraliste (2026-12-04)

Objet : rendre les repères (FR + AR, multi-book) avec le socle **local** devenu généraliste,
sans toucher `pyproject.toml` / `uv.lock`, et vérifier qu'on n'abîme rien — par rapport au rendu
précédent et par rapport au précis d'origine (`precis-socio-fiscal-tunisie/precis/<langue>/`).

Commande de rendu (celle du workflow, socle et modèle en editable) :

```bash
P=..; RUN="uv run --extra site --with-editable $P/socle-socio-fiscal --with-editable $P/openfisca-tunisia"
$RUN socle-assembler --manifeste structure-ar.yml --racine site --sortie site/_site --optimiser
$RUN socle-assembler --manifeste structure-fr.yml --racine site --sortie site/_site --optimiser
```

Mesures : `scripts/mesurer_rendu.py` (retiré le 15/12/2026 : `socle-golden comparer` et le contrôle
« références » de `socle-recette` le remplacent ; `rendu` : mots du contenu principal hors SVG en ligne,
titres, tableaux, figures numérotées, citations résolues, citations et renvois non résolus, liens
internes morts ; `sources` : mêmes grandeurs sur les `.qmd`, inclusions dépliées ; `comparer`).
L'état « avant » est le `_site` du 2 décembre (identique au golden de 256 pages), copié avec tout
le dépôt dans `/tmp/bascule-tn/avant/` (copie de travail, non durable).

## 1. Ce qui a changé, et pourquoi

| Étape | Résultat |
|---|---|
| **Bascule pure** (socle local, sources inchangées, copie du dépôt) | golden **identique** (256/256 pages) ; **0 écart** sur mots, titres, tableaux, figures, citations, renvois, liens morts. Le dépôt n'emploie ni `socle.bareme` (fin du défaut FCFA), ni `plan`/`macro`/`connecteurs.eden` : **aucune rupture d'API**. `figtools_riche`, `optimisation`, `verification` sont inchangés depuis la révision épinglée (`82ef464`). |
| `socle-structurer` (nouveau socle) | tous les `_quarto.yml` gagnent `execute: {echo: false, warning: false}` — sans effet mesurable. |
| **Gel par dépendances** (`socle.gel`) | premier passage : empreintes écrites dans `site/<langue>/<volume>/_freeze/socle-dependances.json` (**à versionner**). Correctif **socle** (générique, testé) : le catalogue d'un dossier de séries (`catalog.snapshot.yml`) devient une dépendance des pages qui lisent une série de ce dossier — sans quoi des réserves réécrites n'apparaissaient pas. Pages ré-exécutées au dernier passage : 72 fr et 15 ar, plus 3 pages de l'éducation et 1 du marché du travail purgées à la main (dépendances invisibles, § 4). |
| **Anti-jargon** (34 pages) | traité : voir `docs/notes/backlog-anti-jargon.md` (règles `data/reserves-lecteur.yml`, script `scripts/reserves_lecteur.py`, 4 sources, figdata de l'éducation). **0 page en jargon.** |
| **Accueil FR** | un `<!-- TODO … partie VI` mal capturé dans le résumé du volume « Entreprises publiques » s'affichait en clair (nouveau contrôle « TODO visibles ») ; retiré, et la partie VI vide (« La synthèse », masquée dans le précis) supprimée du manifeste. |
| **Volume « Les entreprises publiques »** | **perte héritée trouvée par la comparaison au précis** : depuis le passage au multi-book (1er décembre), `structure-fr.yml` ne listait que `index.qmd` — les 19 chapitres du précis (parties I à VI imbriquées, que le manifeste ne sait pas porter) avaient disparu du site (≈ 150 000 mots source, 144 figures). **Rétablis** (parties aplaties, ordre du précis). |
| Tests | `tests/test_identite_precis.py` adapté à l'arborescence multi-book (il cherchait `site/references.json` et `site/tables/` : échouait déjà avec l'ancien socle). |

## 2. Non-régression

### Rendu après / avant

| | FR avant | FR après | AR avant | AR après |
|---|---|---|---|---|
| Pages | 147 | 166 (+19 chapitres EP) | 108 | 108 |
| Mots (rendu) | 1 483 998 | 2 212 604 | 301 095 | 301 046 |
| Titres | 2 649 | 2 837 | 1 215 | 1 215 |
| Tableaux | 1 554 | 2 096 | 250 | 250 |
| Figures numérotées | 233 | 377 | 47 | 47 |
| Citations résolues | 16 611 | 32 811 | 4 968 | 4 968 |
| Citations non résolues | 0 | 0 | 0 | 0 |
| Renvois non résolus | 27 | 1 | 1 | 1 |
| Liens internes morts | 257 | 231 | 1 | 1 |

Écarts sur les pages existantes, tous expliqués :

- **Hors blocs « Sources & traçabilité », le texte est identique mot pour mot** sur les 33 pages
  ré-exécutées en écart (contrôle par différence de texte, blocs `figure-sources-detail` retirés) ;
  tableaux et figures inchangés partout. Les écarts de mots (−330 à +25 par page) sont les
  réserves réécrites. Les ré-exécutions n'ont changé aucune donnée.
- Corrections volontaires : `fr/index` (TODO et partie VI), `fr/agriculture/index` (renvoi
  interne), `fr/annexe-comptes-nation` (« instantané »).
- `fr/entreprises_publiques/index` et ses annexes : 27 renvois `?sec-…`/`?tbl-…` non résolus
  deviennent des numéros de section, les chapitres existant de nouveau.
- Liens morts −26 : renvois vers des chapitres EP rétablis.
- Golden : écarts = 19 pages nouvelles + titre « VI. La synthèse » disparu de l'accueil →
  **recapturé** (275 pages).

### Repères / précis

Comparaison au niveau source (le précis n'a pas de rendu local) : pour **chaque chapitre porté**,
part des 5-grammes du texte du précis retrouvés dans les repères, et comptes de titres, tableaux,
figures, citations. Résultat : **identité ≥ 98 % et comptes égaux pour tous les chapitres FR et AR**
sauf les accueils engendrés (`fr/index` 80 %, `ar/index` 41 %), `fr/agriculture/index` (93 %,
encadré corrigé) et `fr/comment-constitue` (96,5 %, hérité). Les figures numérotées du rendu
égalent les figures du source du précis dans tous les chapitres (une exception héritée :
`entreprises_publiques/_annexe_liste`, 4 pour 5). Les références (`references.json` par langue et
par volume) et les tables `tables/*.md` sont identiques au précis (test `test_identite_precis`).

Ce que les repères n'ont toujours pas (pertes héritées, non causées par la bascule) :

- **8 pages générales FR** du précis non portées : `annexe-budget-etat` (3 609 mots source,
  13 figures), `annexe-dette-publique` (3 705, 12), `principes-structure` (1 613), `index-institutions`
  (791), `comment-lire` (533), `annexe-sources` (476), `parcours-atmp` (246),
  `correspondance-instruments` (52) — d'où les liens morts `../annexe-budget-etat.html` (6) et
  `principes-structure.html` (1). Les modules `site/fr/figures/annexe_budget.py`, `annexe_dette.py`
  sont déjà là.
- **Édition arabe** : `ar/a-propos` (488 mots) non portée ; les 11 autres pages générales AR du
  précis sont des ébauches de 8 mots. Volumes AR = ceux du précis (12) ; les 5 volumes FR sans
  édition arabe (éducation, entreprises publiques, environnement, informel, transport) font les
  212 liens morts `../../ar/<volume>/_glossaire.html` des glossaires FR.
- Renvoi non résolu hérité du précis : `?tbl-ep-enr-jalons` (`entreprises_publiques/_energie`) ;
  `?sec-prest-contributives` (`ar/prestations_sociales/index`, chapitre absent du précis AR).

## 3. Recette, golden, déploiement, tests

- `socle-recette --site site/_site --max-page-ko 4500` (socle local, **sans**
  `--jargon-non-bloquant`) : tout passe **sauf « ancres de glossaire orphelines »** (contrôle
  ajouté au socle pendant cette session) : 12 liens `#g-…` sans ancre, **identiques dans le
  précis** — `fr/annexe-comptes-nation` (11 notions de comptabilité nationale : aucune page de
  glossaire ne couvre les pages générales) et `ar/fiscalite/_tva` (`g-chiffre-affaires-imposable`,
  absent du glossaire arabe de la fiscalité). Les 12 notions existent dans le `glossaire.yml` du
  précis, pas dans celui des repères. Avertissement non bloquant : 12 liens `.html` morts (ci-dessus).
- Avec le socle épinglé (`uv run socle-recette`) : **OK**.
- `socle-golden verifier` : identique au golden recapturé (275 pages), avec les deux socles.
- `socle-deployer verifier --racine . --manifeste structure-fr.yml --manifeste structure-ar.yml --rendu` : **OK**
  (245 sorties figées ; rendu CI sans modèle des deux éditions). NB : cette simulation tourne avec
  le socle **épinglé** et réécrit `_site` sans `--optimiser` ; le site a été réassemblé ensuite
  (`--sans-rendu --optimiser`, 0 écart).
- `pytest` : 3/3 (dépôt, avec les deux socles) ; socle : 248 passés, 6 sautés.

## 4. Reports et lacunes

1. **Bump du socle** (humain, après push du socle) : `uv.lock` puis CI. Tant que les 12 ancres
   de glossaire ne sont pas réglées, la recette du nouveau socle échouera en CI. Remède proposé :
   porter les 12 notions du précis dans `glossaire.yml` et soit une page de glossaire des pages
   générales, soit un assouplissement du contrôle pour les notions connues des infobulles.
2. **À versionner avec ce changement** : `_freeze/` ré-écrits (≈ 90 pages) et
   `socle-dependances.json` (21 fichiers), figdata de l'éducation, `golden/contenu.json`,
   `_quarto.yml` régénérés, `site/<langue>/<volume>/_site/` (sorties de volumes suivies par git).
3. **Réserves** : maintenir `data/reserves-lecteur.yml` à chaque rafraîchissement du catalogue ;
   remonter un champ lecteur à tunisia-data (détail : `backlog-anti-jargon.md`).
4. **Pages générales FR manquantes** (8) et `ar/a-propos` : à porter depuis le précis.
5. **Partie VI « La synthèse »** du recueil : à rétablir quand ses volumes existeront.
6. **Gel** : dépendances invisibles à `socle.gel` — modules hors du dossier de la page
   (`scripts/figtools.py`, `dinars_constants.py`), noms de séries calculés
   (`marche_travail/figures/conventions.py`), figdata produits par des scripts manuels
   (`education/figures/fig_educ_*_montants.py`, non relancés au rendu). Purges manuelles faites ici.
7. Volume « Entreprises publiques » : relecture humaine des 19 chapitres rétablis (premier jet du
   précis) ; édition arabe absente.

## Propositions pour le backlog du socle (non écrites dans le fichier commun)

- `gel` : catalogue de séries comme dépendance — **fait** (`CATALOGUES_SERIES`, test
  `test_catalogue_de_series_est_une_dependance`). Reste : dépendances par chemin calculé et
  figdata écrits hors rendu (point 6).
- `structure` : un manifeste ne sait pas porter les parties imbriquées d'un volume ; le
  générateur précis → manifeste a perdu en silence 19 chapitres. Proposer un contrôle « chapitre
  orphelin » (`.qmd` d'un volume absent du manifeste) dans `socle-structurer` ou la recette.
- `recette` glossaire orphelin : les pages générales n'ont pas de page de glossaire ;
  `include_after_body: _glossaire.infobulles.html` du niveau langue pointe vers un fichier absent.
- `deploiement verifier --rendu` : utilise le socle épinglé et n'optimise pas (déjà noté).
- `figtools_riche.refresh_cache` écrase les champs réécrits localement (le script de réserves les
  réapplique) ; un champ lecteur (`caveats_lecteur`) prioritaire dans `source_details` serait plus
  sûr — mais attention : un champ `caveats_<langue>` passe AVANT les réserves déclarées par les
  modules de figures (`register_provenance` copie les champs du catalogue), piège rencontré ici.
- Modifications concurrentes du socle pendant la session (contrôles de recette, infobulles de
  `structure`) : l'état final reflète le socle de 11 h.

## Annexe — mesures par volume et par chapitre

### Par volume

| Langue | Volume | Chapitres (précis) | Pages rendues avant → après | Mots précis (source) | Mots repères avant → après (rendu) | Titres avant → après | Tableaux avant → après | Figures avant → après |
|---|---|---|---|---|---|---|---|---|
| ar | (pages générales) | 13 | 1 → 1 | 908 | 197 → 197 | 7 → 7 | 0 → 0 | 0 → 0 |
| ar | agriculture | 9 | 9 → 9 | 2708 | 5195 → 5195 | 52 → 52 | 0 → 0 | 0 → 0 |
| ar | caisses | 8 | 8 → 8 | 9061 | 18683 → 18683 | 63 → 63 | 11 → 11 | 3 → 3 |
| ar | compensation | 11 | 11 → 11 | 4013 | 7050 → 7050 | 63 → 63 | 0 → 0 | 0 → 0 |
| ar | cotisations_sociales | 14 | 13 → 13 | 13292 | 26049 → 26049 | 99 → 99 | 41 → 41 | 5 → 5 |
| ar | finances_locales | 10 | 10 → 10 | 3256 | 4459 → 4459 | 76 → 76 | 0 → 0 | 0 → 0 |
| ar | fiscalite | 15 | 15 → 15 | 36984 | 57430 → 57430 | 297 → 297 | 49 → 49 | 5 → 5 |
| ar | marche_travail | 13 | 13 → 13 | 7460 | 12100 → 12100 | 89 → 89 | 0 → 0 | 0 → 0 |
| ar | prestations_sociales | 13 | 9 → 9 | 16326 | 28293 → 28292 | 135 → 135 | 30 → 30 | 2 → 2 |
| ar | remunerations_publiques | 9 | 8 → 8 | 17416 | 38578 → 38578 | 124 → 124 | 29 → 29 | 10 → 10 |
| ar | retraites | 6 | 5 → 5 | 45197 | 100375 → 100327 | 172 → 172 | 90 → 90 | 22 → 22 |
| ar | sante | 6 | 6 → 6 | 1679 | 2686 → 2686 | 38 → 38 | 0 → 0 | 0 → 0 |
| fr | (pages générales) | 13 | 5 → 5 | 21407 | 43290 → 43276 | 57 → 56 | 21 → 21 | 2 → 2 |
| fr | agriculture | 9 | 9 → 9 | 15150 | 26013 → 26000 | 115 → 115 | 21 → 21 | 7 → 7 |
| fr | caisses | 8 | 8 → 8 | 13639 | 29776 → 29756 | 67 → 67 | 20 → 20 | 7 → 7 |
| fr | compensation | 11 | 11 → 11 | 60764 | 274153 → 273367 | 202 → 202 | 203 → 203 | 54 → 54 |
| fr | cotisations_sociales | 14 | 13 → 13 | 23700 | 43344 → 43348 | 122 → 122 | 53 → 53 | 7 → 7 |
| fr | education | 8 | 8 → 8 | 51430 | 88217 → 88184 | 188 → 188 | 93 → 93 | 13 → 13 |
| fr | entreprises_publiques | 24 | 5 → 24 | 160330 | 28912 → 759417 | 93 → 282 | 21 → 563 | 5 → 149 |
| fr | environnement | 7 | 7 → 7 | 5402 | 8256 → 8256 | 40 → 40 | 14 → 14 | 3 → 3 |
| fr | finances_locales | 10 | 10 → 10 | 64673 | 100580 → 100353 | 235 → 235 | 163 → 163 | 18 → 18 |
| fr | fiscalite | 15 | 15 → 15 | 199460 | 322664 → 322329 | 527 → 527 | 341 → 341 | 42 → 42 |
| fr | informel | 6 | 6 → 6 | 5718 | 7206 → 7206 | 39 → 39 | 12 → 12 | 0 → 0 |
| fr | marche_travail | 13 | 13 → 13 | 68988 | 118586 → 118324 | 253 → 253 | 148 → 148 | 21 → 21 |
| fr | prestations_sociales | 10 | 9 → 9 | 84255 | 125785 → 125658 | 219 → 219 | 155 → 155 | 9 → 9 |
| fr | remunerations_publiques | 9 | 8 → 8 | 56770 | 105939 → 105889 | 177 → 177 | 121 → 121 | 11 → 11 |
| fr | retraites | 6 | 5 → 5 | 59678 | 121126 → 121068 | 176 → 176 | 105 → 105 | 23 → 23 |
| fr | sante | 6 | 6 → 6 | 15924 | 23201 → 23201 | 71 → 71 | 46 → 46 | 9 → 9 |
| fr | transport | 9 | 9 → 9 | 10778 | 16950 → 16972 | 68 → 68 | 17 → 17 | 2 → 2 |

### Par chapitre

Précis : mesures **source** (`.qmd`, inclusions dépliées, code et commentaires retirés) mots/titres/tableaux/figures. Identité : part des 5-grammes du texte du précis retrouvés dans la source des repères (%). Avant/après : mesures **du rendu HTML** (contenu principal, SVG en ligne exclus) mots/titres/tableaux/figures.

| Langue | Volume | Chapitre | Précis (source) | Identité % | Repères avant (rendu) | Repères après (rendu) | Note |
|---|---|---|---|---|---|---|---|
| ar | (pages générales) | a-propos | 488/7/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| ar | agriculture | _calamites | 13/1/0/0 | 100.0 | 13/1/0/0 | 13/1/0/0 |  |
| ar | agriculture | _credit | 16/1/0/0 | 100.0 | 16/1/0/0 | 16/1/0/0 |  |
| ar | agriculture | _depense | 15/1/0/0 | 100.0 | 15/1/0/0 | 15/1/0/0 |  |
| ar | agriculture | _eau | 10/1/0/0 | 100.0 | 10/1/0/0 | 10/1/0/0 |  |
| ar | agriculture | _etudes | 11/1/0/0 | 100.0 | 11/1/0/0 | 11/1/0/0 |  |
| ar | agriculture | _glossaire | 2609/43/0/0 | 100.0 | 5091/43/0/0 | 5091/43/0/0 |  |
| ar | agriculture | _institution | 13/1/0/0 | 100.0 | 13/1/0/0 | 13/1/0/0 |  |
| ar | agriculture | _investissement | 12/1/0/0 | 100.0 | 12/1/0/0 | 12/1/0/0 |  |
| ar | agriculture | index | 9/1/0/0 | 100.0 | 14/2/0/0 | 14/2/0/0 |  |
| ar | (pages générales) | annexe-budget-etat | 8/0/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| ar | (pages générales) | annexe-comptes-nation | 8/0/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| ar | (pages générales) | annexe-dette-publique | 8/0/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| ar | (pages générales) | annexe-pib | 8/0/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| ar | (pages générales) | annexe-sources | 8/0/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| ar | caisses | _chronologie | 1023/1/1/0 | 100.0 | 2450/1/1/0 | 2450/1/1/0 |  |
| ar | caisses | _comptes_longue_periode | 881/5/0/3 | 100.0 | 4484/5/6/3 | 4484/5/6/3 |  |
| ar | caisses | _comptes_regimes | 1275/8/2/0 | 100.0 | 2118/8/2/0 | 2118/8/2/0 |  |
| ar | caisses | _etat_caisses | 717/4/0/0 | 100.0 | 1273/4/0/0 | 1273/4/0/0 |  |
| ar | caisses | _glossaire | 1874/24/0/0 | 100.0 | 2914/24/0/0 | 2914/24/0/0 |  |
| ar | caisses | _histoire | 1878/13/1/0 | 100.0 | 2985/13/1/0 | 2985/13/1/0 |  |
| ar | caisses | _statut_cadre | 914/4/0/0 | 100.0 | 1472/4/0/0 | 1472/4/0/0 |  |
| ar | caisses | index | 499/3/1/0 | 100.0 | 987/4/1/0 | 987/4/1/0 |  |
| ar | (pages générales) | comment-constitue | 8/0/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| ar | (pages générales) | comment-lire | 8/0/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| ar | compensation | _carburants | 10/1/0/0 | 100.0 | 10/1/0/0 | 10/1/0/0 |  |
| ar | compensation | _depense | 11/1/0/0 | 100.0 | 11/1/0/0 | 11/1/0/0 |  |
| ar | compensation | _electricite_gaz | 12/1/0/0 | 100.0 | 12/1/0/0 | 12/1/0/0 |  |
| ar | compensation | _exterieurs | 14/1/0/0 | 100.0 | 14/1/0/0 | 14/1/0/0 |  |
| ar | compensation | _glossaire | 3896/52/0/0 | 100.0 | 6928/52/0/0 | 6928/52/0/0 |  |
| ar | compensation | _incidence | 15/1/0/0 | 100.0 | 15/1/0/0 | 15/1/0/0 |  |
| ar | compensation | _institution | 10/1/0/0 | 100.0 | 10/1/0/0 | 10/1/0/0 |  |
| ar | compensation | _produits_base | 12/1/0/0 | 100.0 | 12/1/0/0 | 12/1/0/0 |  |
| ar | compensation | _reformes | 13/1/0/0 | 100.0 | 13/1/0/0 | 13/1/0/0 |  |
| ar | compensation | _transport | 11/1/0/0 | 100.0 | 11/1/0/0 | 11/1/0/0 |  |
| ar | compensation | index | 9/1/0/0 | 100.0 | 14/2/0/0 | 14/2/0/0 |  |
| ar | (pages générales) | correspondance-instruments | 8/0/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| ar | cotisations_sociales | _accidents_travail | 647/5/0/1 | 100.0 | 3283/7/4/1 | 3283/7/4/1 |  |
| ar | cotisations_sociales | _assiette | 1162/9/1/0 | 100.0 | 1990/9/2/0 | 1990/9/2/0 |  |
| ar | cotisations_sociales | _autres_branches | 788/11/0/0 | 100.0 | 1056/11/1/0 | 1056/11/1/0 |  |
| ar | cotisations_sociales | _bilan | 868/4/1/4 | 100.0 | 3685/4/9/4 | 3685/4/9/4 |  |
| ar | cotisations_sociales | _encadre_caisses | 184/0/0/0 | 100.0 | —/—/—/— | —/—/—/— | non rendu |
| ar | cotisations_sociales | _glossaire | 1891/25/0/0 | 100.0 | 2901/25/0/0 | 2901/25/0/0 |  |
| ar | cotisations_sociales | _maladie | 578/6/3/0 | 100.0 | 1029/6/4/0 | 1029/6/4/0 |  |
| ar | cotisations_sociales | _notations | 71/1/1/0 | 100.0 | 79/1/1/0 | 79/1/1/0 |  |
| ar | cotisations_sociales | _pensions | 1436/5/3/0 | 100.0 | 2938/5/5/0 | 2938/5/5/0 |  |
| ar | cotisations_sociales | _prelevements_salaires | 14/1/0/0 | 100.0 | 14/1/0/0 | 14/1/0/0 |  |
| ar | cotisations_sociales | _regimes | 2926/16/1/0 | 100.0 | 4440/16/9/0 | 4440/16/9/0 |  |
| ar | cotisations_sociales | _taux_global | 1021/5/2/0 | 100.0 | 1593/5/4/0 | 1593/5/4/0 |  |
| ar | cotisations_sociales | _textes_modificatifs | 490/1/1/0 | 100.0 | 1311/1/1/0 | 1311/1/1/0 |  |
| ar | cotisations_sociales | index | 1216/7/1/0 | 100.0 | 1730/8/1/0 | 1730/8/1/0 |  |
| ar | finances_locales | _budgets | 11/1/0/0 | 100.0 | 11/1/0/0 | 11/1/0/0 |  |
| ar | finances_locales | _competences | 15/1/0/0 | 100.0 | 15/1/0/0 | 15/1/0/0 |  |
| ar | finances_locales | _glossaire | 3148/66/0/0 | 100.0 | 4345/66/0/0 | 4345/66/0/0 |  |
| ar | finances_locales | _histoire | 13/1/0/0 | 100.0 | 13/1/0/0 | 13/1/0/0 |  |
| ar | finances_locales | _impots_activite | 12/1/0/0 | 100.0 | 12/1/0/0 | 12/1/0/0 |  |
| ar | finances_locales | _impots_immeubles | 13/1/0/0 | 100.0 | 13/1/0/0 | 13/1/0/0 |  |
| ar | finances_locales | _notions | 10/1/0/0 | 100.0 | 10/1/0/0 | 10/1/0/0 |  |
| ar | finances_locales | _taxes_redevances | 13/1/0/0 | 100.0 | 13/1/0/0 | 13/1/0/0 |  |
| ar | finances_locales | _transferts | 12/1/0/0 | 100.0 | 12/1/0/0 | 12/1/0/0 |  |
| ar | finances_locales | index | 9/1/0/0 | 100.0 | 15/2/0/0 | 15/2/0/0 |  |
| ar | fiscalite | _contributions_conjoncturelles | 17/1/0/0 | 100.0 | 17/1/0/0 | 17/1/0/0 |  |
| ar | fiscalite | _depenses_fiscales | 11/1/0/0 | 100.0 | 11/1/0/0 | 11/1/0/0 |  |
| ar | fiscalite | _droits_consommation | 5539/34/5/1 | 100.0 | 10923/34/12/1 | 10923/34/12/1 |  |
| ar | fiscalite | _droits_douane | 12/1/0/0 | 100.0 | 12/1/0/0 | 12/1/0/0 |  |
| ar | fiscalite | _glossaire | 11916/181/0/0 | 100.0 | 17537/181/0/0 | 17537/181/0/0 |  |
| ar | fiscalite | _impot_fortune | 12/1/0/0 | 100.0 | 12/1/0/0 | 12/1/0/0 |  |
| ar | fiscalite | _impot_revenu | 10578/32/4/1 | 100.0 | 15073/32/23/1 | 15073/32/23/1 |  |
| ar | fiscalite | _impot_societes | 5252/24/2/1 | 100.0 | 7266/24/6/1 | 7266/24/6/1 |  |
| ar | fiscalite | _patrimoine_immobilier | 15/1/0/0 | 100.0 | 15/1/0/0 | 15/1/0/0 |  |
| ar | fiscalite | _regimes_incitation | 13/1/0/0 | 100.0 | 13/1/0/0 | 13/1/0/0 |  |
| ar | fiscalite | _taxes_fonds_speciaux | 17/1/0/0 | 100.0 | 17/1/0/0 | 17/1/0/0 |  |
| ar | fiscalite | _timbre_enregistrement | 16/1/0/0 | 100.0 | 16/1/0/0 | 16/1/0/0 |  |
| ar | fiscalite | _tva | 2760/12/3/1 | 100.0 | 4904/12/5/1 | 4904/12/5/1 |  |
| ar | fiscalite | _tva_tableaux | 20/1/0/0 | 100.0 | 36/1/0/0 | 36/1/0/0 |  |
| ar | fiscalite | index | 806/4/1/1 | 100.0 | 1578/5/3/1 | 1578/5/3/1 |  |
| ar | (pages générales) | index-institutions | 8/0/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| ar | (pages générales) | index | 332/3/0/0 | 40.7 | 197/7/0/0 | 197/7/0/0 |  |
| ar | marche_travail | _annexe_conventions | 14/1/0/0 | 100.0 | 24/1/0/0 | 24/1/0/0 |  |
| ar | marche_travail | _annexe_repertoire | 14/1/0/0 | 100.0 | 24/1/0/0 | 24/1/0/0 |  |
| ar | marche_travail | _conventions | 11/1/0/0 | 100.0 | 11/1/0/0 | 11/1/0/0 |  |
| ar | marche_travail | _employeurs | 10/1/0/0 | 100.0 | 10/1/0/0 | 10/1/0/0 |  |
| ar | marche_travail | _glossaire | 7317/76/0/0 | 100.0 | 11931/76/0/0 | 11931/76/0/0 |  |
| ar | marche_travail | _institutions | 12/1/0/0 | 100.0 | 12/1/0/0 | 12/1/0/0 |  |
| ar | marche_travail | _negociations | 11/1/0/0 | 100.0 | 11/1/0/0 | 11/1/0/0 |  |
| ar | marche_travail | _notions | 10/1/0/0 | 100.0 | 10/1/0/0 | 10/1/0/0 |  |
| ar | marche_travail | _politiques_emploi | 12/1/0/0 | 100.0 | 12/1/0/0 | 12/1/0/0 |  |
| ar | marche_travail | _rupture_contrat | 14/1/0/0 | 100.0 | 14/1/0/0 | 14/1/0/0 |  |
| ar | marche_travail | _salaire_minimum | 11/1/0/0 | 100.0 | 11/1/0/0 | 11/1/0/0 |  |
| ar | marche_travail | _temps_travail | 15/1/0/0 | 100.0 | 15/1/0/0 | 15/1/0/0 |  |
| ar | marche_travail | index | 9/1/0/0 | 100.0 | 15/2/0/0 | 15/2/0/0 |  |
| ar | (pages générales) | parcours-atmp | 8/0/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| ar | prestations_sociales | _annexe_circulaire_42 | 19/1/0/0 | 100.0 | 34/1/0/0 | 34/1/0/0 |  |
| ar | prestations_sociales | _autres_risques | 2391/13/4/0 | 100.0 | 3322/13/7/0 | 3322/13/7/0 |  |
| ar | prestations_sociales | _contributives | 263/1/0/0 | 100.0 | —/—/—/— | —/—/—/— | non rendu |
| ar | prestations_sociales | _encadre_caisses | 186/0/0/0 | 100.0 | —/—/—/— | —/—/—/— | non rendu |
| ar | prestations_sociales | _glossaire | 5746/76/0/0 | 100.0 | 10124/76/0/0 | 10124/76/0/0 |  |
| ar | prestations_sociales | _logement_social | 24/1/0/0 | 100.0 | 24/1/0/0 | 24/1/0/0 |  |
| ar | prestations_sociales | _matrice | 573/1/1/0 | 100.0 | 1120/1/1/0 | 1120/1/1/0 |  |
| ar | prestations_sociales | _non_contributives | 3535/24/7/1 | 100.0 | 6745/24/14/1 | 6745/24/14/1 |  |
| ar | prestations_sociales | _notations | 108/1/1/0 | 100.0 | —/—/—/— | —/—/—/— | non rendu |
| ar | prestations_sociales | _pnafn | 0/0/0/0 | 100 | —/—/—/— | —/—/—/— | non rendu |
| ar | prestations_sociales | _prestations_familiales | 2348/12/1/1 | 100.0 | 4672/12/7/1 | 4671/12/7/1 |  |
| ar | prestations_sociales | _soins | 17/1/0/0 | 100.0 | 17/1/0/0 | 17/1/0/0 |  |
| ar | prestations_sociales | index | 1116/5/1/0 | 100.0 | 2235/6/1/0 | 2235/6/1/0 |  |
| ar | (pages générales) | principes-structure | 8/0/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| ar | remunerations_publiques | _demo_figure_onglets | 23/0/0/1 | 100.0 | —/—/—/— | —/—/—/— | non rendu |
| ar | remunerations_publiques | _fonctions_politiques | 11/1/0/0 | 100.0 | 11/1/0/0 | 11/1/0/0 |  |
| ar | remunerations_publiques | _glossaire | 6574/74/0/0 | 100.0 | 12366/74/0/0 | 12366/74/0/0 |  |
| ar | remunerations_publiques | _references | 45/1/0/0 | 100.0 | 4133/1/0/0 | 4133/1/0/0 |  |
| ar | remunerations_publiques | _regime_conventionnel | 1312/7/0/0 | 100.0 | 1766/6/0/0 | 1766/6/0/0 |  |
| ar | remunerations_publiques | _regime_indiciaire | 5309/18/3/8 | 100.0 | 13237/17/23/8 | 13237/17/23/8 |  |
| ar | remunerations_publiques | _regime_marche_controle | 938/5/0/0 | 100.0 | 1321/4/0/0 | 1321/4/0/0 |  |
| ar | remunerations_publiques | _regime_statutaire_autonome | 1190/13/1/0 | 100.0 | 1732/13/1/0 | 1732/13/1/0 |  |
| ar | remunerations_publiques | index | 2014/7/1/2 | 100.0 | 4012/8/5/2 | 4012/8/5/2 |  |
| ar | retraites | _encadre_caisses | 194/0/0/0 | 100.0 | —/—/—/— | —/—/—/— | non rendu |
| ar | retraites | _glossaire | 7633/63/0/0 | 100.0 | 11062/63/0/0 | 11062/63/0/0 |  |
| ar | retraites | _regard_banque_mondiale | 14/1/0/0 | 100.0 | 14/1/0/0 | 14/1/0/0 |  |
| ar | retraites | _secteur_prive | 20269/53/11/14 | 100.0 | 55382/53/52/14 | 55334/53/52/14 |  |
| ar | retraites | _secteur_public | 14658/45/12/3 | 100.0 | 28359/45/26/3 | 28359/45/26/3 |  |
| ar | retraites | index | 2429/9/2/5 | 100.0 | 5558/10/12/5 | 5558/10/12/5 |  |
| ar | sante | _couverture | 17/1/0/0 | 100.0 | 17/1/0/0 | 17/1/0/0 |  |
| ar | sante | _glossaire | 1608/32/0/0 | 100.0 | 2610/32/0/0 | 2610/32/0/0 |  |
| ar | sante | _histoire | 16/1/0/0 | 100.0 | 16/1/0/0 | 16/1/0/0 |  |
| ar | sante | _hopital | 14/1/0/0 | 100.0 | 14/1/0/0 | 14/1/0/0 |  |
| ar | sante | _medecine_ville | 15/1/0/0 | 100.0 | 15/1/0/0 | 15/1/0/0 |  |
| ar | sante | index | 9/1/0/0 | 100.0 | 14/2/0/0 | 14/2/0/0 |  |
| fr | (pages générales) | a-propos | 858/7/0/0 | 100.0 | 872/8/0/0 | 872/8/0/0 |  |
| fr | agriculture | _calamites | 1970/12/1/2 | 100.0 | 3492/12/5/2 | 3492/12/5/2 |  |
| fr | agriculture | _credit | 2040/12/1/0 | 100.0 | 2652/12/1/0 | 2652/12/1/0 |  |
| fr | agriculture | _depense | 1712/13/1/3 | 100.0 | 4792/13/7/3 | 4792/13/7/3 |  |
| fr | agriculture | _eau | 1999/10/1/1 | 100.0 | 2607/10/3/1 | 2607/10/3/1 |  |
| fr | agriculture | _etudes | 23/1/0/0 | 100.0 | 23/1/0/0 | 23/1/0/0 |  |
| fr | agriculture | _glossaire | 2965/43/0/0 | 100.0 | 5415/43/0/0 | 5415/43/0/0 |  |
| fr | agriculture | _institution | 2597/10/1/0 | 100.0 | 3717/10/1/0 | 3717/10/1/0 |  |
| fr | agriculture | _investissement | 1592/11/1/1 | 100.0 | 3056/11/3/1 | 3056/11/3/1 |  |
| fr | agriculture | index | 252/2/1/0 | 93.1 | 259/3/1/0 | 246/3/1/0 |  |
| fr | (pages générales) | annexe-budget-etat | 3609/19/2/13 | — | —/—/—/— | —/—/—/— | non rendu |
| fr | (pages générales) | annexe-comptes-nation | 3152/12/7/0 | 99.7 | 3944/11/7/0 | 3943/11/7/0 |  |
| fr | (pages générales) | annexe-dette-publique | 3705/16/2/12 | — | —/—/—/— | —/—/—/— | non rendu |
| fr | (pages générales) | annexe-pib | 4758/25/10/2 | 100.0 | 37016/25/14/2 | 37016/25/14/2 |  |
| fr | (pages générales) | annexe-sources | 476/3/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| fr | caisses | _chronologie | 1034/1/1/0 | 100.0 | 2456/1/1/0 | 2456/1/1/0 |  |
| fr | caisses | _comptes_longue_periode | 2580/9/0/7 | 100.0 | 11575/9/14/7 | 11555/9/14/7 |  |
| fr | caisses | _comptes_regimes | 1506/8/2/0 | 100.0 | 2346/8/2/0 | 2346/8/2/0 |  |
| fr | caisses | _etat_caisses | 1233/4/1/0 | 100.0 | 1893/4/1/0 | 1893/4/1/0 |  |
| fr | caisses | _glossaire | 2048/24/0/0 | 100.0 | 3109/24/0/0 | 3109/24/0/0 |  |
| fr | caisses | _histoire | 2678/13/1/0 | 100.0 | 3974/13/1/0 | 3974/13/1/0 |  |
| fr | caisses | _statut_cadre | 1952/4/0/0 | 100.0 | 3312/4/0/0 | 3312/4/0/0 |  |
| fr | caisses | index | 608/3/1/0 | 100.0 | 1111/4/1/0 | 1111/4/1/0 |  |
| fr | (pages générales) | comment-constitue | 530/4/0/0 | 96.5 | 536/5/0/0 | 536/5/0/0 |  |
| fr | (pages générales) | comment-lire | 533/3/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| fr | compensation | _carburants | 6872/34/12/10 | 100.0 | 50913/34/32/10 | 50814/34/32/10 |  |
| fr | compensation | _depense | 2258/8/5/4 | 100.0 | 23076/8/13/4 | 23076/8/13/4 |  |
| fr | compensation | _electricite_gaz | 10580/27/24/11 | 100.0 | 53756/27/46/11 | 53504/27/46/11 |  |
| fr | compensation | _exterieurs | 1311/5/4/1 | 100.0 | 11315/5/6/1 | 11315/5/6/1 |  |
| fr | compensation | _glossaire | 4861/52/0/0 | 100.0 | 8065/52/0/0 | 8065/52/0/0 |  |
| fr | compensation | _incidence | 3091/6/5/5 | 100.0 | 6451/6/15/5 | 6352/6/15/5 |  |
| fr | compensation | _institution | 6145/13/7/7 | 100.0 | 26688/13/23/7 | 26655/13/23/7 |  |
| fr | compensation | _produits_base | 13367/20/8/8 | 100.0 | 65294/20/31/8 | 65096/20/31/8 |  |
| fr | compensation | _reformes | 2328/6/3/0 | 100.0 | 3501/6/3/0 | 3501/6/3/0 |  |
| fr | compensation | _transport | 9057/27/16/8 | 100.0 | 24186/27/34/8 | 24081/27/34/8 |  |
| fr | compensation | index | 894/3/0/0 | 100.0 | 908/4/0/0 | 908/4/0/0 |  |
| fr | (pages générales) | correspondance-instruments | 52/7/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| fr | cotisations_sociales | _accidents_travail | 5647/19/2/3 | 100.0 | 13406/21/13/3 | 13406/21/13/3 |  |
| fr | cotisations_sociales | _assiette | 1802/9/2/0 | 100.0 | 2895/9/3/0 | 2895/9/3/0 |  |
| fr | cotisations_sociales | _autres_branches | 1001/11/0/0 | 100.0 | 1268/11/1/0 | 1268/11/1/0 |  |
| fr | cotisations_sociales | _bilan | 1142/4/1/4 | 100.0 | 4373/4/9/4 | 4377/4/9/4 |  |
| fr | cotisations_sociales | _encadre_caisses | 208/0/0/0 | 100.0 | —/—/—/— | —/—/—/— | non rendu |
| fr | cotisations_sociales | _glossaire | 2103/25/0/0 | 100.0 | 3121/25/0/0 | 3121/25/0/0 |  |
| fr | cotisations_sociales | _maladie | 922/6/3/0 | 100.0 | 1398/6/4/0 | 1398/6/4/0 |  |
| fr | cotisations_sociales | _notations | 74/1/1/0 | 100.0 | 83/1/1/0 | 83/1/1/0 |  |
| fr | cotisations_sociales | _pensions | 1808/5/3/0 | 100.0 | 3364/5/5/0 | 3364/5/5/0 |  |
| fr | cotisations_sociales | _prelevements_salaires | 1245/10/0/0 | 100.0 | 2013/10/1/0 | 2013/10/1/0 |  |
| fr | cotisations_sociales | _regimes | 4297/16/2/0 | 100.0 | 6018/16/10/0 | 6018/16/10/0 |  |
| fr | cotisations_sociales | _taux_global | 1356/5/2/0 | 100.0 | 1958/5/4/0 | 1958/5/4/0 |  |
| fr | cotisations_sociales | _textes_modificatifs | 505/1/1/0 | 100.0 | 1341/1/1/0 | 1341/1/1/0 |  |
| fr | cotisations_sociales | index | 1590/7/1/0 | 100.0 | 2106/8/1/0 | 2106/8/1/0 |  |
| fr | education | _aides | 13397/14/31/2 | 100.0 | 21363/14/35/2 | 21330/14/35/2 |  |
| fr | education | _depense | 4338/13/10/6 | 100.0 | 16392/13/22/6 | 16392/13/22/6 |  |
| fr | education | _formation_professionnelle | 3888/6/4/0 | 100.0 | 4995/6/4/0 | 4995/6/4/0 |  |
| fr | education | _glossaire | 6394/116/0/0 | 100.0 | 11728/116/0/0 | 11728/116/0/0 |  |
| fr | education | _histoire | 3680/9/6/2 | 100.0 | 7352/9/10/2 | 7352/9/10/2 |  |
| fr | education | _scolaire | 11915/14/11/2 | 100.0 | 16362/14/15/2 | 16362/14/15/2 |  |
| fr | education | _superieur | 6446/11/3/1 | 100.0 | 8578/11/5/1 | 8578/11/5/1 |  |
| fr | education | index | 1372/4/2/0 | 100.0 | 1447/5/2/0 | 1447/5/2/0 |  |
| fr | entreprises_publiques | _annexe_couverture | 805/6/0/0 | 100.0 | 1730/6/3/0 | 1730/6/3/0 |  |
| fr | entreprises_publiques | _annexe_liste | 3370/15/3/5 | 100.0 | 12044/12/14/4 | 12044/12/14/4 |  |
| fr | entreprises_publiques | _annexe_registre | 536/3/0/0 | 100.0 | 1155/3/1/0 | 1155/3/1/0 |  |
| fr | entreprises_publiques | _autres_entreprises | 1656/3/2/3 | 100.0 | —/—/—/— | 23183/3/11/3 | rendu absent avant |
| fr | entreprises_publiques | _cessions | 3337/10/8/1 | 100.0 | —/—/—/— | 10571/10/17/1 | rendu absent avant |
| fr | entreprises_publiques | _cotees | 884/5/0/2 | 100.0 | —/—/—/— | 3375/5/7/2 | rendu absent avant |
| fr | entreprises_publiques | _eau_communications | 10878/7/4/11 | 100.0 | —/—/—/— | 55570/7/35/11 | rendu absent avant |
| fr | entreprises_publiques | _emploi_comptes | 785/4/1/3 | 100.0 | —/—/—/— | 6091/4/11/3 | rendu absent avant |
| fr | entreprises_publiques | _energie | 15015/23/10/15 | 100.0 | —/—/—/— | 71644/24/55/15 | rendu absent avant |
| fr | entreprises_publiques | _etudes | 905/6/0/0 | 100.0 | —/—/—/— | 1717/6/5/0 | rendu absent avant |
| fr | entreprises_publiques | _garanties | 5714/6/5/5 | 100.0 | —/—/—/— | 26076/6/25/5 | rendu absent avant |
| fr | entreprises_publiques | _glossaire | 4836/67/0/0 | 100.0 | 10230/67/0/0 | 10230/67/0/0 |  |
| fr | entreprises_publiques | _grandes_entreprises | 1178/5/0/3 | 100.0 | —/—/—/— | 6054/5/7/3 | rendu absent avant |
| fr | entreprises_publiques | _habitat | 9913/7/5/6 | 100.0 | —/—/—/— | 36702/7/27/6 | rendu absent avant |
| fr | entreprises_publiques | _industrie | 15177/12/7/17 | 100.0 | —/—/—/— | 88359/12/57/17 | rendu absent avant |
| fr | entreprises_publiques | _longue_periode | 947/3/1/1 | 100.0 | —/—/—/— | 3939/3/3/1 | rendu absent avant |
| fr | entreprises_publiques | _offices | 23923/12/10/18 | 100.0 | —/—/—/— | 97752/12/63/18 | rendu absent avant |
| fr | entreprises_publiques | _recettes | 1788/6/1/4 | 100.0 | —/—/—/— | 9281/7/15/4 | rendu absent avant |
| fr | entreprises_publiques | _restructuration | 3118/10/6/0 | 100.0 | —/—/—/— | 4546/10/6/0 | rendu absent avant |
| fr | entreprises_publiques | _secteur_financier | 16817/33/6/31 | 100.0 | —/—/—/— | 147540/33/94/31 | rendu absent avant |
| fr | entreprises_publiques | _statut | 8155/16/9/1 | 100.0 | —/—/—/— | 12252/16/11/1 | rendu absent avant |
| fr | entreprises_publiques | _transferts | 682/1/0/1 | 100.0 | —/—/—/— | 2881/1/8/1 | rendu absent avant |
| fr | entreprises_publiques | _transports | 28781/18/19/22 | 100.0 | —/—/—/— | 122997/18/85/22 | rendu absent avant |
| fr | entreprises_publiques | index | 1130/4/1/1 | 100.0 | 3753/5/3/1 | 3728/5/3/1 |  |
| fr | environnement | _assainissement | 903/5/1/0 | 100.0 | 1165/5/1/0 | 1165/5/1/0 |  |
| fr | environnement | _dechets | 671/4/0/0 | 100.0 | 735/4/0/0 | 735/4/0/0 |  |
| fr | environnement | _depense | 1084/7/3/1 | 100.0 | 1654/7/5/1 | 1654/7/5/1 |  |
| fr | environnement | _depollution | 668/5/2/2 | 100.0 | 1744/5/6/2 | 1744/5/6/2 |  |
| fr | environnement | _glossaire | 609/8/0/0 | 100.0 | 1101/8/0/0 | 1101/8/0/0 |  |
| fr | environnement | _institutions | 906/7/1/0 | 100.0 | 1288/6/1/0 | 1288/6/1/0 |  |
| fr | environnement | index | 561/4/1/0 | 100.0 | 569/5/1/0 | 569/5/1/0 |  |
| fr | finances_locales | _budgets | 9594/25/21/6 | 100.0 | 18629/25/33/6 | 18605/25/33/6 |  |
| fr | finances_locales | _competences | 8761/18/16/0 | 100.0 | 9760/18/16/0 | 9760/18/16/0 |  |
| fr | finances_locales | _glossaire | 3703/66/0/0 | 100.0 | 4831/66/0/0 | 4831/66/0/0 |  |
| fr | finances_locales | _histoire | 10126/18/15/1 | 100.0 | 13178/18/17/1 | 13164/18/17/1 |  |
| fr | finances_locales | _impots_activite | 6990/19/16/3 | 100.0 | 12783/19/25/3 | 12709/19/25/3 |  |
| fr | finances_locales | _impots_immeubles | 7953/24/18/5 | 100.0 | 15068/24/32/5 | 14994/24/32/5 |  |
| fr | finances_locales | _notions | 3665/21/3/0 | 100.0 | 3857/21/3/0 | 3857/21/3/0 |  |
| fr | finances_locales | _taxes_redevances | 6194/21/11/1 | 100.0 | 9797/21/16/1 | 9764/21/16/1 |  |
| fr | finances_locales | _transferts | 6913/18/17/2 | 100.0 | 11838/18/21/2 | 11830/18/21/2 |  |
| fr | finances_locales | index | 774/4/0/0 | 100.0 | 839/5/0/0 | 839/5/0/0 |  |
| fr | fiscalite | _contributions_conjoncturelles | 6316/20/17/0 | 100.0 | 7453/20/17/0 | 7453/20/17/0 |  |
| fr | fiscalite | _depenses_fiscales | 3176/9/8/1 | 100.0 | 4107/9/10/1 | 4107/9/10/1 |  |
| fr | fiscalite | _droits_consommation | 11347/36/9/1 | 100.0 | 18173/36/18/1 | 18187/36/18/1 |  |
| fr | fiscalite | _droits_douane | 26774/26/12/4 | 100.0 | 41103/26/27/4 | 41108/26/27/4 |  |
| fr | fiscalite | _glossaire | 15054/181/0/0 | 100.0 | 20652/181/0/0 | 20652/181/0/0 |  |
| fr | fiscalite | _impot_fortune | 2959/15/2/0 | 100.0 | 3263/15/2/0 | 3263/15/2/0 |  |
| fr | fiscalite | _impot_revenu | 29885/64/26/7 | 100.0 | 47699/64/70/7 | 47647/64/70/7 |  |
| fr | fiscalite | _impot_societes | 7226/25/2/1 | 100.0 | 10024/25/6/1 | 10038/25/6/1 |  |
| fr | fiscalite | _patrimoine_immobilier | 14749/24/14/3 | 100.0 | 24557/24/23/3 | 24491/24/23/3 |  |
| fr | fiscalite | _regimes_incitation | 16327/30/35/7 | 100.0 | 25445/30/49/7 | 25450/30/49/7 |  |
| fr | fiscalite | _taxes_fonds_speciaux | 6273/21/14/0 | 100.0 | 7438/21/14/0 | 7438/21/14/0 |  |
| fr | fiscalite | _timbre_enregistrement | 15212/28/21/9 | 100.0 | 44876/28/39/9 | 44593/28/39/9 |  |
| fr | fiscalite | _tva | 23301/33/24/8 | 100.0 | 44489/33/42/8 | 44517/33/42/8 |  |
| fr | fiscalite | _tva_tableaux | 19353/10/21/0 | 100.0 | 20901/10/21/0 | 20901/10/21/0 |  |
| fr | fiscalite | index | 1508/4/1/1 | 100.0 | 2484/5/3/1 | 2484/5/3/1 |  |
| fr | (pages générales) | index-institutions | 791/12/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| fr | (pages générales) | index | 1084/7/0/0 | 80.1 | 922/8/0/0 | 909/7/0/0 |  |
| fr | informel | _couverture | 724/4/3/0 | 100.0 | 860/4/3/0 | 860/4/3/0 |  |
| fr | informel | _definitions | 1157/5/2/0 | 100.0 | 1286/5/2/0 | 1286/5/2/0 |  |
| fr | informel | _estimations | 1370/7/5/0 | 100.0 | 1857/7/5/0 | 1857/7/5/0 |  |
| fr | informel | _glossaire | 1084/11/0/0 | 100.0 | 1438/11/0/0 | 1438/11/0/0 |  |
| fr | informel | _mesures | 1113/8/1/0 | 100.0 | 1485/8/1/0 | 1485/8/1/0 |  |
| fr | informel | index | 270/3/1/0 | 100.0 | 280/4/1/0 | 280/4/1/0 |  |
| fr | marche_travail | _annexe_conventions | 4429/20/5/5 | 100.0 | 15386/20/17/5 | 15221/20/17/5 |  |
| fr | marche_travail | _annexe_repertoire | 435/3/0/0 | 100.0 | 524/3/0/0 | 524/3/0/0 |  |
| fr | marche_travail | _conventions | 2943/8/3/3 | 100.0 | 9099/8/12/3 | 9099/8/12/3 |  |
| fr | marche_travail | _employeurs | 1249/10/0/2 | 100.0 | 2833/10/4/2 | 2833/10/4/2 |  |
| fr | marche_travail | _glossaire | 8247/76/0/0 | 100.0 | 13018/76/0/0 | 13018/76/0/0 |  |
| fr | marche_travail | _institutions | 1109/4/2/0 | 100.0 | 1395/4/2/0 | 1395/4/2/0 |  |
| fr | marche_travail | _negociations | 1918/4/3/0 | 100.0 | 3202/4/3/0 | 3202/4/3/0 |  |
| fr | marche_travail | _notions | 756/5/0/0 | 100.0 | 970/5/0/0 | 970/5/0/0 |  |
| fr | marche_travail | _politiques_emploi | 24794/48/35/1 | 100.0 | 32059/48/37/1 | 32059/48/37/1 |  |
| fr | marche_travail | _rupture_contrat | 7988/23/13/3 | 100.0 | 10671/23/22/3 | 10671/23/22/3 |  |
| fr | marche_travail | _salaire_minimum | 5233/26/6/6 | 100.0 | 16993/26/30/6 | 16896/26/30/6 |  |
| fr | marche_travail | _temps_travail | 9026/22/15/1 | 100.0 | 11446/22/21/1 | 11446/22/21/1 |  |
| fr | marche_travail | index | 861/3/0/0 | 100.0 | 990/4/0/0 | 990/4/0/0 |  |
| fr | (pages générales) | parcours-atmp | 246/0/0/0 | — | —/—/—/— | —/—/—/— | non rendu |
| fr | prestations_sociales | _annexe_circulaire_42 | 3764/1/8/0 | 100.0 | 3835/1/8/0 | 3835/1/8/0 |  |
| fr | prestations_sociales | _autres_risques | 11887/25/21/0 | 100.0 | 13290/25/21/0 | 13290/25/21/0 |  |
| fr | prestations_sociales | _encadre_caisses | 215/0/0/0 | 100.0 | —/—/—/— | —/—/—/— | non rendu |
| fr | prestations_sociales | _glossaire | 6504/76/0/0 | 100.0 | 10772/76/0/0 | 10772/76/0/0 |  |
| fr | prestations_sociales | _logement_social | 14144/27/22/1 | 100.0 | 23196/27/24/1 | 23210/27/24/1 |  |
| fr | prestations_sociales | _matrice | 2256/4/3/0 | 100.0 | 3193/4/3/0 | 3193/4/3/0 |  |
| fr | prestations_sociales | _non_contributives | 19938/40/41/4 | 100.0 | 32181/40/57/4 | 32135/40/57/4 |  |
| fr | prestations_sociales | _prestations_familiales | 10123/21/9/4 | 100.0 | 18658/21/21/4 | 18563/21/21/4 |  |
| fr | prestations_sociales | _soins | 13231/19/18/0 | 100.0 | 17399/19/19/0 | 17399/19/19/0 |  |
| fr | prestations_sociales | index | 2193/5/2/0 | 100.0 | 3261/6/2/0 | 3261/6/2/0 |  |
| fr | (pages générales) | principes-structure | 1613/6/1/0 | — | —/—/—/— | —/—/—/— | non rendu |
| fr | remunerations_publiques | _demo_figure_onglets | 21/0/0/1 | 100.0 | —/—/—/— | —/—/—/— | non rendu |
| fr | remunerations_publiques | _fonctions_politiques | 3009/7/8/0 | 100.0 | 3683/7/8/0 | 3683/7/8/0 |  |
| fr | remunerations_publiques | _glossaire | 7348/74/0/0 | 100.0 | 11464/74/0/0 | 11464/74/0/0 |  |
| fr | remunerations_publiques | _references | 43/1/0/0 | 100.0 | 16278/1/0/0 | 16278/1/0/0 |  |
| fr | remunerations_publiques | _regime_conventionnel | 6622/16/9/0 | 100.0 | 8510/16/9/0 | 8510/16/9/0 |  |
| fr | remunerations_publiques | _regime_indiciaire | 16785/32/29/8 | 100.0 | 29124/32/51/8 | 29074/32/51/8 |  |
| fr | remunerations_publiques | _regime_marche_controle | 4230/10/10/0 | 100.0 | 6251/10/10/0 | 6251/10/10/0 |  |
| fr | remunerations_publiques | _regime_statutaire_autonome | 15034/28/35/0 | 100.0 | 23500/28/35/0 | 23500/28/35/0 |  |
| fr | remunerations_publiques | index | 3678/8/2/3 | 100.0 | 7129/9/8/3 | 7129/9/8/3 |  |
| fr | retraites | _encadre_caisses | 205/0/0/0 | 100.0 | —/—/—/— | —/—/—/— | non rendu |
| fr | retraites | _glossaire | 8096/63/0/0 | 100.0 | 11510/63/0/0 | 11510/63/0/0 |  |
| fr | retraites | _regard_banque_mondiale | 334/1/0/0 | 100.0 | 415/1/0/0 | 415/1/0/0 |  |
| fr | retraites | _secteur_prive | 24070/53/11/14 | 100.0 | 61213/53/52/14 | 61155/53/52/14 |  |
| fr | retraites | _secteur_public | 23872/49/22/4 | 100.0 | 41559/49/41/4 | 41559/49/41/4 |  |
| fr | retraites | index | 3101/9/2/5 | 100.0 | 6429/10/12/5 | 6429/10/12/5 |  |
| fr | sante | _couverture | 5933/34/11/8 | 100.0 | 9195/16/25/8 | 9195/16/25/8 |  |
| fr | sante | _glossaire | 2029/32/0/0 | 100.0 | 3079/32/0/0 | 3079/32/0/0 |  |
| fr | sante | _histoire | 1625/6/3/0 | 99.6 | 1864/6/3/0 | 1864/6/3/0 |  |
| fr | sante | _hopital | 4222/11/9/0 | 100.0 | 6211/8/12/0 | 6211/8/12/0 |  |
| fr | sante | _medecine_ville | 1770/7/4/1 | 100.0 | 2500/7/6/1 | 2500/7/6/1 |  |
| fr | sante | index | 345/1/0/0 | 100.0 | 352/2/0/0 | 352/2/0/0 |  |
| fr | transport | _aerien_maritime | 783/4/3/0 | 100.0 | 931/4/3/0 | 931/4/3/0 |  |
| fr | transport | _depense | 1733/9/2/0 | 100.0 | 2062/9/2/0 | 2062/9/2/0 |  |
| fr | transport | _ferroviaire | 527/4/0/0 | 100.0 | 675/4/0/0 | 675/4/0/0 |  |
| fr | transport | _glossaire | 1043/15/0/0 | 100.0 | 1680/15/0/0 | 1680/15/0/0 |  |
| fr | transport | _infrastructure | 791/5/0/0 | 100.0 | 1120/5/0/0 | 1120/5/0/0 |  |
| fr | transport | _institution | 1357/7/5/0 | 100.0 | 2557/7/5/0 | 2557/7/5/0 |  |
| fr | transport | _rapports | 1793/9/0/0 | 100.0 | 2037/9/0/0 | 2037/9/0/0 |  |
| fr | transport | _urbain | 1232/7/0/0 | 100.0 | 1741/7/0/0 | 1741/7/0/0 |  |
| fr | transport | index | 1519/7/3/2 | 100.0 | 4147/8/7/2 | 4169/8/7/2 |  |

## Suivi — point 11 du socle (15/12/2026)

Branchés sur le socle (0c0b6c2) : `annexe-sources.qmd` → `socle.annexe_sources.rendre()` avec
`sources_parametres.yml` (472 lignes identiques ; `figures/annexe_sources.py` retiré) ;
`reconstruire_comptes.py` → `socle.encadre_comptes` (seuls changent « recueil »/« المؤلَّف » →
« guide »/« الدليل » et les libellés arabes relus) ; `qa_commun.py` → `socle.pages_controle` ;
`taux_bareme.py` → shim sur `socle.bareme_figures` (+ `set_unite`) ; copie d'`abscisse_date` retirée
de `figtools.py` ; `mesurer_rendu.py` retiré. Renvois non résolus corrigés (sections `.unnumbered`
appelées par `@sec-…`, étiquette arabe `sec-tva-en-bref`, légende du tableau
`tbl-fl-hist-modifs-communes` en arabe) : la recette n'en compte plus aucun.
Reste : titres arabes de `retraites/_secteur_prive.qmd` (§ 1989 et 1995) encore en français.
