"""Le fonds de restructuration du capital des entreprises publiques, gestions 2004-2011 : figure
riche (part de la dépense de l'État).

Les montants sont lus (relevé `releves/ep-restr-fonds.csv`, valeur par valeur dans les rapports de
la Cour des comptes sur le projet de loi de règlement, page par page ; manifeste à côté). Vue :
recettes de l'année et dépenses ordonnancées du fonds, rapportées à la dépense réalisée de l'État
hors service de la dette de la même année (série `budget-vote-realise`, lignes `realise`, colonne
`total_hors_dette_MDT`, même dénominateur que le Fonds national de l'emploi). Prévisions et
excédents restent dans les données, non tracés. Pas de vue en monnaie constante : ce sont les
comptes d'un fonds, un agrégat, non des montants reçus par un ménage.

    fonds.figure(caption=…, note_lecture=…)
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "scripts"))
import figtools  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

ICI = Path(__file__).resolve().parent
RELEVE = ICI.parent / "releves" / "ep-restr-fonds.csv"
SERIE_DEPENSES = "budget-vote-realise"
SLUG = "fig_ep_restr_fonds"
BLEU, ORANGE = "#08519c", "#e6550d"
LIBELLES = {
    "recettes": "Recettes de l'année, hors excédent reporté",
    "depenses_ordonnancees": "Dépenses ordonnancées",
    "previsions_finales": "Prévisions finales (non tracées)",
    "excedent_fin_gestion": "Excédent en fin de gestion (non tracé)",
}
TRACEES = {"recettes": (ORANGE, -0.19), "depenses_ordonnancees": (BLEU, 0.19)}


def _nb(v: float, dec: int) -> str:
    """Arrondi commercial (60,5 → 61), et non l'arrondi au pair."""
    from decimal import ROUND_HALF_UP, Decimal
    q = Decimal(str(v)).quantize(Decimal(1).scaleb(-dec), rounding=ROUND_HALF_UP)
    return f"{q:,.{dec}f}".replace(",", "\u202f").replace(".", ",")


def donnees() -> pd.DataFrame:
    d = pd.read_csv(RELEVE, dtype={"page": str, "remarque": str}).fillna({"page": "", "remarque": ""})
    dep = figtools.series(SERIE_DEPENSES)
    dep = dep[dep["etat"].astype(str) == "realise"].set_index("annee")["total_hors_dette_MDT"]
    d["depense_etat_hors_dette_md"] = d["annee"].map(dep)
    d["part_depense_etat_pct"] = (100 * d["valeur_md"] / d["depense_etat_hors_dette_md"]).round(3)
    d["libelle"] = d["mesure"].map(LIBELLES)
    return d


def _vue(d: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(8.5, 4.4))
    for m, (couleur, dx) in TRACEES.items():
        for r in d[d["mesure"] == m].itertuples():
            v = r.part_depense_etat_pct
            (b,) = ax.bar(r.annee + dx, v, width=0.38, color=couleur, edgecolor=couleur, lw=1)
            ax.annotate(_nb(v, 2), (r.annee + dx, v), xytext=(0, 2), textcoords="offset points",
                        ha="center", fontsize=7)
            figtools.infobulle(b, f"{r.annee} : {_nb(v, 2)} % de la dépense de l'État "
                                  f"({_nb(r.valeur_md, 1)} MD) — {LIBELLES[m]}")
    annees = sorted(set(d["annee"]))
    ax.set_xticks(list(range(min(annees), max(annees) + 1)))
    ax.tick_params(axis="x", labelsize=8)
    ax.set_ylabel(figtools.fig_text("% de la dépense de l'État hors dette (réalisée)"))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.10g}".replace(",", "\u202f").replace(".", ",")))
    ax.grid(axis="y", color="#d7dce2", lw=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.margins(y=0.12)
    ax.legend(handles=[Patch(facecolor=c, edgecolor=c, label=figtools.fig_text(LIBELLES[m]))
                       for m, (c, _dx) in TRACEES.items()],
              fontsize=7.5, frameon=False, loc="upper right")
    fig.tight_layout()
    return fig


def vues():
    return [("Part de la dépense de l'État", _vue(donnees()))]


def figure(caption: str, note_lecture: str | None = None) -> None:
    d = donnees()
    cles = list(dict.fromkeys(d["cle"]))
    figtools.figure_tabs(
        vues(), d[["annee", "libelle", "valeur_md", "part_depense_etat_pct",
                   "depense_etat_hors_dette_md", "cle", "page", "remarque"]],
        SERIE_DEPENSES, slug=SLUG,
        caption=caption, note_lecture=note_lecture,
        sources_md=("Cour des comptes, rapports sur le projet de loi de règlement du budget de "
                    f"l'État [{' ; '.join('@' + c for c in cles)}] ; dépense de l'État : "
                    "lois de règlement (série du budget voté et réalisé)."),
        colonnes_table={"annee": "Gestion", "libelle": "Grandeur", "valeur_md": "MD courants",
                        "part_depense_etat_pct": "% de la dépense de l'État hors dette",
                        "depense_etat_hors_dette_md": "Dépense de l'État hors dette, réalisée (MD)",
                        "cle": "Source", "page": "Page", "remarque": "Remarque"})
