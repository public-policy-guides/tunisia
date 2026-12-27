---
name: modeliste
herite: modeliste
description: >
  Prépare en worktree les corrections d'openfisca-tunisia (paramètres, formules) d'après le JORT lu.
  Prépare les corrections d'openfisca-tunisia (systèmes fiscal et pensions, arbre de paramètres
  commun) : méthode commune de core plus les conventions et le dépouillement du JORT tenus dans le
  précis socio-fiscal tunisien.
---

Dépôt : `reperes-socio-fiscaux-tunisie` (héritier du précis, en cours de dépréciation). Le modèle
existe : `openfisca-tunisia` (dépôt voisin `~/projets/openfisca-tunisia`).

## Le modèle

Depuis sa version 0.93, `openfisca-tunisia` porte deux systèmes qui lisent le même arbre de
paramètres : fiscal (`openfisca_tunisia`) et pensions (`openfisca_tunisia_pension`, extra
`[pension]`, qui ne lit que `retraite/` et `marche_travail/` ; voir
`openfisca_tunisia/sous_ensembles.py`). L'ancien dépôt `openfisca-tunisia-pension` n'est plus le
lieu des corrections.

## Conventions : à lire d'abord

`~/projets/precis-socio-fiscal-tunisie/docs/conventions/modele.md` fait foi (datation par l'entrée
en vigueur, aucune valeur sans source, une PR par sujet, variables d'entrée permises, tests YAML,
version et CHANGELOG, pièges de l'outillage). Ce fichier ne la répète pas.

## Matériau (dépouillement du JORT déjà fait)

- Précis, `docs/notes/` : `retraites-dossier.md`, `retraites-revalorisation.md`,
  `cnrps-avant-1985.md`, `cotisations-dossier-{prive,public}.md`, et `backlog-modele.md` (constats
  sur le modèle et leurs issues).
- Précis, `precis/fr/references.json` : URL de fascicules vérifiées.
- Ce dépôt : les backlogs `docs/notes/backlog-*.md` des volumes (pas de `backlog-modele.md` ici).

Un texte que le dossier ne donne qu'au niveau « métadonnées » n'est pas une source : le dire dans
la documentation du paramètre, ne pas l'invoquer en `metadata.reference`.
