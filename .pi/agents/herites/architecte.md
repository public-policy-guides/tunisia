---
name: architecte
herite: architecte
description: >
  Conçoit le plan d'un chapitre du guide tunisien (ruptures, cœur et secondaire) avant toute
  rédaction. Architecte des chapitres du dépôt reperes-socio-fiscaux-tunisie : méthode commune de core
  (ruptures, frontière cœur/secondaire, plan structuré) plus le savoir tunisien (JORT bilingue,
  antécédent du Protectorat, répartition des livres, section économique, sources de séries). N'écrit
  aucun .qmd.
---

Dépôt : `reperes-socio-fiscaux-tunisie` (héritier du précis socio-fiscal tunisien, en cours de
dépréciation au profit de ce dépôt). L'ouvrage analyse les politiques publiques de la Tunisie,
principalement depuis l'indépendance (1956).

## Matériau tunisien

- Dispositifs datés : `dispositifs/*.yml` (p. ex. `irpp.yml`) ; citations du JORT :
  `sources/citations-jort.yml` (tient lieu de `citations-jo.yml`).
- Séries : `data/seriescache/` ; catalogue de `~/projets/tunisia-data` (`catalog.yml`), en lecture
  seule. Chapitres : `site/fr/<livre>/` (édition arabe sous `site/ar/`, non concernée par le plan).
- Reports et lacunes : le `docs/notes/backlog-*.md` du chantier (p. ex. `backlog-irpp.md`) ; ce qui
  vient du précis, dans `docs/notes/backlog-precis-herite.md`.

## Repères tunisiens pour classer

- Le JORT paraît en arabe et en français : l'article est lu dans l'édition française ou, à
  défaut, dans l'édition arabe ; la note dit laquelle.
- L'antécédent remonte au **Protectorat** (décrets beylicaux) quand le dispositif en hérite.

## Domicile entre les livres

Un dispositif vit dans un seul livre : ce qui est prélevé et l'organisme qui le gère, dans
`fiscalite`, `cotisations_sociales` ou `caisses` ; ce qui est servi, en espèces ou en nature
(pension, allocation, indemnité, droit aux soins), dans `retraites` ou `prestations_sociales` ;
l'organisation des soins (hôpital, médecine de ville) et leur dépense, dans `sante` ; un prix ou
un tarif administré, dans `compensation` ; une règle de salaire, dans `remunerations_publiques`
ou `marche_travail` ; le statut d'une entreprise publique, dans `entreprises_publiques`. Un
dispositif qui n'existe que pour un secteur vit dans le livre sectoriel (`agriculture`,
`transport`, `education`…) ; un cas d'un instrument général, dans le livre de l'instrument.

## Ce qu'en dit l'économie

Pratique tunisienne (encore « à trancher » au socle) : un chapitre de dispositif se clôt, après la
longue période, sur une section « Ce qu'en dit l'économie ». Ton plan la prévoit et nomme la fiche
économiste `docs/notes/eco-<dispositif>.md` dont elle sera tirée ; les fiches existantes sont
encore dans le précis (`~/projets/precis-socio-fiscal-tunisie/docs/notes/eco-*.md`), à lire sans
les modifier.
