# Backlog — fiche « données » de la Tunisie (roadmap, Q134 a)

La fiche vit dans `roadmap/docs/notes/donnees/tunisia/paysage-donnees-tn.yml` (jamais dans ce dépôt public) ;
écriture par une PR roadmap depuis un worktree.

## À faire
- [ ] Passage au schéma `fiche-donnees/1.1` (core#307, SOC-26 ; demande de roadmap du 27/12, sans urgence). Constat du
  27/12 : la fiche v1 ne range rien sous `propre` ; le seul ajout v1.1 utile repéré est `loi_statistique.etat_vigueur`
  pour la loi n° 99-32, à n'écrire qu'après avoir vérifié qu'aucun texte ne l'abroge ni ne la remplace (catalogue JORT,
  1999-2026), puis en-tête `schema: fiche-donnees/1.1` et `ppg-data-landscape check --strict` à 0/0. Autres champs
  v1.1 à examiner : `editions[].etat` (vagues repérées sans version relevée : ERF-OAMDI 1995, 2000, 2005, 2015),
  `series_liees`.
