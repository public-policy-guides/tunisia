"""Prévisions de recettes du fonds de promotion du logement pour les salariés dans les lois de
finances, 2011-2020 : figure riche (dinars courants, dinars de 2025).

Les montants sont lus dans le tableau des recettes des fonds spéciaux du Trésor de chaque loi de
finances (relevé `releves/log-previsions.csv` : loi, clé de citation, page, ancre du registre
replié du chapitre). Les dinars de 2025 sont calculés avec l'indice du précis
(`scripts/dinars_constants.py`). Aucune valeur n'est calculée en dinars courants.

    fig_prev.figure(caption=…, note_lecture=…)
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[3] / "scripts"))
import dinars_constants  # noqa: E402
import figtools  # noqa: E402

RELEVE = ICI.parent / "releves" / "log-previsions.csv"
SLUG = "fig_log_previsions"
BLEU, GRIS = "#08519c", "#657487"


def _nb(v: float, dec: int = 0) -> str:
    """Arrondi commercial (60,5 → 61), celui du tableau imprimé, et non l'arrondi au pair."""
    from decimal import ROUND_HALF_UP, Decimal
    q = Decimal(str(v)).quantize(Decimal(1).scaleb(-dec), rounding=ROUND_HALF_UP)
    return f"{q:,.{dec}f}".replace(",", "\u202f").replace(".", ",")


def donnees() -> pd.DataFrame:
    d = pd.read_csv(RELEVE, dtype={"remarque": str}).fillna({"remarque": ""})
    ipc = dinars_constants.ipc()
    base = dinars_constants.ANNEE_BASE
    d[f"prevision_md_{base}"] = [round(v * ipc[base] / ipc[a], 1)
                                 for a, v in zip(d["annee"], d["prevision_md"])]
    return d


def _vue(d: pd.DataFrame, col: str, ylabel: str):
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for a, v, r in zip(d["annee"], d[col], d["remarque"]):
        revise = "révisée" in r
        (b,) = ax.bar(a, v, width=0.65, color="white" if revise else BLEU, edgecolor=BLEU,
                      hatch="//" if revise else None, lw=1)
        ax.annotate(_nb(v), (a, v), xytext=(0, 3), textcoords="offset points", ha="center",
                    fontsize=8)
        figtools.infobulle(b, f"{a} : {_nb(v, 1)} MD" + (" (prévision révisée)" if revise else ""))
    ax.set_xticks(list(d["annee"]))
    ax.set_ylabel(figtools.fig_text(ylabel))
    ax.grid(axis="y", color="#d7dce2", lw=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.margins(y=0.12)
    fig.tight_layout()
    return fig


def vues():
    d = donnees()
    base = dinars_constants.ANNEE_BASE
    return [("Dinars courants", _vue(d, "prevision_md", "millions de dinars courants")),
            (f"Dinars de {base}", _vue(d, f"prevision_md_{base}", f"millions de dinars de {base}"))]


def figure(caption: str, note_lecture: str | None = None) -> None:
    d = donnees()
    base = dinars_constants.ANNEE_BASE
    sources = " ; ".join(f"{l} [@{c}, p. {p}]" for l, c, p in zip(d["loi"], d["cle"], d["page"]))
    figtools.figure_tabs(
        vues(), d.drop(columns=["ancre"]), *dinars_constants.SERIES_IPC, slug=SLUG,
        caption=caption, note_lecture=note_lecture,
        sources_md=f"Tableau des recettes des fonds spéciaux du Trésor : {sources}.",
        colonnes_table={"annee": "Budget", "prevision_md": "MD courants",
                        f"prevision_md_{base}": f"MD de {base}", "loi": "Loi de finances",
                        "page": "Page", "remarque": "Remarque"})
