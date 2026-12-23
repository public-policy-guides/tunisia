# Sources du volume « Le cadre » : monnaie et crédit, comptabilité nationale, régions

Note documentaire du 2026-12-22 (documentaliste). Aucun `.qmd` ni fichier partagé modifié.
Statuts : **vérifié** = lu dans le fichier source ce jour ; **non vérifié** = rapporté par une fiche
ou un catalogue, non relu ; **indécidable** = ne se tranche pas vite.
Entrepôt : `~/projets/tunisia-data` (noté `TD/`).

## Constats qui changent la rédaction (à lire d'abord)

1. **La série `masse-monetaire-m2-m3` est fausse en 2025.** Le CSV (`TD/data/processed/bct/masse_monetaire_M2_M3_long.csv`)
   donne pour 2025 M2 = 132 030 253 et M3 = 142 041 909 (source `bsf232_fr.pdf`). Dans le BSF n° 234
   (avril 2026), tableau IV-1-A p. 15, ces deux valeurs sont celles d'**août 2025** ; **décembre 2025**
   vaut **M3 = 146 951 670 et M2 = 136 431 218** (milliers de dinars). Le script a pris la dernière colonne
   *numérique* du bulletin d'octobre au lieu de la colonne « DÉC ». Même chiffre de décembre 2025
   dans le BSF n° 236 (octobre 2026). **Ne pas tracer 2025 avant correction** (voir lacunes L1).
2. **Rupture de définition en 2001** dans la même série : M2/M3 = 0,931 en 2000, 0,818 en 2001
   (M2 recule de 14 644 121 à 14 283 292 alors que M3 monte de 15 727 533 à 17 453 496). Le raccord
   vient du changement de source (anciens bulletins « stat*fr » jusqu'en 2000 ; tableau « agrégats de
   monnaie » des bulletins modernes de 2001 à 2024, MFSMCG 2016). À présenter comme **deux séries
   accolées**, non comme une seule. La fiche `sources/bct-masse-monetaire-long.md` le dit déjà en termes
   généraux (« possible rupture de définition ») sans le localiser.
3. **La clé de citation existe déjà** : `bct-bsf` figure dans `site/fr/references.json` (partagé) ;
   le TODO du chapitre (« à créer ») est périmé. La note du catalogue `TD/catalog.yml` (« aucune clé BCT, 0 sur 169 »)
   l'est aussi.
4. **Régions : la note méthodologique existe** (INS, juin 2021) et a été rapatriée ; le PIB régional ne couvre que
   **2013 et 2016**, en **7 grandes régions** (pas par gouvernorat).
5. Le renvoi des TODO à `docs/notes/annexe-pib.md` est **mort** dans ce dépôt (fichier absent de `docs/notes/`) ;
   les lacunes L4, L6, L8 citées s'y trouvaient, non relisibles ici.

---

## 1. Monnaie et crédit (`_monnaie_credit.qmd`)

### 1.1 Source exacte de la série

| Élément | Valeur | Statut |
|---|---|---|
| Titre | « Statistiques financières » (couverture) / « Bulletin des Statistiques Financières » (BSF), trimestriel ; n° 234 : « Avril 2026 — N° 234 » | vérifié (couverture du PDF) |
| Éditeur | Banque centrale de Tunisie (BCT) | vérifié |
| Tableaux | IV-1-A « Agrégats de monnaie et autres ressources » (récent) ; « Situation rétrospective des agrégats de monnaie… » IV-2-A ; anciens numéros : lignes « MASSE MONÉTAIRE (SENS) LARGE [M3] » / « SENS STRICT M2 » | vérifié (BSF 234, p. 15-18 sommaire ; tableau lu) |
| Unité | milliers de dinars, **fin de période** | vérifié (en-tête du tableau) |
| Archive | `TD/data/raw/bct-archives/108/` (227 PDF) ; catalogue `TD/sources/bct-archives-urls.csv` ; page `https://www.bct.gov.tn/bct/siteprod/page.jsp?id=77` (POST `archive.jsp`, `input_id_article=108`) | vérifié |
| URL type | `https://www.bct.gov.tn/bct/siteprod/documents/bsf234_fr.pdf` ; `…/bsf236_fr.pdf` (octobre 2026) ; `…/stat141fr.pdf` (déc. 2002) | vérifié (catalogue) |
| Construction | `TD/scripts/stitch_money_long.py` ; entrée `catalog.yml` l. 49-62 (`masse-monetaire-m2-m3`) ; fiche `TD/sources/bct-masse-monetaire-long.md` | vérifié |
| Contrôles de provenance du CSV | 1988-2000 : bulletins `stat93`…`stat141fr` ; 2001-2024 : `bsf229`/`232`/`234` ; 2025 : `bsf232` | vérifié |

