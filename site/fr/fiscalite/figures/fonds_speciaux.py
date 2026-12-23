"""Figure « les recettes des fonds spéciaux du Trésor, 1991-2025 » du livre *Fiscalité*.

UNE LIGNE DU CLASSEUR, RIEN D'AUTRE : série `minfin-fonds-speciaux-tresor` de l'entrepôt
(tunisia-data, `scripts/build_minfin_fonds_speciaux_tresor.py`), sous-ligne « Fonds Spéciaux de
Trésor » de la rubrique 2.4 « Autres impôts indirects » du classeur des recettes fiscales du
ministère des Finances. Réalisations seulement ; les prévisions des lois de finances restent
dans l'entrepôt. La part des recettes fiscales est celle que l'entrepôt calcule sur le total de
la même colonne du classeur ; aucun PIB ici.

CE QUE LA FIGURE MONTRE AU LIEU DE LE TAIRE (les réserves de la fiche de série) :
  - 2000 : case vide du classeur, aucune barre ;
  - 2014-2015 : rupture (reclassement probable vers la sous-ligne « Autres », cause non
    écrite) : barres hachurées et bande grise ;
  - 2025 : « réalisation » égale à la prévision de la LF 2025 : barre creuse.
Aucun nombre en dur hors ces années, qui sont relues dans la colonne `remarque` de la série.
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch

_SCRIPTS = Path(__file__).resolve().parents[4] / "scripts"
sys.path.insert(0, str(_SCRIPTS))
import figtools  # noqa: E402

SERIE = "minfin-fonds-speciaux-tresor"
SERIES = (SERIE,)

BLEU = "#0969da"
GRIS = "#8c959f"

_L = {
    "vue_md": {"fr": "Millions de dinars courants", "ar": "بملايين الدنانير الجارية"},
    "vue_pct": {"fr": "% des recettes fiscales", "ar": "% من المداخيل الجبائية"},
    "vue_pib": {"fr": "% du PIB", "ar": "% من الناتج"},
    "y_pib": {"fr": "En % du PIB", "ar": "% من الناتج المحلي الإجمالي"},
    "col_pib": {"fr": "% du PIB", "ar": "% من الناتج"},
    "y_md": {"fr": "Millions de dinars courants", "ar": "ملايين الدنانير الجارية"},
    "y_pct": {"fr": "En % des recettes fiscales de l'État",
              "ar": "% من المداخيل الجبائية للدولة"},
    "lg_real": {"fr": "Réalisation", "ar": "إنجاز"},
    "lg_rupture": {"fr": "2014-2015 : rupture (reclassement probable)",
                   "ar": "2014-2015: انقطاع (إعادة تصنيف محتملة)"},
    "lg_prov": {"fr": "2025 : égale à la prévision (provisoire)",
                "ar": "2025: تساوي التقدير (مؤقتة)"},
    "vide": {"fr": "case vide", "ar": "خانة فارغة"},
    "col_annee": {"fr": "Année", "ar": "السنة"},
    "col_md": {"fr": "Fonds spéciaux du Trésor (millions de dinars)",
               "ar": "الصناديق الخاصة للخزينة (م.د)"},
    "col_pct": {"fr": "% des recettes fiscales", "ar": "% من المداخيل الجبائية"},
    "col_rem": {"fr": "Remarque", "ar": "ملاحظة"},
}


def _lab(cle: str) -> str:
    return _L[cle].get(figtools.lang(), _L[cle]["fr"])


def _realisations() -> pd.DataFrame:
    d = figtools.series(SERIE)
    d = d[d["nature"] == "réalisation"].copy()
    d["annee"] = d["annee"].astype(int)
    # Part du PIB (dénominateur `pib` de figtools : PIB base 2015, raccords documentés).
    pib = figtools.denominateur("pib")
    d["part_pib_pct"] = [100 * float(v) / pib[a] if a in pib else float("nan")
                         for a, v in zip(d["annee"], d["valeur_md"])]
    return d.sort_values("annee").reset_index(drop=True)


def _annees_marquees(d: pd.DataFrame) -> tuple[list[int], list[int]]:
    """Années de rupture et année provisoire, lues dans la colonne `remarque`."""
    rem = d["remarque"].fillna("").astype(str)
    rupture = d.loc[rem.str.startswith("rupture"), "annee"].tolist()
    provisoire = d.loc[rem.str.contains("prévision") & ~rem.str.startswith("rupture"),
                       "annee"].tolist()
    return rupture, provisoire


def table() -> pd.DataFrame:
    d = _realisations()
    return pd.DataFrame({
        _lab("col_annee"): d["annee"],
        _lab("col_md"): d["valeur_md"].round(1),
        _lab("col_pct"): d["part_recettes_fiscales_pct"].round(2),
        _lab("col_pib"): d["part_pib_pct"].round(3),
        _lab("col_rem"): d["remarque"].fillna(""),
        "source": d["cle"],
    })


def _vue(colonne: str, ylabel: str):
    d = _realisations()
    rupture, provisoire = _annees_marquees(d)
    fig, ax = plt.subplots(figsize=(9, 4.6))
    if rupture:
        ax.axvspan(min(rupture) - 0.5, max(rupture) + 0.5, color=GRIS, alpha=0.15, lw=0)
    for _, r in d.iterrows():
        a, v = int(r["annee"]), float(r[colonne])
        if v != v:   # année sans dénominateur
            continue
        if a in provisoire:
            ax.bar(a, v, width=0.8, facecolor="none", edgecolor=BLEU, lw=1.2)
        elif a in rupture:
            ax.bar(a, v, width=0.8, facecolor="white", edgecolor=BLEU, hatch="///", lw=0.8)
        else:
            ax.bar(a, v, width=0.8, color=BLEU)
    manquantes = sorted(set(range(d["annee"].min(), d["annee"].max() + 1)) - set(d["annee"]))
    for a in manquantes:
        ax.annotate("×", (a, 0), ha="center", va="bottom", color=GRIS, fontsize=11)
    ax.set_ylabel(ylabel)
    ax.set_xlim(d["annee"].min() - 0.8, d["annee"].max() + 0.8)
    ax.spines[["top", "right"]].set_visible(False)
    poignees = [Patch(color=BLEU, label=_lab("lg_real"))]
    if rupture:
        poignees.append(Patch(facecolor="white", edgecolor=BLEU, hatch="///",
                              label=_lab("lg_rupture")))
    if provisoire:
        poignees.append(Patch(facecolor="none", edgecolor=BLEU, label=_lab("lg_prov")))
    if manquantes:
        poignees.append(Patch(color="none", label="× " + ", ".join(map(str, manquantes))
                              + " : " + _lab("vide")))
    ax.legend(handles=poignees, frameon=False, loc="upper left", fontsize=9)
    fig.tight_layout()
    return fig


def figure():
    """Trois vues : millions de dinars courants ; part des recettes fiscales ; part du PIB."""
    return [(_lab("vue_md"), _vue("valeur_md", _lab("y_md"))),
            (_lab("vue_pct"), _vue("part_recettes_fiscales_pct", _lab("y_pct"))),
            (_lab("vue_pib"), _vue("part_pib_pct", _lab("y_pib")))]
