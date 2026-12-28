# Lot 17 — modeliste (arrêt des séries de deux corps éteints)

Worktree `/tmp/oft-lot17` (branche `tierc-lot17`, depuis origin/master 0.201.41) ; **PR openfisca-tunisia #627**, version 0.201.42. Non fusionnée.
Convention du lot 16 : `value: null` à la date d'arrêt, référence au décret, note d'en-tête.

## Appliqué (161 paramètres, `indemnite_specifique_mensuelle.yaml` seulement)
| Corps | Paramètres | Arrêt | Base |
|---|---|---|---|
| Agents de conciliation (3 grades) | 61 | 2010-10-29 | D. 2010-2768, art. 20-21, JORT 87 du 29/10/2010, p. 2986 (href pist.tn Jo0872010, 200) |
| Contrôleurs des règlements municipaux (4 grades) | 100 | 2012-06-08 | D. 2012-518 du 2/6/2012, art. 1-2, JORT 45 du 8/6/2012, p. 1376 (href Jo0452012, 200) |

Dates = publication au JORT ; art. 3 (entrée en vigueur) non lu : **probable**, dit dans la note d'en-tête et la référence.

## Contrôles
- Aucune valeur postérieure à retirer : dernière valeur 2010-07-01 (conciliation) et 2011-02-01 / 2010-01-01 (règlements municipaux), avant les dates d'arrêt ; 0 valeur retirée.
- Lecture des chemins : aucune formule, aucun test, aucun YAML de test ne lit `agents_de_conciliation` ni `controleurs_reglements_municipaux` (seule occurrence hors paramètres : `scripts/libelles_ar_grilles.csv` ; `fonction_publique` n'apparaît que dans `sous_ensembles.py`).
- `pytest tests/test_fichiers_parametres.py tests/test_parameters.py tests/test_basics.py` : 43 passed (73 s) ; `uv.lock` restauré.

## Reports
- `traitement_de_base` des deux corps (3 et 4 fichiers) : **non touché** (hors consigne) ; ses séries finissent en 2007 (conciliateur) et ne sont pas arrêtées : à décider.
- Lire l'art. 3 du D. 2010-2768 et du D. 2012-518, et le D. 2013-3829 (complément) : confirmer les dates d'effet.
- Pour les conciliateurs, le grade équivalent de l'inspection du travail (D. 2010-2770) est déjà porté par `inspection_du_travail_et_de_conciliation` : correspondance non revérifiée ici.

## Lacunes
Articles 3 des deux décrets ; D. 2013-3829 ; sort des agents des règlements municipaux dans la sûreté nationale (aucune série de remplacement).
