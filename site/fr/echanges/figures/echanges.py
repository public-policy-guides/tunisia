"""Figures du livre *Les échanges extérieurs*.

    from figures import echanges as ech
    ech.vues_echanges() ; ech.table_echanges()

Série `echanges-rapprochement` (tunisia-data) : trois familles de chiffres, jamais fondues —
comptes nationaux de l'INS (biens et services ; biens seuls), statistiques douanières (INS,
Annuaire ; BCT, rapport annuel), balance des paiements de la BCT (MBP6, 2023-2024). Chaque
famille a son périmètre : la balance des paiements compte le travail à façon net, en service ;
la douane et les comptes nationaux l'enregistrent en brut.
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "scripts"))
import figtools  # noqa: E402

PERIMETRES = [("biens et services", "Comptes nationaux, biens et services", "#0b4f6c", "-"),
              ("biens", "Comptes nationaux, biens", "#2d8c6f", "-"),
              ("biens, douane (FOB / CAF)", "Douane (INS)", "#c0862b", "--"),
              ("biens et services, balance des paiements (MBP6)", "Balance des paiements, biens et services", "#bf3989", ":")]


def donnees():
    d = figtools.series("echanges-rapprochement")
    d = d[~d["source"].str.startswith("BCT, Rapport annuel 2024, tableau 3-2")]  # relais du chiffre douanier de l'INS
    return d


def _vue(flux: str) -> plt.Figure:
    figtools.apply_lang_font()
    d = donnees()
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    for per, lib, couleur, style in PERIMETRES:
        s = d[(d["flux"] == flux) & (d["perimetre"] == per)].sort_values("annee")
        if len(s):
            ax.plot(s["annee"], s["valeur_md"], style, marker="o", ms=3, color=couleur, label=figtools.fig_text(lib))
    ax.set_title(figtools.fig_text(f"{flux.capitalize()} selon trois familles de chiffres"), fontsize=10.5)
    ax.set_ylabel(figtools.fig_text("millions de dinars courants"), fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)
    ax.legend(fontsize=7.5, framealpha=0.9)
    fig.tight_layout()
    return fig


def donnees_pib():
    """`donnees()` avec le PIB courant de la même base que le chiffre : les comptes nationaux
    au PIB de la base qu'imprime leur édition (base 1997 jusqu'en 2014, base 2015 ensuite) ; la
    douane et la balance des paiements, qui n'ont pas de base, au PIB de la base des comptes
    nationaux de la même année, pour que les trois familles d'une année partagent un dénominateur."""
    import re
    d = donnees().copy()
    cache = pd.read_csv(PIB_CACHE)
    par_base = {(b, int(a)): float(v) for b, a, v in zip(cache["base"], cache["annee"], cache["pib_MD"])}
    base_cn = {}
    for a, src in zip(d["annee"], d["source"]):
        m = re.search(r"\((base \d{4})\)", src)
        if m:
            base_cn[int(a)] = m.group(1)
    bases, pibs = [], []
    for a in d["annee"]:
        b = base_cn.get(int(a))
        v = par_base.get((b, int(a)))
        bases.append(b if v is not None else None)
        pibs.append(v)
    d["base_pib"], d["pib_md"] = bases, pibs
    d["pct_pib"] = [round(100 * x / p, 1) if p else None for x, p in zip(d["valeur_md"], d["pib_md"])]
    return d


def _vue_pib(flux: str) -> plt.Figure:
    """Part du PIB, un segment par base du PIB : aucun trait ne relie deux bases."""
    figtools.apply_lang_font()
    d = donnees_pib().dropna(subset=["pct_pib"])
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    for per, lib, couleur, style in PERIMETRES:
        s = d[(d["flux"] == flux) & (d["perimetre"] == per)].sort_values("annee")
        premier = True
        for _b, g in s.groupby("base_pib", sort=False):
            g = g.sort_values("annee")
            ax.plot(g["annee"], g["pct_pib"], style, marker="o", ms=3, color=couleur,
                    label=figtools.fig_text(lib) if premier else None)
            premier = False
    ax.axvline(2014.5, color=GRIS, ls=":", lw=0.9)
    ax.annotate(figtools.fig_text("PIB base 1997 | base 2015"), xy=(2014.5, ax.get_ylim()[1]), xytext=(4, -10),
                textcoords="offset points", fontsize=7.5, color=GRIS)
    ax.set_title(figtools.fig_text(f"{flux.capitalize()} selon trois familles de chiffres, en part du PIB"), fontsize=10.5)
    ax.set_ylabel(figtools.fig_text("% du PIB courant de la même base"), fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)
    ax.xaxis.get_major_locator().set_params(integer=True)
    ax.legend(fontsize=7.5, loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=2, frameon=False)
    fig.tight_layout()
    return fig


