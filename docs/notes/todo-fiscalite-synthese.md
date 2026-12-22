# Synthèse du triage des TODO — volume fiscalité

Triage seulement : aucun `.qmd` n'a été modifié. Source : `docs/notes/todo-fiscalite.csv`,
produit par `scripts/extraire_todos_fiscalite.py` (`uv run python scripts/extraire_todos_fiscalite.py`).

235 commentaires `<!-- TODO ... -->` extraits sur `site/fr/fiscalite/_*.qmd` et `index.qmd`
(le compte initial de 237-238 incluait des occurrences du mot « TODO » hors commentaire, par
exemple un renvoi `Cf. ... TODO 12 de docs/notes/...`).

## Effectifs par catégorie

| Catégorie     | Effectif | Faisable sans recherche |
|---------------|---------:|-------------------------:|
| source        | 155      | 0 |
| donnees       | 55       | 31 |
| verification  | 19       | 0 |
| redaction     | 4        | 3 |
| modele        | 1        | 0 |
| obsolete      | 1        | 1 |
| **Total**     | **235**  | **35** |

Lecture : les trois quarts des TODO (source + verification + modele, soit 175/235) demandent une
recherche documentaire (JORT, notes communes, débats parlementaires) ou dépendent du paramétrage
openfisca-tunisia — ils ne sont pas traitables « sur-le-champ ». La catégorie « donnees » est
gonflée par un motif mécanique récurrent détaillé ci-dessous (23 occurrences quasi identiques
« remplacer par un tableau engendré »), qui ne requiert pas de recherche documentaire mais une
vérification que le paramètre existe déjà dans `scripts/openfisca_tables.py`.

Répartition par rôle déclaré dans le TODO : documentaliste 170, rédacteur 45, sans rôle 7,
économiste 4, figures 3, terminologue 1, modéliste 1, bibliographe 1, vérification 1,
« rédacteur, données » 1, « TODO clos » 1.

## Effectifs par chapitre

| Fichier | Total | source | donnees | verification | redaction | obsolete | modele |
|---|---:|---:|---:|---:|---:|---:|---:|
| `_timbre_enregistrement.qmd` | 46 | 18 | 23 | 5 | 0 | 0 | 0 |
| `_impot_revenu.qmd` | 43 | 31 | 6 | 3 | 1 | 1 | 1 |
| `_droits_douane.qmd` | 32 | 22 | 7 | 3 | 0 | 0 | 0 |
| `_patrimoine_immobilier.qmd` | 26 | 21 | 5 | 0 | 0 | 0 | 0 |
| `_regimes_incitation.qmd` | 20 | 12 | 7 | 1 | 0 | 0 | 0 |
| `_taxes_fonds_speciaux.qmd` | 17 | 13 | 2 | 0 | 2 | 0 | 0 |
| `_contributions_conjoncturelles.qmd` | 12 | 7 | 4 | 0 | 1 | 0 | 0 |
| `_droits_consommation.qmd` | 12 | 11 | 0 | 1 | 0 | 0 | 0 |
| `_tva.qmd` | 12 | 8 | 0 | 4 | 0 | 0 | 0 |
| `_depenses_fiscales.qmd` | 7 | 5 | 0 | 2 | 0 | 0 | 0 |
| `_impot_societes.qmd` | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| `_impot_fortune.qmd` | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| `_tva_tableaux.qmd` | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| `index.qmd` | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| `_glossaire.qmd` | 0 | — | — | — | — | — | — |

`_timbre_enregistrement.qmd` et `_impot_revenu.qmd` concentrent 38 % des TODO du volume (89/235).

## TODO obsolètes repérés (à retirer, après dernière relecture)

Un seul cas est un vrai « TODO clos » explicite :

- **`_impot_revenu.qmd:299`** — marqué `TODO clos (9 novembre 2026)` par son auteur : les
  acomptes provisionnels (article 51) et les retenues (article 52) ont été vérifiés au code
  consolidé de 2023 et écrits à `@sec-irpp-recouvrement`. **À retirer directement**, aucune
  recherche requise.

Deux cas repérés par l'heuristique (mots « RÉSOLU », « sans objet ») ont été relus et **ne sont
pas obsolètes** — ils restent correctement classés `source`/`redaction` avec une note expliquant
pourquoi :

- `_impot_revenu.qmd:518` — le mécanisme (notes communes DGI) est élucidé, mais le TODO signale
  lui-même un reste à faire (« RESTE : inventorier la collection complète des notes de barèmes »).
  Toujours ouvert.
