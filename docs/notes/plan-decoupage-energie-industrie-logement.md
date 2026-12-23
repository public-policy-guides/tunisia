# Plan de découpage — volumes « L'industrie et les mines », « L'énergie », « Le logement et la construction »

Architecte, 2026 (état du dépôt : `main`, après d05f1eb5 « portage du précis, option 1 »). Plan seul :
aucun `.qmd` écrit. Décision de l'utilisateur : découper les trois monolithes hérités du volume
« Les entreprises publiques » en chapitres par sous-thème. **Découpage conservateur** : on déplace des
sections entières (titres, ancres `{#…}`, blocs de code, registres, `TODO` inchangés) ; les seuls
ajouts sont listés au § 0.3.

## 0. Principes retenus (valables pour les trois volumes)

### 0.1 Frontière cœur / secondaire et types de chapitres

- Le **cœur** de chaque volume, pour ces chapitres, est l'**entreprise publique** de la branche : chaque
  section d'entreprise est un chapitre (ou demi-chapitre) de type **institution** (r. 32 : naissance,
  statut, ce qu'elle sert, comptes, longue période). Tout ce qui concerne une entreprise (statut, capital,
  garanties JORT, dette envers l'État, commissaires aux comptes, participations, registre des textes)
  **reste dans sa section** ; rien n'en part vers `_institutions` ni `_depense`.
- Une seule section est un **dispositif** : « Les énergies renouvelables et le photovoltaïque »
  (`sec-ep-enr`, déjà `.domicile-unique`, avec mise en place, grandes réformes, état du droit, longue
  période). Son cœur est l'ouverture de la production d'électricité renouvelable (loi de 2015) ; ses
  secondaires (STEG Énergies renouvelables, commission technique de production privée,
  autoproduction photovoltaïque) **restent avec lui**, y compris la filiale STEG-ER, qui ne part pas au
  chapitre STEG (elle n'existe dans le texte que comme opérateur du dispositif). Il devient un chapitre
  de type dispositif, distinct du chapitre institution de la STEG (r. 32-33 : une seule épine par
  chapitre).
- Les sections **transversales** d'un volume (vue d'ensemble, longue période du secteur, source des
  chiffres) restent dans le fichier d'origine, réduit à un **chapitre d'ouverture** qui garde l'ancre
  `sec-ep-<secteur>` ; le seul contenu transversal qui relève de la dépense (« Ce que le secteur coûte
  et rapporte ») part à `_depense.qmd`.

### 0.2 Règle mécanique de découpage

- **Fichier d'origine conservé** (`_industrie.qmd`, `_energie.qmd`, `_habitat.qmd`) comme chapitre
  d'ouverture : il garde son titre de niveau 1, son ancre (`sec-ep-industrie`, `sec-ep-energie`,
  `sec-ep-habitat`) et sa classe `.domicile-unique`. Raison : 20 liens entrants en `fr` (+ 1 en `ar`)
  visent `…/_<fichier>.html#sec-ep-<secteur>`, plus les `@sec-ep-<secteur>` des trois `index.qmd`, le
  golden et les `_gen/overview-adjacent.md` ; tous restent valides sans retouche.
- **Chapitre à plusieurs entreprises** : titre de niveau 1 **neuf** avec ancre `sec-<volume>-<thème>`
  et `.domicile-unique`, une phrase de chapeau (§ 0.3), puis les sections `##` d'origine **telles
  quelles** (mêmes niveaux, mêmes ancres).
- **Chapitre à une seule section** (STEG, énergies renouvelables, SNCPA, AFI) : la section est
  **promue** — son `##` devient `#` (même titre, même ancre, `.domicile-unique` ajoutée si absente) et
  ses `###` deviennent `##`. Pas de titre-coquille au-dessus d'une section unique.
- Les renvois `@sec-…`, `@fig-…`, `@tbl-…` entre chapitres **d'un même volume** se résolvent (book
  Quarto) : on n'y touche pas. Les liens de fragment `](#r-…)` (ancres de ligne de registre) **ne se
  résolvent pas d'une page à l'autre** : ceux qui changent de page sont réécrits en
  `](./_<cible>.html#r-…)` (liste exacte aux § 1-3). Les liens `#g-…` (infobulles de glossaire, JS
  global) ne dépendent pas de la page : rien à faire.

### 0.3 Ajouts nécessaires (et seulement ceux-là)

1. Titre de niveau 1 + une phrase de chapeau par chapitre neuf à plusieurs entreprises, qui nomme
   les entreprises et renvoie à la vue d'ensemble (`@sec-ep-<secteur>`) — aucun fait nouveau.
