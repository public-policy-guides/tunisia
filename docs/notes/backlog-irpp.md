# Backlog — repères socio-fiscaux Tunisie (IRPP)

État au montage initial sur le socle. La page IRPP a été **réduite au barème** (de l'héritage
cédulaire/CPE à l'IRPP 1990/2017/2025) ; le reste du chapitre du précis reste à porter.

## Sections du précis non encore portées (fidélité : à recopier)
Toutes présentes dans `precis/fr/fiscalite/_impot_revenu.qmd`, coupées ici car dépendantes de
l'infrastructure de figures **propre à la Tunisie** (voir ci-dessous) :
- « Comment se calcule l'IRPP » (mécanique, formules) ;
- barème année par année en **dinars constants** (`@fig-irpp-annuel`) — nécessite les séries IPC ;
- évolution de l'assiette et des **7 catégories** de revenu ;
- déductions pour charges de famille ; minimum d'impôt ; recouvrement ;
- **régime forfaitaire** et auto-entrepreneur ; revenus de l'**épargne et du capital** ;
- contribution sociale de solidarité ; réformes texte par texte ; longue période / rendement.

## Dépendances à trancher (propre Tunisie vs socle)
- Figures du précis : `scripts/figtools.py`, `scripts/openfisca_tables.py`, `scripts/figures/*`,
  `scripts/dinars_constants.py`, `scripts/taux_bareme.py`. Décider, pour chacune, port vers le socle
  (générique) ou vendoring local (propre TN). Voir le compte rendu, liste A/B.
- Séries macro (IPC, rendement de l'IRPP) : à cataloguer via `socle.serie` + `tunisia-data`.

## Écarts assumés avec le précis (branchement socle)
- L'onglet « Base législative » des tableaux (précis) renvoie à l'explorateur de paramètres du
  modèle ; retiré ici (règle « aucune mention du modèle »). La base légale vient de
  `dispositifs/irpp.yml` via `socle.dispositif`.
- Barème **lu** dans openfisca-tunisia (`impot_revenu.bareme`,
  `impot_revenu.contribution_personnelle_etat.bareme`) mais jamais cité dans le publié.

## À reconstituer (déjà noté par le précis)
- Tarifs de la CPE antérieurs à 1962 et lois de finances 1967-1979 non dépouillées (JORT/pist.tn).
- Seuil de la tranche à 0 % rapporté au SMIG (série à construire, `tunisia-data`).

## Figure « IRPP année par année » remontée au socle (2026-12-09)
- [x] Calcul, vues et tableau dans `socle.bareme_reel` (+ `socle.monnaie_constante`) ;
  `site/{fr,ar}/fiscalite/figures/baremes_revenu.py` n'en garde que les paramètres ;
  `scripts/dinars_constants.py`, `scripts/taux_bareme.py` délèguent leur calcul au socle ; monnaie
  (`rr_*`) posée par `set_ui` dans `scripts/figtools.py`. Sorties identiques (tableau, SVG), sauf le
  Markdown arabe (taux marginaux à 1 décimale au lieu de 2, défaut corrigé).
- [x] Socle a86ce9e poussé, verrou mis à jour ; sorties revérifiées avec le socle verrouillé
  (identiques). La page arabe n'importe pas `baremes_revenu` ; le `_freeze` fr est inchangé, aucun
  re-rendu requis.

## TODO « source » du chapitre : lots 1 et 2 intégrés (2026-12-24)
Détail et sources : `docs/notes/resolution-todo-irpp.md`. Intégré dans `_impot_revenu.qmd` fr et ar :
minima 12 bis / 44 § II (nature distincte), NC 3/2025 (justification de la réforme 2025, clé
`dgi-nc-3-2025` créée fr+ar), inventaire des 61 notes de barèmes agricoles, LF 2026 en arabe seul,
art. 42 non modifié (consolidation DGI) et art. 61 abrogé, série du 12 bis (45 % LF 1997 art. 23
p. 2579, 60 % LF 1998 art. 62 dès 1999, 45 % depuis 2017), seuil annuel des 10 000 D, liste des
États à régime privilégié (décret 2014-3833, arrêtés 2019, 2022, 2026), première année du CEA
(décret du 21/12/1999), régime antérieur des SICAV, CSS en LF 2025-2026 (LF 2026 art. 87). Les TODO
partiels sont réécrits avec l'état atteint.
Corrections du juriste relevées à la vérification : le sous-plafond de 1 000 D de 1992 figure déjà
au chapitre ; l'art. 4 du DL 2011-28 est en p. 488 (non 487).

Reports :
- [x] (25/12/2026, openfisca-tunisia #584, 0.201.0) `impot_revenu/minimum_impot/taux` : art. 12 bis
  ajouté par la LF 1993 (art. 112, JORT n° 88/1992 p. 1678 : 30 %, entreprises individuelles),
  généralisé par la LF 1994 (art. 42, n° 100/1993 p. 2198 : 30 %), 45 % au 1er janvier 1997 (LF 1997
  art. 23, n° 105/1996 **p. 2580**, et non 2579), lus à l'image ; 2017 : art. 2 § 6 et art. 23
  (p. 784) de la loi 2017-8 relus, « à partir du 1er avril 2017 ». Chapitre fr+ar, tableau engendré,
  dispositif (5 étapes, accord 34/34). Reste : exercice de rattachement du 1er avril 2017.
- [x] (25/12, openfisca-tunisia #587 = 0.201.3 : barème borné au 1er janvier 2015, LFC 2014 art. 28-29 p. 2102, NC 19/2014 ; FCP 2002 déjà au modèle (#508), page 4252 ; TODO du chapitre retiré, instantané recapturé) **Modèle (modéliste)** : borner à 2014 la « contribution au budget de l'État » si la NC 19/2014
  confirme qu'il s'agit de la contribution conjoncturelle de la LFC 2014 ; ligne FCP 2002 (LF 2002
  art. 21) dans le tableau engendré `irpp_epargne_fonds`.
- [x] Lot 3 (25/12/2026) : 154 (partiel), 1226 (partiel), 809 (i), 1258, 1277 résolus et intégrés fr+ar ; 1143 indécidable localement. Détail : docs/notes/resolution-todo-irpp.md, « Lot 3 ».
- [ ] Reports du lot 3 (cf. note, « Reports et lacunes du lot 3 ») : CPE avant 1955, arrêtés de barème 1956 et 1958, cellules 1958 à l'image, année de revenus du barème 1977, cotes du décret n° 84-1265 ; tableau et figure CPE à étendre (1955, 1957, 1977) ; produit du forfait après 2013 ; terminologue : indécidable sans OCR de l'art. 29-33 de la loi 89-114 (AR) et du JORT 84/1982 (cf. note) — avoir fiscal, tantièmes, « محاضر جلسات » (titre l. 1388) → « منح الحضور » ?.
- [ ] Non instruits (bas de priorité) : 453 (autres lectures, bibliographe), 941 (annexes III absentes du code 1990 local : indécidable), 1292 (contexte 2004, rapport BCT 2004), 1343, 1421.
- [ ] À l'image : JORT n° 148/2025 pp. 4253-4254 (LF 2026 art. 87) ; DL 2020-30 (pp. 1407-1413 au
  catalogue, chapitre p. 1414) ; édition arabe du DL 2011-28 (« 50.0000 ») ; pages 2014/2019 des listes
  d'États ; contenu des listes non extrait.
- [ ] Doctrine absente du corpus : NC 25/2000 (loi 99-92), NC 19/2014 (barème en jours), NC 1/2014
  (CA mixte), NC sur DL 2011-28, sur l'art. 12 du DL 2020-30, sur l'art. 87 LF 2026 ; NC antérieures à
  2000 ; notes de barèmes agricoles manquantes (revenus 2004, 2006, 2007 hors céréales, 2014-2016,
  2018, 2022).
- [ ] Bibliographe : clés loi 88-92, loi 92-107, NC 1/2023 ; présence des clés dans Zotero ;
  `docs/notes/biblio-a-rapatrier.md` absent du dépôt.
- [ ] À lire : LF 2023 art. 52-54 (auto-entrepreneur) ; retenue CSS sur salaires payés en 2026 ;
  date d'effet de l'art. 21 LF 2002 ; décrets d'application de l'auto-entrepreneur (introuvables).