def vues_echanges():
    return [("Exportations", _vue("exportations")), ("Importations", _vue("importations")),
            ("Exportations, % du PIB", _vue_pib("exportations")), ("Importations, % du PIB", _vue_pib("importations"))]


def table_echanges():
    d = donnees_pib()
    return d[["annee", "flux", "source", "perimetre", "valeur_md", "ecart_pct", "base_pib", "pib_md", "pct_pib",
              "note"]].rename(
        columns={"annee": "Année", "flux": "Flux", "source": "Source", "perimetre": "Périmètre",
                 "valeur_md": "Valeur (MD)", "ecart_pct": "Écart aux comptes nationaux (%)",
                 "base_pib": "Base du PIB", "pib_md": "PIB courant (MD)", "pct_pib": "% du PIB (calculé)",
                 "note": "Note"})


# =====================================================================================
# Chapitres « Le commerce de marchandises », « La balance des paiements » et « Le dinar »
#
# D'OÙ VIENNENT LES DONNÉES. Relevés du dossier `releves/` du volume, copiés de l'entrepôt
# tunisia-data (fichiers `data/processed/...` nommés dans docs/notes/sources-volume-echanges.md),
# chaque ligne avec sa clé de citation (colonne `cle`) ou son édition :
# - commerce extérieur par régime, 1998-2023 (INS, Annuaire statistique, tableau 14.2) ;
# - balance des paiements avant le MBP5, 1978-1996 (rapports annuels de la BCT) ;
# - balance des paiements MBP5, 1994-2021 (publication annuelle de la BCT, annexes) ;
# - balance des paiements MBP6, 2019-2024 (même publication, éditions 2022 à 2024) ;
# - cours du dinar contre le dollar, 1960-2025 (Banque mondiale, WDI).
# Aucun montant n'est déflaté : ce sont des agrégats (convention du guide). Les parts du PIB
# sont calculées ici, par segment de base, jamais d'un trait continu.
# =====================================================================================
import pandas as pd  # noqa: E402

from ppg_core.quarto import figure_series  # noqa: E402

RELEVES = Path(__file__).resolve().parents[1] / "releves"
PIB_CACHE = Path(__file__).resolve().parents[4] / "data" / "seriescache" / "pib-courant-par-base.csv"
GRIS = "#57606a"
C_RA, C_MBP5, C_MBP6 = "#c0862b", "#0b4f6c", "#bf3989"
C_GEN, C_OFF = "#2d8c6f", "#0b4f6c"
SEGMENTS_PIB = [("base 1983", 1992, 1996), ("base 1997", 1997, 2009), ("base 2015", 2010, 2024)]


def _releve(nom: str) -> pd.DataFrame:
    return pd.read_csv(RELEVES / f"{nom}.csv")


