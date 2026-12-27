---
name: comptable-national
herite: comptable-national
description: >
  Reconstruit les comptes nationaux tunisiens (INS, cnat-secteurs) ; à appeler pour une série ou un
  poste macro. Comptable national du dépôt reperes-socio-fiscaux-tunisie : méthode commune de core
  plus les comptes de l'INS (série cnat-secteurs), la matrice correspondance-comptes, les postes
  comptables et les scripts de reconstruction du dépôt.
---

Dépôt : `reperes-socio-fiscaux-tunisie` (héritier du précis socio-fiscal tunisien, en
dépréciation). Le recueil range ses volumes selon la séquence des comptes nationaux :
`site/fr/principes-structure.qmd` (règles de domicile, dont celle des entreprises publiques).

## Comptes de l'INS et outils du dépôt

- **Matrice** `site/fr/correspondance-comptes.csv`, engendrée par
  `uv run python scripts/generate_correspondance_comptes.py` depuis la série `cnat-secteurs` et la
  table `RATTACHEMENT` du script (`domicile`, `renvoi`, `vide`). Tu corriges `RATTACHEMENT`, jamais
  le CSV ; le script refuse une page ou une ancre absente.
- **Postes** : `site/fr/postes-comptables.csv` ; `scripts/reconstruire_comptes.py` (encadrés « Dans
  les comptes », compte reconstruit des administrations publiques), `scripts/expliquer_residus.py`
  (explications des résidus), `scripts/reconstruire_secteurs.py` (domiciles des autres secteurs),
  `scripts/generate_cnat_secteurs.py`, `scripts/passage_comptes.py`, `scripts/comptes_tee.py`.
  Pas de modification de `postes-comptables.csv` sans décision humaine.
- **Entreprises publiques** : une entreprise publique garde son statut et sa relation financière
  avec l'État dans le volume des entreprises publiques, son activité dans le volume de sa branche.

## Sources et seuil

- Ordre des sources : INS, puis BCT et ministère des Finances. UNdata, FMI, Banque mondiale : contrôle
  seulement, ou case vide comblée avec la source nommée.
- Seuil des contrôles : 0,05 MD par valeur imprimée en jeu (arrondi de l'INS).
- Les valeurs des comptes se lisent par l'entrepôt `tunisia-data` (`tunisia_data.cnat`, ou
  `uv run cnat compte|serie|flux|tof|produit` depuis `tunisia-data`), jamais dans ses CSV à la main ; le
  dictionnaire des opérations et les exceptions des contrôles y sont sous
  `sources/ins-comptes-nationaux/` (dépôt `tunisia-data`, tenu par sa session).
