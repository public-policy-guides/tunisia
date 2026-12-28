# Tier C — lot 10 (notes) — 28/12/2026

Résultats : `/tmp/tierc/lot10-resultats.csv` (28 lignes, mêmes colonnes que lot 9). Lecture seule ; modèle lu sur `origin/master`.
Grille 2007 (JORT 14/2007 p.501, tableau n° 1) relue à l'image, saisie en `/tmp/tierc/l10/lib.py` (pas constants vérifiés : A1 11,5 ; A2 9 ; A3 8,25 ; B 5,5 ; C 4 ; D 3).

## 1. Primaire 2013 — ÉCART confirmé (et plus large que prévu)
- Aucune grille postérieure au D. 2007-268 : requêtes `97-1832`, `grille des salaires`, `traitement de base`, `augmentation des salaires…` (fr + ar, 2007-2024) → seul 2007-268 modifie la grille ; 2019-1133, 2020-767, 2022-797 sont, d'après leur titre, des décrets d'augmentation (non lus).
- D. 2013-2226, art. 1 (JORT 46, p.1777-1780), concordance : maître et maître EMT = B 1-25↔1-25 ; maître d'application et EMT = A3 éch. 1-24 ↔ niveaux 2-25 ; maître principal = A3 1-25↔1-25 ; MAP = A2 1-22↔4-25 ; MAPHC = A2 1-20↔6-25 ; prof. des écoles A2 1-25 ; prof. principal A1 1-25 ; PPHC et émérite A1 1-20↔6-25.
- Le modèle au 2013-06-07 applique la **colonne A2** (niveau 1+décalage) à tous les grades. Exact pour MAP, MAPHC, prof. des écoles (22/22, 20/20, 25/25) ; **faux** pour les six autres :

| grade | modèle éch.1 | valeur proposée éch.1 (éch. 25 ou dernier) | colonne |
|---|---|---|---|
| maître ; maître EMT | 521,25 | 360,25 (492,25) | B |
| maître d'application ; id. EMT | 530,25 | 451,25 (641,00, éch. 24) | A3 |
| maître principal | 521,25 | 443,00 (641,00) | A3 |
| professeur principal | 521,25 | 611,00 (887,00) | A1 |
| PPHC ; professeur émérite | 566,25 | 668,50 (887,00, éch. 20) | A1 |

- Correction : pour maître, maître EMT, maître d'application et EMT, **supprimer l'entrée 2013-06-07** (les valeurs 2007 = grille 2007 restent exactes, vérifié 25/25 et 24/24). Pour maître principal, prof. principal, PPHC, émérite (entrée 2013 seule), remplacer par la colonne ci-dessus (échelon n = niveau n+décalage ; pas A3 8,25 / A1 11,5). Ces quatre grades n'ont pas de valeur antérieure : à vérifier s'ils existaient avant 2013 (D. 2003-2432, non relu).

## 2. Cour des comptes (2000-506/507) et règlements municipaux (2000-1121/1122/1032)
- **Cour des comptes** — 2000-506 art.1 et 3 (JORT 21, p.623) : 7 grades, A1 = général, en chef, conseiller ; A2 administrateur ; A3 greffier principal ; B greffier ; C adjoint ; D huissier. 2000-507 art.1 (p.629, image) : général A1 éch. 1-16↔niveaux 10-25 ; en chef A1 1-20↔6-25 ; autres 1-25↔1-25. Modèle (2007 : 714,5 et 668,5 ; 16 et 20 échelons) conforme.
- ISM général/en chef = 0 au 2000-03-14 : **probable** (non réfuté). Indemnité = « indemnité de procédure » (D. 92-2125). Tranches 2000-1207 (JORT 47, 13/06/2000, p.1438, art.1, effet 1/7/2000 : 32/28/25/20/17/15 D) et 2001-854 (JORT 33, 24/04/2001, p.921 : 32/29/25/20/17/15 D) ne visent que 6 grades. Aucun texte lu ne donne 488,5 / 508,5 au 2001-01-01.
- **Règlements municipaux** — 2000-1121 art.2 (JORT 44, p.1318) : 4 grades ; 2000-1122 art.1 (p.1322) : inspecteur A2, attaché A3, contrôleur B, surveillant C, tous 1-25↔1-25. Modèle conforme (classement). 2000-1032 art.1 (JORT 42, p.1171-1172) : +25/+20/+17 D dès le 1/7/2000 pour attaché/contrôleur/surveillant, pas pour l'inspecteur. D. 92-1728 (art.13, p.1348) et 92-1730 (art.2, p.1349), JORT 68 du 9/10/1992 : trois grades seulement. ISM inspecteur = 0 : **probable** (réserve : autre indemnité non exclue).
- Valeurs 2000 du traitement de base (grille 1997) non relues : cohérence interne seulement (A1 203 + 11,5×(n−1)).

## 3. Échelons ≥ 3 (lycées 2015-1165, SG 2014-1462, infirmier principal 2011-920)
Concordances relues : lycées (JORT 71 p.2117) « De 1 à 25 » pour les quatre grades ; SG en chef et en chef hors classe (JORT 36 p.1084) 1-25 (le SG en chef *principal* est 1-20↔6-25, non concerné) ; infirmier principal (JORT 51 p.1234) 1-25. Comparaison 25 échelons modèle/grille 2007 : **0 écart** pour les sept grades. Rien à corriger aux échelons ≥ 3.

## 4. Infirmier principal (451,25 → 443)
D. 2000-1691 art.1 (JORT 59 du 25/07/2000, p.1781, image) : éch. 1-24 ↔ niveaux 2-25. D. 2011-920 art.1 nouveau (JORT 51, p.1234) : éch. 1-25 ↔ niveaux 1-25. La baisse vaut donc pour **tous les échelons 1 à 24** (−8,25 D chacun ; 451,25→443,00 … 641,00→632,75) ; l'**échelon 25 est nouveau** (641,00). Modèle conforme. Pas de clause de maintien dans 2011-920 : effet = publication 12/07/2011 (à confirmer).

## Pages
Convention pied de page vérifiée : JORT 46/2013 (2226 commence p.1777, 2227 p.1781 d'après le sommaire), JORT 71/2015, JORT 36/2014, JORT 51/2011 ; fascicules 2000 et 1992 lus à l'image (n° en bas).
PDF 2000 (JORT 21, 42, 44, 47, 59) : couche texte codée (décalage +29, chiffres perdus) → lecture à l'image obligatoire.

## Reports
- Lire D. 92-2125 (indemnité de procédure, JORT 84/1992 ?) et D. 99-2427 (JORT 91/1999 p.2304) pour établir la structure de l'ISM Cour des comptes ; chercher le texte de 488,5 / 508,5 au 2001-01-01 (général/en chef). Idem décrets globaux 96-1913, 99-2186 pour l'ISM des règlements municipaux (date 2000-07-01 absente du modèle).
- Relire la grille 1997 (D. 97-1832) pour valider les valeurs 2000 du traitement de base.
- Vérifier l'existence avant 2013 (D. 2003-2432) de maître principal, PPHC, émérite, prof. principal (primaire).
- Lire 2019-1133 / 2020-767 / 2022-797 pour exclure formellement une modification de grille.
- Autres grades des mêmes décrets non comparés (lycées : classe exceptionnelle ; SG principal/hors classe…).

## Lacunes
- D. 92-2125 introuvable au catalogue (requête vide) ; D. 2002-323 (échelons/concordance « niveaux de rémunération spécifiques ») titre tronqué, non lu.
- Entrée en vigueur du D. 2011-920 non écrite : publication supposée.
