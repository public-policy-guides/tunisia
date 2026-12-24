"""Le dispositif IRPP se charge et se valide par le socle.

Repris de l'ancien `test_identite_precis.py`, retiré le 2026-12-10 : la recopie verbatim depuis le
précis (références CSL, instantanés de tables) a servi de preuve de migration ; le précis est archivé
et les repères, désormais seule référence, peuvent en diverger (docs/notes/deprecation-precis.md).
"""

from __future__ import annotations

from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]


def test_dispositif_irpp_valide():
    """Le dispositif IRPP se charge et se valide par le socle."""
    from ppg_core import dispositif

    disp = dispositif.charger(RACINE / "dispositifs" / "irpp.yml")
    assert disp.id == "irpp"
    assert any(e.rupture for e in disp.etapes), "aucune rupture datée"
    assert dispositif.base_legislative_md(disp).strip()
