# Backlog : présentations de volume (règle 34 du socle)

23/12/2026 : les 24 `index.qmd` de l'édition française sont remis à l'ordre r. 34 (`ppg-volume-overview
--scaffold`, plan commenté rédigé, sujets limitrophes `adjacent_topics` au manifeste, carte engendrée). Le
dispositif `irpp` porte l'étape `irpp-1990` comme texte fondateur (`founding` du volume fiscalité).

## Reports

- [ ] **Édition arabe** : 11 `index.qmd` de `site/ar` non repris (ordre r. 34, plan, limitrophes) ; ils
      gardent les anciennes sections. `docs/notes/etat-traduction-ar.csv` cite encore des ancres retirées en
      fr (`sec-fl-mouvements`, `sec-mt-plan`, `sec-mt-perimetre`, `sec-compensation-perimetre`).
- [ ] **Carte des dispositifs vide** dans 23 volumes : un seul dispositif (`dispositifs/irpp.yml`). Les cartes
      écrites à la main restent en section de fond : fiscalité (« La carte des impôts », 7 impôts),
      transport (« La carte des dispositifs »), cotisations sociales et retraites (« La carte des régimes »).
      Les verser en `dispositifs/*.yml` + `policies`/`founding`, puis retirer les cartes manuelles.
- [ ] **Figure « Ce que pèse … »** : TODO dans les 24 volumes (clé `weight` du manifeste). Fiscalité : la
      section « Ce que pèse chaque impôt » (`fig-recettes-composition`) pourrait l'alimenter ; transport,
      industrie, énergie, logement ont des figures de branche gardées dans la présentation.
- [ ] **Doublons de conventions** : éducation, prestations sociales, entreprises publiques, compensation,
      finances locales gardent leur propre encadré de conventions à côté de l'encadré engendré des familles de
      chiffres. Entreprises publiques : envisager `figure_families: [budget, external_reports, studies]`.
- [ ] **Entreprises publiques** : l'ancien plan en six parties (I à VI) est remplacé par 22 entrées à plat ;
      réintroduire des intertitres dans la liste si besoin.
- [ ] **Sections de fond qui iraient mieux dans un chapitre** (laissées en place) : rémunérations publiques
      « Le périmètre du secteur public » (figures, effectifs : un `_perimetre.qmd`) ; retraites « Ce que pèsent
      les deux caisses » (figures d'effectifs) ; industrie et énergie « Le périmètre », « La branche en
      chiffres » ; volumes d'une seule page (consommation, investissement, échanges) : toute leur matière.
- [ ] **Texte de chantier visible** : industrie et énergie, « La branche en chiffres » : « mais il n'est pas
      encore extrait » (extraire le tableau de l'édition 2015-2020, p. 50-51, ou reformuler). Investissement :
      deux « À rédiger : » passés en commentaire TODO (sections `sec-invest-etat-cadre`,
      `sec-invest-transferts-capital-cadre` : à rédiger).
- [ ] **Incohérences relevées** : cotisations sociales, « La carte des régimes » annonce huit régimes privés et
      en énumère neuf (travailleuses agricoles, 2024) ; santé, taux de 64 % de 2013 à rattachement ambigu
      (`_histoire.qmd`) ; entreprises publiques, 6,0 milliards de dinars de cessions 1987-2009 sans citation
      dans la présentation (sourcé au chapitre) ; rémunérations publiques, quatre périodes de la politique
      salariale sans citation ; fiscalité, « remarquablement stable » non attribué.
- [ ] **TODO cachés périmés** : informel (« l'ébauche ne contient que le plan ») ; synthèse (note de plan du
      24/11 retirée).
- [ ] **Chapitres minces** (le plan le dit) : synthèse (7 ébauches), cadre `_monnaie_credit`, `_regions` ;
      agriculture `_etudes` ; industrie et énergie `_institutions`, `_depense`, `_etudes` ; logement
      `_depense`, `_etudes` ; entreprises publiques `_energie`, `_habitat`, `_industrie`.
- [ ] **Limitrophes non repris** (6 au plus) : éducation — agence et fonds de la formation
      (`marche_travail/_politiques_emploi.qmd`), TVA de la restauration scolaire ; santé — Pharmacie centrale
      (`entreprises_publiques/_offices.qmd`) ; transport — la taxe de circulation n'a pas de chapitre en
      fiscalité (vignette).
- [ ] `backlog-precis-herite.md` cite des ancres retirées (`sec-cot-branches`, `sec-caisses-perimetre`,
      `sec-fl-perimetre`) : mentions historiques, aucun lien cassé.
