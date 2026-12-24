"""Figures du livre *Le cadre* — chapitre « La population ».

    from figures import cadre
    cadre.vues_population() ; cadre.table_population()

D'OÙ VIENNENT LES DONNÉES. Série `population-milieu-communal-recensements` du cache : la
population aux recensements de l'INS, une ligne par recensement, grandeur et ÉDITION lue. La
figure retient une seule publication pour tous les points, le Bilan démographique du
recensement de 2024 (tableau « Évolution de la population étrangère à travers les recensements
(1921-2024) », p. 7), qui imprime le total de chaque recensement depuis 1956 en effectifs. Les
autres éditions donnent pour 2004 et 2014 des totaux légèrement différents ; la fiche de la
série les liste, la figure ne les mélange pas.

Le taux de croissance annuel moyen entre deux recensements est calculé ici :
(P2 / P1) ** (1 / n) - 1, n étant l'écart en années entre les deux recensements (les dates de
référence exactes ne sont pas toutes relevées ; l'écart est compté en années civiles).
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "scripts"))
import figtools  # noqa: E402

SERIE = "population-milieu-communal-recensements"
EDITION = "rgph2024-bilan"
BLEU, GRIS = "#0b4f6c", "#57606a"


def _nombre(v: float, dec: int = 1) -> str:
    return f"{v:,.{dec}f}".replace(",", "\u202f").replace(".", ",")


def totaux() -> dict[int, float]:
    d = figtools.series(SERIE)
    d = d[(d["edition"] == EDITION) & (d["grandeur"] == "total") & d["valeur_personnes"].notna()]
    return {int(r.recensement): float(r.valeur_personnes) for r in d.itertuples(index=False)}


def croissance() -> dict[int, float]:
    t = totaux()
    a = sorted(t)
    return {a2: 100 * ((t[a2] / t[a1]) ** (1 / (a2 - a1)) - 1) for a1, a2 in zip(a, a[1:])}


def _barres() -> plt.Figure:
    figtools.apply_lang_font()
    t = totaux()
    annees = sorted(t)
    vals = [t[a] / 1e6 for a in annees]
    fig, ax = plt.subplots(figsize=(8.5, 4.4))
    barres = ax.bar([str(a) for a in annees], vals, color=BLEU, width=0.6)
    for a, b, v in zip(annees, barres, vals):
        figtools.infobulle(b, f"{a} · {_nombre(t[a], 0)} habitants")
        ax.annotate(_nombre(v, 2), xy=(b.get_x() + b.get_width() / 2, v), xytext=(0, 3),
                    textcoords="offset points", ha="center", fontsize=7.5, color=GRIS)
    ax.set_title(figtools.fig_text("Population aux recensements"), fontsize=10.5)
    ax.set_ylabel(figtools.fig_text("millions d'habitants"), fontsize=9)
    ax.set_ylim(0, max(vals) * 1.15)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)
    fig.tight_layout()
    return fig


def _croissance() -> plt.Figure:
    figtools.apply_lang_font()
    c = croissance()
    a = sorted(c)
    t = sorted(totaux())
    etiquettes = [f"{p}-{s}" for p, s in zip(t, t[1:])]
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    barres = ax.bar(etiquettes, [c[x] for x in a], color="#2d8c6f", width=0.6)
    for b, x in zip(barres, a):
        ax.annotate(_nombre(c[x], 2), xy=(b.get_x() + b.get_width() / 2, c[x]), xytext=(0, 3),
                    textcoords="offset points", ha="center", fontsize=7.5, color=GRIS)
    ax.set_title(figtools.fig_text("Croissance annuelle moyenne entre deux recensements"), fontsize=10.5)
    ax.set_ylabel(figtools.fig_text("% par an"), fontsize=9)
    ax.set_ylim(0, max(c.values()) * 1.2)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)
    fig.tight_layout()
    return fig


def vues_population():
    barres = _barres()
    # La population elle-même : la rapporter à la population n'a pas de sens.
    barres.denominateur_exempt = "population totale (le dénominateur lui-même)"
    return [("Population", barres), ("Croissance", _croissance())]


def table_population():
    import pandas as pd
    t, c = totaux(), croissance()
    return pd.DataFrame([{"Recensement": a, "Population (habitants)": int(t[a]),
                          "Croissance annuelle moyenne depuis le recensement précédent (%)":
                              None if a not in c else round(c[a], 2)} for a in sorted(t)])


# =====================================================================================
# Chapitres « La monnaie et le crédit » et « Les régions »
#
# D'OÙ VIENNENT LES DONNÉES. Relevés du dossier `releves/` du volume, copiés de l'entrepôt
# tunisia-data (fichiers `data/processed/...` cités dans chaque relevé) et rapprochés des
# bulletins de la BCT et des publications de l'INS cités en colonne `cle` :
# - masse monétaire M2/M3 1988-2024 (série masse-monetaire-m2-m3, valeur 2025 écartée : elle
#   est celle d'août 2025, non de décembre ; voir docs/notes/sources-volume-cadre.md, L1) ;
# - contreparties des agrégats de monnaie 2003-2024 (BSF n° 234, tableau IV-2-B, p. 19) ;
# - endettement de l'État au sens monétaire 2020-2025 (portail statistique de la BCT) ;
# - PIB des sept grandes régions 2013 et 2016 (INS, juin 2021, tableaux 1 et 8) ;
# - population par gouvernorat au recensement de 2024 (classeur de l'INS, agrégé).
# Aucun montant n'est déflaté : ce sont des agrégats (convention du guide).
# =====================================================================================
import pandas as pd  # noqa: E402

from ppg_core.quarto import figure_series  # noqa: E402

RELEVES = Path(__file__).resolve().parents[1] / "releves"
PIB_CACHE = Path(__file__).resolve().parents[4] / "data" / "seriescache" / "pib-courant-par-base.csv"
C_M3, C_M2, C_ECO, C_AC, C_EXT = "#0072B2", "#E69F00", "#009E73", "#D55E00", "#56B4E9"
REGIONS = ["Grand Tunis", "Nord-Est", "Nord-Ouest", "Centre-Est", "Centre-Ouest", "Sud-Est",
           "Sud-Ouest"]
COUL_REGION = dict(zip(REGIONS, ["#0072B2", "#56B4E9", "#009E73", "#E69F00", "#D55E00",
                                 "#CC79A7", "#57606a"]))


def _releve(nom: str) -> pd.DataFrame:
    return pd.read_csv(RELEVES / f"{nom}.csv")


def pib_base_2015() -> pd.Series:
    """PIB aux prix courants, base 2015 (INS), millions de dinars, 2010-2025."""
    d = pd.read_csv(PIB_CACHE)
    return d[d["base"] == "base 2015"].set_index("annee")["pib_MD"]


def _provenance() -> None:
    figtools.register_provenance(
        "cadre-masse-monetaire", titre="Masse monétaire M2 et M3, fin décembre, 1988-2024",
        sources=["bct-bsf", "bct-bsf-2002-141", "bct-bsf-2025-229", "bct-bsf-2026-234"],
        unite="milliers de dinars courants",
        perimetre=("1988-2000 : bulletins « Statistiques financières » de l'époque, lignes « masse "
                   "monétaire sens large M3 » et « sens strict M2 » ; 2001-2024 : tableau "
                   "rétrospectif des agrégats de monnaie des bulletins récents"),
        caveats=("Deux séries accolées, non raccordées : en décembre 2001, l'ancien tableau donne "
                 "M2 = 16 150 636 et M3 = 17 500 390, le tableau actuel M2 = 14 283 292 et "
                 "M3 = 17 453 496. Valeur de 2025 écartée."))
    figtools.register_provenance(
        "cadre-contreparties", titre="Contreparties des agrégats de monnaie, fin décembre, 2003-2024",
        sources=["bct-bsf-2026-234"], unite="milliers de dinars courants",
        perimetre="BSF n° 234, tableau IV-2-B « Situation rétrospective des contreparties des agrégats de monnaie », p. 19")
    figtools.register_provenance(
        "cadre-endettement-etat", titre="Endettement de l'État au sens des statistiques monétaires, 2020-2025",
        sources=["bct-stat-endettement-total"], unite="millions de dinars courants",
        perimetre="part intérieure (sociétés financières et marché obligataire) et part extérieure",
        caveats="Concept monétaire, distinct de la dette publique du ministère des Finances.")
    figtools.register_provenance(
        "cadre-pib-regions", titre="PIB des sept grandes régions, 2013 et 2016 (base 1997)",
        sources=["ins-pib-grandes-regions-2021"], unite="millions de dinars courants ; % ; dinars",
        perimetre="tableau 1, p. 3 ; tableau 8, p. 9")
    figtools.register_provenance(
        "cadre-population-gouvernorats", titre="Population par gouvernorat au recensement de 2024",
        sources=["ins-rgph-2024-population-secteur"], unite="habitants",
        perimetre=("somme des lignes du classeur par gouvernorat ; regroupement en grandes régions "
                   "selon la note méthodologique des comptes régionaux de l'INS (2021), p. 3"))
    figtools.register_provenance(
        "cadre-pib-base-2015", titre="PIB aux prix courants, base 2015, 2010-2024",
        sources=["ins-cnat-2015", "ins-pib-base-2015-2010-2020"], unite="millions de dinars courants")


_provenance()


def _segment(annees, valeurs, debut, fin):
    return [v if debut <= a <= fin and pd.notna(v) else None for a, v in zip(annees, valeurs)]


def _rupture(ax, x=2000.5, texte="changement de tableau source"):
    ax.axvline(x, color=GRIS, ls="--", lw=1)
    ax.annotate(texte, xy=(x, ax.get_ylim()[1]), xytext=(4, -12), textcoords="offset points",
                fontsize=7.5, color=GRIS)


def _masse_niveaux() -> plt.Figure:
    m = _releve("masse-monetaire-m2-m3-1988-2024")
    a = m["annee"].tolist()
    m3, m2 = (m["M3_milliers_dinars"] / 1e6).tolist(), (m["M2_milliers_dinars"] / 1e6).tolist()
    fig = figure_series(a, {"M3, 1988-2000": _segment(a, m3, 1988, 2000),
                            "M3, 2001-2024": _segment(a, m3, 2001, 2024),
                            "M2, 1989-2000": _segment(a, m2, 1988, 2000),
                            "M2, 2001-2024": _segment(a, m2, 2001, 2024)},
                        xlabel="", ylabel=figtools.fig_text("milliards de dinars courants"))
    ax = fig.axes[0]
    for ligne, c, s in zip(ax.lines, [C_M3, C_M3, C_M2, C_M2], ["-", "-", "--", "--"]):
        ligne.set_color(c)
        ligne.set_linestyle(s)
    ax.legend(frameon=False, fontsize="small")
    _rupture(ax)
    return fig


def _masse_ratio() -> plt.Figure:
    m = _releve("masse-monetaire-m2-m3-1988-2024")
    a = m["annee"].tolist()
    r = (100 * m["M2_milliers_dinars"] / m["M3_milliers_dinars"]).tolist()
    fig = figure_series(a, {"1989-2000": _segment(a, r, 1988, 2000),
                            "2001-2024": _segment(a, r, 2001, 2024)},
                        xlabel="", ylabel=figtools.fig_text("M2 en % de M3"))
    ax = fig.axes[0]
    for ligne in ax.lines:
        ligne.set_color(C_M2)
    ax.legend(frameon=False, fontsize="small")
    _rupture(ax)
    return fig


def _masse_pib() -> plt.Figure:
    m = _releve("masse-monetaire-m2-m3-1988-2024").set_index("annee")
    pib = pib_base_2015()
    a = list(range(2010, 2025))
    fig = figure_series(a, {"M3": [100 * m.loc[x, "M3_milliers_dinars"] / 1e3 / pib[x] for x in a],
                            "M2": [100 * m.loc[x, "M2_milliers_dinars"] / 1e3 / pib[x] for x in a]},
                        xlabel="", ylabel=figtools.fig_text("% du PIB (base 2015)"))
    for ligne, c in zip(fig.axes[0].lines, [C_M3, C_M2]):
        ligne.set_color(c)
    fig.axes[0].legend(frameon=False, fontsize="small")
    return fig


def vues_masse_monetaire():
    return [("Montants", _masse_niveaux()), ("M2 rapporté à M3", _masse_ratio()),
            ("En part du PIB, 2010-2024", _masse_pib())]


def table_masse_monetaire() -> pd.DataFrame:
    m = _releve("masse-monetaire-m2-m3-1988-2024")
    pib = pib_base_2015()
    return pd.DataFrame({
        "Année": m["annee"],
        "Segment": m["segment"],
        "M2 (milliers de dinars)": m["M2_milliers_dinars"].astype("Int64"),
        "M3 (milliers de dinars)": m["M3_milliers_dinars"].astype("Int64"),
        "M2 en % de M3 (calculé)": (100 * m["M2_milliers_dinars"] / m["M3_milliers_dinars"]).round(1),
        "M3 en % du PIB, base 2015 (calculé)": [
            round(100 * v / 1e3 / pib[a], 1) if a in pib.index and a >= 2010 else None
            for a, v in zip(m["annee"], m["M3_milliers_dinars"])],
        "source": m["cle"]})


def _contreparties_niveaux() -> plt.Figure:
    c = _releve("contreparties-agregats-2003-2024")
    a = c["annee"].tolist()
    fig = figure_series(a, {"Créances sur l'économie": (c["creances_economie_total"] / 1e6).tolist(),
                            "Créances nettes sur l'administration centrale":
                                (c["creances_nettes_ac_total"] / 1e6).tolist(),
                            "Avoirs extérieurs nets": (c["avoirs_exterieurs_nets"] / 1e6).tolist()},
                        xlabel="", ylabel=figtools.fig_text("milliards de dinars courants"))
    for ligne, col in zip(fig.axes[0].lines, [C_ECO, C_AC, C_EXT]):
        ligne.set_color(col)
    fig.axes[0].legend(frameon=False, fontsize="small")
    return fig


def _contreparties_parts() -> plt.Figure:
    c = _releve("contreparties-agregats-2003-2024")
    a = c["annee"].tolist()
    t = c["total_contreparties"]
    fig = figure_series(a, {"Créances sur l'économie": (100 * c["creances_economie_total"] / t).tolist(),
                            "Créances nettes sur l'administration centrale":
                                (100 * c["creances_nettes_ac_total"] / t).tolist(),
                            "Avoirs extérieurs nets": (100 * c["avoirs_exterieurs_nets"] / t).tolist()},
                        xlabel="", ylabel=figtools.fig_text("% du total des contreparties"))
    for ligne, col in zip(fig.axes[0].lines, [C_ECO, C_AC, C_EXT]):
        ligne.set_color(col)
    fig.axes[0].legend(frameon=False, fontsize="small")
    return fig


def _contreparties_pib() -> plt.Figure:
    c = _releve("contreparties-agregats-2003-2024").set_index("annee")
    pib = pib_base_2015()
    a = list(range(2010, 2025))
    fig = figure_series(a, {"Créances sur l'économie":
                                [100 * c.loc[x, "creances_economie_total"] / 1e3 / pib[x] for x in a],
                            "Créances nettes sur l'administration centrale":
                                [100 * c.loc[x, "creances_nettes_ac_total"] / 1e3 / pib[x] for x in a]},
                        xlabel="", ylabel=figtools.fig_text("% du PIB (base 2015)"))
    for ligne, col in zip(fig.axes[0].lines, [C_ECO, C_AC]):
        ligne.set_color(col)
    fig.axes[0].legend(frameon=False, fontsize="small")
    return fig


def vues_contreparties():
    return [("Montants", _contreparties_niveaux()), ("Parts du total", _contreparties_parts()),
            ("En part du PIB, 2010-2024", _contreparties_pib())]


def table_contreparties() -> pd.DataFrame:
    c = _releve("contreparties-agregats-2003-2024")
    pib = pib_base_2015()
    return pd.DataFrame({
        "Année": c["annee"],
        "Avoirs extérieurs nets (milliers de dinars)": c["avoirs_exterieurs_nets"],
        "Créances nettes sur l'administration centrale (milliers de dinars)": c["creances_nettes_ac_total"],
        "Crédits des institutions de dépôts (milliers de dinars)": c["credits_id"],
        "Portefeuille-titres des institutions de dépôts (milliers de dinars)": c["portefeuille_titres_id"],
        "Créances sur l'économie (milliers de dinars)": c["creances_economie_total"],
        "Total des contreparties (milliers de dinars)": c["total_contreparties"],
        "Créances sur l'économie en % du PIB, base 2015 (calculé)": [
            round(100 * v / 1e3 / pib[a], 1) if a >= 2010 else None
            for a, v in zip(c["annee"], c["creances_economie_total"])],
        "source": c["cle"]})


def _endettement() -> plt.Figure:
    figtools.apply_lang_font()
    e = _releve("endettement-etat-2020-2025")
    fig, ax = plt.subplots(figsize=(7.0, 4.0))
    a = e["annee"].tolist()
    i, x = (e["etat_interieur_MDT"] / 1e3).tolist(), (e["etat_exterieur_MDT"] / 1e3).tolist()
    ax.bar(a, x, color=C_EXT, width=0.6, label=figtools.fig_text("Part extérieure"))
    ax.bar(a, i, bottom=x, color=C_AC, width=0.6, label=figtools.fig_text("Part intérieure"))
    for an, xi, ii in zip(a, x, i):
        ax.annotate(_nombre(xi + ii, 1), xy=(an, xi + ii), xytext=(0, 3), textcoords="offset points",
                    ha="center", fontsize=7.5, color=GRIS)
    ax.set_xticks(a)
    ax.set_ylabel(figtools.fig_text("milliards de dinars courants"), fontsize=9)
    ax.set_ylim(0, max(e["etat_total_MDT"]) / 1e3 * 1.15)
    ax.legend(frameon=False, fontsize="small", loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def _endettement_pib() -> plt.Figure:
    e = _releve("endettement-etat-2020-2025")
    fig = figure_series(e["annee"].tolist(), {"": e["etat_pct_pib_bct"].tolist()}, xlabel="",
                        ylabel=figtools.fig_text("% du PIB (publié par la BCT)"))
    fig.axes[0].lines[0].set_color(C_AC)
    fig.axes[0].set_ylim(0, 90)
    return fig


def vues_endettement():
    return [("Montants", _endettement()), ("En part du PIB", _endettement_pib())]


def table_endettement() -> pd.DataFrame:
    e = _releve("endettement-etat-2020-2025")
    return pd.DataFrame({
        "Année": e["annee"],
        "Part intérieure (millions de dinars)": e["etat_interieur_MDT"].astype(int),
        "Part extérieure (millions de dinars)": e["etat_exterieur_MDT"].astype(int),
        "Total (millions de dinars)": e["etat_total_MDT"].astype(int),
        "Part intérieure en % du total (calculé)": (100 * e["etat_interieur_MDT"] / e["etat_total_MDT"]).round(1),
        "Total en % du PIB (publié)": e["etat_pct_pib_bct"],
        "source": e["cle"]})


def _pib_regions_parts() -> plt.Figure:
    figtools.apply_lang_font()
    p = _releve("pib-grandes-regions-2013-2016")
    p = p[p["region"] != "National"].sort_values("part_2016")
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    y = range(len(p))
    ax.barh([v + 0.2 for v in y], p["part_2013"], height=0.4, color=C_EXT, label="2013")
    ax.barh([v - 0.2 for v in y], p["part_2016"], height=0.4, color=C_M3, label="2016")
    for v, a, b in zip(y, p["part_2013"], p["part_2016"]):
        ax.annotate(_nombre(b, 1), xy=(b, v - 0.2), xytext=(3, 0), textcoords="offset points",
                    va="center", fontsize=7.5, color=GRIS)
    ax.set_yticks(list(y))
    ax.set_yticklabels(p["region"], fontsize=8.5)
    ax.set_xlabel(figtools.fig_text("% du PIB national"), fontsize=9)
    ax.legend(frameon=False, fontsize="small", loc="lower right")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def _pib_regions_hab() -> plt.Figure:
    figtools.apply_lang_font()
    p = _releve("pib-grandes-regions-2013-2016")
    p = p[p["region"] != "National"].sort_values("pib_hab_2016_DT", ascending=False)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.0, 4.2), sharey=True)
    y = list(range(len(p)))[::-1]
    a1.barh(y, p["pib_hab_2016_DT"], color=C_M3, height=0.6)
    a1.axvline(7943, color=GRIS, ls="--", lw=1)
    a1.annotate(figtools.fig_text("moyenne nationale"), xy=(7943, max(y) + 0.45), xytext=(3, 0),
                textcoords="offset points", fontsize=7.5, color=GRIS)
    a1.set_title(figtools.fig_text("PIB par habitant, 2016 (dinars)"), fontsize=9.5)
    a2.barh(y, p["pauvrete_2015_pct"], color=C_AC, height=0.6)
    a2.set_title(figtools.fig_text("Taux de pauvreté, 2015 (%)"), fontsize=9.5)
    for ax, col, dec in ((a1, "pib_hab_2016_DT", 0), (a2, "pauvrete_2015_pct", 1)):
        for v, val in zip(y, p[col]):
            ax.annotate(_nombre(val, dec), xy=(val, v), xytext=(3, 0), textcoords="offset points",
                        va="center", fontsize=7.5, color=GRIS)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(labelsize=8)
    a1.set_yticks(y)
    a1.set_yticklabels(p["region"], fontsize=8.5)
    a1.set_xlim(0, 14000)
    a2.set_xlim(0, 36)
    fig.tight_layout()
    return fig


def vues_pib_regions():
    return [("Part du PIB national", _pib_regions_parts()),
            ("PIB par habitant et pauvreté", _pib_regions_hab())]


def table_pib_regions() -> pd.DataFrame:
    p = _releve("pib-grandes-regions-2013-2016")
    return pd.DataFrame({
        "Grande région": p["region"],
        "PIB 2013 (millions de dinars)": p["pib_2013_MD"],
        "Part 2013 (%)": p["part_2013"],
        "PIB 2016 (millions de dinars)": p["pib_2016_MD"],
        "Part 2016 (%)": p["part_2016"],
        "PIB par habitant 2013 (dinars)": p["pib_hab_2013_DT"].astype("Int64"),
        "PIB par habitant 2016 (dinars)": p["pib_hab_2016_DT"].astype("Int64"),
        "Taux de pauvreté 2015 (%)": p["pauvrete_2015_pct"],
        "source": p["cle"]})


def _pop_gouvernorats() -> plt.Figure:
    figtools.apply_lang_font()
    g = _releve("population-gouvernorats-2024").sort_values("population")
    fig, ax = plt.subplots(figsize=(8.0, 6.6))
    y = range(len(g))
    ax.barh(list(y), g["population"] / 1e3, color=[COUL_REGION[r] for r in g["grande_region"]],
            height=0.7)
    for v, val in zip(y, g["population"]):
        ax.annotate(_nombre(val / 1e3, 0), xy=(val / 1e3, v), xytext=(3, 0),
                    textcoords="offset points", va="center", fontsize=7, color=GRIS)
    ax.set_yticks(list(y))
    ax.set_yticklabels(g["gouvernorat"], fontsize=8)
    ax.set_xlabel(figtools.fig_text("milliers d'habitants"), fontsize=9)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=COUL_REGION[r], label=r) for r in REGIONS], frameon=False,
              fontsize=7.5, loc="lower right", title=figtools.fig_text("Grande région"),
              title_fontsize=8)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def _pop_regions() -> plt.Figure:
    figtools.apply_lang_font()
    g = _releve("population-gouvernorats-2024")
    s = g.groupby("grande_region")["population"].sum().reindex(REGIONS)
    s = 100 * s / s.sum()
    s = s.sort_values()
    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    ax.barh(list(s.index), s.values, color=[COUL_REGION[r] for r in s.index], height=0.6)
    for r, v in s.items():
        ax.annotate(_nombre(v, 1), xy=(v, r), xytext=(3, 0), textcoords="offset points",
                    va="center", fontsize=7.5, color=GRIS)
    ax.set_xlabel(figtools.fig_text("% de la population recensée"), fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8.5)
    fig.tight_layout()
    return fig


def vues_population_gouvernorats():
    return [("Par gouvernorat", _pop_gouvernorats()), ("Par grande région", _pop_regions())]


def table_population_gouvernorats() -> pd.DataFrame:
    g = _releve("population-gouvernorats-2024")
    return pd.DataFrame({
        "Code": g["code_gouvernorat"], "Gouvernorat": g["gouvernorat"],
        "Grande région (INS, 2021)": g["grande_region"],
        "Population au recensement de 2024 (habitants)": g["population"],
        "Part de la population (%, calculée)": (100 * g["population"] / g["population"].sum()).round(2),
        "source": g["cle"]})