def _provenance() -> None:
    figtools.register_provenance(
        "echanges-commerce-regime", titre="Exportations et importations de biens par régime, 1998-2023",
        sources=["ins-annuaire"], unite="millions de dinars courants",
        perimetre=("INS, Annuaire statistique, tableau 14.2, lignes « Ensemble des Produits », "
                   "« régime général » et « régime off shore » ; dernière édition qui imprime l'année"),
        caveats=("L'annuaire ne définit pas les deux régimes ; libellé arabe « régime non résident ». "
                 "Années 2004 et 2005 révisées sur le seul régime off shore ; 1998-2003 non réimprimées "
                 "après cette révision : deux segments."))
    figtools.register_provenance(
        "echanges-bdp-ra-1978-1996", titre="Balance des paiements avant le MBP5 : solde des paiements courants et revenus du travail, 1978-1996",
        sources=["bct-ra-1982", "bct-ra-1984", "bct-ra-1985", "bct-ra-1986", "bct-ra-1988", "bct-ra-1989",
                 "bct-ra-1990", "bct-ra-1992", "bct-ra-1994", "bct-ra-1995", "bct-ra-1996"],
        unite="millions de dinars courants",
        perimetre="rapports annuels de la BCT, tableau des principaux soldes et des principales recettes courantes ; édition la plus récente",
        caveats="Présentation antérieure au MBP5, rubriques changeantes ; sans raccord au MBP5.")
    figtools.register_provenance(
        "echanges-bdp-mbp5", titre="Balance des paiements, présentation MBP5, 1994-2021",
        sources=["bct-balance-paiements"], unite="millions de dinars courants",
        perimetre="annexes des éditions 1997 à 2021 de la publication annuelle de la BCT ; édition la plus récente",
        caveats="Marchandises FOB en brut, travail à façon compris ; ne se chaîne pas avec le MBP6.")
    figtools.register_provenance(
        "echanges-bdp-mbp6", titre="Balance des paiements, présentation MBP6, 2019-2024",
        sources=["bct-bdp-2022", "bct-bdp-2023", "bct-bdp-2024"], unite="millions de dinars courants",
        perimetre="tableaux de la balance des paiements, éditions 2022 à 2024 ; édition la plus récente",
        caveats="Travail à façon net, en services ; ne se chaîne pas avec le MBP5.")
    figtools.register_provenance(
        "echanges-pib-par-base", titre="PIB aux prix courants par base, 1992-2024",
        sources=["ins-cnat-2015"], unite="millions de dinars courants",
        perimetre="bases 1983 (1992-1996), 1997 (1997-2009) et 2015 (2010-2024), sans raccord",
        caveats="Voir l'annexe sur le PIB.")


_provenance()


def pib_par_base() -> dict[int, tuple[str, float]]:
    d = pd.read_csv(PIB_CACHE)
    out = {}
    for base, debut, fin in SEGMENTS_PIB:
        s = d[(d["base"] == base) & d["annee"].between(debut, fin)]
        out.update({int(a): (base, float(v)) for a, v in zip(s["annee"], s["pib_MD"])})
    return out


def _seg(annees, valeurs, debut, fin):
    return [v if debut <= a <= fin and pd.notna(v) else None for a, v in zip(annees, valeurs)]


def _vline(ax, x, texte):
    ax.axvline(x, color=GRIS, ls="--", lw=1)
    ax.annotate(figtools.fig_text(texte), xy=(x, ax.get_ylim()[1]), xytext=(4, -12),
                textcoords="offset points", fontsize=7.5, color=GRIS)


def _style(fig, couleurs, styles=None):
    ax = fig.axes[0]
    for i, ligne in enumerate(ax.lines):
        ligne.set_color(couleurs[i % len(couleurs)])
        if styles:
            ligne.set_linestyle(styles[i % len(styles)])
    ax.legend(frameon=False, fontsize="small")
    ax.spines[["top", "right"]].set_visible(False)
    return fig


# --- Commerce par régime ----------------------------------------------------------------
def commerce_regime() -> pd.DataFrame:
    return _releve("commerce-regime-1998-2023")


def _regime_flux(flux: str) -> plt.Figure:
    figtools.apply_lang_font()
    c = commerce_regime()
    c = c[c["flux"] == flux].sort_values("annee")
    a = c["annee"].tolist()
    g, o = (c["regime_general_md"] / 1e3).tolist(), (c["regime_off_shore_md"] / 1e3).tolist()
    fig = figure_series(a, {"régime général, 1998-2003": _seg(a, g, 1998, 2003),
                            "régime général, 2004-2023": _seg(a, g, 2004, 2023),
                            "régime off shore, 1998-2003": _seg(a, o, 1998, 2003),
                            "régime off shore, 2004-2023": _seg(a, o, 2004, 2023)},
                        xlabel="", ylabel=figtools.fig_text("milliards de dinars courants"))
    _style(fig, [C_GEN, C_GEN, C_OFF, C_OFF], ["-", "-", "--", "--"])
    _vline(fig.axes[0], 2003.5, "révision de 2004")
    return fig


