# Lot 13 — ISM : décrets 2019-209, 2019-1133, 2020-767, 2019-433, 2022-797 (notes du juriste)

Sources lues : fascicules PDF du corpus local `~/projets/PDFs-legislation-tunisie/PDFs/JORT/` (JORT 2019 n° 20, 41, 100 ; 2020 n° 94 ; 2022 n° 120 ; 2017 n° 5), texte extrait par `pdftotext`. Catalogue interrogé : `jort_cache.db` (table `textes`) et MCP `jort_tunisie` (recherches sans accents). Tableau de classement : `/tmp/tierc/lot13-ism.csv`, `lot13-tl.pkl` (chronologies), `lot13-cls.pkl` (classes). Rien écrit dans le worktree.

**Convention de page (vérifiée page par page, `pdftotext -f/-l`)** : dans ces fascicules la ligne « N° X … Page NNNN » est en **pied** de page ; un passage appartient à la page dont la ligne le suit. Conséquence : le tableau de l'art. 2 de 2022-797 est **p. 2966** (et non 2965 : l'art. 2 commence p. 2965), le tableau de 2019-1133 est **p. 4284**, celui de 2020-767 **p. 2079**. Les références « 2022-797, p. 2965 » du modèle sont donc décalées d'une unité pour le tableau. Le catalogue donne « 1072-1078 » pour 2020-767 : coquille, c'est p. **2072-2079** (pied de page 2078/2079 ; titre p. 2072).

## Barème des décrets (établi)

| Décret | Effet | A1 | A2 | A3 | B (+ouvriers 3e unité) | C/D (+ouvriers 1re, 2e unité) |
|---|---|---|---|---|---|---|
| D. gouv. 2019-209 du 5/3/2019 (1re tranche), JORT 20 du 8/3/2019, art. 2, p. 733 (fascicule arabe seul) | 1/3/2019 | 90 | 90 | 80 | 75 | 70 |
| D. gouv. 2019-1133 du 12/12/2019, JORT 100, art. 2 p. 4284 : 2e tranche « à compter du 1/7/2019 » | — | 40 | 40 | 40 | 35 | 30 |
| idem : 3e tranche « à compter du 1/1/2020 » | — | 50 | 50 | 50 | 45 | 35 |
| idem art. 3 : montants des 2 tranches « versés à compter du **1/1/2020** » | 1/1/2020 | 90 | 90 | 90 | 80 | 65 |
| D. gouv. 2020-767 du 18/9/2020, JORT 94, art. 2 p. 2079 | 1/8/2020 | 90 | 90 | 75 | 70 | 70 |
| D. 2022-797 du 8/11/2022, JORT 120, art. 2 p. 2966 | 1/10/2022 ; 1/1/2024 ; 1/1/2025 | 100 ; 100 ; 100 | 90 ; 90 ; 90 | 73 ; 73 ; 74 | 70 ; 70 ; 70 | 65 ; 65 ; 65 |

Les tableaux sont en dinars (DT) mensuels. Les textes disent « A1+A2 » ensemble pour 209/1133/767. **Erreur de la consigne** : « 2019-1133 : A1 90, A2 90, A3 80, B 65 » ne correspond pas au texte : A3 = **90**, B = **80**, C/D = **65** (somme 2e+3e tranche).

## Q1 — Champ de 2019-1133 et 2020-767 (degré : établi pour le texte)

**Constat.** Ni l'un ni l'autre ne vise « tous les agents par catégorie » ni « une liste de corps » : ils octroient la hausse aux agents de l'État, des collectivités locales et des EPA, mais précisent à l'art. 1 qu'elle « **est intégrée aux indemnités spécifiques suivantes** » (liste fermée d'indemnités, pas de corps). Le critère est donc : l'indemnité servie au corps figure-t-elle dans la liste de l'art. 1 ? Le montant dépend ensuite de la catégorie (tableau art. 2).

