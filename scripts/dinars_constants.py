"""Les dinars constants du précis : un indice des prix et une année de base, partagés.

Un seul indice et une seule année de base pour toutes les figures en dinars constants des
volumes qui l'emploient — « Le marché du travail » (salaire minimum, salaires déclarés,
grilles des conventions collectives), « Prestations sociales » (prestations familiales) :

  - `ipc-longue-periode` : l'indice des prix à la consommation, base 100 en 1970, 1962-2023 ;
  - `bct-ipc-base2015` : l'indice en base 2015 que relaie la Banque centrale, dont la
    variation prolonge le premier au-delà de sa dernière année.

Dinars constants : montant × IPC(ANNEE_BASE) / IPC(année). Pour un montant fixé par un texte,
le montant de l'année est la moyenne des montants en vigueur au premier jour de chacun des
douze mois (`figtools.moyenne_annuelle_escalier`). Le module ne lit que `figtools.series()` ;
le calcul (raccord des deux indices, conversion) est celui du socle (`socle.monnaie_constante`).

Un module de figures l'importe par `import dinars_constants` — `scripts/` est sur le chemin
de tout chapitre. Celui du marché du travail le réexporte sous son ancien nom
(`precis/fr/marche_travail/figures/deflateur.py`).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import figtools  # noqa: E402
from ppg_core import monnaie_constante  # noqa: E402

SERIE_IPC = "ipc-longue-periode"
SERIE_IPC_RECENT = "bct-ipc-base2015"
# Les séries à citer dans l'onglet « Sources » d'une figure en dinars constants.
SERIES_IPC = (SERIE_IPC, SERIE_IPC_RECENT)
# Année des dinars constants : la dernière dont l'indice des prix est publié, jamais une année
# à venir.
ANNEE_BASE = 2025


def ipc() -> dict[int, float]:
    """Indice des prix, base 1970 ; prolongé au-delà de sa dernière année par la variation de
    l'indice en base 2015 que relaie la Banque centrale (`socle.monnaie_constante`)."""
    indice = {int(r.annee): float(r.indice_base1970)
              for r in figtools.series(SERIE_IPC).itertuples()}
    recent = {int(r.annee): float(r.valeur)
              for r in figtools.series(SERIE_IPC_RECENT).itertuples()}
    return monnaie_constante.prolonger_indice(indice, recent)


def en_dinars_constants(montant: float, annee: int, indice: dict[int, float] | None = None,
                        base: int = ANNEE_BASE) -> float:
    """Un montant de l'année `annee` en dinars de l'année de base."""
    return monnaie_constante.en_monnaie_constante(montant, annee, indice or ipc(), base)
