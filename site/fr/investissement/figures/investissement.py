"""Figures du livre *L'investissement*.

    from figures import investissement as inv

D'OÙ VIENNENT LES DONNÉES (cache `data/seriescache/`, construit depuis tunisia-data) :

- `bct-pib-emplois-long` : série rétrospective de la BCT (tableaux PL203150 et PL203180), PIB aux
  prix courants et FBCF, 1974-2024, avec la ventilation de la FBCF par agent de 1974 à 2005. La BCT
  relaie l'INS en accolant ses bases sans rétropoler (base 1983 reproduite pour 1992-1996, base 1997
  pour 1997-2009, base 2015 pour 2010-2022 ; base non établie avant 1992 et après 2022). Le taux
  d'investissement (FBCF ÷ PIB) est CALCULÉ ici, numérateur et dénominateur pris la même année dans
  la même source, donc dans la même base.
- `cnat-fbcf` : tableaux de FBCF des Comptes de la nation de l'INS, quinze éditions, base 1997
  (2005-2017) et base 2015 (2015-2025), jamais chaînées ; pour chaque base et chaque année,
  l'édition la plus récente qui l'imprime.
- `budget-desagregation-nature` : dépenses de l'État réalisées hors service de la dette, par
  nature (ministère des Finances), dont l'équipement, 1986-2025.
- `denominateurs-depenses-etat-pib` : PIB retenu par année, avec sa source et son segment de base.
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "scripts"))
import figtools  # noqa: E402
from ppg_core.quarto import figure_series  # noqa: E402

BLEU, ROSE, OCRE, VERT, VIOLET, GRIS = "#0b4f6c", "#bf3989", "#c0862b", "#2d8c6f", "#8250df", "#57606a"

SECTEURS = [("societes non financieres", "Sociétés non financières", BLEU),
            ("entreprises individuelles", "Entreprises individuelles", VIOLET),
            ("administration publique", "Administrations publiques", ROSE),
            ("menages ( logement )", "Ménages (logement)", OCRE),
            ("institutions financieres", "Institutions financières", VERT)]

# Segments de base de la série BCT (colonne `base_ins_reproduite`), pour les bandes de fond.
FONDS = {"non établie": "#f2f2f2", "base 1983": "#e8f0f5", "base 1997": "#f5ede0",
         "base 2015": "#e6f2ec"}


def _nombre(v: float, dec: int = 1) -> str:
    return f"{v:,.{dec}f}".replace(",", "\u202f").replace(".", ",")


# --------------------------------------------------------------------------------------------
# 1. Taux d'investissement et FBCF par agent, série BCT 1974-2024
# --------------------------------------------------------------------------------------------

def bct_long():
    """DataFrame annuel : PIB, FBCF et sa ventilation par agent, base reproduite, taux calculé."""
    d = figtools.series("bct-pib-emplois-long")
    p = d.pivot_table(index="annee", columns="indicateur", values="valeur_md")
    base = d[d["indicateur"] == "fbcf"].set_index("annee")["base_ins_reproduite"]
    p["base"] = base
    p = p[p["fbcf"].notna() & p["pib_prix_courants"].notna()].copy()
    p["taux_investissement_pct"] = 100 * p["fbcf"] / p["pib_prix_courants"]
    p.index = p.index.astype(int)
    return p


def _bandes(ax, p):
    """Bandes de fond par segment de base, sans légende propre (la note de lecture les dit)."""
    seg, debut = None, None
    annees = list(p.index)
    for a in annees + [None]:
        b = p.loc[a, "base"] if a is not None else None
        if b != seg:
            if seg is not None:
                ax.axvspan(debut - 0.5, prev + 0.5, color=FONDS.get(seg, "#ffffff"), zorder=0, lw=0)
                ax.text((debut + prev) / 2, 0.98, figtools.fig_text(seg), transform=ax.get_xaxis_transform(),
                        ha="center", va="top", fontsize=7, color=GRIS)
            seg, debut = b, a
        prev = a


def _taux():
    figtools.apply_lang_font()
    p = bct_long()
    fig = figure_series(list(p.index), {figtools.fig_text("FBCF ÷ PIB"): list(p["taux_investissement_pct"])},
                        xlabel="", ylabel=figtools.fig_text("% du PIB aux prix courants"),
                        titre=figtools.fig_text("Taux d'investissement (FBCF en % du PIB), 1974-2024"))
    ax = fig.axes[0]
    _bandes(ax, p)
    ax.set_ylim(0, 38)
    if ax.get_legend():
        ax.get_legend().remove()
    for a in (1982, 2010, 2024):
        v = p.loc[a, "taux_investissement_pct"]
        ax.annotate(_nombre(v), xy=(a, v), xytext=(0, 6), textcoords="offset points",
                    ha="center", fontsize=7.5, color=GRIS)
    fig.set_size_inches(8.8, 4.6)
    fig.tight_layout()
    return fig


def _agents():
    figtools.apply_lang_font()
    p = bct_long()
    p = p[p["fbcf_entreprises"].notna() & p["fbcf_menages"].notna() & p["fbcf_administration"].notna()]
    series = {figtools.fig_text(lib): list(100 * p[col] / p["fbcf"])
              for col, lib in (("fbcf_entreprises", "Entreprises"), ("fbcf_administration", "Administration"),
                               ("fbcf_menages", "Ménages"))}
    fig = figure_series(list(p.index), series, xlabel="", ylabel=figtools.fig_text("% de la FBCF totale"),
                        titre=figtools.fig_text("Part de chaque agent dans la FBCF, 1974-2005"))
    fig.set_size_inches(8.8, 4.6)
    fig.tight_layout()
    return fig


def vues_taux():
    return [("Taux d'investissement", _taux()), ("Par agent, 1974-2005", _agents())]


def table_taux():
    import pandas as pd
    p = bct_long()
    return pd.DataFrame({
        "Année": p.index,
        "Base de l'INS reproduite": p["base"].values,
        "PIB (MD courants)": p["pib_prix_courants"].values,
        "FBCF (MD courants)": p["fbcf"].values,
        "dont entreprises (MD)": p["fbcf_entreprises"].values,
        "dont administration (MD)": p["fbcf_administration"].values,
        "dont ménages (MD)": p["fbcf_menages"].values,
        "FBCF ÷ PIB (%, calculé)": p["taux_investissement_pct"].round(1).values,
    })


# --------------------------------------------------------------------------------------------
# 2. FBCF par secteur institutionnel, INS 2005-2025
# --------------------------------------------------------------------------------------------

def _fbcf_ins(famille: str = "secteur_institutionnel"):
    d = figtools.series("cnat-fbcf")
    return d[d["famille"] == famille].sort_values("edition").groupby(["base", "annee", "cle"]).tail(1)


def fbcf():
    d = _fbcf_ins()
    return {base: {lib: {int(r.annee): float(r.valeur_md) for r in g[g["cle"] == cle].itertuples()}
                   for cle, lib, _ in SECTEURS} for base, g in d.groupby("base")}


def _lignes() -> plt.Figure:
    figtools.apply_lang_font()
    f = fbcf()
    fig, ax = plt.subplots(figsize=(8.8, 4.8))
    for base, style in (("base 1997", "--"), ("base 2015", "-")):
        for cle, lib, couleur in SECTEURS:
            pts = f.get(base, {}).get(lib, {})
            if pts:
                ans = sorted(pts)
                ax.plot(ans, [pts[a] for a in ans], style, marker="o", ms=2.5, color=couleur,
                        label=figtools.fig_text(lib) if base == "base 2015" else None)
    ax.set_title(figtools.fig_text("FBCF par secteur institutionnel, base 1997 (tirets) et base 2015"), fontsize=10.5)
    ax.set_ylabel(figtools.fig_text("millions de dinars courants"), fontsize=9)
    ax.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(2))
    ax.xaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter("%d"))
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)
    ax.legend(fontsize=7.5, framealpha=0.9)
    fig.tight_layout()
    return fig


def _parts_2015() -> plt.Figure:
    """Part de chaque secteur dans la FBCF totale, base 2015 (calculée dans chaque édition retenue)."""
    figtools.apply_lang_font()
    d = _fbcf_ins()
    d = d[d["base"] == "base 2015"]
    # tri par année : `_fbcf_ins` rend les lignes dans l'ordre des éditions (sinon zigzag)
    tot = d[d["cle"] == "total general"].set_index("annee")["valeur_md"].sort_index()
    series = {}
    for cle, lib, _ in SECTEURS:
        s = d[d["cle"] == cle].set_index("annee")["valeur_md"]
        series[figtools.fig_text(lib)] = list((100 * s / tot).reindex(tot.index))
    fig = figure_series([int(a) for a in tot.index], series, xlabel="",
                        ylabel=figtools.fig_text("% de la FBCF totale"),
                        titre=figtools.fig_text("Part de chaque secteur dans la FBCF, base 2015"))
    fig.axes[0].legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=3, frameon=False, fontsize=8)
    fig.set_size_inches(8.8, 4.9)
    fig.tight_layout()
    return fig


PIB_CACHE = Path(__file__).resolve().parents[4] / "data" / "seriescache" / "pib-courant-par-base.csv"


def pib_par_base() -> dict[tuple[str, int], float]:
    """{(base, année): PIB aux prix courants (MD)} de l'INS, bases 1997 (1997-2017) et 2015 (2010-2025),
    jamais chaînées : chaque FBCF se rapporte au PIB de sa propre base."""
    import pandas as pd
    d = pd.read_csv(PIB_CACHE)
    d = d[d["base"].isin(["base 1997", "base 2015"])]
    return {(b, int(a)): float(v) for b, a, v in zip(d["base"], d["annee"], d["pib_MD"])}


def _lignes_pib() -> plt.Figure:
    """FBCF par secteur en % du PIB courant de la même base ; années sans PIB de la base : non tracées."""
    figtools.apply_lang_font()
    f = fbcf()
    pib = pib_par_base()
    fig, ax = plt.subplots(figsize=(8.8, 4.8))
    for base, style in (("base 1997", "--"), ("base 2015", "-")):
        for cle, lib, couleur in SECTEURS:
            pts = {a: 100 * v / pib[(base, a)] for a, v in f.get(base, {}).get(lib, {}).items() if (base, a) in pib}
            if pts:
                ans = sorted(pts)
                ax.plot(ans, [pts[a] for a in ans], style, marker="o", ms=2.5, color=couleur,
                        label=figtools.fig_text(lib) if base == "base 2015" else None)
    ax.set_title(figtools.fig_text("FBCF par secteur institutionnel en part du PIB, base 1997 (tirets) et base 2015"),
                 fontsize=10.5)
    ax.set_ylabel(figtools.fig_text("% du PIB courant de la même base"), fontsize=9)
    ax.set_ylim(0, None)
    ax.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(2))
    ax.xaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter("%d"))
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=3, frameon=False, fontsize=8)
    fig.tight_layout()
    return fig


def vues_fbcf():
    return [("Par secteur", _lignes()), ("Parts, base 2015", _parts_2015()), ("En % du PIB", _lignes_pib())]


def table_fbcf():
    import pandas as pd
    f = fbcf()
    pib = pib_par_base()
    return pd.DataFrame([{"Base": b, "Secteur": lib, "Année": a, "FBCF (MD courants)": v,
                          "PIB courant de la même base (MD)": pib.get((b, a)),
                          "Part du PIB (%, calculée)": round(100 * v / pib[(b, a)], 2) if (b, a) in pib else None}
                         for b, secteurs in f.items() for lib, pts in secteurs.items() for a, v in sorted(pts.items())])


def _fr(x):
    return f"{x:,.1f}".replace(",", "\u202f").replace(".", ",")


def table_entreprises_publiques(annees=(2005, 2010, 2015, 2017, 2019, 2020, 2021, 2023, 2025)) -> str:
    """Tableau markdown : sociétés non financières, entreprises publiques et sociétés privées, par base."""
    d = _fbcf_ins()
    v = {(r.base, r.cle, int(r.annee)): float(r.valeur_md) for r in d.itertuples()}
    lignes = ["| Base | Année | Sociétés non financières<br>(MD) | dont entreprises publiques<br>(MD) "
              "| dont sociétés privées<br>(MD) | Part des entreprises publiques<br>(%, calculée) |",
              "|---|--:|--:|--:|--:|--:|"]
    for base in ("base 1997", "base 2015"):
        for a in annees:
            k = (base, "societes non financieres", a)
            if k not in v:
                continue
            snf, ep, sp = v[k], v[(base, "entreprises publiques", a)], v[(base, "societes privees", a)]
            lignes.append(f"| {base} | {a} | {_fr(snf)} | {_fr(ep)} | {_fr(sp)} | {_fr(100 * ep / snf)} |")
    return "\n".join(lignes)


def table_branches(annees=(2015, 2019, 2020, 2023, 2025)) -> str:
    """Tableau markdown : FBCF par branche, base 2015, édition la plus récente qui imprime l'année."""
    d = _fbcf_ins("branche")
    d = d[d["base"] == "base 2015"]
    ordre = d.sort_values(["edition", "rang"]).drop_duplicates("cle", keep="last").sort_values("rang")
    v = {(r.cle, int(r.annee)): float(r.valeur_md) for r in d.itertuples()}
    tot = {a: v[("total general", a)] for a in annees}
    lignes = ["| Branche | " + " | ".join(str(a) for a in annees) + " | Part en 2025<br>(%, calculée) |",
              "|---|" + "--:|" * (len(annees) + 1)]
    for r in ordre.itertuples():
        lib = ("— " if int(r.retrait) > 2 else "") + r.libelle
        if r.cle in ("activites marchandes", "activites non marchandes", "total general"):
            lib = f"**{lib}**"
        cells = [(_fr(v[(r.cle, a)]) if (r.cle, a) in v else "") for a in annees]
        part = _fr(100 * v[(r.cle, 2025)] / tot[2025]) if (r.cle, 2025) in v else ""
        lignes.append(f"| {lib} | " + " | ".join(cells) + f" | {part} |")
    return "\n".join(lignes)


