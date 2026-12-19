"""Figures des crédits des aides du chapitre des aides : cantines et foyers scolaires ; bourses
de l'enseignement supérieur.

Les montants sont ceux du figdata `figdata/fig_educ_aides_dinars_constants.csv` (relevés ligne
à ligne, avec clé de citation et page, dans `fig_educ_aides_dinars_constants.py`). `donnees()` en
extrait deux figdata propres aux figures, avec leur en-tête de provenance, et rapporte chaque
crédit à la dépense réalisée de l'État hors dette de l'année (série `budget-vote-realise`) : un
agrégat budgétaire se lit en part, jamais en monnaie constante (règle du 19/12) ; `vues_*()` les lisent ; `fig_educ_depense.onglets` les met en onglets.
Aucune valeur saisie ici. Relancer après une correction des relevés :

    .venv/bin/python site/fr/education/figures/fig_educ_aides_dinars_constants.py
    .venv/bin/python site/fr/education/figures/fig_educ_credits_aides.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
sys.path.insert(0, str(ICI.parents[3] / "scripts"))
import figtools  # noqa: E402
import fig_educ_depense as fd  # noqa: E402
from fig_educ_depense import BLEU, GRIS, ORANGE, VERT, VIOLET, _habille, _nb  # noqa: E402

FIGDATA = ICI.parent / "figdata"
SOURCE = FIGDATA / "fig_educ_aides_dinars_constants.csv"
CANTINES = "fig_educ_cantines_credits"
BOURSES = "fig_educ_credits_bourses"
SERIE_DEPENSES = "budget-vote-realise"
PART = "% de la dépense de l'État"
COLONNES = {"montant_courant": "MD courants", "part_depense_etat": PART}


def _lire() -> pd.DataFrame:
    d = pd.read_csv(SOURCE, comment="#")
    dep = figtools.series(SERIE_DEPENSES)
    dep = dep[dep["etat"].astype(str) == "realise"].set_index("annee")["total_hors_dette_MDT"]
    d["part_depense_etat"] = (100 * d["montant_courant"] / d["annee_indice"].map(dep)).round(3)
    return d


def _cles(textes) -> list[str]:
    return sorted({t.split(",")[0].strip() for t in textes})


def _ecrire(slug: str, df: pd.DataFrame, caveats: list[str], note: str) -> None:
    cles = _cles(df["Source"]) + ["minfin-repartition-depenses-xls"]
    head = [
        "# Figure-data du précis socio-fiscal tunisien",
        f"# séries (tunisia_data) : {SERIE_DEPENSES}",
        f"# sources (citation) : {', '.join('@' + k for k in cles)}",
        "# fiches : site/fr/education/figures/fig_educ_aides_dinars_constants.py",
        f"# méthode/hypothèses : {'. '.join(caveats)}",
        f"# note : {note}",
    ]
    (FIGDATA / f"{slug}.csv").write_text("\n".join(head) + "\n" + df.to_csv(index=False),
                                         encoding="utf-8")


def donnees() -> None:
    d = _lire()
    c = d[d["tableau"].isin(["cantines", "office"])].copy()
    c["Famille"] = c["tableau"].map({
        "cantines": "Ministère de l'Éducation, crédits d'intervention (projet de budget)",
        "office": "Office des services scolaires, budget prévisionnel (annexe de la loi de finances)"})
    c = c.rename(columns={"grandeur": "Grandeur", "annee_indice": "Année", "texte": "Source",
                          **COLONNES})
    _ecrire(CANTINES, c[["Famille", "Grandeur", "Année", *COLONNES.values(), "Source"]],
            ["Prévisions, non dépenses constatées",
             "Le total du ministère est celui de toutes ses interventions, qui comprennent d'autres "
             "lignes que les trois tracées",
             "2018 : le tableau de l'annexe de la loi de finances porte des lignes décalées, valeur de "
             "l'office non établie",
             "% de la dépense de l'État : crédit voté rapporté à la dépense réalisée de l'État hors "
             "service de la dette de la même année ; numérateur voté, dénominateur réalisé"],
            "Cantines et foyers scolaires : crédits de l'État, 2013-2020")
    b = d[d["tableau"].eq("credits")].copy()
    b["Lieu"] = b["grandeur"].str.split(",").str[0].str.replace("bourses ", "Bourses ", regex=False)
    b["Colonne"] = b["grandeur"].map(
        lambda g: "prévision de l'année (« تقديرات »)" if "prévision" in g
        else "loi de finances, reprise au budget suivant (« ق . م »)")
    b = b.rename(columns={"annee_indice": "Année", "texte": "Source", **COLONNES})
    _ecrire(BOURSES, b[["Lieu", "Colonne", "Année", *COLONNES.values(), "Source"]],
            ["Prévisions, non dépenses constatées",
             "Pour une année, deux colonnes de deux budgets : la prévision du budget de l'année "
             "(« تقديرات ») et la loi de finances de l'année, reprise par le budget suivant (« ق . م »)",
             "Les prêts universitaires, de 1 à 5 MD, ne sont pas tracés : voir le tableau replié",
             "% de la dépense de l'État : crédit voté rapporté à la dépense réalisée de l'État hors "
             "service de la dette de la même année ; numérateur voté, dénominateur réalisé"],
            "Crédits des bourses universitaires au budget du ministère de l'Enseignement supérieur, 2012-2017")


# --------------------------------------------------------------------------- cantines
DONT = (("bourses scolaires et de formation", BLEU), ("cantines des écoles primaires", ORANGE),
        ("aides scolaires", VIOLET))
OFFICE = (("subvention de l'État", VERT), ("ressources propres", "#8fd19e"))


def _vue_cantines(d: pd.DataFrame, col: str, ylabel: str):
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    m = d[d["Famille"].str.startswith("Ministère")]
    o = d[d["Famille"].str.startswith("Office")]
    v = lambda df, g, a: float(df[(df["Grandeur"] == g) & (df["Année"] == a)][col].iloc[0])  # noqa: E731
    for a in sorted(m["Année"].unique()):
        x = a - 0.2 if a in set(o["Année"]) else a
        tot = v(m, "total des interventions", a)
        ax.bar(x, tot, width=0.38, color="white", edgecolor=GRIS, lw=1)
        bas = 0.0
        for g, coul in DONT:
            h = v(m, g, a)
            ax.bar(x, h, bottom=bas, width=0.38, color=coul)
            bas += h
        ax.annotate(_nb(tot, 2), (x, tot), xytext=(0, 3), textcoords="offset points",
                    ha="center", fontsize=7.5)
    for a in sorted(o["Année"].unique()):
        x = a + 0.2 if a in set(m["Année"]) else a
        bas = 0.0
        for g, coul in OFFICE:
            h = v(o, g, a)
            ax.bar(x, h, bottom=bas, width=0.38, color=coul, hatch="//", edgecolor="white", lw=0.3)
            bas += h
        ax.annotate(_nb(v(o, "total", a), 2), (x, bas), xytext=(0, 3), textcoords="offset points",
                    ha="center", fontsize=7.5)
    ax.annotate(figtools.fig_text("non établi"), (2018, 0), xytext=(0, 4), textcoords="offset points",
                ha="center", fontsize=7.5, color=GRIS, rotation=90, va="bottom")
    _habille(ax, ylabel, 2013, 2020, pas=1)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{y:g}".replace(".", ",")))
    poignees = [Patch(facecolor="white", edgecolor=GRIS, label=figtools.fig_text(
        "Ministère : total des interventions"))]
    poignees += [Patch(color=c, label=figtools.fig_text(f"dont {g}")) for g, c in DONT]
    poignees += [Patch(facecolor=c, hatch="//", edgecolor="white",
                       label=figtools.fig_text(f"Office : {g}")) for g, c in OFFICE]
    ax.legend(handles=poignees, frameon=False, fontsize=7.5, ncol=2, loc="upper center",
              bbox_to_anchor=(0.5, -0.1))
    ax.margins(y=0.1)
    fig.tight_layout()
    return fig


def vues_cantines():
    d = fd.lire(CANTINES)
    return [("Part de la dépense de l'État", _vue_cantines(d, PART, "% de la dépense de l'État hors dette (réalisée)"))]


# --------------------------------------------------------------------------- bourses
LIEUX = (("Bourses en Tunisie", BLEU), ("Bourses à l'étranger", ORANGE))


def _vue_bourses(d: pd.DataFrame, col: str, ylabel: str):
    fig, ax = plt.subplots(figsize=(8, 4.4))
    for lieu, coul in LIEUX:
        for colonne, ls, mfc in (("prévision", "-", None), ("loi de finances", "--", "white")):
            s = d[(d["Lieu"] == lieu) & d["Colonne"].str.startswith(colonne)]
            s = s.set_index("Année")[col].sort_index()
            ax.plot(s.index, s.values, ls=ls, lw=1.8, color=coul, marker="o", ms=5,
                    mfc=mfc or coul)
            for a, y in s.items():
                (pt,) = ax.plot([a], [y], ls="none", marker="o", ms=5, color=coul, mfc=mfc or coul)
                figtools.infobulle(pt, f"{a} · {lieu}, {colonne} : {_nb(y, 3)} % de la dépense de l'État")
    _habille(ax, ylabel, 2012, 2017, pas=1)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"{y:g}".replace(".", ",")))
    poignees = [Line2D([], [], color=c, lw=2, label=figtools.fig_text(lieu)) for lieu, c in LIEUX]
    poignees += [Line2D([], [], color=GRIS, ls="-", marker="o", label=figtools.fig_text(
                     "prévision du budget de l'année")),
                 Line2D([], [], color=GRIS, ls="--", marker="o", mfc="white",
                        label=figtools.fig_text("loi de finances, reprise au budget suivant"))]
    ax.legend(handles=poignees, frameon=False, fontsize=8, ncol=2, loc="upper center",
              bbox_to_anchor=(0.5, -0.12))
    fig.tight_layout()
    return fig


def vues_bourses():
    d = fd.lire(BOURSES)
    return [("Part de la dépense de l'État", _vue_bourses(d, PART, "% de la dépense de l'État hors dette (réalisée)"))]


if __name__ == "__main__":
    donnees()
    print(fd.lire(CANTINES).shape, fd.lire(BOURSES).shape)
