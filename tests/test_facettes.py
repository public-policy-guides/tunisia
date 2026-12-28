"""Registres de facettes (GUI-16, lot 4) : la facette `instrument` suit le CSV des instruments, les registres
passent le contrôle du socle, et les pages d'index engendrées sont à jour."""
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))

from ppg_core import facets, structure  # noqa: E402

import facettes_instruments  # noqa: E402


def test_instruments_suivent_le_csv():
    assert facettes_instruments.main(["--check"]) == 0


def test_registres_sans_erreur_et_exposes():
    rep = facets.check(RACINE)
    assert rep is not None and rep.ok, rep.errors
    assert rep.exposure["institution"]["exposed"] and rep.exposure["instrument"]["exposed"]


def test_pages_de_facette_a_jour():
    manifeste = structure.charger(RACINE / "structure-fr.yml")
    trouvees = facets.pages(RACINE, manifeste.site.facets, "fr")
    for nom in ("institution", "instrument"):
        page = RACINE / "site" / "fr" / f"index-{nom}.qmd"
        assert page.is_file(), page
        assert trouvees[nom][1] in page.read_text(encoding="utf-8"), f"{page} à régénérer (ppg-structure)"