def table_apu_domaine(annees=range(2015, 2024)) -> str:
    """Tableau markdown : FBCF des administrations publiques par domaine (base 2015), édition la plus récente
    qui imprime l'année ; lignes dans l'ordre imprimé par l'INS, « dont » en retrait."""
    d = figtools.series("cnat-fbcf")
    d = d[(d["famille"] == "apu_domaine") & (d["base"] == "base 2015")]
    d = d.sort_values("edition").groupby(["annee", "cle"]).tail(1)
    ordre = d.sort_values(["edition", "rang"]).drop_duplicates("cle", keep="last").sort_values("rang")
    ans = [a for a in annees if a in set(d["annee"].astype(int))]
    v = {(r.cle, int(r.annee)): float(r.valeur_md) for r in d.itertuples()}
    fr = lambda x: f"{x:,.1f}".replace(",", " ").replace(".", ",")
    lignes = ["| Domaine | " + " | ".join(str(a) for a in ans) + " |", "|---|" + "--:|" * len(ans)]
    for r in ordre.itertuples():
        lib = ("— " if int(r.retrait) else "") + r.libelle
        lib = f"**{lib}**" if r.cle in ("equipements collectifs des administrations publiques", "total general") else lib
        lignes.append(f"| {lib} | " + " | ".join(fr(v[(r.cle, a)]) if (r.cle, a) in v else "" for a in ans) + " |")
    return "\n".join(lignes)