**Listes comparées (lues dans les trois textes français et dans 209 en arabe) :**
- 2019-1133 (art. 1, p. 4282-4283) et 2019-209 (art. 1, p. 732-733) : gestion et exécution, gestion éducative/universitaire/intérieur/régionale, risque de contagion, ingénieur, architecture, géologie, étude de projets, urbanisme, traitement automatique de l'informatique, conseillers des services publics, résultat d'exploitation, sujétions spéciales télécoms/chiffre (MAE), encadrement et recherche (sup. militaire, enseignants-chercheurs), non-clientèle, plein-temps, contrôles (domaines, services publics, finances), recherches économiques, procédure (greffes), inspection du travail et conciliation, service social, soutien scientifique, sujétions pédagogiques, rédaction, psychologie, contrôle des dépenses, commande publique, comité du contrôle d'État, conseillers PTT, instruction et plaidoirie, opérations foncières, résidanat, stage interné, pédagogie technologue, délégués à la protection de l'enfance, huissiers du trésor, hygiène municipale. 1133 ajoute les indemnités de gestion des affaires culturelles, des conservateurs du patrimoine et des services bibliothécaires (créées par les décrets 2019-433/436/439, qui renvoient eux-mêmes à 209 à l'art. 5).
- **2020-767 (art. 1, p. 2078-2079) OMET huit indemnités** présentes dans 1133 : architecture, géologie, étude de projets, urbanisme, traitement automatique de l'informatique, conseillers des services publics, résultat d'exploitation, sujétions spéciales télécoms MAE. (Elle ajoute : conseillers des services financiers.) Pourtant les visas de 767 citent leurs décrets d'institution. Motif de l'omission : **non trouvé**.
- **2022-797 (art. 1, p. 2964-2965)** réintègre ces huit, ajoute les conseillers des services financiers, mais **omet opérations foncières et rédaction** (conservation de la propriété foncière).

**Conséquence pour les échelons « a2020 = False » avec seulement les crans 2022-797 :** *oui*, s'ils relèvent d'une indemnité listée, ils doivent recevoir 209 (1/3/2019), 1133 (1/1/2020) et 767 (1/8/2020) — sauf 767 pour les huit omises (informatique 136, architectes 106, urbanistes 106, géologues 45 = 393 échelons : 2 crans seulement). Effectifs : 2 829 échelons (24 corps) à 3 crans, 393 à 2 crans, 114 (professeurs EPS, hors classe et principal JS, dernière valeur 2019-03-01) à compléter par 1133+767+797. Environ 1 766 autres échelons (contrôles, enseignants-chercheurs, médecins HU, ingénieurs…) portent en plus des majorations spécifiques de 2020-2021 (décrets 2020-73 à 2020-143) : cumul avec le barème général **probable** (liste commune), clause de cumul de chaque décret de 2020 non relue.
Réserve : l'identification de l'indemnité servie par chaque corps (donc de son appartenance à la liste) est établie pour le texte du décret mais **probable** pour la correspondance corps ↔ indemnité (le modèle ne la nomme qu'en note) ; à confirmer corps par corps, une ligne chacun.

**Échelons « sans date après 2019 » (6 253) : deux populations.**
- **5 135 valeurs 0,0** : la note du modèle dit « 0 nominal, indécidable (D) ». Ce n'est pas une ISM servie : ne **rien prolonger**. Tant que le montant de base n'est pas lu, les hausses n'ont rien à qui s'ajouter. Les corps administratifs à indemnité de gestion listée (éducative, universitaire, intérieur, régionale, gestion et exécution) ont droit aux hausses mais leur base est à lire dans leur décret de rémunération (2013-2530, 2014-4212, 2016-774, 2017-1180…). Douanes, MAE, ouvriers : aucune indemnité listée correspondante identifiée → non couverts (probable), ISM non « remplacée » mais absente du modèle.
- **1 118 valeurs non nulles** : enseignants des écoles primaires 255 (sujétions pédagogiques, listée), service social 161, agents de conciliation 61, conservation foncière 186 et rédacteurs 103 (listées en 209/1133/767, pas en 797), → prolonger + hausses (probable). Non listées : contrôleurs des règlements municipaux 100 (charges spéciales, D. 2011-1262), cadre commun médecins vétérinaires 92, personnels de l'inspection pédagogique de la culture 22 (à vérifier).

## Q2 — 315 échelons A1 « +50 seul au 1/1/2020 » (établi)

Aucune anomalie de montant. Ces 315 échelons (inspection pédagogique JS 126, personnels de l'inspection pédagogique 110, CIO 79) portent **+40 au 2019-07-01 puis +50 au 2020-01-01**, soit 40 (2e tranche) + 50 (3e tranche) du tableau 1133, catégorie A1+A2 : total 90. La règle est donc celle de 2019-1133, pas un texte propre au corps (la base 1/3/2019 vient de D. 2019-922 pour l'inspection JS, JORT 85, p. 3668-3671, qui inclut déjà 209). Seul point de convention : l'art. 3 de 1133 dit que les montants des deux tranches sont **versés à compter du 1/1/2020** ; les autres échelons « True » du modèle posent +90 à cette date. **Règle** : supprimer l'entrée 2019-07-01 et mettre +90 au 2020-01-01 (convention « date de versement »), ou documenter que la 2e tranche est acquise au 1/7/2019 (rappel non prévu par le texte, non trouvé). Degré : établi (montants), probable (choix de la date).

## Q3 — D. gouv. 2019-433 du 10/5/2019, corps des agents des affaires culturelles (établi)

JORT 41 du 21/5/2019 : art. 3 (tableau), p. 1518 ; art. 5 (majoration de l'indemnité de gestion des affaires culturelles « conformément à 209 »), p. 1518 ; art. 8-9 p. 1519. Montants mensuels à partir du 1/1/2019, 2020, 2021, 2022 : général 1048,375 → 1077,25 → 1106,125 → 1135 ; adjoint 708,375 → 737,25 → 766,125 → 795 ; agent d'accueil 544,625 → 573,5 → 602,375 → 631,25 ; **+28,875 chaque 1er janvier pour tous les grades** (vérifié sur les 8 grades). Les valeurs du modèle sont conformes. **Cumul** : explicite avec 209 (art. 5) ; avec 1133 et 767 (indemnité listée aux deux) et 797 (listée) : oui, la hausse s'ajoute. Le modèle ne pose ces hausses qu'en bloc au 2025-01-01 : 570/540/465/435/400 = somme exacte des quatre décrets par catégorie : 570 (A1) = 90+90+90+300 ; 540 (A2) = 90+90+90+270 ; 465 (A3) = 80+90+75+220 ; 435 (B) = 75+80+70+210 ; 400 (C/D) = 70+65+70+195. Catégorie par grade : 61 échelons à 570 (général, en chef, conseiller), 25 à 540 (administrateur), 25 à 465 (adjoint), 25 à 435 (secrétaire), 50 à 400 (commis, agent d'accueil). **Règle** : remplacer le bloc par six entrées datées (2019-03-01, 2020-01-01, 2020-08-01, 2022-10-01, 2024-01-01, 2025-01-01, montants du barème). Même défaut pour les 186 échelons des **bibliothèques/documentation** (D. 2019-436 art. 5, JORT 41, p. 1534) : rampe +28,875 présente, mais 209/1133/767 absents (les crans 797 y sont) : ajouter les trois crans.

## Q4 — 643 échelons à bloc 2025 (établi pour la décomposition)

Animateurs culturels (115) et cadres des métiers du sport (342) : indemnité de sujétions pédagogiques (liste 209/1133/767/797 : « allouée aux corps bénéficiaires »). Bases : D. gouv. 2017-69 du 6/1/2017 art. 3 (JORT 5 du 17/1/2017, p. 307 ; 609,5 pour le professeur adjoint, 733 professeur, 802 principal… ; la date 2017-01-06 du modèle est la date de signature, aucune clause d'effet trouvée) ; D. 2011-4836 du 10/12/2011 (JORT 1/2012, p. 164-166) pour les métiers du sport. Aucun texte propre au corps 2017-2021 trouvé dans le catalogue (recherches sans accents : « remuneration animateurs culturels », « metiers du sport », « sujetions pedagogiques » 2013-2023). Les blocs 570/540/465 sont exactement les sommes 209+1133+767+797 des catégories A1/A2/A3 (tableau de concordance de janvier 2017, JORT 5 p. 305 : principaux = A1, professeurs = A2, adjoint = A3). **Règle** : même décomposition en six entrées datées que Q3 (570 : 90,90,90,100,100,100 ; 540 : 90,90,90,90,90,90 ; 465 : 80,90,75,73,73,74). Les 86 échelons « manager … en sport » (valeur 2008 unique) ne sont pas dans le périmètre.

## Anomalie supplémentaire
166 échelons (comité général de l'inspection du travail 84, inspection médicale du travail 82) portent +300 daté 2022-11-08 (date du décret) : à remplacer par trois crans A1 (100 chacun) aux 2022-10-01, 2024-01-01, 2025-01-01.

## Reports
- Identification corps ↔ indemnité listée (une ligne par corps) à faire avec le modeliste ; classement ligne à ligne : `lot13-resultats.csv`.
- Lecture des décrets 2020-73…143 (clauses de cumul) ; 2019-922 (dates JS) ; décrets de rémunération des 7 corps administratifs à indemnité de gestion (bases 0,0).
- Pourquoi 2020-767 omet huit indemnités (circulaire ? décret séparé ?) : non trouvé.
- Interprétation de « versés à compter du 1/1/2020 » (rappel 2019 ou non) : non trouvée (circulaire non cherchée).

## Lacunes
- JORT n° 20/2019 : seul le fascicule arabe est disponible ; extraction avec lettre « ج » illisible (�), chiffres des tableaux lisibles et recoupés (90/80/75/70).
- 2017-69 : texte lu dans le fascicule français « traduction pour information » ; pas de vérification de la version arabe.
