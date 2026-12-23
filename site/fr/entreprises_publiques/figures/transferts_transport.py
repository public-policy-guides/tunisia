"""Transferts du budget à quelques entités du ministère du Transport, par nature, 2016-2024.

Lit la série `transport-transferts-par-entreprise` (cache `data/seriescache/`, copie de
tunisia-data : rapports du ministère des Finances sur les transferts et les garanties, annexe 8
des projets de loi de finances, éditions LF 2020, LF 2022, LF 2024 et LF 2025). Pour chaque
exercice, la dernière édition qui le donne (`derniere_edition`) ; 2024 est une loi de finances
(barre hachurée), les autres exercices des réalisations. Valeurs lues, jamais calculées : le
total tracé est le total imprimé, les natures sont les colonnes imprimées.

    figure("rfr_sfax", caption=…)       # RFR et métro léger de Sfax
    figure("srt_sntri", caption=…)      # sociétés régionales de transport et SNTRI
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

from figures.entreprises_publiques import BLEU, GRIS, ORANGE, VERT, VIOLET, _n, _style  # noqa: E402

SERIE = "transport-transferts-par-entreprise"
CLES = {"LF2020": "minfin-transferts-2020", "LF2022": "minfin-transferts-2022",
        "LF2024": "minfin-transferts-2024", "LF2025": "minfin-transferts-2025"}
NATURES = {"investissements": ("Investissements", BLEU), "interventions": ("Interventions", ORANGE),
           "fonctionnement": ("Fonctionnement", VERT), "remunerations": ("Rémunérations", VIOLET)}
GROUPES = {
    "rfr_sfax": ("fig_ep_transferts_rfr_sfax", [("rfr", "Réseau ferroviaire rapide de Tunis"),
                                                 ("metro_sfax", "Métro léger de Sfax")]),
    "srt_sntri": ("fig_ep_transferts_srt_sntri", [("societes_regionales",
                                                   "Sociétés régionales de transport"),
                                                  ("sntri", "SNTRI")]),
}


def donnees(groupe: str) -> pd.DataFrame:
    """Lignes de la série pour les entités du groupe, dernière édition de chaque exercice."""
    entites = [e for e, _ in GROUPES[groupe][1]]
    d = figtools.series(SERIE)
    d = d[d["entite"].isin(entites) & d["derniere_edition"].astype(str).eq("True")].copy()
    d["document"] = d["edition"].map(CLES)
    d["page_pdf"] = d["page_pdf"].astype(str)
    cols = ["entite", "libelle", "annee", "etat", "nature", "valeur_md", "imprime", "edition",
            "document", "page_pdf"]
    return d[cols].sort_values(["entite", "annee", "nature"]).reset_index(drop=True)


def _vue(d: pd.DataFrame, nom: str):
    fig, ax = plt.subplots(figsize=(8, 4.2))
    annees = sorted(d["annee"].unique())
    natures = [n for n in NATURES if n in set(d["nature"])]
    bas = pd.Series(0.0, index=annees)
    for n in natures:
        v = d[d["nature"] == n].set_index("annee")["valeur_md"].reindex(annees).fillna(0.0)
        lib, coul = NATURES[n]
        for a in annees:
            lf = (d[(d["annee"] == a)]["etat"] == "loi de finances").any()
            ax.bar(a, v[a], bottom=bas[a], color=coul, width=0.7,
                   hatch="///" if lf else None, edgecolor="white" if not lf else GRIS, lw=0.4)
        bas = bas + v
    tot = d[d["nature"] == "total"].set_index("annee")["valeur_md"].reindex(annees)
    if not natures:  # seul le total est imprimé (SNTRI)
        for a in annees:
            lf = (d[(d["annee"] == a)]["etat"] == "loi de finances").any()
            ax.bar(a, tot[a], color=GRIS, width=0.7, hatch="///" if lf else None,
                   edgecolor="white", lw=0.4)
    for a in annees:
        if pd.notna(tot[a]):
            ax.annotate(_n(tot[a], 1), (a, tot[a]), xytext=(0, 3), textcoords="offset points",
                        ha="center", fontsize=8)
    ax.set_title(nom, fontsize=10, loc="left")
    ax.set_ylabel("millions de dinars courants")
    ax.set_xticks(annees)
    _style(ax)
    poignees = [Patch(color=NATURES[n][1], label=NATURES[n][0]) for n in natures]
    poignees.append(Patch(facecolor="white", edgecolor=GRIS, hatch="///",
                          label="loi de finances (2024)"))
    ax.legend(handles=poignees, fontsize=8, frameon=False, loc="upper left")
    ax.margins(y=0.12)
    fig.tight_layout()
    return fig


def _vue_rapportee(d: pd.DataFrame, groupe: str):
    """Total imprimé de chaque entité, en % du PIB (haut) et en % des dépenses de l'État hors
    service de la dette (bas) : dénominateurs de `figtools.denominateur`."""
    fig, axes = plt.subplots(2, 1, figsize=(8, 5.6), sharex=True)
    couleurs = (BLEU, ORANGE)
    for ax, (mesure, unite) in zip(axes, (("pib", "en % du PIB"),
                                          ("depenses_etat", "en % des dépenses de l'État\n"
                                                            "hors service de la dette"))):
        den = figtools.denominateur(mesure)
        for (e, nom), coul in zip(GROUPES[groupe][1], couleurs):
            tot = d[(d["entite"] == e) & (d["nature"] == "total")].set_index("annee")["valeur_md"]
            xs = [int(a) for a in tot.index if int(a) in den and pd.notna(tot[a])]
            ys = [100 * float(tot[a]) / den[a] for a in xs]
            ax.plot(xs, ys, "-o", color=coul, ms=4.5, lw=1.5, label=nom)
            for x, y in zip(xs, ys):
                pt, = ax.plot([x], [y], "o", color=coul, ms=4.5)
                figtools.infobulle(pt, f"{nom}, {x} : {_n(y, 3)} % ({unite.replace(chr(10), ' ')})")
        ax.set_ylabel(unite, fontsize=8)
        ax.set_ylim(bottom=0)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _n(v, 2)))
        _style(ax)
    axes[0].legend(fontsize=8, frameon=False, loc="upper left")
    axes[1].set_xticks(sorted(int(a) for a in d["annee"].unique()))
    fig.tight_layout()
    return fig


def vues(groupe: str):
    d = donnees(groupe)
    return ([(nom, _vue(d[d["entite"] == e], nom)) for e, nom in GROUPES[groupe][1]]
            + [("En % du PIB et des dépenses de l'État", _vue_rapportee(d, groupe))])


def figure(groupe: str, caption: str, note_lecture: str | None = None) -> None:
    slug = GROUPES[groupe][0]
    figtools.figure_tabs(
        vues(groupe), donnees(groupe), SERIE, slug=slug, caption=caption,
        note_lecture=note_lecture,
        colonnes_table={"libelle": "Entité", "annee": "Exercice", "etat": "État",
                        "nature": "Nature", "valeur_md": "MD", "edition": "Édition",
                        "page_pdf": "Page du PDF"})
