"""Fabrique de situation du serveur MCP du socle (`ppg-mcp`) pour le modèle tunisien.

Déclarée dans `socle.toml` : `[modele] situation = "scripts.mcp_situation:foyer"`. Le socle l'appelle
`foyer(systeme, periode, **arguments)` pour `openfisca_build_situation`, `openfisca_simulate_household`
et `openfisca_compare_dates` (arguments : `parent1`, `parent2`, `enfants`, `foyer_fiscal`, `menage`).
"""

from __future__ import annotations

from typing import Any


def foyer(
    systeme: Any,
    periode: str,
    parent1: dict | None = None,
    parent2: dict | None = None,
    enfants: list[dict] | None = None,
    foyer_fiscal: dict | None = None,
    menage: dict | None = None,
) -> dict:
    """Un foyer fiscal et un ménage : `parent1` (personne de référence, déclarant), `parent2`
    (conjoint, déclarant) et `enfants` (à charge). Chaque dict donne {variable: valeur} ; un scalaire
    est daté de `periode`, un dict {période: valeur} est gardé tel quel."""
    from ppg_core.mcp_openfisca import saisies

    personnes = [("parent1", parent1 or {}), ("parent2", parent2)] + [
        (f"enfant{i + 1}", e or {}) for i, e in enumerate(enfants or [])
    ]
    individus = {
        pid: saisies(systeme, "individu", vals, periode) for pid, vals in personnes if vals is not None
    }
    declarants = [p for p in ("parent1", "parent2") if p in individus]
    a_charge = [p for p in individus if p.startswith("enfant")]

    foyer_ = saisies(systeme, "foyer_fiscal", foyer_fiscal, periode)
    foyer_["declarants"] = declarants
    if a_charge:
        foyer_["personnes_a_charge"] = a_charge

    menage_ = saisies(systeme, "menage", menage, periode)
    menage_["personne_de_reference"] = ["parent1"]
    if "parent2" in individus:
        menage_["conjoint"] = ["parent2"]
    if a_charge:
        menage_["enfants"] = a_charge

    return {
        "individus": individus,
        "foyers_fiscaux": {"ff0": foyer_},
        "menages": {"m0": menage_},
    }
