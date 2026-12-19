"""Le Fonds national de l'emploi et le fonds de la formation au budget de l'État, 2011-2025 :
figure riche (part de la dépense de l'État). Édition arabe : copie de
`site/fr/marche_travail/figures/fne_budget.py`, chaînes visibles en arabe, relevé copié dans
`site/ar/marche_travail/releves/`.

Les montants sont lus (relevé `releves/fne-lf.csv`, transcrit du tableau `tbl-mt-pe-fne-lf`) :
prévisions du tableau des comptes spéciaux du Trésor des lois de finances (2011-2020), dotations
des rapports du ministère des Finances sur le budget de l'État (2022, 2024, 2025), excédents
transférés au budget par les lois de règlement (2016-2018, dans les données, non tracés : ce sont
des soldes, non des dépenses). Première vue : chaque montant rapporté à la dépense réalisée de l'État hors service de la dette
de la même année (série `budget-vote-realise`, lignes `realise`, colonne `total_hors_dette_MDT`,
même dénominateur que les fonds de l'environnement) : numérateur voté, dénominateur réalisé, la
part situe le poids du fonds, ce n'est pas un ratio d'exécution. Pas de vue en monnaie
constante : ce sont des crédits budgétaires, non des montants reçus par un ménage.

    fne.figure(caption=…, note_lecture=…)
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402
import pandas as pd  # noqa: E402

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[3] / "scripts"))
import figtools  # noqa: E402

RELEVE = ICI.parent / "releves" / "fne-lf.csv"
SERIE_DEPENSES = "budget-vote-realise"
SLUG = "fig_mt_pe_fne_lf"
BLEU, GRIS = "#08519c", "#8c96a3"
LIBELLES = {
    "fne_prevision_lf": "الصندوق الوطني للتشغيل: توقعات قانون المالية",
    "fne_dotation_rapport": "الصندوق الوطني للتشغيل: الاعتماد الوارد بتقرير الميزانية",
    "formation_prevision_lf": "صندوق التكوين: توقعات قانون المالية",
    "fne_excedent_transfere": "الصندوق الوطني للتشغيل: الفائض المحال إلى الميزانية (غير مرسوم)",
}
REMARQUES = {"sous réserve": "على وجه الاحتياط"}


def _nb(v: float, dec: int = 0) -> str:
    """Arrondi commercial (60,5 → 61), et non l'arrondi au pair."""
    from decimal import ROUND_HALF_UP, Decimal
    q = Decimal(str(v)).quantize(Decimal(1).scaleb(-dec), rounding=ROUND_HALF_UP)
    return f"{q:,.{dec}f}".replace(",", "\u202f").replace(".", ",")


def donnees() -> pd.DataFrame:
    d = pd.read_csv(RELEVE, dtype={"page": str, "remarque": str}).fillna({"page": "", "remarque": ""})
    dep = figtools.series(SERIE_DEPENSES)
    dep = dep[dep["etat"].astype(str) == "realise"].set_index("annee")["total_hors_dette_MDT"]
    d["depense_etat_hors_dette_md"] = d["annee"].map(dep)
    d["part_depense_etat_pct"] = (100 * d["valeur_md"] / d["depense_etat_hors_dette_md"]).round(2)
    d["libelle"] = d["mesure"].map(LIBELLES)
    d["remarque"] = d["remarque"].map(lambda r: REMARQUES.get(r, r))
    return d


def _vue(d: pd.DataFrame, col: str, ylabel: str):
    fig, ax = plt.subplots(figsize=(8.5, 4.4))
    larg = 0.38
    styles = {"fne_prevision_lf": dict(color=BLEU, edgecolor=BLEU, hatch=None, dx=-larg / 2),
              "fne_dotation_rapport": dict(color="white", edgecolor=BLEU, hatch="//", dx=-larg / 2),
              "formation_prevision_lf": dict(color=GRIS, edgecolor=GRIS, hatch=None, dx=larg / 2)}
    for m, st in styles.items():
        for r in d[d["mesure"] == m].itertuples():
            v = getattr(r, col)
            (b,) = ax.bar(r.annee + st["dx"], v, width=larg, color=st["color"],
                          edgecolor=st["edgecolor"], hatch=st["hatch"], lw=1)
            dec = 2 if col == "part_depense_etat_pct" else (0 if float(v).is_integer() or col != "valeur_md" else 1)
            ax.annotate(_nb(v, dec), (r.annee + st["dx"], v), xytext=(0, 2),
                        textcoords="offset points", ha="center", fontsize=7)
            pct = col == "part_depense_etat_pct"
            unite = " % من نفقات الدولة" if pct else " م.د"
            figtools.infobulle(b, f"{r.annee}: {_nb(v, 2 if pct else 1)}{unite} — {LIBELLES[m]}")
    annees = sorted(set(d["annee"]))
    ax.set_xticks(list(range(min(annees), max(annees) + 1)))
    ax.tick_params(axis="x", labelsize=8)
    ax.set_ylabel(figtools.fig_text(ylabel))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.10g}".replace(",", "\u202f").replace(".", ",")))
    ax.grid(axis="y", color="#d7dce2", lw=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.margins(y=0.12)
    ax.legend(handles=[Patch(facecolor=BLEU, edgecolor=BLEU, label=figtools.fig_text(LIBELLES["fne_prevision_lf"])),
                       Patch(facecolor="white", edgecolor=BLEU, hatch="//",
                             label=figtools.fig_text(LIBELLES["fne_dotation_rapport"])),
                       Patch(facecolor=GRIS, edgecolor=GRIS,
                             label=figtools.fig_text(LIBELLES["formation_prevision_lf"]))],
              fontsize=7.5, frameon=False, loc="upper left", bbox_to_anchor=(0, -0.1), ncol=1)
    fig.tight_layout()
    return fig


def vues():
    d = donnees()
    return [("نسبة من نفقات الدولة", _vue(d, "part_depense_etat_pct",
                                          "% من نفقات الدولة باستثناء خدمة الدين (المنجزة)"))]


def figure(caption: str, note_lecture: str | None = None) -> None:
    d = donnees()
    cles = list(dict.fromkeys(d["cle"]))
    sources = " ; ".join(f"@{c}" for c in cles)
    figtools.figure_tabs(
        vues(), d[["annee", "libelle", "valeur_md", "part_depense_etat_pct",
                   "depense_etat_hors_dette_md", "cle", "page", "remarque"]],
        SERIE_DEPENSES, slug=SLUG,
        caption=caption, note_lecture=note_lecture,
        sources_md=("جدول الحسابات الخاصة للخزينة بقوانين المالية، وتقارير وزارة المالية حول "
                    "ميزانية الدولة، وقوانين غلق ميزانية الدولة "
                    f"[{sources}]."),
        colonnes_table={"annee": "السنة المالية", "libelle": "المقدار", "valeur_md": "مليون دينار جارٍ",
                        "part_depense_etat_pct": "% من نفقات الدولة باستثناء خدمة الدين",
                        "depense_etat_hors_dette_md": "نفقات الدولة باستثناء خدمة الدين، المنجزة (مليون دينار)",
                        "cle": "المصدر", "page": "الصفحة",
                        "remarque": "ملاحظة"})
