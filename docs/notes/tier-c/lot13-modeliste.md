# Lot 13 — ISM : compte rendu du modeliste

Worktree `/tmp/oft-lot13` (branche `tierc-lot13`), ni commit ni push. Version 0.201.38 (`pyproject.toml` ; pas de `setup.py` ; `uv.lock` laissé intact comme au lot 12), entrée CHANGELOG en tête (PR n° 623 supposé). Scripts : `/tmp/tierc/l13_apply.py`, `l13_run.py` (application), `l13_check.py` (contrôle), journal `l13_log.json`.

## Modifié (3 943 paramètres, 336 fichiers ISM + 303 fichiers pour la page)
| Point | Paramètres | Effet |
|---|---|---|
| 1. Blocs 2025 → 6 entrées | 643 : animateurs culturels 115, cadres des métiers du sport 342, agents des affaires culturelles 186 | valeur 2025 inchangée (vérifié 643/643) ; affaires culturelles : entrées 2019-433 gardées et cumulées aux mêmes dates (2020-01-01 : la référence 2019-1133 s'ajoute à celle de 2019-433) |
| 2. Bibliothèques/documentation | 186 | +209, +1133, +767 ; 2025 augmente du total |
| 3. Crans 797 seuls | 2 948 dans 25 corps | +209, +1133, +767 (393 paramètres : 209 et 1133 seulement) ; valeurs postérieures relevées du total ; 2025 augmente de 270 (A1, A2), 245 (A3), 225 (B), 205 (C/D) (moins le cran 767 pour les 393) |
| 4. Inspection du travail | 166 (comité général 84 + inspection médicale 82) | +300 au 2022-11-08 → 3 × A1 +100 ; 2025 inchangée |
| Page | 303 fichiers du lot 12 | « p. 2965. » → « p. 2965-2966. » (tableau p. 2966) |

Catégories lues : point 1 : A1 194, A2 120, A3 254, B 25, C/D 50 (A = 643) ; point 2 : A1 61, A2 25, A3 25, B 25, C/D 50 ; point 3 : A1 1 577, A2 548, A3 348, B 275, C/D 200 ; point 4 : A1 166. Seule valeur 2025 modifiée : points 2 et 3 (3 134 = 186 + 2 948, contrôlé avant/après sur les 14 372) ; points 1 et 4 : aucune.

Références : une par date ajoutée, titre « Décret … du …, art. …, JORT n° … p. … (cran / tranche, catégorie, montant) », href vers les fascicules `Jo0202019`, `Jo1002019`, `Jo0942020`, `Jo1202022`, note (cumul, catégorie, convention de date). Pour 2019-1133 : date d'effet 2020-01-01 (art. 3, « versés à compter du 1/1/2020 »), sans rappel 2019.

## Classement après correction (`l13_classe.py`, 14 372 échelons)
- 2019-209/1133/767 + 797 présents (a2020 = True, 5 dates) : 2 204 (A1 +90) + 1 103 (A2/A1 90) + 774 (A3 74) + 325 (B) + 250 (C/D) + autres variantes avec 2021-2022 (122+100+50+50+50) ; sans 767 (209 + 1133 + 797) : 183 + 135 + 50 + 25 = 393 ✓ ; comité/inspection du travail : 84 (2020-08-27, 2021-01-01 + 3 crans) et 82 (3 crans seuls ; le classement les range avec les « crans seuls » à base 0,0 antérieure, sans 209/1133/767 : ils n'en ont pas, leur base vient de décrets propres).
- Restent sans 209/1133/767 : 6 253 sans date après 2019 (inchangé) ; 1 324 + 68 + 25 + … avec dates 2021 (majorations 2020-73…143 ou 2021-06/07) ; 315 A1 « +40/+50 » ; 193 + 74 à 2020-02-28 (décrets non ISM) ; 150 à 2025-01-03 ; 136 contrôle économique + 125 enseignement jeunesse/enfance + 100 contrôle des dépenses (84 ci-dessus) etc. : voir « Écartés ».

## Écartés ou non touchés (à lister)
1. **Contrôle économique (136)** : indemnité « des enquêtes économiques » (décret 2013-3114, art. 2, JORT 61 p. 2293-2295), que la liste des art. 1 nomme « recherches économiques » ; l'identité n'est pas vérifiable en arabe (extraction illisible) → écarté, probable.
2. **Majorations 2020-2021 (2020-73…143)** : non touchés les échelons qui portent des dates 2020-2021 spécifiques (ex. contrôle des dépenses publiques 84 avec 2020-129, géologues 86 avec 2021-07-01, contrôle d'État, domaines, services publics, commande publique, enseignants-chercheurs, médecins hospitalo-universitaires, ingénieurs, chercheurs agricoles, techniciens… ~1 766). **Mais** deux corps sont partiellement touchés (grades sans majoration) : contrôle des dépenses publiques (100 paramètres) et géologues (45, 209 et 1133 seulement) — **à arbitrer** (la consigne disait « exclure les corps » ; j'ai suivi les effectifs du juriste pour les géologues).
3. Hors périmètre : 315 A1 « +40/+50 » ; 6 253 sans date après 2019 ; 114 professeurs d'EPS, hors classe, principal JS (dernière valeur 2019-03-01) ; 86 « manager en sport » ; 125 échelons `enseignement_jeunesse_enfance` sans crans ; 170 mélangés (autres dates).
4. Écart d'effectif : la consigne annonçait ~2 829 échelons / 24 corps ; le script en trouve 3 084 (26 corps) à crans seuls, dont 2 948 appliqués (25 corps) après exclusion du contrôle économique.

## Vérification du corps ↔ indemnité (art. 1 des décrets 209/1133/767)
Établie par le titre des décrets d'appui lus au catalogue JORT : informatique (2012-2962, « traitement automatique de l'informatique »), architectes (2012-2955), urbanistes (2012-2952), géologues (2012-2954) : listés à 209/1133/797, **omis à 767** ; infirmiers et techniciens supérieurs de santé (2012-2957, risque de contagion) ; inspecteurs médicaux (2014-1796, non clientèle) ; médecins dentistes (2014-4564) et pharmaciens (2014-4560) (plein-temps) ; greffes ×3 (2012-2964, 2014-1715, procédure) ; psychologues (2012-2953) ; travailleurs sociaux (2012-2967, service social) ; délégués à la protection de l'enfance (2012-2980, liste 1133 et 767 lue) ; conseillers rapporteurs du contentieux (2012-2982, 2014-50, instruction et plaidoirie) ; contrôle général des finances (2012-2970) ; contrôle des dépenses (2013-719, 2020-129) ; sup. militaire (2005-3172, 2008-4086, encadrement et recherche) ; assistants à l'application (2014-4216, art. 2-3) et conseillers praticiens (2014-57, JORT 6 p. 183-184 : soutien scientifique, nommés à l'art. 1 des décrets) ; huissiers du trésor (2013-3801 : sujétions spéciales spécifique) ; enseignement jeunesse et enfance (2012-2963) et prédicateurs (2014-3943, art. 3 : sujétions pédagogiques). La présence à l'art. 1 de 209, 1133 et 767 a été relue pour 1133 (texte français) et 767 (grep des 15 intitulés).
Limite : la correspondance se fonde sur le titre du décret d'appui du modèle ; le texte n'est lu qu'en partie.

## Tests
- `uv run pytest tests/test_fichiers_parametres.py tests/test_basics.py` : 42 passés (1 min 42).
- `tests/test_parameters.py tests/test_parametres_lisibles.py tests/test_sous_ensembles.py` : 6 passés.
- Aucun test YAML de formule ne lit `fonction_publique` (grep). Chargement `CountryTaxBenefitSystem()` : OK (20 s), code lu depuis le worktree.
- Contrôle automatique avant/après (HEAD ↔ worktree) : 3 943 paramètres, valeurs attendues recalculées ; aucune date perdue ; références cohérentes (0 anomalie) ; valeurs 2025 modifiées seulement aux points 2 et 3 (3 134).
- Non lancé : suite complète, `make check-yaml` (yamllint des tests changés : aucun test YAML changé).

## Reports
- Arbitrage : contrôle des dépenses 100 + géologues 45 (majorations 2020-129/2020-100 sur d'autres grades).
- Lire les décrets 2020-73…143 (clauses de cumul) ; décrets de rémunération des 7 corps administratifs à base 0,0 ; 315 A1 (date 2019-07-01 vs 2020-01-01) ; contrôle économique (arabe) ; 114 profs d'EPS ; 5 135 valeurs 0,0.
- 2020-767 : pourquoi huit indemnités sont omises (non trouvé) ; sens de « versés à compter du 1/1/2020 » (rappel 2019 ?).
- Comité général / inspection médicale du travail : le 2022-10-01 est antérieur au 2022-11-08 (date du décret) : le saut de 2022-11-08 disparaît, l'effet 2022-10-01 s'applique aux 4 grades ; une partie des bases est à 0,0 (2014-08-08).
- La note du lot 12 (CHANGELOG 0.201.37) cite encore « p. 2965 » : historique inchangé.
## Lacunes
- JORT 20/2019 : fascicule arabe seul ; hrefs `Jo0202019` (version française) pour 2019-209 par cohérence avec l'existant, non vérifiés.
- Texte des décrets d'institution (par corps) non lu pour la plupart : indemnité identifiée par titre.