- `_impot_revenu.qmd:1876` — vingt notions sur vingt et une sont déjà vérifiées (« sans objet » ne
  porte que sur l'ajout d'une annexe, devenu inutile), mais un arbitrage terminologique reste à
  rendre sur « revenu annuel global net » vs « revenu net global ».
- `_droits_consommation.qmd:194` — « sans objet » ne qualifie qu'une hypothèse interne discutée
  dans le TODO (rapport annexe/tableau), pas le TODO lui-même : toujours ouvert.

**Conclusion : un seul TODO à retirer sans autre vérification** (`_impot_revenu.qmd:299`). Les
autres candidats à l'obsolescence apparente se sont révélés être des TODO actifs à la relecture —
confirme qu'il ne faut pas se fier au seul vocabulaire (« résolu », « sans objet ») sans lire le
contexte complet du commentaire.

## Les 15 TODO les plus rentables (faisables sans recherche, priorité 1)

34 TODO au total sont classés faisables sans recherche et priorité 1 (30 « donnees » du motif
mécanique ci-dessous, 3 « redaction », 1 « obsolete »). Les 15 les plus rentables, par effort
croissant et effet de levier :

1. **`_impot_revenu.qmd:299`** (obsolete) — supprimer le commentaire, déjà traité dans le texte.
2. **`_timbre_enregistrement.qmd:23`** (donnees) — « remplacer par un tableau engendré ».
3. **`_timbre_enregistrement.qmd:82`** (donnees) — idem.
4. **`_timbre_enregistrement.qmd:93`** (donnees) — idem.
5. **`_timbre_enregistrement.qmd:121`** (donnees) — idem.
6. **`_timbre_enregistrement.qmd:161`** (donnees) — idem.
7. **`_timbre_enregistrement.qmd:186`** (donnees) — idem.
8. **`_timbre_enregistrement.qmd:208`** (donnees) — idem.
9. **`_timbre_enregistrement.qmd:327`** (donnees) — idem.
10. **`_timbre_enregistrement.qmd:358`** (donnees) — idem.
11. **`_timbre_enregistrement.qmd:380`** (donnees) — idem.
12. **`_regimes_incitation.qmd:311`** (donnees) — idem.
13. **`_regimes_incitation.qmd:353`** (donnees) — idem.
14. **`_regimes_incitation.qmd:469`** (donnees) — idem.
15. **`_contributions_conjoncturelles.qmd:23`** (redaction) — frise des épisodes, à aligner sur la
    frise commune du livre (§ 4 du plan) ; matière déjà réunie dans le chapitre.

**Lacune à signaler** : les items 2 à 14 partagent le texte exact « remplacer par un tableau
engendré » (23 occurrences au total dans le CSV, surtout `_timbre_enregistrement.qmd` : 20).
Aucune recherche JORT n'est nécessaire, mais je n'ai **pas vérifié** que le paramètre
openfisca-tunisia correspondant à chaque tableau existe déjà dans
`scripts/openfisca_tables.py` — c'est la condition réelle de faisabilité « sans recherche » (sinon
cela bascule en tâche « modele »). Un agent `developpeur-socle` ou `redacteur` devrait traiter ce
lot en une seule passe scriptée plutôt que TODO par TODO.

Les 19 autres TODO priorité 1/faisables (restants parmi les 34) sont du même motif mécanique dans
`_timbre_enregistrement.qmd` (401, 430, 479, 517, 543, 577, 597, 641, 670, 697), `_droits_douane.qmd`
(245, 261, 277, 324, 383), `_impot_revenu.qmd` (974, 1033) et `_taxes_fonds_speciaux.qmd` (341) —
voir le CSV, colonne `priorite = 1`, pour la liste complète.

## Reports et lacunes

- Pour les 23 occurrences « remplacer par un tableau engendré », la faisabilité réelle dépend
  d'une vérification non faite ici : le paramètre existe-t-il déjà dans
  `scripts/openfisca_tables.py` / le paramétrage openfisca-tunisia ? À faire avant de les traiter.
- Le classement reste heuristique (mots-clés + rôle déclaré) pour les 235 lignes ; seuls les cas
  signalés comme ambigus par l'heuristique (obsolescence apparente, 3 cas) ont été relus
  intégralement. Les autres catégorisations (notamment la frontière source/verification/donnees)
  n'ont pas fait l'objet d'une relecture individuelle de chaque TODO — un échantillonnage a
  confirmé la cohérence générale mais pas une vérification exhaustive.
- `_glossaire.qmd` ne contient aucun TODO.
- Le script est réutilisable (`uv run python scripts/extraire_todos_fiscalite.py`) si le volume
  évolue ; il ne modifie aucun `.qmd`.