2. Une ligne `- @sec-… — …` par chapitre neuf dans « Le plan du volume » de chaque `index.qmd`
   (r. 34 ; forme `@sec-x — `, jamais `@sec-x. `) ; la ligne existante `@sec-ep-<secteur>` est
   ramenée au chapitre d'ouverture. Prose à écrire par le rédacteur à partir des phrases existantes
   (l. 21 des trois `index.qmd`).
3. Réécriture des liens listés aux § 1-3 et § 4 (chemin seulement ; libellé « section » → « chapitre »
   quand la cible est promue).
4. Un `<!-- TODO (rédacteur) -->` dans chaque chapitre d'ouverture : son paragraphe liminaire dit
   encore « ce chapitre présente, une par une… » / « chaque section… » ; à ajuster après le découpage
   (non fait ici : pas de réécriture).
5. Les ébauches `_institutions` / `_depense` reçoivent des `TODO` sourcés (§ 1.3, 2.3, 3.3) ;
   leur lien vers le chapitre des entreprises reste valide.

---

## 1. Volume « L'industrie et les mines » (`site/fr/industrie/`)

Monolithe : `_industrie.qmd`, 28 051 mots (au-delà du seuil de 25 000 de la r. 33), 7 entreprises en
deux familles que le chapitre nomme lui-même (« le phosphate et la chimie d'un côté ; la sidérurgie, le
ciment, le papier et le foncier industriel de l'autre », l. 9).

### 1.1 Nouveaux chapitres

| Fichier | Titre (niveau 1) | Ancre | Contenu (lignes du fichier actuel) | ≈ mots |
|---|---|---|---|---|
| `_industrie.qmd` (conservé) | Les entreprises publiques de l'industrie et des mines | `sec-ep-industrie` | l. 1-5 (titre, liminaire, TODO) · `## En bref {#sec-ep-ind-en-bref}` (7-17) · `## Le secteur sur la longue période {#sec-ep-ind-longue-periode}` (18-30) · `## D'où viennent les chiffres {#sec-ep-ind-source}` (913-916) | 1 150 |
| `_phosphates.qmd` (neuf) | Les phosphates et les engrais | `sec-industrie-phosphates` | `## La CPG {#sec-ep-ge-cpg}` (31-129) · `## Le Groupe chimique tunisien {#sec-ep-ge-gct}` (130-232) | 6 400 |
| `_siderurgie_ciment.qmd` (neuf) | La sidérurgie et le ciment | `sec-industrie-siderurgie-ciment` | `## El Fouladh {#sec-ep-ge-fouladh}` (233-418, avec `### …-rapports`, `### …-cac`) · `## Les Ciments de Bizerte {#sec-ep-ge-cimbiz}` (419-594, avec `### …-cac`, `### …-perimetre`) · `## Les Ciments d'Oum El Kélil {#sec-ep-ge-cimoek}` (595-676) | 11 550 |
| `_cellulose.qmd` (neuf) | La SNCPA (section promue) | `sec-ep-ge-sncpa` | l. 677-791 | 3 150 |
| `_foncier_industriel.qmd` (neuf) | L'Agence foncière industrielle (section promue) | `sec-ep-ge-afi` | l. 792-912 | 5 400 |
| `_depense.qmd` (ébauche existante) | La dépense publique | `sec-industrie-depense` | reçoit `## Ce que le secteur coûte et rapporte {#sec-ep-ind-cout-rapport}` (917-fin) après son paragraphe d'ébauche | +350 |

Figures et tableaux : chacun suit sa section, sans changement de label —
CPG : `fig-ep-cpg-va`, `fig-ep-cpg-fiches`, `tbl-ep-registre-cpg` ; GCT : `fig-ep-gct-va`,
`fig-ep-gct-fiches`, `tbl-ep-registre-gct` ; El Fouladh : `fig-ep-fouladh-va`, `-budget`, `-fiches`,
`-cac`, `tbl-ep-registre-fouladh` ; Ciments de Bizerte : `fig-ep-ciments-va` (les deux cimenteries,
d'où le regroupement), `fig-ep-cimbiz-budget`, `-fiches`, `-cac`, `tbl-ep-registre-cimbiz` ; Oum El
Kélil : `fig-ep-cimoek-fiches`, `tbl-ep-registre-cimoek` ; SNCPA : `fig-ep-sncpa-budget`, `-fiches`,
`tbl-ep-registre-sncpa` ; AFI : `fig-ep-afi-budget`, `-fiches`, `tbl-ep-registre-afi`.

Ordre retenu : celui du fichier (des plus grosses aux plus petites, choix du plan pilote
`entreprises_publiques-industrie-plan.md`) ; regroupement par sous-thème seulement.

### 1.2 Liens internes à réécrire (fragments `#r-` qui changent de page)

Tous dans `## Le secteur sur la longue période` (l. 22-28), qui reste dans `_industrie.qmd` :

| Lien actuel | Nouveau lien |
|---|---|
| `(#r-ep-cimbiz-1959)`, `(#r-ep-cimbiz-1975)` | `(./_siderurgie_ciment.html#r-ep-cimbiz-1959)`, `…-1975` |
| `(#r-ep-sncpa-1988)` | `(./_cellulose.html#r-ep-sncpa-1988)` |
| `(#r-ep-afi-1987)`, `(#r-ep-afi-1991)` | `(./_foncier_industriel.html#r-ep-afi-1987)`, `…-1991` |
| `(#r-ep-gct-1993)`, `(#r-ep-cpg-1996)` | `(./_phosphates.html#r-ep-gct-1993)`, `…#r-ep-cpg-1996` |
| `(#r-ep-cimoek-2000)` | `(./_siderurgie_ciment.html#r-ep-cimoek-2000)` |
| `(#r-ep-fouladh-2013)` | `(./_siderurgie_ciment.html#r-ep-fouladh-2013)` |

Restent tels quels (résolus par le book) : les `@sec-ep-ge-*` de « En bref », « longue période »
et « coût et rapport » ; les 14 `@sec-ep-ind-source` des sept sections d'entreprise.

### 1.3 `_institutions.qmd` et `_depense.qmd`

- **`_institutions`** : **rien à déplacer** (les mentions de tutelle des l. 631, 825, 879-880 sont
  propres à une entreprise et restent dans sa section). À ajouter (TODO documentaliste, déjà posé) :
  ministère de tutelle et ses structures, agences de promotion de l'industrie, avec textes de création
  (JORT, décrets d'attributions) — **non documenté dans le dépôt** ; aucune série. Le lien
  `./_industrie.html#sec-ep-industrie` (l. 7) reste valide ; ajouter les liens vers les quatre chapitres
  neufs (ajout § 0.3).
- **`_depense`** : déplacement de `sec-ep-ind-cout-rapport` (ci-dessus) ; sa première phrase (« Ce
  chapitre dit, entreprise par entreprise… ») devient inexacte → TODO rédacteur. Séries à exploiter
  (vérifiées dans `~/projets/tunisia-data/data/processed/entreprises-publiques/` et
  `data/seriescache/`) :

| Série (cache) | Fichier de l'entrepôt | Ce qu'elle donne pour la branche | État |
|---|---|---|---|
| `entreprises-publiques-transferts-par-entreprise` | `transferts_par_entreprise_2017_2022.csv` | AFI 2018-2022, Ciments de Bizerte 2018-2022, El Fouladh 2017-2021, SNCPA 2017-2022 (CPG, GCT, Oum El Kélil absents) | faisable |
| `entreprises-publiques-transferts-par-etablissement` | `transferts_budget_par_etablissement_2017_2024.csv` | bloc « industrie » : ligne du ministère de l'Industrie (et de l'Énergie), STIR, STEG, 2017-2024 | faisable, **mais** la ligne ministère couvre l'énergie : ne pas l'additionner à STIR + STEG (vérifier l'emboîtement à la fiche `sources/minfin-transferts-par-etablissement.md`) |
| `garanties-etat` | `garanties_etat_2016_2024.csv` | **agrégats seulement** (plafond, garanties accordées, encours, par nature) ; aucune ventilation par entreprise ni par branche | pas de ligne de branche possible → lacune |
| `entreprises-publiques-dividendes-etat` | `dividendes_etat_2017_2023.csv` | total par exercice 2017-2023 ; cumul 2021-2023 de la CPG (`cumul_part_etat:cpg`, 50 MD) | faisable (une ligne de prose, déjà au chapitre) |
| `entreprises-publiques-dettes-creances-croisees` | `dettes_creances_croisees_2021_2023.csv` | CPG, SNCPA | faisable |
| `entreprises-publiques-fiches-entreprises` | `fiches_entreprises_2018_2023.csv` | les 7 entreprises, dont `subventions_exploitation`, `dette_etat` | faisable |

  Nature : agrégats (transferts, dividendes, garanties) → part de la dépense (ou des recettes) de
  l'État et du PIB, jamais en monnaie constante ; une figure par famille de chiffres.

### 1.4 Bloc `structure-fr.yml` (l. 192-209, volume `industrie`)

```yaml
    chapitres:
    - index.qmd
    - _institutions.qmd
    - _industrie.qmd
    - _phosphates.qmd
    - _siderurgie_ciment.qmd
    - _cellulose.qmd
    - _foncier_industriel.qmd
    - _depense.qmd
    - _etudes.qmd
```

`adjacent_topics` du volume, l. 208 (vise un chapitre de l'énergie découpé) — à scinder :

```yaml
    - {topic: Le raffinage et le transport des produits pétroliers, volume: energie, chapter: _produits_petroliers.qmd}
    - {topic: L'exploration et la production d'hydrocarbures, volume: energie, chapter: _hydrocarbures.qmd}
```

---

## 2. Volume « L'énergie » (`site/fr/energie/`)

Monolithe : `_energie.qmd`, 26 633 mots, 6 entreprises et un dispositif (énergies renouvelables),
sans vue d'ensemble.

### 2.1 Nouveaux chapitres

| Fichier | Titre (niveau 1) | Ancre | Contenu (lignes actuelles) | ≈ mots |
|---|---|---|---|---|
| `_energie.qmd` (conservé) | Les entreprises publiques de l'énergie | `sec-ep-energie` | l. 1-6 (titre, deux paragraphes liminaires) | 270 |
| `_electricite.qmd` (neuf) | La Société tunisienne de l'électricité et du gaz (STEG) (section promue) | `sec-ep-steg` | l. 7-193 ; `### …-rapports`, `### …-cac`, `### …-participations` → `##` | 4 100 |
| `_renouvelables.qmd` (neuf) | Les énergies renouvelables et le photovoltaïque (section promue) | `sec-ep-enr` (`.domicile-unique` déjà là) | l. 194-297 ; les 7 `###` (`-mise-en-place`, `-reformes`, `-etat-du-droit`, `-steg-er`, `-commission`, `-autoproduction`, `-longue-periode`) → `##` | 2 450 |
| `_hydrocarbures.qmd` (neuf) | L'exploration et la production d'hydrocarbures | `sec-energie-hydrocarbures` | `## … (ETAP) {#sec-ep-etap}` (298-469, avec ses 3 `###`) · `## … (CTF) {#sec-ep-ge-ctf}` (844-fin) | 6 700 |
| `_produits_petroliers.qmd` (neuf) | Le raffinage, le transport et la distribution des produits pétroliers | `sec-energie-produits-petroliers` | `## … (STIR) {#sec-ep-ge-stir}` (470-590) · `## … (SOTRAPIL) {#sec-ep-ge-sotrapil}` (682-843, avec ses 2 `###`) · `## … (SNDP) {#sec-ep-ge-sndp}` (591-681) | 13 050 |

Ordre dans `_produits_petroliers` : filière amont → aval (raffinage, transport, distribution), donc
SOTRAPIL avant SNDP (déplacement de bloc entier, sans effet sur les renvois). Si l'on préfère l'ordre
du fichier, STIR-SNDP-SOTRAPIL convient aussi.

Figures et tableaux suivant leur section : STEG `fig-ep-steg-va`, `-fiches`, `-comptes`, `-cac`,
`tbl-ep-registre-steg` ; ENR `tbl-ep-enr-jalons`, `tbl-ep-enr-reformes`, `tbl-ep-enr-regimes`,
`tbl-ep-registre-enr` ; ETAP `fig-ep-etap-va`, `-fiches`, `-rapports`, `-cac`, `tbl-ep-registre-etap` ;
CTF `fig-ep-ctf-fiches`, `tbl-ep-registre-ctf` ; STIR `fig-ep-stir-budget`, `-fiches`,
`tbl-ep-registre-stir` ; SNDP `fig-ep-sndp-fiches`, `tbl-ep-registre-sndp` ; SOTRAPIL
`fig-ep-sotrapil-va`, `-fiches`, `-cac`, `tbl-ep-registre-sotrapil`.

### 2.2 Liens internes à réécrire

| Où | Lien actuel | Nouveau lien |
|---|---|---|
| `_renouvelables` (ex-l. 194-297), 2 occurrences | `(#r-ep-steg-1962)` | `(./_electricite.html#r-ep-steg-1962)` |

Restent tels quels : `@sec-ep-enr` du liminaire ; les 3 `@sec-ep-steg…` de l'ENR ; les `@sec-ep-ge-ctf`,
`@sec-ep-ge-sndp`, `@sec-ep-ge-sotrapil` de l'ETAP ; `(#r-ep-stir-1975)` dans SNDP (même chapitre
`_produits_petroliers`) ; les 21 liens `#r-ep-enr-*` internes à l'ENR.

### 2.3 `_institutions.qmd` et `_depense.qmd`

- **`_institutions`** : rien à déplacer. La commission technique de production privée
  (`sec-ep-enr-commission`) est un secondaire du dispositif : **elle reste** au chapitre
  `_renouvelables` ; `_institutions` y renvoie par un lien. À documenter (TODO existant) : ministère de
  tutelle et ses structures ; l'ANME n'est connue du dépôt que comme copilote du PROSOL Elec (l. 210)
  — son texte de création n'est pas au dossier (question au documentaliste).
- **`_depense`** : rien à déplacer du monolithe (les flux État-entreprise restent dans chaque section
  d'entreprise). Déjà là : `fig-energie-transferts` (STIR + STEG, 2017-2024). À ajouter (TODO
  existant, séries vérifiées) :

| Série (cache) | Ce qu'elle donne | État |
|---|---|---|
| `entreprises-publiques-transferts-par-entreprise` | STEG et STIR, 2017-2022 (ETAP, SNDP, SOTRAPIL, CTF absentes) | faisable ; recouvre la série par établissement : une seule des deux en figure |
| `entreprises-publiques-dividendes-etat` | `dont_etap` 2017-2019 (109,0 ; 295,0 ; 146,5 MD) ; cumul 2021-2023 de la SNDP | faisable (prose ou point de figure) |
| `garanties-etat` | agrégats seulement | lacune (pas de ligne STEG/STIR) ; seul chiffre STEG : dette extérieure garantie 2016 dans `etudes_rapportees.csv` (Banque mondiale, rapport extérieur) → `_etudes` |
| `entreprises-publiques-dettes-creances-croisees` | ETAP, SNDP, STEG, STIR, 2021-2023 | faisable |
| `steg-subvention-exploitation` | subvention d'exploitation de la STEG | faisable ; renvoi à `compensation/_electricite_gaz` pour ce qu'elle finance |

### 2.4 Bloc `structure-fr.yml` (l. 211-229, volume `energie`)

```yaml
    chapitres:
    - index.qmd
    - _institutions.qmd
    - _energie.qmd
    - _electricite.qmd
    - _renouvelables.qmd
    - _hydrocarbures.qmd
    - _produits_petroliers.qmd
    - _depense.qmd
    - _etudes.qmd
```

`adjacent_topics` du volume, l. 228 : `chapter: _industrie.qmd` → `chapter: _phosphates.qmd`.

---

## 3. Volume « Le logement et la construction » (`site/fr/logement/`)

Monolithe : `_habitat.qmd`, 16 987 mots (sous le seuil ; découpage par décision de l'utilisateur),
5 entreprises.

### 3.1 Nouveaux chapitres

| Fichier | Titre (niveau 1) | Ancre | Contenu (lignes actuelles) | ≈ mots |
|---|---|---|---|---|
| `_habitat.qmd` (conservé) | Les entreprises publiques de l'habitat et de l'équipement | `sec-ep-habitat` | l. 1-8 (titre, liminaire, `## La source {#sec-ep-habitat-source}`) | 400 |
| `_promotion_immobiliere.qmd` (neuf) | Le foncier et la promotion immobilière | `sec-logement-promotion` | `## L'Agence foncière d'habitation {#sec-ep-ge-afh}` (9-85) · `## La Société de promotion des logements sociaux {#sec-ep-ge-sprols}` (86-163) · `## La SNIT {#sec-ep-ge-snit}` (164-248) | 11 500 |
| `_renovation_travaux.qmd` (neuf) | La rénovation urbaine et les travaux publics | `sec-logement-renovation-travaux` | `## L'Agence de réhabilitation et de rénovation urbaine {#sec-ep-ge-arru}` (249-319) · `## La Société générale d'entreprises de matériel et de travaux {#sec-ep-ge-sogemt}` (320-fin) | 5 050 |

Figures/tableaux : `fig-ep-afh-fiches`, `tbl-ep-registre-afh` ; `fig-ep-sprols-fiches`,
`tbl-ep-registre-sprols` ; `fig-ep-snit-fiches`, `tbl-ep-registre-snit` ; `fig-ep-arru-fiches`,
`tbl-ep-registre-arru` ; `fig-ep-sogemt-budget`, `-fiches`, `tbl-ep-registre-sogemt`.

Frontière : la SPROLS reste ici (entreprise de promotion) ; le logement social comme prestation reste
au volume « Les prestations sociales » (`_logement_social.qmd`), déjà dit au liminaire.

### 3.2 Liens internes : aucun lien `#r-` ni `@` ne traverse les sections. Les deux liens de la l. 40
vers l'AFI changent (§ 4).

### 3.3 `_institutions.qmd` et `_depense.qmd`

- **`_institutions`** : **n'existe pas** dans ce volume (le manifeste ne liste que `_habitat`,
  `_depense`, `_etudes`). Rien à y déplacer. Option (à arbitrer, § 6) : créer une ébauche
  `_institutions.qmd` `{#sec-logement-institutions}` (tutelle : ministère de l'Équipement et de
  l'Habitat, que le chapitre nomme l. 72, 82, 90, 116) — symétrie avec les deux autres volumes.
- **`_depense`** : rien à déplacer. À ajouter (TODO existant) :

| Série (cache) | Ce qu'elle donne | État |
|---|---|---|
| `entreprises-publiques-transferts-par-entreprise` | SOGEMT 2020-2022 seulement ; **AFH, SPROLS, SNIT absentes** du fichier alors que `## La source` dit que le rapport donne leurs transferts (éditions LF 2022-2024) | à dépouiller d'abord (entrepôt) ; en attendant, `fiches_entreprises` (`subventions_exploitation`, `subventions_investissement`) pour les 5 |
| `garanties-etat` | agrégats seulement | lacune |
| `entreprises-publiques-dividendes-etat` | aucune entreprise de la branche nommée | rien |
| `entreprises-publiques-dettes-creances-croisees` | aucune entreprise de la branche | rien ; `dette_etat` des fiches à la place |
| missions « Équipement » et « Habitat » du budget | **aucune série** dans l'entrepôt (`jort-lf-budget-etat` ne ventile pas par ministère) | lacune |

### 3.4 Bloc `structure-fr.yml` (l. 230-246, volume `logement`)

```yaml
    chapitres:
    - index.qmd
    - _habitat.qmd
    - _promotion_immobiliere.qmd
    - _renovation_travaux.qmd
    - _depense.qmd
    - _etudes.qmd
```

(avec `- _institutions.qmd` après `index.qmd` si l'option est retenue).
`adjacent_topics` du volume, l. 246 : `chapter: _industrie.qmd` → `chapter: _foncier_industriel.qmd`.

---

## 4. Liens entrants venant d'autres volumes (grep `site/fr`, `site/ar`, `.qmd`/`.md`/`.yml`)

**À réécrire** (ancre déplacée vers un nouveau fichier) :

| Fichier : ligne | Cible actuelle | Nouvelle cible |
|---|---|---|
| `fr/entreprises_publiques/_cotees.qmd:3` | `../industrie/_industrie.html#sec-ep-ge-cimbiz` | `../industrie/_siderurgie_ciment.html#sec-ep-ge-cimbiz` |
| `fr/entreprises_publiques/_grandes_entreprises.qmd:11` (×1) et `:73` | `../energie/_energie.html#sec-ep-steg` | `../energie/_electricite.html#sec-ep-steg` (libellé « section » → « chapitre ») |
| `fr/entreprises_publiques/_grandes_entreprises.qmd:11` | `../energie/_energie.html#sec-ep-etap` | `../energie/_hydrocarbures.html#sec-ep-etap` |
| `fr/compensation/_electricite_gaz.qmd:836` | `../energie/_energie.html#sec-ep-enr` (libellé « Les entreprises publiques de l'énergie ») | `../energie/_renouvelables.html#sec-ep-enr` (libellé : titre du chapitre) |
| `fr/compensation/_electricite_gaz.qmd:841` | `../energie/_energie.html#sec-ep-enr-etat-du-droit` | `../energie/_renouvelables.html#sec-ep-enr-etat-du-droit` |
| `ar/compensation/_electricite_gaz.qmd:836` et `:841` | idem | idem (lien seulement) |
| `fr/logement/_habitat.qmd:40` (×2, part dans `_promotion_immobiliere`) | `../industrie/_industrie.html#sec-ep-ge-afi` | `../industrie/_foncier_industriel.html#sec-ep-ge-afi` (« section » → « chapitre ») |

**Restent valides sans retouche** (ancre restée dans le fichier d'ouverture) : les liens
`#sec-ep-energie` (`compensation/_carburants:15` fr et ar, `entreprises_publiques/_autres_entreprises:3`,
`_eau_communications:3`, `_energie:3`, `_grandes_entreprises:3`, `_offices:3`, `energie/_institutions:7`,
`industrie/_industrie:3`), `#sec-ep-industrie` (`_autres_entreprises`, `_eau_communications`,
`_grandes_entreprises`, `_industrie`, `_offices`, `industrie/_institutions:7`, `logement/_habitat:3`),
`#sec-ep-habitat` (`_autres_entreprises`, `_grandes_entreprises`, `_habitat`, `_offices`,
`industrie/_industrie:3`) ; les `@sec-ep-energie|industrie|habitat` des trois `index.qmd` ; les
`@sec-ep-*-renvoi` de `entreprises_publiques/index.qmd` (ancres des renvois, non touchés).
Option : compléter les trois chapitres-renvois du volume EP par un lien vers chaque chapitre neuf
(ajout facultatif, non requis pour la validité).

**Manifestes, `adjacent_topics`** (puis `ppg-volume-overview` pour régénérer `_gen/`) :

| Fichier : ligne | Actuel | Nouveau |
|---|---|---|
| `structure-fr.yml:208` (industrie) | `energie`, `_energie.qmd` (raffinage + hydrocarbures) | deux entrées : `_produits_petroliers.qmd`, `_hydrocarbures.qmd` (§ 1.4) |
| `structure-fr.yml:228` (energie) | `industrie`, `_industrie.qmd` (phosphates) | `_phosphates.qmd` |
| `structure-fr.yml:246` (logement) | `industrie`, `_industrie.qmd` (AFI) | `_foncier_industriel.qmd` |
| `structure-fr.yml:343` (compensation) | `energie`, `_energie.qmd` (électricité, ENR, prix de rachat) | `_renouvelables.qmd` |
| `structure-fr.yml:496` (prestations_sociales) | `logement`, `_habitat.qmd` | inchangé (chapitre d'ouverture) ou `_promotion_immobiliere.qmd` (plus précis, recommandé) |
| `structure-ar.yml:242` | `energie`, `_energie.qmd` | `_renouvelables.qmd` |
| `structure-ar.yml:391` | `logement`, `_habitat.qmd` | comme l. 496 fr |

Les trois volumes ont `edition: fr` dans `structure-ar.yml` : pas de liste de chapitres à y modifier.
Notes de travail (`backlog-precis-herite.md`, `entreprises_publiques-industrie-plan.md`,
`backlog-bascule-12-volumes.md`) : mentions historiques, non modifiées.

## 5. Risques et contrôles

- **Conservation** : `uv run python scripts/conservation_chapitre.py site/fr/<vol>/<monolithe>.qmd
  --ancien HEAD --nouveaux <monolithe> <chapitres neufs…> [<vol>/_depense.qmd] --detail` doit ne
  lister que les phrases neuves du § 0.3 et les liens réécrits ; aucun bloc de code, ancre, clé, `#g-`
  ni `TODO` perdu. Pour industrie, ajouter `_depense.qmd` aux `--nouveaux` (cout-rapport).
- **Crossref** : numéros de chapitres, sections, figures et tableaux renumérotés (le golden et les
  libellés « Figure 3.x » changent) ; `@sec-` intra-volume sans risque. Les fragments `#r-` (11 en tout,
  § 1.2, 2.2) sont le seul piège silencieux : Quarto ne les signale pas. Contrôle : après rendu, grep
  des `href="#r-` des pages produites contre les `id="r-` de la même page.
- **Sections promues** (STEG, ENR, SNCPA, AFI) : passage `###`→`##` à faire sur toute la section,
  `.domicile-unique` ajoutée au `#` (STEG, SNCPA, AFI) ; l'ENR la porte déjà — ne pas la dupliquer.
- **Titres de chapitre promus brefs** (« La SNCPA ») : lisibles en table des matières mais terses ;
  un éventuel allongement est une retouche de rédaction, hors de ce plan.
- **Freeze** : `_freeze/_industrie`, `_freeze/_habitat`, `_freeze/_energie` deviennent partiellement
  orphelins ; les chapitres neufs n'ont aucun freeze → rendu local avec exécution (séries en
  `data/seriescache/`, modules `figures/` et `figures.ep` inchangés, `figdata/` par slug inchangé),
  puis commit des `_freeze/<nouveau>/` et de `socle-dependances.json` ; purger les entrées orphelines.
  La CI (`ppg-assemble`) s'appuie sur le freeze : ne pas pousser sans lui.
- **Golden** (`golden/contenu.json`) : pages `fr/energie/_energie.html`, `fr/industrie/_industrie.html`,
  `fr/logement/_habitat.html` fortement réduites, 9 pages nouvelles → `ppg-golden verify` échouera ;
  recapture (`ppg-golden capture`) après vérification que les cellules se retrouvent, réparties.
- **`_quarto.yml`** des volumes : engendrés par `ppg-structure` — ne pas éditer à la main ; relancer
  après la modification du manifeste.
- **Manifeste partagé** : `structure-fr.yml`/`structure-ar.yml` sont aussi touchés par les chantiers
  synthese, cadre, fiscalite en parallèle → modifier par hunks ciblés (blocs `chapitres` des trois
  volumes et 6 lignes `adjacent_topics`), relire le diff avant commit.
- **Liens profonds externes** (signets vers `_industrie.html#sec-ep-ge-…`) : ils tombent sur la page
  d'ouverture, sans l'ancre ; acceptable (pas de mécanisme de redirection d'ancre dans
  `site.redirections`, qui redirige des pages).
- **Index** : `ppg-verify-all` (contrôle `overview`) attend une entrée de plan par chapitre ; à faire
  dans le même changement.
- **Cliquets** : `tableaux-bruts.lock.yml`, `tables*.lock.yml` ne contiennent aucune clé de ces
  chapitres — rien à renommer (vérifié).

## 6. Points à arbitrer (recommandation en tête)

1. **Fichier d'ouverture conservé** vs suppression. *Recommandé : conserver* (zéro lien cassé sur 20,
   golden stable). Contre : `_energie.qmd` n'a plus que 270 mots ; alternative : verser ses deux
   paragraphes dans `index.qmd` et réécrire 9 liens supplémentaires (8 fr, 1 ar).
2. **STEG et ENR séparés** vs un chapitre « L'électricité » (6 550 mots). *Recommandé : séparés*
   (institution vs dispositif, r. 32-33 ; le dispositif ENR a sa propre épine 2015-2024).
3. **Industrie, entreprises seules** (SNCPA, AFI en chapitres propres) vs SNCPA rattachée à
   « La sidérurgie et le ciment » (« Les industries manufacturières », 14 700 mots). *Recommandé :
   séparés* — le papier d'alfa n'est pas un matériau de construction, l'AFI est du foncier ; contre :
   deux chapitres d'une entreprise (la règle « trois entités par secteur » du TODO l. 5 n'est plus
   tenue, mais elle ne l'est pas non plus pour les phosphates).
4. **Logement : 2 chapitres** vs 3 (ARRU et SOGEMT séparées, 2 700 et 2 300 mots). *Recommandé : 2*.
5. **`_institutions` pour le logement** : *recommandé : créer l'ébauche* (symétrie, tutelle nommée
   dans le chapitre) ; contre : un chapitre vide de plus.
6. **« Ce que le secteur coûte et rapporte » → `_depense`** vs maintien dans `_industrie.qmd` avec
   renvoi. *Recommandé : déplacer* (c'est le contenu propre de `_depense`) ; contre : sa phrase
   d'entrée devient inexacte jusqu'à retouche.

## 7. Ordre d'exécution proposé

1. Créer les chapitres neufs par extraction de blocs de lignes (`git mv` impossible pour une scission :
   copier les blocs, puis tronquer l'original) ; promotions ; liens § 1.2, 2.2, 4.
2. Manifestes (§ 1.4, 2.4, 3.4, § 4) → `ppg-structure` → `ppg-volume-overview`.
3. Entrées de plan des `index.qmd` ; TODO des chapitres d'ouverture et ébauches.
4. Contrôle de conservation (§ 5) par volume.
5. Rendu des trois volumes (+ `compensation`, `entreprises_publiques`, `prestations_sociales` pour les
   liens), contrôle des `#r-`, `ppg-verify-all`, recapture golden, commit des `_freeze`.

## Reports

- Ventilation des garanties de l'État par entreprise : non disponible ; non recherchée dans les
  annexes 8 (le résumé ne la donne pas).
- Texte de création de l'ANME, du ministère de tutelle de l'industrie et de l'énergie, du ministère de
  l'Équipement et de l'Habitat : non au dossier (documentaliste).
- Fiche économiste pour le dispositif ENR (`docs/notes/eco-energies-renouvelables.md`) : aucune, ni ici
  ni dans le précis (seule `eco-compensation-energie.md`) ; la section « Ce qu'en dit l'économie » du
  chapitre `_renouvelables` reste à prévoir. `eco-ep-transferts-contrainte-budgetaire-molle.md` et
  `eco-ep-garanties-passifs-eventuels.md` (précis) peuvent nourrir les `_etudes`.

## Lacunes

- `garanties_etat_2016_2024.csv` : agrégats seulement, aucune ligne de branche (les trois `_depense`).
- `transferts_par_entreprise_2017_2022.csv` : AFH, SPROLS, SNIT absentes alors que la source les
  imprime (selon `## La source` du chapitre) ; ETAP, SNDP, SOTRAPIL, CTF, CPG, GCT, Oum El Kélil
  absentes ; série arrêtée à 2022.
- Dépense par ministère / mission (Industrie, Énergie, Équipement, Habitat) : aucune série dans
  l'entrepôt.
- Ligne « ministère de l'Industrie et de l'Énergie » de `transferts_budget_par_etablissement` :
  emboîtement avec STIR et STEG à vérifier avant toute somme.