def _regime_soldes() -> plt.Figure:
    figtools.apply_lang_font()
    c = commerce_regime().pivot(index="annee", columns="flux")
    a = c.index.tolist()
    sg = ((c["regime_general_md"]["exportations"] - c["regime_general_md"]["importations"]) / 1e3).tolist()
    so = ((c["regime_off_shore_md"]["exportations"] - c["regime_off_shore_md"]["importations"]) / 1e3).tolist()
    fig = figure_series(a, {"régime général, 1998-2003": _seg(a, sg, 1998, 2003),
                            "régime général, 2004-2023": _seg(a, sg, 2004, 2023),
                            "régime off shore, 1998-2003": _seg(a, so, 1998, 2003),
                            "régime off shore, 2004-2023": _seg(a, so, 2004, 2023)},
                        xlabel="", ylabel=figtools.fig_text("milliards de dinars courants"))
    _style(fig, [C_GEN, C_GEN, C_OFF, C_OFF], ["-", "-", "--", "--"])
    fig.axes[0].axhline(0, color=GRIS, lw=0.8)
    _vline(fig.axes[0], 2003.5, "révision de 2004")
    return fig


def commerce_regime_pib() -> pd.DataFrame:
    """`commerce_regime()` avec le PIB du segment de base (`pib_par_base`) et les parts du PIB."""
    c = commerce_regime().copy()
    pib = pib_par_base()
    c["base_pib"] = [pib.get(int(a), (None, None))[0] for a in c["annee"]]
    c["pib_md"] = [pib.get(int(a), (None, None))[1] for a in c["annee"]]
    for col in ("ensemble", "regime_general", "regime_off_shore"):
        c[f"{col}_pct"] = [round(100 * v / p, 1) if p else None for v, p in zip(c[f"{col}_md"], c["pib_md"])]
    return c


def _regime_pib() -> plt.Figure:
    figtools.apply_lang_font()
    c = commerce_regime_pib().dropna(subset=["pib_md"]).sort_values("annee")
    a = sorted(c["annee"].astype(int).unique())
    coupures = [(1998, 2003), (2004, 2009), (2010, 2023)]  # révision de 2004 ; base du PIB en 2010
    courbes, couleurs, styles = {}, [], []
    for flux, ls in (("exportations", "-"), ("importations", "--")):
        for reg, col, coul in (("régime général", "regime_general_pct", C_GEN),
                               ("régime off shore", "regime_off_shore_pct", C_OFF)):
            s = c[c["flux"] == flux].set_index("annee")[col]
            v = [s.get(x) for x in a]
            for i, (d0, d1) in enumerate(coupures):
                courbes[f"{flux}, {reg}" if i == 0 else f"_{flux}{reg}{i}"] = _seg(a, v, d0, d1)
                couleurs.append(coul)
                styles.append(ls)
    fig = figure_series(a, courbes, xlabel="", ylabel=figtools.fig_text("% du PIB courant"))
    ax = fig.axes[0]
    for ligne, coul, ls in zip(ax.lines, couleurs, styles):
        ligne.set_color(coul)
        ligne.set_linestyle(ls)
    vis = [l for l in ax.lines if not l.get_label().startswith("_")]
    ax.legend(vis, [l.get_label() for l in vis], frameon=False, fontsize="small",
              loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=2)
    ax.spines[["top", "right"]].set_visible(False)
    _vline(ax, 2003.5, "révision de 2004")
    _vline(ax, 2009.5, "PIB base 2015")
    fig.tight_layout()
    return fig


def vues_commerce_regime():
    return [("Exportations", _regime_flux("exportations")), ("Importations", _regime_flux("importations")),
            ("Solde (exportations − importations)", _regime_soldes()), ("Part du PIB", _regime_pib())]


def table_commerce_regime() -> pd.DataFrame:
    c = commerce_regime_pib()
    return c[["annee", "flux", "ensemble_md", "regime_general_md", "regime_off_shore_md",
              "part_off_shore_pct", "base_pib", "pib_md", "ensemble_pct", "regime_general_pct",
              "regime_off_shore_pct", "edition"]].rename(columns={
        "annee": "Année", "flux": "Flux", "ensemble_md": "Ensemble (MD)",
        "regime_general_md": "Régime général (MD)", "regime_off_shore_md": "Régime off shore (MD)",
        "part_off_shore_pct": "Part off shore (%, calculée)", "base_pib": "Base du PIB",
        "pib_md": "PIB courant (MD)", "ensemble_pct": "Ensemble (% du PIB, calculé)",
        "regime_general_pct": "Régime général (% du PIB, calculé)",
        "regime_off_shore_pct": "Régime off shore (% du PIB, calculé)", "edition": "Édition de l'annuaire"})