# --------------------------------------------------------------------------------------------
# 3. Dépenses d'équipement de l'État, 1986-2025
# --------------------------------------------------------------------------------------------

def equipement():
    """DataFrame annuel : équipement, dépenses hors dette, PIB retenu et son segment, parts calculées."""
    b = figtools.series("budget-desagregation-nature").set_index("annee")
    den = figtools.series("denominateurs-depenses-etat-pib").set_index("annee")
    p = b[["equipement_MDT", "total_hors_dette_MDT"]].join(den[["pib_MDT", "source_pib", "base_pib"]], how="left")
    p = p[p["equipement_MDT"].notna()].copy()
    p.index = p.index.astype(int)
    p["part_depenses_pct"] = 100 * p["equipement_MDT"] / p["total_hors_dette_MDT"]
    p["part_pib_pct"] = 100 * p["equipement_MDT"] / p["pib_MDT"]
    return p


def _equipement_parts():
    figtools.apply_lang_font()
    p = equipement()
    fig = figure_series(list(p.index), {
        figtools.fig_text("en % des dépenses de l'État hors dette"): list(p["part_depenses_pct"]),
        figtools.fig_text("en % du PIB"): list(p["part_pib_pct"])},
        xlabel="", ylabel="%", titre=figtools.fig_text("Dépenses d'équipement de l'État réalisées, 1986-2025"))
    ax = fig.axes[0]
    for a, lib in ((1992, "1992"), (1997, "1997"), (2010, "2010")):
        ax.axvline(a - 0.5, color=GRIS, lw=0.8, ls=":")
    ax.axvline(2019.5, color=ROSE, lw=0.9, ls="--")
    ax.text(2019.7, 0.97, figtools.fig_text("missions (2020)"), transform=ax.get_xaxis_transform(),
            fontsize=7, color=ROSE, va="top")
    ax.set_ylim(0, None)
    fig.set_size_inches(8.8, 4.6)
    fig.tight_layout()
    return fig