### 1.2 Série disponible

`TD/data/processed/bct/masse_monetaire_M2_M3_long.csv` : 38 années, 1988-2025 (M2 vide en 1988).
Périmètres voisins non fusionnés : `agregats_monnaie_2003_2024.csv` (composantes M1 : fiduciaire,
scripturale…), `agregats_monnaie_long_stitch.csv` (2001-2024, partie moderne).
Avant 1988 : numéros BSF 1972-1987 en texte natif dégradé, OCR nécessaire (non vérifié ; dire seulement que
la série part de 1988).

### 1.3 Chiffres-clés lus (milliers de dinars, fin décembre)

| Année | M2 | M3 | Source lue |
|---|---:|---:|---|
| 1989 | 5 102 781 | 5 426 103 | CSV (stat99fr) — non relu au PDF |
| 2000 | 14 644 121 | 15 727 533 | CSV (stat141fr) — non relu |
| 2001 | 14 283 292 | 17 453 496 | CSV (bsf229) — non relu ; rupture |
| 2010 | 37 050 429 | 41 052 467 | CSV |
| 2020 | 86 066 771 | 93 165 872 | CSV |
| 2023 | 111 644 974 | 120 398 355 | **vérifié** BSF 234, IV-1-A |
| 2024 | 123 534 302 | 132 939 159 | **vérifié** BSF 234 (le CSV porte 123 534 436 / 132 939 293 : écart 0,0001 %, révision) |
| **2025** | **136 431 218** | **146 951 670** | **vérifié** BSF 234, colonne DÉC. 2025 (le CSV : 132 030 253 / 142 041 909 = août) |

Ordre de grandeur : M3 passe de 5,4 Md DT (1989) à 147 Md DT (2025). Ces montants sont **nominaux** ; PIB 2025 en base 2015 :
171 642,1 MD (voir § 2) → M3/PIB ≈ 0,86 en 2025 (calcul de la note, PIB INS mise à jour du 03-08-2026 ; PIB de 2025 déjà
provisoire). Le ratio sur longue période mêle des bases de PIB : à ne pas faire sans note.

Définition de M2 et M3 : le BSF 234 ne les définit pas dans le tableau (lignes « M2 – M1 » placements
monétaires, « M3 – M2 » titres monétaires). Définition institutionnelle : note méthodologique BCT
« Notes méthodologiques d'élaboration des statistiques monétaires » (fichier d'octobre 2026, 10 p.), qui adopte le
**MFSMCG 2016** (Manuel de statistiques monétaires et financières, FMI) ; vérifié.
`TD/data/raw/bct/notes/202610-note-methodologique-monetaire-fr.pdf` (URL :
`https://www.bct.gov.tn/bct/siteprod/documents/202610_NOTE_METHODOLOGIQUE_MONETAIRE_FR.pdf`, sha256
`3dedb32a…d042d`, `TD/sources/bct-notes-methodologiques-urls.csv`). Date de publication exacte : non vérifiée
(« 202610 » dans le nom du fichier).

### 1.4 Crédit à l'économie et endettement de l'État (présents)

- **Crédit à l'économie : présent, 2003-2024**, `TD/data/processed/bct/bsf-retrospectif/situation-retrospective-des-contreparties-des-agregats-de-mo.csv`
  (colonnes `v1…v9` ; en-tête dans le `.header.txt` voisin) : v1 avoirs extérieurs nets, v2 créances nettes de la BCT,
  v3 créances nettes des AID, v4 contrepartie des dépôts CCP & CEP, v5 total (créances sur l'administration centrale),
  **v6 crédits des institutions de dépôts (ID)**, v7 portefeuille-titres des ID, **v8 total des créances sur
  l'économie**, v9 total des contreparties. Les noms de colonnes sont **à confirmer à l'image** (lecture de l'en-tête
  texte, 9 colonnes) ; v8 = v6 + v7 vérifié sur 4 années (2003 : 18 571 338 + 1 353 166 = 19 924 504 ✓).
  Valeurs (milliers de dinars) : 2003 : v8 19 924 504 ; 2010 : 41 964 276 ; 2015 : 64 114 671 ; 2020 : 98 820 699 ;
  2024 : 119 180 657 (v6 crédits 111 919 397). Créances sur l'administration centrale (v5) : 719 453 (2003) →
  52 974 279 (2024) : **elle surpasse la croissance du crédit à l'économie** — chiffre-clé du chapitre (effet d'éviction ?
  à ne pas affirmer, à formuler en fait). Ce CSV n'est **pas** dans `catalog.yml` : série non cataloguée (à proposer).
  Avant 2003 et pour 2025 : tables dans les BSF (III-2-B, IV-2-B), non extraites ; indécidable en 45 min.
  Ventilation par secteur ou par branche : tableaux « Crédits… » des BSF, non repérés (à chercher dans l'index
  `TD/sources/bct-archives.md`).
