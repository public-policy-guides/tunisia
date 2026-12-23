"""Médecins de libre pratique conventionnés par la CNAM, 2007-2021.

L'effectif est celui des deux lignes « Médecins Généralistes » et « Médecins
Spécialistes » de la publication CNAM ; l'activité privée complémentaire est
une autre ligne et n'est pas additionnée. Série issue de tunisia-data, lue par
figtools.series() pour que le site puisse aussi se construire sur son snapshot.
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "scripts"))
import figtools  # noqa: E402


SERIE = "cnam-medecins-conventionnes-2007-2021"
COULEURS = {"generalistes": "#08519c", "specialistes": "#b45100"}
MARQUEURS = {"generalistes": "o", "specialistes": "s"}
LIBELLES = {
    "generalistes": {"fr": "Généralistes", "ar": "أطباء عامّون"},
    "specialistes": {"fr": "Spécialistes", "ar": "أطباء مختصّون"},
    "annee": {"fr": "Année", "ar": "السنة"},
    "nombre": {"fr": "Médecins conventionnés", "ar": "أطباء متعاقدون"},
    "edition": {"fr": "Édition", "ar": "الطبعة"},
    "page": {"fr": "Page", "ar": "الصفحة"},
    "vue_effectifs": {"fr": "Effectifs", "ar": "الأعداد"},
    "pour_100k": figtools.LIB_POUR_100K,
    "y_100k": {"fr": "Médecins conventionnés pour 100 000 habitants",
               "ar": "أطباء متعاقدون لكل 100 ألف ساكن"},
    "generalistes_100k": {"fr": "Généralistes (pour 100 000 habitants)",
                          "ar": "أطباء عامّون (لكل 100 ألف ساكن)"},
    "specialistes_100k": {"fr": "Spécialistes (pour 100 000 habitants)",
                          "ar": "أطباء مختصّون (لكل 100 ألف ساكن)"},
}


def _lab(cle: str) -> str:
    return LIBELLES[cle][figtools.lang()]


def _donnees():
    d = figtools.series(SERIE).sort_values("annee")
    assert len(d) == 15 and d.annee.tolist() == list(range(2007, 2022))
    return d


def _densite(d, cle: str) -> list:
    """Médecins conventionnés pour 100 000 habitants (population INS au milieu de l'année)."""
    return figtools.part_population(d.annee.tolist(), d[cle].tolist(), echelle=100_000)


def vues():
    """Effectifs, puis les mêmes pour 100 000 habitants."""
    return [(_lab("vue_effectifs"), fig_effectifs()),
            (_lab("pour_100k"), fig_effectifs(densite=True))]


def fig_effectifs(densite: bool = False):
    """`densite` : médecins pour 100 000 habitants (sinon en nombre)."""
    figtools.apply_lang_font()
    d = _donnees()
    fig, ax = plt.subplots(figsize=(9.4, 4.7))
    for cle in ("generalistes", "specialistes"):
        couleur, marqueur = COULEURS[cle], MARQUEURS[cle]
        valeurs = _densite(d, cle) if densite else d[cle].tolist()
        ax.plot(d.annee, valeurs, color=couleur, marker=marqueur, lw=2,
                ms=5, label=figtools.fig_text(_lab(cle)))
        for a, v in zip(d.annee, valeurs):
            if v is None:
                continue
            (point,) = ax.plot([int(a)], [v], marker=marqueur,
                               ls="none", ms=14, color=couleur, alpha=0.01, zorder=5)
            texte = (f"{v:.1f}".replace(".", ",") if densite
                     else f"{int(v):,}".replace(",", " "))
            figtools.infobulle(point, f"{int(a)} · {_lab(cle)} : {texte}")
    ax.set_xlim(2006.5, 2021.5)
    ax.set_ylim(0, 52 if densite else 6100)
    ax.set_xticks([2007, 2010, 2013, 2016, 2019, 2021])
    ax.set_xlabel(figtools.fig_text(_lab("annee")))
    ax.set_ylabel(figtools.fig_text(_lab("y_100k" if densite else "nombre")))
    ax.grid(axis="y", color="#d7dce2", lw=0.8)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    return fig


def table():
    d = _donnees().copy()
    for cle in ("generalistes", "specialistes"):
        d[f"{cle}_100k"] = [None if v is None else round(v, 1) for v in _densite(d, cle)]
    return d.rename(columns={
        "generalistes_100k": _lab("generalistes_100k"),
        "specialistes_100k": _lab("specialistes_100k"),
        "annee": _lab("annee"),
        "generalistes": _lab("generalistes"),
        "specialistes": _lab("specialistes"),
        "edition": _lab("edition"),
        "page": _lab("page"),
    })