def _equipement_montants():
    figtools.apply_lang_font()
    p = equipement()
    fig = figure_series(list(p.index), {figtools.fig_text("Dépenses d'équipement"): list(p["equipement_MDT"])},
                        xlabel="", ylabel=figtools.fig_text("millions de dinars courants"),
                        titre=figtools.fig_text("Dépenses d'équipement de l'État réalisées, 1986-2025"))
    fig.set_size_inches(8.8, 4.6)
    fig.tight_layout()
    return fig


def vues_equipement():
    return [("Parts", _equipement_parts()), ("Montants", _equipement_montants())]


def table_equipement():
    import pandas as pd
    p = equipement()
    return pd.DataFrame({
        "Année": p.index,
        "Équipement (MD courants)": p["equipement_MDT"].round(1).values,
        "Dépenses de l'État hors dette (MD)": p["total_hors_dette_MDT"].round(1).values,
        "Part des dépenses hors dette (%, calculée)": p["part_depenses_pct"].round(1).values,
        "PIB retenu (MD)": p["pib_MDT"].values,
        "Source et base du PIB": (p["source_pib"].astype(str) + " ; " + p["base_pib"].astype(str)).values,
        "Part du PIB (%, calculée)": p["part_pib_pct"].round(2).values,
    })


# --------------------------------------------------------------------------------------------
# 4. Ce que pèse l'investissement (présentation), 2023
# --------------------------------------------------------------------------------------------