- **Endettement de l'État, concept monétaire** : `TD/data/processed/bct-stat/endettement_etat.csv` (2020-2025 seulement,
  MDT : 2020 84 480 ; 2024 124 635 ; 2025 131 055 ; part intérieure 23 189 → 75 498 ; part extérieure 61 291 → 55 557).
  Pas la série longue. Mise en garde du catalogue (`catalog.yml` l. 5020-5034) : **concept monétaire**, différent de la dette
  budgétaire du ministère ; ne pas le confondre avec `dette-publique-interieur-exterieur` (2001-2026). Cette fenêtre de
  six ans suffit à montrer la bascule intérieure/extérieure, pas davantage. Le champ `sources:` du catalogue renvoie à
  `bct-dette-exterieure-2024`, source qui ne correspond pas (page web « tableau statistique Endettement total », BCT,
  `data/raw/bct-stat/endettement.html`) : clé à corriger côté entrepôt.
- Crédit dirigé ou bonifié : volumes de branche ; banques publiques : « Les entreprises publiques » (renvois déjà au
  chapitre).

### 1.5 Références CSL prêtes

Déjà présente (à **réutiliser**) : `bct-bsf` dans `site/fr/references.json` (partagé), titre « Bulletin des statistiques
financières », URL générique `BSF_fr.pdf`. Entrées proposées, à ajouter dans **`site/fr/cadre/references.json`** (propre
au volume, déjà dans la `bibliography:` de `cadre/_quarto.yml` avant `../references.json`) :

```json
[
  {
    "id": "bct-bsf-2026-234",
    "type": "report",
    "title": "Statistiques financières, n° 234 (avril 2026)",
    "title-short": "BCT, Statistiques financières, n° 234",
    "author": [{"literal": "Banque centrale de Tunisie"}],
    "publisher": "Banque centrale de Tunisie",
    "publisher-place": "Tunis",
    "issued": {"date-parts": [[2026, 4]]},
    "URL": "https://www.bct.gov.tn/bct/siteprod/documents/bsf234_fr.pdf",
    "note": "citation-key: bct-bsf-2026-234\nBulletin trimestriel (série « Bulletin des statistiques financières », clé bct-bsf). Tableau IV-1-A, p. 15 : agrégats de monnaie, M3 et M2 en fin de période, décembre 2023 à février 2026 (milliers de dinars). Archives : https://www.bct.gov.tn/bct/siteprod/page.jsp?id=77."
  },
  {
    "id": "bct-notes-methodologiques-monetaires",
    "type": "report",
    "title": "Notes méthodologiques d'élaboration des statistiques monétaires",
    "title-short": "BCT, Notes méthodologiques des statistiques monétaires",
    "author": [{"literal": "Banque centrale de Tunisie"}],
    "publisher": "Banque centrale de Tunisie",
    "publisher-place": "Tunis",
    "URL": "https://www.bct.gov.tn/bct/siteprod/documents/202610_NOTE_METHODOLOGIQUE_MONETAIRE_FR.pdf",
    "note": "citation-key: bct-notes-methodologiques-monetaires\nDocument de 10 pages, fichier daté « 202610 » (date de publication non vérifiée), adopte le Manuel de statistiques monétaires et financières 2016 (MFSMCG-2016). Collecté le 2026-12-08, sha256 3dedb32acfb14f0ff704a1a034b37e6e7e9b6d8feb9fa6101d698688eb1d042d."
  }
]
```

Citation de l'ensemble de la série : `[@bct-bsf]` (déjà là), avec `[@bct-bsf-2026-234, p. 15]` pour les valeurs de 2023-2025.

### 1.6 Plan de chapitre suggéré (≈ 4 sections, sans rédiger)

1. **Les agrégats** : M1, M2, M3 (définition BCT, MFSMCG 2016 ; une phrase sur le changement de manuel).
2. **Trente-sept ans de masse monétaire** : figure M2/M3 1988-2025 en **deux segments** (1988-2000 ; 2001-2025), la rupture 2001 dite en note de lecture ; croissance moyenne par période à calculer avec années civiles.
3. **Le crédit à l'économie et les créances sur l'État** (2003-2024) : v8 contre v5, en milliers de dinars puis en part du total des contreparties (v8/v9 : 87,3 % en 2003, 65,6 % en 2024, calcul de la note sur le CSV).
4. **L'endettement de l'État au sens monétaire** (2020-2025), avec le renvoi à l'annexe dette publique (concept budgétaire).

---

## 2. Comptabilité nationale (`_comptabilite_nationale.qmd`)

### 2.1 Ce que les annexes contiennent (réutilisable, mots-clés)

