# Compte rendu : passe de style sobre sur le noyau français (GUI-69, étape 7)

PR : https://github.com/public-policy-guides/tunisia/pull/178 (branche `style-noyau`, non fusionnée).

## Densités (noyau fr, 22 fichiers, colonne `total`, pour 1 000 mots)

| Périmètre | Mots | Avant | Après |
|---|---|---|---|
| Noyau complet | 171 641 | 198 (1,15) | 128 (0,75) |
| Hors `fiscalite/_tva_tableaux` | 162 812 | 101 (0,62) | 32 (0,20) |

Mesures : `/tmp/tn-style-avant.csv`, `/tmp/tn-style-apres.csv`.

## Fichiers touchés (total avant → après)

- fiscalite/_impot_revenu : 32 → 4
- retraites/_secteur_prive : 14 → 4
- compensation/_produits_base : 9 → 7
- compensation/_electricite_gaz : 8 → 0
- compensation/_carburants : 6 → 3
- fiscalite/_tva : 5 → 0
- prestations_sociales/_non_contributives : 4 → 0
- retraites/_secteur_public : 4 → 0
- compensation/_incidence : 3 → 2
- cotisations_sociales/_taux_global : 1 → 0
- prestations_sociales/_prestations_familiales : 2 → 0
- prestations_sociales/_autres_risques : 1 → 0
- fiscalite/_tva_tableaux : 97 → 96 (une phrase de prose ; tableaux non touchés)

Sans signalement au départ, donc non touchés : _contributions_conjoncturelles, _pensions, _maladie, _autres_branches,
_prelevements_salaires, synthese/_redistribution. Non touchés malgré des signalements (énumérations réelles) :
_accidents_travail (6), _droits_consommation (4), _assiette (2).

## Ce qui a été fait

- Tirets cadratins en série remplacés par des parenthèses, des virgules ou des deux-points.
- « l'essentiel » / « pour l'essentiel » remplacé par « la plus grande part », « surtout » ou « principalement » ;
  « essentielle » par « décisive » ; « s'inscrit dans » par « relève de » ; « taux véritable » par « taux exact ».

## Signalements restants (laissés à dessein)

- TRIAD : énumérations du droit (art. 25 et 29 à 32 du code de l'IRPP, art. 42 de la loi n° 60-30, loi de 1991 sur
  les prix, intitulés de ministères), auteurs (Jouini, Lustig, Moummi et Shimeles), listes de produits et de
  positions tarifaires (_droits_consommation, _tva_tableaux : faux positifs confirmés, ce sont les listes du JORT).
- FR_ENSOMME (_secteur_prive, ×2) : « majoration en somme » est un terme du droit (lump sum), faux positif.
- FR_NONSEULEMENT (_produits_base) : citation de la BCT.
- FR_ESSENTIEL (_tva_tableaux) : « huiles essentielles », nom de produit.
- Cellules de figures (notes de lecture en Python) non touchées, même quand elles contiennent des tirets en série ou
  « véritable » (_secteur_prive, fig. taux d'équilibre).

## Invariants

`/tmp/style-pilote/invariants.py` (originaux copiés dans `/tmp/tn-style-orig/`) : nombres, clés @, ancres et
shortcodes identiques sur les 22 fichiers du noyau. Diff relu en `git diff --word-diff`. Pas de lien, de tableau,
de titre ni de citation modifié.

## Édition arabe

Non touchée. Ligne ajoutée à `docs/notes/backlog-edition-ar.md` (forme seulement, pas de retraduction nécessaire).

## Reports

- Pas de `ppg-render` strict ni de `ppg-verify-all` (machine chargée, consigne) : à lancer avant fusion.
- Les notes de lecture des figures (code Python) ont aussi des tirets en série que le compteur ne voit pas :
  passe possible plus tard, avec le relecteur des figures.
- Les incises à deux tirets (sous le seuil) sont restées en l'état.

## Lacunes

- `ppg-check-style` ne localise pas les passages (pas d'option ligne ni extrait) : j'ai écrit un localisateur
  ad hoc (`/tmp/tn-style-tools/locate.py`, qui réutilise `ppg_core.style_check`). À proposer à core
  (option `--details`).
- L'heuristique TRIAD compte les énumérations du droit et les listes de produits (96 occurrences dans
  _tva_tableaux) : elle fausse la densité du noyau. À remonter à core (ignorer les paragraphes de listes à `·`
  ou les citations entre guillemets).
