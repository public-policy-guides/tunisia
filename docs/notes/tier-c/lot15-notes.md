# Lot 15 — ISM : échelons sans date après 2019 et décrets de majoration 2020-2021 (notes du juriste)

Budget 75 min atteint. Questions 1 et 2 traitées (partiellement pour les tableaux non relus, signalés) ; question 3 non traitée. Rien écrit dans le worktree. Détail : `lot15-resultats.csv` (106 lignes). Fascicules lus par `pdftotext -layout` : JORT 2010 n° 87, 2012 n° 45 et 97, 2015 n° 74, 2019 n° 100, 2020 n° 14, 17, 18, 19. Catalogue : `jort_cache.db` (recherches par mots-clés de titre).
Convention de page : « Page N » en pied, vérifiée page par page (JORT 2020 n° 14, pdf p. 15-16 = p. 503-504). **Les pages du catalogue sont celles du titre, pas du tableau** : ex. D. 2020-80, catalogue p. 502, tableau p. 503 ; D. 2020-82, tableau p. 505 ; D. 2020-130, tableau p. 606.

## Q1 — 1 118 échelons à valeur non nulle sans date après 2019

Décomposition (CSV, a2020=False, val_2019≠0) : primaire 255, opérations foncières 186, service social 161, rédacteurs 103, contrôleurs des règlements municipaux 100, cadre commun vétérinaires 92, conciliation 61, EPS 50, prof. hors classe JS 40, conseillers des services publics 24, prof. principal JS 24, inspection pédagogique 22.

