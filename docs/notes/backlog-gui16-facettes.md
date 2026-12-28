# Backlog — index par facette (GUI-16, lot 4 : pilote tunisien de core#388)

État (28/12) : PR #140. Les index par institution et par instrument sont engendrés par le socle depuis
`facettes.yml` et `sections-facettes.yml`. Facettes déclarées en français seulement.

## Fait
- [x] Facette institution : `index-institutions.qmd` converti (12 organismes, 38 sections), page retirée. Libellés
  arabes tirés de `glossaire.yml` (terme arabe + sigle) ; Tunisair « الخطوط التونسية » n'y figure pas : à relire.
- [x] Facette instrument : engendrée depuis `site/fr/correspondance-instruments.csv` par
  `scripts/facettes_instruments.py` (37 instruments, 45 sections) ; test `tests/test_facettes.py`.
- [x] Comparaison scriptée avec les pages d'avant : 66/66 liens (institution), 46/46 (instrument).

## Reports
- [ ] Exposer l'arabe (`facets:` dans `structure-ar.yml`, vues sans `href`) quand le socle aura :
  1. renvoyé au français les ancres absentes de l'arabe (aujourd'hui lien cassé) ;
  2. traduit « N sections, N entrées » et le séparateur « : » ;
  3. traduit les familles (vocabulaire avec libellés) ;
  4. titré les liens de page (parcours-atmp, annexes).
  Signalé à core et à roadmap le 28/12.
- [ ] Libellés arabes des 37 instruments (37 avertissements de `ppg-facets check`) : à tirer des titres arabes
  des chapitres ou du glossaire, relecture arabophone.
- [ ] Retirer `index-institution` et `index-instrument` de `pages_generales` quand le socle les rendra lui-même
  (contournement : sans cela, la page est écrite mais jamais rendue).
- [ ] Lien vers l'annexe chronologie des caisses : repasser de `caisses/_chronologie` à l'ancre
  `sec-caisses-chronologie` quand `ppg_core.sections` inventoriera les annexes.
- [ ] Texte d'introduction perdu (règle « objet d'étude, pas simple mention », renvoi au parcours AT-MP) : à
  remettre quand le socle acceptera une `intro` par facette.
- [ ] Choix à confirmer (roadmap) : la table des juristes (`correspondance-instruments`) reste une vue, à côté
  de l'index par instrument, et le CSV reste la source. Le socle ne rend pas les colonnes application, statut et
  notes.
- [ ] Vue par opération branchée sur le socle (facette dérivée `operation`, depuis `plan-macro.yml`).