# --- Solde courant ----------------------------------------------------------------------
def solde_courant() -> pd.DataFrame:
    ra = _releve("bdp-ra-1978-1996")
    ra = ra[ra["poste"] == "paiements_courants"][["annee", "valeur_md", "cle"]].assign(
        presentation="rapports annuels (avant MBP5)")
    m5 = _releve("bdp-mbp5-1994-2021").dropna(subset=["solde_courant"])
    m5 = m5[["annee", "solde_courant", "edition_bct"]].rename(columns={"solde_courant": "valeur_md"})
    m5 = m5.assign(cle="bct-balance-paiements", presentation="MBP5").drop(columns="edition_bct")
    m6 = _releve("bdp-mbp6-2019-2024")
    m6 = m6[m6["poste"] == "compte_courant"][["annee", "soldes_md", "cle"]].rename(
        columns={"soldes_md": "valeur_md"}).assign(presentation="MBP6")
    d = pd.concat([ra, m5, m6], ignore_index=True)
    pib = pib_par_base()
    d["base_pib"] = [pib.get(int(a), (None, None))[0] for a in d["annee"]]
    d["pct_pib"] = [round(100 * v / pib[int(a)][1], 1) if int(a) in pib else None
                    for a, v in zip(d["annee"], d["valeur_md"])]
    return d


def _courbes_presentations(d: pd.DataFrame, col: str, div: float = 1.0):
    a = list(range(int(d["annee"].min()), int(d["annee"].max()) + 1))
    courbes = {}
    for pres, lib in [("rapports annuels (avant MBP5)", "rapports annuels de la BCT, 1978-1996"),
                      ("MBP5", "MBP5, 1994-2021"), ("MBP6", "MBP6, 2019-2024")]:
        s = d[d["presentation"] == pres].set_index("annee")[col]
        courbes[lib] = [None if (x not in s.index or pd.isna(s[x])) else s[x] / div for x in a]
    return a, courbes


def _solde_niveaux() -> plt.Figure:
    figtools.apply_lang_font()
    a, c = _courbes_presentations(solde_courant(), "valeur_md", 1e3)
    fig = figure_series(a, c, xlabel="", ylabel=figtools.fig_text("milliards de dinars courants"))
    _style(fig, [C_RA, C_MBP5, C_MBP6], ["-", "-", ":"])
    fig.axes[0].axhline(0, color=GRIS, lw=0.8)
    return fig


def _solde_pib() -> plt.Figure:
    figtools.apply_lang_font()
    d = solde_courant().dropna(subset=["pct_pib"])
    a = list(range(int(d["annee"].min()), int(d["annee"].max()) + 1))
    courbes = {}
    for pres, lib in [("rapports annuels (avant MBP5)", "rapports annuels"), ("MBP5", "MBP5"), ("MBP6", "MBP6")]:
        for base, debut, fin in SEGMENTS_PIB:
            s = d[(d["presentation"] == pres) & (d["base_pib"] == base)].set_index("annee")["pct_pib"]
            if len(s):
                courbes[f"{lib}, PIB {base}"] = [s.get(x) if debut <= x <= fin else None for x in a]
    fig = figure_series(a, courbes, xlabel="", ylabel=figtools.fig_text("% du PIB"))
    coul = {"rapports": C_RA, "MBP5": C_MBP5, "MBP6": C_MBP6}
    ax = fig.axes[0]
    for ligne, lib in zip(ax.lines, courbes):
        ligne.set_color(coul[lib.split(",")[0].split(" ")[0]])
        if "MBP6" in lib:
            ligne.set_linestyle(":")
    ax.legend(frameon=False, fontsize="x-small", ncol=2)
    ax.axhline(0, color=GRIS, lw=0.8)
    for x in (1996.5, 2009.5):
        _vline(ax, x, "changement de base du PIB")
    return fig


def vues_solde_courant():
    return [("Milliards de dinars", _solde_niveaux()), ("Part du PIB", _solde_pib())]


def table_solde_courant() -> pd.DataFrame:
    return solde_courant().rename(columns={
        "annee": "Année", "valeur_md": "Solde courant (MD)", "presentation": "Présentation",
        "cle": "Source", "base_pib": "Base du PIB", "pct_pib": "% du PIB (calculé)"})