**Règle mécanique** (pour une indemnité listée à l'art. 1) : à chaque date, valeur = valeur précédente + cran de la catégorie du grade.

| Date | Texte | A1 | A2 | A3 | B | C/D |
|---|---|---|---|---|---|---|
| 2019-03-01 | D. 2019-209 | 90 | 90 | 80 | 75 | 70 |
| 2020-01-01 | D. 2019-1133 (art. 3) | 90 | 90 | 90 | 80 | 65 |
| 2020-08-01 | D. 2020-767 | 90 | 90 | 75 | 70 | 70 |
| 2022-10-01 ; 2024-01-01 ; 2025-01-01 | D. 2022-797 | 100 ×3 | 90 ×3 | 73, 73, 74 | 70 ×3 | 65 ×3 |

Par corps (degré **établi** pour la liste et le barème ; **probable** pour les catégories, lues dans la « grille » du modèle, non reprises du statut) :

| Corps (échelons) | Indemnité | 209 | 1133 | 767 | 797 | Catégories par grade |
|---|---|---|---|---|---|---|
| Primaire (255) | sujétions pédagogiques (D. 2013-2227, art. 3) | oui | oui | oui | oui | B : maître, maître éd. manuelle ; A3 : maître d'application (2 grades) ; A2 : les 7 autres |
| Service social (161) | service social (D. 2012-2967, JORT 97, p. 3133) | oui | oui | oui | oui | A1 : général, en chef, conseiller ; A2 : administrateur ; A3 : assistant principal ; B : assistant ; C/D : animatrice |
| Conservation foncière (186) | opérations foncières (D. 2012-2984) | oui | oui | oui | **non** | A1 : général, en chef, central ; A2 : inspecteur ; A3 : attaché ; B : contrôleur ; C : agent de constatation ; D : préposé |
| Rédacteurs (103) | rédaction (D. 2012-2983) | oui | oui | oui | **non** | A1 : 4 grades ; A2 : adjoint |
| Conseillers des services publics (24) | indemnité spécifique des conseillers des services publics | oui | oui | **non** | oui | A1 |
| EPS / JS (114) | indemnité du personnel enseignant JS (nature à confirmer) | déjà au modèle | probable | probable | probable | A2 : professeur, prof. HC ; A1 : principal, principal HC |

Références : liste de l'art. 1 de 1133 (JORT 100 du 13/12/2019, p. 4282-4283 ; la liste commence p. 4282) ; 767 (JORT 94, p. 2078-2079, omet 8 indemnités dont « conseillers des services publics ») ; 797 (JORT 120, p. 2964-2965, omet « opérations foncières » et « rédaction »). Réserve de libellé : la liste dit « service social allouée aux **travailleurs sociaux du ministère des affaires sociales** », alors que 2012-2967 vise « les agents du service social des administrations publiques » : même indemnité, périmètre du corps à confirmer.

**Cas où la règle ne s'applique pas (établi)**
- **Agents de conciliation (61)** : corps éteint. D. 2010-2768, art. 20-21 (JORT 87 du 29/10/2010, p. 2986) intègre conciliateurs (général, en chef, simple) dans les grades de l'inspection du travail et de conciliation. Leur régime est celui du D. 2010-2770 (art. 2, p. 2989 : 502/463/424/357 DT dès 1/7/2010), relevé par D. 2012-2968 (JORT 97, p. 3134 : +35 au 1/7/2012, +35 au 1/1/2013). La valeur 2010-07-01 du modèle ne doit pas être prolongée ; date d'arrêt : 29/10/2010 (publication ; art. 3 non lu, **probable**).
- **Contrôleurs des règlements municipaux (100)** : corps supprimé par D. 2012-518 du 2/6/2012 (JORT 45 du 8/6/2012, art. 1-2, p. 1376 ; intégration à la sûreté nationale). L'indemnité des charges spéciales (D. 2011-1262) n'est pas listée : ne pas prolonger après le 8/6/2012 (date d'effet **probable**, art. 3 non lu ; complément D. 2013-3829 non lu).
- **Cadre commun des vétérinaires (92)** : base D. 93-2309 = indemnité de non clientèle des vétérinaires à plein temps. Les listes ne visent que les vétérinaires hospitalo-universitaires ou hospitalo-sanitaires : **non listée (probable)**, aucun cran.
- **Inspecteur principal de la vie scolaire (22)** : bloqué à 795 (2001) ; D. 2012-2971 (sujétions pédagogiques de l'inspection pédagogique, JORT 97, p. 3135 à confirmer : +35 au 1/5/2012, +35 au 1/1/2013) puis A1 90/90/90 + 100×3. Le grade est isolé dans son corps : à rapprocher des grades voisins (**probable**).

**Relèvements 2014-2019 propres aux corps** : non trouvés. Recherches par titre (catalogue, 2013-2019) : « écoles primaires », « service social », « conciliation », « propriété foncière » / « conservation foncière », « vétérinaire », « éducation physique », « règlements municipaux », « conseillers des services publics ». Résultats voisins hors sujet : indemnités de fonction (D. 2013-2908, 2015-308, 2020-579, 2020-583 : autre indemnité), fournitures scolaires, D. 2015-212 (publicité foncière, autre indemnité). D. 2015-1229 (ISM EPS de 90 DT, JORT 74, p. 2202) **n'est pas** l'indemnité de 663/732 du modèle. Dernier texte propre pour les 4 corps 2012 : les décrets du 29/11/2012 (tranche du 1/1/2013), ce qui correspond à la date 2013-01-01 du modèle. Recherche limitée aux titres : non exhaustive.

## Q2 — décrets de majoration 2020-2021 (D. 2020-73 à 2020-143)

**Constat** : 17 décrets lus (73, 79-85, 114, 127-130, 141-143 ; 141 en partie, 100 arabe non lu). Chacun a un art. 1 (tableau de quatre tranches « à compter du » 1/1/2020, 1/7/2020, 1/1/2021, 1/7/2021 + colonne « Total ») et un art. 2 d'exécution. **Aucune clause de cumul ni d'exclusion.** Contraste : les décrets du 29/11/2012 contiennent « majoration exclusive de toute autre majoration similaire » (JORT 97, p. 3133-3135). Les indemnités majorées figurent presque toutes à l'art. 1 de 1133 : les deux relèvements portent sur la même indemnité et s'ajoutent (**probable** ; l'absence de clause est **établie**).

**Écarts du modèle (établi pour les montants, 1 805 échelons concernés dans le CSV)** :
1. Le modèle pose le **total** (750, 650, 550, 450, 300, 1100…) au seul **2021-07-01**. La loi échelonne : ex. 195 ; +185 ; +185 ; +185. Entre le 2020-01-01 et le 2021-06-30 le modèle sous-estime (195, 380, 565 selon la date). Corps touchés : ingénieurs des administrations (86), contrôle des dépenses A1 (84), contrôle d'Etat (84), domaines (84), services publics (84), commande publique (84), plein-temps hospitalo-sanitaires (130), enseignants-chercheurs (98), supérieur agricole (97), technologues (73), HU médecine/pharmacie/dentaire/vétérinaire (64/66/66/66), géologues (86, arabe non lu).
2. Pour ces mêmes échelons (`saut_2020_01 = saut_2020_08 = 0`), le modèle **n'a pas les crans généraux 209/1133/767** (seulement 797) : +90 ; +90 ; +90 pour A1 (dates 2019-03-01, 2020-01-01, 2020-08-01), sauf 767 pour géologues (omis). Les grades non-A1 de ces corps les portent déjà (exemple contrôle des dépenses : A2/A3/B/C ont 209/1133/767 ; A1 non).
3. **Chercheurs agricoles (97)** : sauts de 1603,5 à 3095,5 au 2021-07-01, sans tableau correspondant (2020-142 : 250 à 1000 au plus) : à relire.
4. **Conseillers des services publics (24)** et le D. 2020-114 (JORT 17, p. 565) : texte absent du modèle ; tranches par échelon (13e et + : 195/185/185/185 ; 10-12e : 170/160/160/160 ; 6-9e : 145/135/135/135 ; 3-5e : 114/112/112/112).
5. Vétérinaires HU : le modèle cite 2020-81 (pharmaciens) par analogie ; aucun décret propre trouvé.

**Règle modeliste** : quatre entrées cumulatives par grade aux dates du décret + crans 209/1133/767 (A1) + crans 797 déjà présents ; valeur finale inchangée (pas d'effet sur 2025 sauf ajouts 209/1133/767 = +270 pour A1).

## Q3 — non traité
Contrôle économique (136 ; D. 2013-3114, JORT 61 du 2013, p. 2293-2295, déjà localisé au catalogue) et EPS/JS (D. 2019-922 est le décret de l'inspection pédagogique JS, JORT 85, p. 3668-3671, **pas** celui des professeurs d'EPS) : à reprendre.

## Reports
- Lire les tableaux : D. 2012-2984/2983 (p. 3149-3150), D. 2020-141 (fin), 2020-142 (tous grades), 2020-79, D. 2020-100 et 101 (arabe).
- Art. 3 de D. 2012-518 et de D. 2010-2768 (date d'effet) ; D. 2013-3829.
- Confirmer l'indemnité servie au personnel enseignant JS/EPS (D. 2014-2438 art. 3, D. 2016-153) et son rattachement à « sujétions pédagogiques ».
- Catégories par grade : vérifier à la loi (statuts/concordances) au lieu de la grille du modèle.
- Q3 entière.

## Lacunes
- JORT 20/2019 : arabe seul (lot 13).
- Catalogue : pages = titre, pas tableau ; recherche par mots de titre, non exhaustive pour les décrets propres 2014-2019.
- « Ingénierie » (2020-73, 79) vs « ingénieur » (liste art. 1) : identité probable, non établie.
