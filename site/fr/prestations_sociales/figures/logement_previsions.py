"""Prévisions de recettes du fonds de promotion du logement pour les salariés dans les lois de
finances, 2011-2020 : figure riche (part des recettes de l'État).

Les montants sont lus dans le tableau des recettes des fonds spéciaux du Trésor de chaque loi de
finances (relevé `releves/log-previsions.csv` : loi, clé de citation, page, ancre du registre
replié du chapitre). Chaque prévision est rapportée aux recettes totales réalisées de l'État de
la même année (série `budget-recettes-totales`) : un agrégat budgétaire se lit en part, jamais en
monnaie constante (règle du 19/12). Aucune valeur n'est calculée en dinars courants.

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
import figtools  # noqa: E402

RELEVE = ICI.parent / "releves" / "log-previsions.csv"
SLUG = "fig_log_previsions"
SERIE_RECETTES = "budget-recettes-totales"
BLEU, GRIS = "#08519c", "#657487"


def _nb(v: float, dec: int = 0) -> str:
    """Arrondi commercial (60,5 → 61), celui du tableau imprimé, et non l'arrondi au pair."""
    from decimal import ROUND_HALF_UP, Decimal
    q = Decimal(str(v)).quantize(Decimal(1).scaleb(-dec), rounding=ROUND_HALF_UP)
    return f"{q:,.{dec}f}".replace(",", "\u202f").replace(".", ",")


def donnees() -> pd.DataFrame:
    d = pd.read_csv(RELEVE, dtype={"remarque": str}).fillna({"remarque": ""})
    rec = figtools.series(SERIE_RECETTES).set_index("annee")["recettes_totales_MDT"]
    d["recettes_etat_md"] = d["annee"].map(rec)
    d["part_recettes_etat_pct"] = (100 * d["prevision_md"] / d["recettes_etat_md"]).round(3)
    return d


def _vue(d: pd.DataFrame, col: str, ylabel: str):
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for a, v, r in zip(d["annee"], d[col], d["remarque"]):
        revise = "révisée" in r
        (b,) = ax.bar(a, v, width=0.65, color="white" if revise else BLEU, edgecolor=BLEU,
                      hatch="//" if revise else None, lw=1)
        ax.annotate(_nb(v, 2), (a, v), xytext=(0, 3), textcoords="offset points", ha="center",
                    fontsize=8)
        figtools.infobulle(b, f"{a} : {_nb(v, 3)} % des recettes de l'État"
                           + (" (prévision révisée)" if revise else ""))
    ax.set_xticks(list(d["annee"]))
    ax.set_ylabel(figtools.fig_text(ylabel))
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",")))
    ax.grid(axis="y", color="#d7dce2", lw=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.margins(y=0.12)
    fig.tight_layout()
    return fig


def vues():
    d = donnees()
    return [("Part des recettes de l'État", _vue(d, "part_recettes_etat_pct",
                                                  "% des recettes totales réalisées de l'État"))]


def figure(caption: str, note_lecture: str | None = None) -> None:
    d = donnees()
    sources = " ; ".join(f"{l} [@{c}, p. {p}]" for l, c, p in zip(d["loi"], d["cle"], d["page"]))
    figtools.figure_tabs(
        vues(), d.drop(columns=["ancre"]), SERIE_RECETTES, slug=SLUG,
        caption=caption, note_lecture=note_lecture,
        sources_md=f"Tableau des recettes des fonds spéciaux du Trésor : {sources}.",
        colonnes_table={"annee": "Budget", "prevision_md": "MD courants",
                        "part_recettes_etat_pct": "% des recettes de l'État",
                        "recettes_etat_md": "Recettes totales réalisées de l'État (MD)",
                        "loi": "Loi de finances",
                        "page": "Page", "remarque": "Remarque"})