ANNEE_POIDS = 2023


def poids():
    """FBCF par secteur en 2023 (INS, base 2015, édition 2021-2025) en % du PIB de la même édition."""
    d = _fbcf_ins()
    d = d[(d["base"] == "base 2015") & (d["annee"] == ANNEE_POIDS)]
    pib = float(figtools.series("denominateurs-depenses-etat-pib").set_index("annee").loc[ANNEE_POIDS, "pib_MDT"])
    v = {r.cle: float(r.valeur_md) for r in d.itertuples()}
    rows = [(lib, v[cle], 100 * v[cle] / pib) for cle, lib, _ in SECTEURS]
    return rows, v["total general"], pib


def _poids():
    figtools.apply_lang_font()
    rows, tot, pib = poids()
    rows = sorted(rows, key=lambda r: r[2])
    fig, ax = plt.subplots(figsize=(8.5, 3.6))
    barres = ax.barh([figtools.fig_text(r[0]) for r in rows], [r[2] for r in rows],
                     color=[c for _, _, c in sorted(SECTEURS, key=lambda s: dict((r[0], r[2]) for r in rows)[s[1]])])
    for b, r in zip(barres, rows):
        ax.annotate(f"{_nombre(r[2])} % ({_nombre(r[1], 0)} MD)", xy=(b.get_width(), b.get_y() + b.get_height() / 2),
                    xytext=(4, 0), textcoords="offset points", va="center", fontsize=7.5, color=GRIS)
    ax.set_title(figtools.fig_text(f"FBCF par secteur en {ANNEE_POIDS}, en % du PIB (total : {_nombre(100 * tot / pib)} %)"),
                 fontsize=10.5)
    ax.set_xlabel(figtools.fig_text("% du PIB aux prix courants"), fontsize=9)
    ax.set_xlim(0, max(r[2] for r in rows) * 1.45)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)
    fig.tight_layout()
    return fig


