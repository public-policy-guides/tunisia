# Backlog — index par facette (GUI-16, lot 4 : pilote tunisien de core#388)

État (28/12) : PR #140. Les index par institution et par instrument sont engendrés par le socle depuis
`facettes.yml` et `sections-facettes.yml`. Facettes déclarées en français seulement.

## Fait
- [x] Facette institution : `index-institutions.qmd` converti (12 organismes, 38 sections), page retirée. Libellés
  arabes tirés de `glossaire.yml` (terme arabe + sigle) ; Tunisair « الخطوط التونسية » n'y figure pas : à relire.
- [x] Facette instrument : engendrée depuis `site/fr/correspondance-instruments.csv` par
  `scripts/facettes_instruments.py` (37 instruments, 45 sections) ; test `tests/test_facettes.py`.
- [x] Comparaison scriptée avec les pages d'avant : 66/66 liens (institution), 46/46 (instrument).

## Suite (core#398, 28/12)
- [x] ppg-core monté. Arabe exposé : `facets:` dans `structure-ar.yml`. Les ancres absentes de l'arabe renvoient
  au français, marquées (النسخة الفرنسية).
- [x] Intro fr et ar des deux facettes. Familles de l'instrument libellées en fr et ar.
- [x] Libellés arabes des 37 instruments (traduction de la session).
- [x] Attribut `gestion` rendu.
- [x] Pages retirées de `pages_generales`. Ancre `sec-caisses-chronologie` rétablie.
- [x] `ppg-facets check` sans avertissement. Golden des 4 pages fr et ar.

## Reports
- [ ] Relecture arabophone des libellés arabes : 37 instruments, 7 familles, 2 intros, Tunisair « الخطوط التونسية ».
- [x] Textes (fondateur, modificatifs, application) rendus en citations (`forme: citation`) depuis core#401
  (bibliographie propre aux pages de facette, 28/12) : 156 citations, 0 non résolue, fr et ar (rendu avec
  `_socle_pages.yml`, CSL precis et precis-ar).
- [ ] Socle : plusieurs clés d'un attribut rendues en citations séparées (« ( A ) , ( B ) ») ; une citation
  groupée `[@a; @b]` serait plus lisible. À proposer à core.
- [ ] `gestion` est en français dans la page arabe (texte libre du CSV) : colonne arabe à ajouter au CSV.
- [ ] Choix à confirmer (roadmap) : la table des juristes (`correspondance-instruments`) reste une vue, à côté
  de l'index par instrument, et le CSV reste la source.
- [ ] Vue par opération branchée sur le socle (facette dérivée `operation`, depuis `plan-macro.yml`).
