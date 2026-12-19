"""Prévisions de recettes du fonds de promotion du logement pour les salariés dans les lois de
finances, 2011-2020 : figure riche (part des recettes de l'État) — édition arabe.

Les montants sont lus dans le tableau des recettes des fonds spéciaux du Trésor de chaque loi de
finances (relevé de l'édition française `site/fr/prestations_sociales/releves/log-previsions.csv` :
loi, clé de citation, page, ancre du registre replié du chapitre ; libellés traduits ici). Chaque
prévision est rapportée aux recettes totales réalisées de l'État de la même année (série
`budget-recettes-totales`) : un agrégat budgétaire se lit en part, jamais en monnaie constante
(règle du 19/12). Aucune valeur n'est calculée en dinars courants.

    fig_prev.figure(caption=…, note_lecture=…)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[3] / "scripts"))
import figtools  # noqa: E402

RELEVE = ICI.parents[2] / "fr" / "prestations_sociales" / "releves" / "log-previsions.csv"
SLUG = "fig_log_previsions"
SERIE_RECETTES = "budget-recettes-totales"
BLEU, GRIS = "#08519c", "#657487"

REMARQUES = {"prévision révisée": "تقدير مُراجع", "édition arabe": "النسخة العربية"}


def _loi_ar(loi: str) -> str:
    """« loi n° 2010-58, loi de finances [complémentaire] pour 2011 » → libellé arabe."""
    m = re.match(r"loi n° (\d{4})-(\d+), loi de finances( complémentaire)? pour (\d{4})", loi)
    if not m:
        return loi
    an, num, compl, budget = m.groups()
    nature = "قانون المالية التكميلي" if compl else "قانون المالية"
    return f"القانون عدد {num} لسنة {an}، {nature} لسنة {budget}"


def _nb(v: float, dec: int = 0) -> str:
    """Arrondi commercial (60,5 → 61), celui du tableau imprimé, et non l'arrondi au pair."""
    from decimal import ROUND_HALF_UP, Decimal
    q = Decimal(str(v)).quantize(Decimal(1).scaleb(-dec), rounding=ROUND_HALF_UP)
    return f"{q:,.{dec}f}".replace(",", "\u202f").replace(".", ",")


def donnees() -> pd.DataFrame:
    d = pd.read_csv(RELEVE, dtype={"remarque": str}).fillna({"remarque": ""})
    d["revise"] = d["remarque"].str.contains("révisée")
    d["loi"] = d["loi"].map(_loi_ar)
    d["remarque"] = d["remarque"].map(lambda r: REMARQUES.get(r, r))
    rec = figtools.series(SERIE_RECETTES).set_index("annee")["recettes_totales_MDT"]
    d["recettes_etat_md"] = d["annee"].map(rec)
    d["part_recettes_etat_pct"] = (100 * d["prevision_md"] / d["recettes_etat_md"]).round(3)
    return d


def _vue(d: pd.DataFrame, col: str, ylabel: str):
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for a, v, revise in zip(d["annee"], d[col], d["revise"]):
        (b,) = ax.bar(a, v, width=0.65, color="white" if revise else BLEU, edgecolor=BLEU,
                      hatch="//" if revise else None, lw=1)
        ax.annotate(_nb(v, 2), (a, v), xytext=(0, 3), textcoords="offset points", ha="center",
                    fontsize=8)
        figtools.infobulle(b, f"{a}: {_nb(v, 3)} % من إيرادات الدولة"
                           + (" (تقدير مُراجع)" if revise else ""))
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
    return [("نسبة من إيرادات الدولة", _vue(d, "part_recettes_etat_pct",
                                           "% من إيرادات الدولة الجملية المنجزة"))]


def figure(caption: str, note_lecture: str | None = None) -> None:
    d = donnees()
    sources = "؛ ".join(f"{l} [@{c}, p. {p}]" for l, c, p in zip(d["loi"], d["cle"], d["page"]))
    figtools.figure_tabs(
        vues(), d.drop(columns=["ancre", "revise"]), SERIE_RECETTES, slug=SLUG,
        caption=caption, note_lecture=note_lecture,
        sources_md=f"جدول إيرادات الحسابات الخاصة للخزينة: {sources}.",
        colonnes_table={"annee": "الميزانية", "prevision_md": "مليون دينار جارٍ",
                        "part_recettes_etat_pct": "% من إيرادات الدولة",
                        "recettes_etat_md": "إيرادات الدولة الجملية المنجزة (مليون دينار)",
                        "loi": "قانون المالية",
                        "page": "الصفحة", "remarque": "ملاحظة"})
