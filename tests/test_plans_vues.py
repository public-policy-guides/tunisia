"""Pages de plan (engendrées par ppg-structure depuis `plans:` du manifeste) et vue par opération
(scripts/vues.py) : à jour du manifeste et des registres."""
import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parent.parent
SCRIPTS = RACINE / "scripts"
sys.path.insert(0, str(SCRIPTS))

from ppg_core import structure  # noqa: E402

import vues  # noqa: E402


@pytest.mark.parametrize("langue", ["fr", "ar"])
def test_plans_a_jour(langue):
    """Chaque page de plan est celle qu'engendre le socle (sinon : relancer ppg-structure)."""
    m = structure.charger(RACINE / f"structure-{langue}.yml")
    ids = [p.id for p in m.plans]
    assert ids == ["plan-comptes", "plan-thematique"]
    for plan in m.plans:
        page = RACINE / "site" / langue / f"{plan.id}.qmd"
        assert page.read_text(encoding="utf-8") == structure.plan_qmd(m, plan), page.name


def test_vue_comptes_a_jour():
    cibles = [vues.FR / "vue-comptes.qmd"] + [vues.fragment_selecteur(p) for p in vues.PAGES_ECRITES]
    assert vues.verifier(cibles, vues.main) == 0


def test_vues_ecrites_incluent_le_selecteur():
    """Q270 b : chaque vue écrite à la main inclut son fragment de sélecteur et figure dans site.vues."""
    ids = [v.id for v in structure.vues(structure.charger(RACINE / "structure-fr.yml"))]
    for page in vues.PAGES_ECRITES:
        assert page in ids
        texte = (vues.FR / f"{page}.qmd").read_text(encoding="utf-8")
        assert f"{{{{< include _selecteur-{page}.md >}}}}" in texte


def test_plans_arabes_liens_vers_le_francais():
    """Un volume sans édition arabe garde son lien vers le français (bloc de l'accueil arabe)."""
    texte = (RACINE / "site" / "ar" / "plan-comptes.qmd").read_text(encoding="utf-8")
    assert "](../fr/cadre/)" in texte and "](./fiscalite/)" in texte
    assert "](../fr/vue-comptes.html)" in texte


def test_vue_comptes_sans_identifiant_pour_le_lecteur():
    texte = (vues.FR / "vue-comptes.qmd").read_text(encoding="utf-8")
    assert "scripts/" not in texte
    assert "](" in texte and "[sec-" not in texte          # liens titrés, pas d'ancre nue
    for code in ("apu_centrale", "menages →", "→ snf"):
        assert code not in texte