# --- Envois de fonds --------------------------------------------------------------------
def envois() -> pd.DataFrame:
    ra = _releve("bdp-ra-1978-1996")
    ra = ra[ra["poste"] == "revenus_travail"][["annee", "valeur_md", "libelle_imprime", "cle"]].assign(
        presentation="rapports annuels (avant MBP5)")
    m5 = _releve("bdp-mbp5-1994-2021")[["annee", "economies_sur_salaires"]].rename(
        columns={"economies_sur_salaires": "valeur_md"}).assign(
        libelle_imprime="Economies sur salaires", cle="bct-balance-paiements", presentation="MBP5")
    m6 = _releve("bdp-mbp6-2019-2024")
    m6 = m6[m6["poste"] == "envois_de_fonds"][["annee", "credits_md", "libelle", "cle"]].rename(
        columns={"credits_md": "valeur_md", "libelle": "libelle_imprime"}).assign(presentation="MBP6")
    d = pd.concat([ra, m5, m6], ignore_index=True)
    pib = pib_par_base()
    d["base_pib"] = [pib.get(int(a), (None, None))[0] for a in d["annee"]]
    d["pct_pib"] = [round(100 * v / pib[int(a)][1], 1) if int(a) in pib else None
                    for a, v in zip(d["annee"], d["valeur_md"])]
    return d


def _envois_niveaux() -> plt.Figure:
    figtools.apply_lang_font()
    d = envois()
    a = list(range(1978, 2025))
    courbes = {}
    for pres, lib in [("rapports annuels (avant MBP5)", "économies sur salaires, puis revenus du travail, 1978-1986"),
                      ("MBP5", "MBP5 : économies sur salaires, 1994-2021"),
                      ("MBP6", "MBP6 : envois de fonds des travailleurs, 2019-2024")]:
        s = d[d["presentation"] == pres].set_index("annee")["valeur_md"]
        courbes[lib] = [s.get(x) / 1e3 if x in s.index else None for x in a]
    fig = figure_series(a, courbes, xlabel="", ylabel=figtools.fig_text("milliards de dinars courants"))
    return _style(fig, [C_RA, C_MBP5, C_MBP6], ["-", "-", ":"])


def _envois_pib() -> plt.Figure:
    figtools.apply_lang_font()
    d = envois().dropna(subset=["pct_pib"])
    a = list(range(1994, 2025))
    courbes = {}
    for pres, lib in [("MBP5", "MBP5"), ("MBP6", "MBP6")]:
        for base, debut, fin in SEGMENTS_PIB:
            s = d[(d["presentation"] == pres) & (d["base_pib"] == base)].set_index("annee")["pct_pib"]
            if len(s):
                courbes[f"{lib}, PIB {base}"] = [s.get(x) if debut <= x <= fin else None for x in a]
    fig = figure_series(a, courbes, xlabel="", ylabel=figtools.fig_text("% du PIB"))
    ax = fig.axes[0]
    for ligne, lib in zip(ax.lines, courbes):
        ligne.set_color(C_MBP6 if lib.startswith("MBP6") else C_MBP5)
        if lib.startswith("MBP6"):
            ligne.set_linestyle(":")
    ax.legend(frameon=False, fontsize="x-small")
    for x in (1996.5, 2009.5):
        _vline(ax, x, "changement de base du PIB")
    return fig


def vues_envois():
    return [("Milliards de dinars", _envois_niveaux()), ("Part du PIB", _envois_pib())]


def table_envois() -> pd.DataFrame:
    return envois().rename(columns={
        "annee": "Année", "valeur_md": "Montant (MD)", "libelle_imprime": "Libellé imprimé",
        "presentation": "Présentation", "cle": "Source", "base_pib": "Base du PIB",
        "pct_pib": "% du PIB (calculé)"})


# --- Le dinar ---------------------------------------------------------------------------
def change() -> pd.DataFrame:
    return _releve("change-dinar-usd-1960-2025")


def _change() -> plt.Figure:
    figtools.apply_lang_font()
    c = change()
    fig = figure_series(c["annee"].tolist(), {"dinars pour un dollar des États-Unis (moyenne annuelle)": c["dinar_par_usd"].tolist()},
                        xlabel="", ylabel=figtools.fig_text("dinars par dollar"))
    return _style(fig, [C_MBP5])


def vues_change():
    return [("Dinars par dollar", _change())]


def table_change() -> pd.DataFrame:
    return change()[["annee", "dinar_par_usd", "cle"]].rename(columns={
        "annee": "Année", "dinar_par_usd": "Dinars par dollar (moyenne annuelle)", "cle": "Source"})