def vues_poids():
    return [("En % du PIB", _poids())]


def table_poids():
    import pandas as pd
    rows, tot, pib = poids()
    rows = rows + [("Total", tot, 100 * tot / pib)]
    return pd.DataFrame([{"Secteur": r[0], "FBCF 2023 (MD courants)": r[1], "PIB 2023 (MD courants)": pib,
                          "Part du PIB (%, calculée)": round(r[2], 2)} for r in rows])


# --------------------------------------------------------------------------------------------
# 5. Transferts en capital versés par l'administration centrale (D.9, D.92, D.99), 2015-2025
# --------------------------------------------------------------------------------------------

def transferts_capital():
    """{(code, année): (valeur, édition)} : emplois du compte de capital de S.1311, édition la plus
    récente qui imprime l'année (série tn.ins_s13_editions, valeurs lues)."""
    d = figtools.series("tn.ins_s13_editions")
    d = d[(d["secteur"] == "apu_centrale") & (d["compte"] == "Compte de capital") & (d["cote"] == "emplois")
          & d["code_scn2008"].isin(["D.9", "D.92", "D.99"])]
    eds = [c for c in d.columns if c.startswith("ed_")][::-1]
    out = {}
    for r in d.to_dict("records"):
        for e in eds:
            if r[e] == r[e]:  # non NaN
                out[(r["code_scn2008"], int(r["annee"]))] = (float(r[e]), e[3:])
                break
    return out


def table_transferts_capital() -> str:
    t = transferts_capital()
    ans = sorted({a for (_, a) in t})
    libs = (("D.92", "Aides à l'investissement (D.92)"), ("D.99", "Autres transferts en capital (D.99)"),
            ("D.9", "**Transferts en capital versés (D.9)**"))
    lignes = ["| Millions de dinars | " + " | ".join(str(a) for a in ans) + " |", "|---|" + "--:|" * len(ans)]
    for code, lib in libs:
        lignes.append(f"| {lib} | " + " | ".join(_fr(t[(code, a)][0]) if (code, a) in t else "" for a in ans) + " |")
    lignes.append("| Édition lue | " + " | ".join(t[("D.9", a)][1] for a in ans) + " |")
    return "\n".join(lignes)
