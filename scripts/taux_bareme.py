"""Shim : taux marginal et taux moyen d'un barème à tranches, et leur figure commune.

Tout le composant est au socle (`socle.bareme_figures`, calcul de `socle.bareme`), repris d'ici
le 14/12/2026 : `bareme_a_la_date`, `grille`, `table_taux`, `fig_taux_moyens_marginaux`,
`taux_marginal`, `montant_du`, `taux_moyen`, `taux_unique`. Langue, police arabe et infobulles
sont celles de `socle.figtools_riche`, réglées par `figtools.py`. Ce fichier ne garde que
l'irréductible au pays : l'unité monétaire des en-têtes (le dinar).

Conventions (rappel ; détail dans le socle) : un barème est une liste `[(seuil, taux), …]` triée ;
le montant dû est calculé barème appliqué par tranche ; le taux moyen d'une assiette nulle n'est
pas défini (`None`, jamais 0). Les séries de tranches sont au format de
`openfisca_tables.lignes_tranches`, lues par `figtools.series()` (snapshot versionné).
"""
from __future__ import annotations

import figtools  # noqa: F401 — règle la langue et la police du socle avant tout tracé
from ppg_core.bareme_figures import *  # noqa: F403 — ré-export pour `taux_bareme.<nom>`
from ppg_core.bareme_figures import set_unite

set_unite({"fr": "D", "ar": "د", "en": "D"})