- `site/fr/annexe-pib.qmd` (7 441 mots) : définition d'une base ; **année des prix ≠ base** (tableau : 1990 → base 1983 ; 2005 et 2010 → base 1997 ; 2015 → base 2015) ; tableau des bases (l. 80-85) ;
  sections « La base 1983 » (l. 93), « Le passage à la base 1997 » (l. 101), « Le passage à la base 2015 » (l. 115) ; **écarts de niveau** 1997-2009 (base 1983 → 1997 : 9,25 à 10,91 %, soit 9,8 % en 1997)
  et 2010-2017 (base 1997 → 2015 : 4,89 à 6,12 %, soit 5 113 MD, 6,04 % en 2015) ; effet sur une part du PIB ; rétropolation (2010-2020 en base 2015) ; séries qui accolent les bases (jonctions 1997, 2002, 2005, 2010).
- `site/fr/annexe-comptes-nation.qmd` (6 826 mots) : secteurs institutionnels, lire un compte, séquence des comptes, TRE/TCEI/TOF, comptes par secteur, comptes des APU face au budget, trois approches du PIB, grandeurs citables, limites, glossaire (12 entrées).
  Le chapitre « cadre » doit **renvoyer** à ces deux annexes (c'est déjà le cas) et ne rien dupliquer.

### 2.2 Bases successives des comptes de l'INS (dates, sources) — vérifié dans `annexe-pib.qmd`, non relu aux PDF

| Base | SCN | Première publication | Source (clé) |
|---|---|---|---|
| avant 1983 | — | non établie | — |
| 1983 | SCN 1968 | plus ancienne édition connue : n° 11, 2001-2005, déc. 2006 ; INS : « instauration dans les années quatre-vingt » | `ins-cnat-2015` éd. 2015-2020 p. 11 ; `bct-ra-1992` p. 52 (« nouveau système des Comptes Nationaux » dès 1990) |
| 1997 | SCN 1993 | n° 15, 2005-2009, déc. 2010 ; FMI : adoption « début 2010 » (effet : +10 % sur le PIB nominal) | `ins-cnat-2015` éd. 2005-2009 p. 3, 11 ; `imf-tunisia-art4-2010` annexe 5 p. 39 |
| 2015 | SCN 2008 | communiqué INS du 15 août 2021 ; édition 2015-2020 (« Edition 2022 ») | `ins-changement-base-2015` ; `ins-cnat-2015` éd. 2015-2020 p. 3 |

Chiffres de l'année 2015 : PIB 89 802,2 MD (base 2015) contre 84 689,2 (base 1997), +5 113 MD, +6 % (`ins-changement-base-2015`, p. 1).
Chiffres mis à jour par l'INS (page `statistiques/73`, 03-08-2026), d'après `docs/en-attente-revision-pib-ins-2026-12-09.md` (vérifié en lisant la note, source INS non relue ici) :
PIB courant 2023 : 149 793,6 MD ; 2024 : 159 852,7 MD ; 2025 : 171 642,1 MD. **À citer avec le millésime** ; l'édition 2021-2025 en PDF porte les mêmes chiffres.

### 2.3 Avant 1983 : ce que l'entrepôt permet de dire

Le TODO demande producteur, système, agrégats aux prix de 1957, 1960, 1966, 1972 et 1980, date d'entrée en service de 1983, premiers volumes.
**Indécidable en 45 min** (aucune publication de comptes d'avant 2001 dans l'entrepôt). Pistes réellement lues :
- Les rapports annuels de la BCT, 1960-1985 (`TD/data/raw/bct-archives/109/RA_fr_19xx.pdf`, tous présents), citent comme source des chiffres macroéconomiques le **« Budget économique » du ministère du Plan** (RA 1970 : « Rapports sur le budget économique de 1970 et 1971 (ministère du Plan) » ; RA 1983, RA 1985 : « Budget économique 1984 », « 1986 »). Ce sont les producteurs de fait des agrégats avant la base 1983 ; **l'attribution aux comptes nationaux n'est pas établie** (non vérifié).
- Aucune occurrence de « prix de 1957/1960/1966/1972/1980 » repérée par `grep` sur les RA 1960-1985 lus par échantillon (RA 1970, 1983, 1985 ; le balayage de 1960 à 1985 n'a compté que des mentions de « budget économique » ou « comptabilité nationale », non lues une à une). La source de ces années de prix est donc l'**ONU (UNdata)** (`undata-sna`, séries 1960-1969 et 1970-1997), pas un volume tunisien.
- Le Protectorat (1881-1956) : pas de comptes nationaux ; **Bulletin économique et social de la Tunisie** à OCRiser (non faite ici).

### 2.4 Références

Déjà présentes dans `site/fr/references.json` : `ins-cnat-2015`, `ins-changement-base-2015`, `ins-pib-base-2015-2010-2020`, `imf-tunisia-art4-2010`, `imf-tunisia-art4-2020`, `undata-sna`, `bct-ra`, `bct-ra-AAAA`, `bct-stat-comptes-nation`. **Aucune entrée à ajouter.**
Série : `TD/catalog.yml` ids `pib-courant-par-base`, `pib-courant-enchaine`, `cnat-pib-emplois`, `bct-pib-emplois-long`, `cnat-pib-nominal` (non relus ; prendre `pib-courant-par-base`, `pivots.lock.yml` épingle `pib-courant-ins` au 2026-08-03).

### 2.5 Plan de chapitre suggéré

Le chapitre existe en deux paragraphes ; l'étoffer avec : (1) à quoi sert la comptabilité nationale pour ce guide (dénominateur du PIB) ; (2) **trois bases en une page** (tableau repris de l'annexe, sans le dupliquer : dates, SCN, rétropolation) ; (3) **ce que change un changement de base** (9,8 % puis 6 % en une phrase chacun, avec la figure de l'annexe `fig-pib-*` à réutiliser par inclusion) ; (4) **avant 1983** : « n'est pas établi ici », liste des pistes § 2.3 ; (5) **les trois publications** : Comptes de la nation, comptes trimestriels, BCT ; (6) renvois.

---

## 3. Régions (`_regions.qmd`)

### 3.1 Note méthodologique des comptes régionaux de l'INS : existe — vérifiée

- **Titre** : « Les comptes régionaux. Valeurs ajoutées et PIB par région : Concepts, méthodes et sources de données », INS, **juin 2021**, 16 p. (fichier créé le 25 juin 2021).
- **URL** : `https://www.ins.tn/sites/default/files-ftp3/files/2021-06/Les%20comptes%20r%C3%A9gionaux%20Tunisiens%20(note%20methodologique).pdf` (page : `https://ins.tn/methode/methodologique-de-la-regionalisation-du-pib`) ; reprise `…/files-ftp1/…` et `…/2021-05/…` (même titre).
- **Copie** : `TD/data/raw/ins-comptes-regionaux/note-methodologique-comptes-regionaux-2021.pdf`, sha256 `bf2aa8ad0e68672d4304a05d9aee4ff9ee53a4c5e65403aa81e593755603133d`. **Catalogue d'entrepôt à compléter** (aucune ligne dans `sources/*-urls.csv` ; fichier téléchargé ce jour, non catalogué : voir reports).
- **Contenu lu** : principe d'une « adaptation régionale des comptes nationaux » ; la somme des PIB régionaux égale le PIB national ; **sept « grandes régions »**
  (Grand Tunis : Tunis, Ariana, Ben Arous, Manouba ; Nord-Est : Nabeul, Bizerte, Zaghouan ; Nord-Ouest : Béja, Jendouba, Le Kef, Siliana ; Centre-Est : Sousse, Monastir, Mahdia, Sfax ; Centre-Ouest : Kairouan, Kasserine, Sidi Bouzid ; Sud-Est : Gabès, Médenine, Tataouine ; Sud-Ouest : Gafsa, Tozeur, Kébili) ;
  critère de **résidence** de l'unité (centre d'intérêt économique ≥ 6 mois) ; méthodes **ascendante, descendante, mixte** (pas de méthode par la demande pour les régions) ; sources RNE, CNSS, DGI, DGEDA, ENAE… ; pour les sièges sociaux (banques, assurances) tout va à Tunis (note p. ~13, « sièges sociaux … situés à Tunis »).
- **Résultats** : `Estimation du produit intérieur brut au niveau des grandes régions — Principaux résultats`, INS, juin 2021, 15 p. ; URL `https://ins.tn/sites/default/files/publication/pdf/PIB-REGIONS-INS.pdf` (page : `https://www.ins.tn/publication/estimation-du-produit-interieur-brut-au-niveau-des-grandes-regions`) ; copie `TD/data/raw/ins-comptes-regionaux/pib-regions-ins.pdf`, sha256 `35bd86c7c494917884645c693f8f410b65c4d507d0706bb2ddd2f742383129ce`. Vérifié.
- **Aucune autre édition repérée** (2019, 2020…) ; l'INS écrit que l'exercice « ne peut être mené que tous les trois à cinq ans » (note de bas de page p. 3). Recherche web unique, 6 résultats : **non exhaustive**.

### 3.2 Chiffres-clés lus (Principaux résultats, tableaux 1 et 8 ; PIB nominal régional)

| Région | PIB 2013 (MD) | Part 2013 | PIB 2016 (MD) | Part 2016 | PIB/hab. 2016 (DT) | Pauvreté 2015 (%) |
|---|---:|---:|---:|---:|---:|---:|
| Grand Tunis | 25 778,8 | 34,3 | 32 261,9 | 35,9 | 11 780 | 5,3 |
| Centre-Est | 19 618,5 | 26,1 | 21 334,4 | 23,8 | 7 952 | 11,5 |
| Nord-Est | 9 815,8 | 13,1 | 12 082,3 | 13,5 | 7 641 | 11,6 |
| Sud-Est | 7 125,3 | 9,5 | 7 011,7 | 7,8 | 6 797 | 18,6 |
| Centre-Ouest | 4 680,0 | 6,2 | 6 577,7 | 7,3 | 4 472 | 30,8 |
| Nord-Ouest | 5 141,3 | 6,8 | 6 503,3 | 7,2 | 5 503 | 28,4 |
| Sud-Ouest | 2 984,3 | 4,0 | 4 017,9 | 4,5 | 6 507 | 17,6 |
| National | 75 144,1 | 100 | 89 789,2 | 100 | 7 943 | — |

Rapport PIB/hab. extrêmes : 3 en 2013, 2,6 en 2016. **Base des comptes** : le total 2013 (75 144,1) est celui de la **base 1997** (annexe-pib l. 168) ; le total 2016 (89 789,2) diffère de **3,0 MD** du PIB 2016 base 1997 de l'annexe (89 792,2) : écart non expliqué dans la source, à signaler (probable arrondi ou révision) — non vérifié. **Aucun chiffre régional en base 2015.** Piège de raccord : ne pas rapporter ces parts au PIB base 2015.

### 3.3 Population par gouvernorat aux recensements

| Recensement | Disponible ? | Fichier / fiche | Statut |
|---|---|---|---|
| **2024** | **oui**, 24 gouvernorats × sexe × 17 tranches de 5 ans, 816 lignes, total 11 972 169 (égal au Bilan) | `TD/data/processed/ins-publications/population_rgph2024_gouvernorat_sexe_age.csv`, fiche `TD/sources/ins-rgph2024-population-gouvernorat.md`, `catalog.yml` l. 3546 (`population-rgph2024-gouvernorat-sexe-age`) | **vérifié** (recalculé : somme 11 972 169 ; plus peuplés Tunis 1 075 306, Sfax 1 047 468, Nabeul 863 172, Sousse 762 281, Ben Arous 722 828 ; moins peuplés Kébili 183 201, Tataouine 162 654, Tozeur 120 036) |
| 2014, 2004 | **non extrait** : les volumes sont dans `TD/data/raw/ins-publications/recensements/` (`rgph2014-v1.pdf` : tableau de totaux par gouvernorat p. 11 selon la fiche milieu ; `rgph2004-vol1.pdf`) | — | à extraire (reports) |
| 1956, 1966, 1975, 1984, 1994 | **non** repérés | — | indécidable ici ; Annuaire statistique (`ins-annuaire`) probable pour les totaux par gouvernorat |
| Estimations annuelles hors recensement | **totaux pays seulement**, 1er janvier 2015-2024 ; gouvernorats non versés | `population_estimations_ins.csv`, fiche `ins-population-estimations.md` | vérifié par fiche |
| Total 7 régions | **pas appliqué** : la colonne « District » du classeur 2024 (cinq districts) n'est pas le découpage en sept régions économiques de l'INS (fiche) | — | le regroupement du § 3.1 est utilisable (liste de gouvernorats lue dans la note) |

**Piège** : les 24 gouvernorats de 2024 dans le classeur portent des libellés d'origine (« Ben arous », « Mednine »). Le **gouvernorat de Manouba** (créé 2000) et de **Ariana/Ben Arous** (2e découpage 1983) changent les périmètres avant : un tableau 1984-2024 par gouvernorat exige un cadre de territoire constant ; non traité.

### 3.4 Références CSL prêtes (à ajouter dans `site/fr/cadre/references.json`)

```json
[
  {
    "id": "ins-comptes-regionaux-note-methodologique-2021",
    "type": "report",
    "title": "Les comptes régionaux. Valeurs ajoutées et PIB par région : concepts, méthodes et sources de données",
    "title-short": "INS, Les comptes régionaux, note méthodologique",
    "author": [{"literal": "Institut national de la statistique"}],
    "publisher": "Institut national de la statistique",
    "publisher-place": "Tunis",
    "issued": {"date-parts": [[2021, 6]]},
    "URL": "https://www.ins.tn/sites/default/files-ftp3/files/2021-06/Les%20comptes%20r%C3%A9gionaux%20Tunisiens%20(note%20methodologique).pdf",
    "note": "citation-key: ins-comptes-regionaux-note-methodologique-2021\n16 pages. Sept grandes régions, méthodes ascendante, descendante et mixte. Copie : tunisia-data, data/raw/ins-comptes-regionaux/, sha256 bf2aa8ad0e68672d4304a05d9aee4ff9ee53a4c5e65403aa81e593755603133d. Page : https://ins.tn/methode/methodologique-de-la-regionalisation-du-pib."
  },
  {
    "id": "ins-pib-grandes-regions-2021",
    "type": "report",
    "title": "Estimation du produit intérieur brut au niveau des grandes régions : principaux résultats",
    "title-short": "INS, PIB des grandes régions, principaux résultats",
    "author": [{"literal": "Institut national de la statistique"}],
    "publisher": "Institut national de la statistique",
    "publisher-place": "Tunis",
    "issued": {"date-parts": [[2021, 6]]},
    "URL": "https://ins.tn/sites/default/files/publication/pdf/PIB-REGIONS-INS.pdf",
    "note": "citation-key: ins-pib-grandes-regions-2021\n15 pages. PIB régional 2013 et 2016 (tableau 1, p. 3), PIB par habitant 2013 et 2016 et taux de pauvreté 2015 (tableau 8, p. 9). Copie : tunisia-data, data/raw/ins-comptes-regionaux/, sha256 35bd86c7c494917884645c693f8f410b65c4d507d0706bb2ddd2f742383129ce. Page : https://www.ins.tn/publication/estimation-du-produit-interieur-brut-au-niveau-des-grandes-regions."
  },
  {
    "id": "ins-rgph-2024-population-secteur",
    "type": "dataset",
    "title": "Recensement général de la population et de l'habitat 2024 : population par secteur, âge et sexe",
    "title-short": "INS, RGPH 2024, population par secteur, âge et sexe",
    "author": [{"literal": "Institut national de la statistique"}],
    "publisher": "Institut national de la statistique",
    "publisher-place": "Tunis",
    "issued": {"date-parts": [[2025, 5]]},
    "URL": "https://www.ins.tn/sites/default/files-ftp3/files/2025-05/Population_Secteur_Age_Sexe_Dynamique.xlsx",
    "note": "citation-key: ins-rgph-2024-population-secteur\nClasseur du portail de l'INS (page : https://www.ins.tn/enquetes/recensement-general-de-la-population-et-de-lhabitat-2024). Feuille « Population », 70 721 lignes, agrégées par gouvernorat dans la série population-rgph2024-gouvernorat-sexe-age de tunisia-data (fiche sources/ins-rgph2024-population-gouvernorat.md)."
  }
]
```

Déjà présentes : `ins-rgph-2024-bilan-demographique`, `…-flash-demographie`, `ins-rgph-2004-vol1`, `ins-rgph-2014-vol1`, `…-vol3`, `…-chiffres` (`site/fr/cadre/references.json`) ; `ins-annuaire` (partagé).
Les entrées ci-dessus sont à passer par `ppg-bibliography` avant toute citation.

### 3.5 Plan de chapitre suggéré

1. **Découpages** : 24 gouvernorats ; 7 grandes régions de l'INS (liste, tableau gouvernorats→région) ; ≠ cinq districts du classeur 2024.
2. **Où vivent les Tunisiens** : population 2024 par gouvernorat (carte ou barres), plus 2014 si extraite ; part des sept régions (calcul sur le CSV + table de correspondance).
3. **Où se crée la richesse** : tableau PIB 2013/2016 par région, parts, PIB par habitant 2016, 2,6 contre 3 ; pauvreté 2015 côte à côte (source distincte, enquête à citer).
4. **Comment c'est mesuré** : trois méthodes, principe de résidence, effet du siège social, limite de 2013-2016 et de la base 1997.
5. Renvois aux volumes de branche (finances locales, fiscalité, offices).

---

## Notions à glossaire (FR / AR)

| FR | AR (à valider) | Source pressentie |
|---|---|---|
| masse monétaire M3 | الكتلة النقدية M3 | BCT, notes méthodologiques monétaires ; `catalog.yml` l. 58 |
| masse monétaire M2 | الكتلة النقدية M2 | idem |
| autres institutions de dépôts | مؤسسات الإيداع الأخرى | BSF 234, sommaire |
| créances sur l'économie | المستحقات على الاقتصاد | BSF 234, contreparties |
| contreparties des agrégats | مقابلات المجاميع النقدية | BSF |
| région économique / grande région | الإقليم / الجهة الكبرى (à vérifier dans la version arabe de l'INS) | note INS 2021 |
| comptes régionaux | الحسابات الجهوية | idem |
| régionalisation du PIB | جهوية الناتج المحلي الإجمالي | INS (titre arabe de la page à lire) |
| principe de résidence | مبدأ الإقامة | note INS 2021 |
| gouvernorat | ولاية | RGPH |

Termes arabes non relus dans une source : **non vérifiés**.

## Recherches infructueuses et fiches proposées (backlog)

| id | Objet | Où / requêtes | Passe | Couverture |
|---|---|---|---|---|
| `rech-cadre-comptes-avant-1983` | Comptes nationaux avant la base 1983 (producteur, prix 1957-1980) | `grep` sur `RA_fr_1970`, `RA_fr_1983`, `RA_fr_1985` : motifs « prix (constants )?de 19(57\|60\|66\|72\|80\|83) », « comptes de la nation », « comptabilité nationale », « budget économique » ; recherche dans `TD/docs` et `TD/sources` | 2026-12-22 | RA 1960-1985 : décompte seulement ; trois lus ; aucun numéro du *Budget économique* ni des « Comptes de la nation » d'avant 2001 repéré ; piste à rejouer : OCR des RA 1966-1983, bibliothèque de l'INS, ministère du Plan |
| `rech-cadre-pib-regional-recent` | PIB régional après 2016 | recherche web « INS Tunisie PIB régional 2019 OR 2021 OR 2022 grandes régions comptes régionaux actualisation publication » ; une seule requête, six résultats, tous de juin 2021 | 2026-12-22 | pages du portail INS `statistiques/72` et `publication` non parcourues |
| `rech-cadre-pop-gouvernorat-anciens` | Population par gouvernorat 1956-2014 | rien lancé ; volumes 2004 et 2014 locaux non lus | — | à rejouer sur `rgph2004-vol1.pdf`, `rgph2014-v1.pdf` |
| `rech-cadre-credit-secteur` | Crédit par secteur/branche et avant 2003 | non lancé ; BSF tableaux III-2-B / IV-2-B ; index `TD/sources/bct-archives.md` | — | — |

**À alimenter dans l'entrepôt** (fait ou à faire) : `TD/sources/bct-archives.md` — le BSF 234 donne la colonne DÉC dans IV-1-A mais
les bulletins récents alignent « DÉC. n-2, DÉC. n-1, puis mois courants » : **piège de lecture** pour tout extracteur qui prend « la dernière colonne » (cause de L1).
Ajouter l'index du tableau : IV-1-A (p. 15, BSF 234) agrégats ; IV-2-A rétrospective ; contreparties IV-1-B, IV-2-B.

## Reports

- Corriger `stitch_money_long.py` / le CSV pour 2025 (colonne « DÉC » du BSF 234, ou BSF 235-236) puis régénérer ; ajouter un test : valeur 2025 = 146 951 670 / 136 431 218.
- Cataloguer dans `TD/sources/ins-comptes-regionaux-urls.csv` les deux PDF rapatriés (url, date 2026-12-22, taille 410 768 et 1 061 415 octets, sha256 ci-dessus) + fiche `ins-comptes-regionaux.md` ; cataloguer les contreparties des agrégats (crédit à l'économie 2003-2024) dans `catalog.yml`.
- Extraire la population par gouvernorat 2014 et 2004 ; construire la table gouvernorat → région (liste de la note INS 2021).
- Relire à l'image les valeurs 1988-2000 et 2001 de la série M2/M3 (bulletins `stat*`), localiser la rupture exacte (deux concepts).
- Corriger `sources:` de `dette-etat-interieur-exterieur` (`bct-dette-exterieure-2024` ne désigne pas la page `endettement.html`).
- Écart 3,0 MD entre le PIB 2016 de la note régionale (89 789,2) et celui de l'annexe (89 792,2, base 1997) : à expliquer (consulter la note p. ~3).
- Les liens `docs/notes/annexe-pib.md` des TODO sont morts : retrouver le fichier (dépôt précis hérité ?) ou retirer les renvois.

## Lacunes

- **L1** : M2/M3 2025 du CSV faux (août au lieu de décembre) ; rupture de 2001 non datée précisément ; avant 1988 non lu (OCR).
- **L2** : définitions M1/M2/M3 : lues uniquement par la note BCT (10 p., non citée page par page) ; date de publication de la note non établie.
- **L3** : crédit à l'économie : noms de colonnes à confirmer à l'image ; pas de ventilation sectorielle ni de série avant 2003 ni après 2024 ; aucun ratio crédit/PIB construit (bases de PIB à fixer).
- **L4** : endettement monétaire de l'État 2020-2025 seulement.
- **L5** : comptes avant 1983 : producteur, date de la base 1983, premiers volumes, rétropolation — indécidables (voir § 2.3).
- **L6** : PIB régional : 2013 et 2016 seulement, base 1997 ; aucune série en base 2015 ; pas de PIB par gouvernorat.
- **L7** : population par gouvernorat avant 2024 ; estimations annuelles par gouvernorat non versées.
- **L8** : termes arabes du glossaire non vérifiés.
