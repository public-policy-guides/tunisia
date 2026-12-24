"""Figures du livre *La consommation et les niveaux de vie*.

    from figures import consommation as co
    co.vues_conso() ; co.table_conso()

Série `cnat-produits` (tunisia-data) : tableau « dépense de consommation finale des ménages par
produit » des comptes de la nation, base 2015, aux prix courants ; pour chaque année, l'édition la
plus récente qui l'imprime. CE TABLEAU TOTALISE LA CONSOMMATION FINALE GLOBALE (ménages et
administrations publiques) : son total est égal à la ligne « consommation finale globale » des
emplois du PIB ; les services d'administration, d'enseignement et de santé y figurent. Les produits
sont regroupés ici en cinq familles ; la correction territoriale (achats des non-résidents en
Tunisie, des résidents à l'étranger) est donnée dans la table, hors des barres.
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "scripts"))
import figtools  # noqa: E402

FAMILLES = [
    ("Produits agricoles et agro-alimentaires", "#2d8c6f", ("agriculture", "industries agro-alimentaires")),
    ("Énergie et eau", "#c0862b", ("extraction petrole", "raffinage", "production et distribution")),
    ("Autres produits industriels", "#0b4f6c", ("extraction des produits miniers", "industrie du textile",
                                                "industries chimiques", "industrie dautre", "industries mecaniques",
                                                "industries diverses", "construction")),
    ("Services marchands", "#8250df", ("commerce", "transport", "hebergement", "information", "activites financieres",
                                       "autres services marchands", "autres activites des menages",
                                       "activites des organisations")),
    ("Administration, enseignement, santé", "#bf3989", ("administration publique", "enseignement", "sante")),
]


PIB_CACHE = Path(__file__).resolve().parents[4] / "data" / "seriescache" / "pib-courant-par-base.csv"


def pib_base_2015() -> dict[int, float]:
    """PIB aux prix courants, base 2015 (INS), millions de dinars, 2010-2025 : dénominateur des
    parts du PIB des séries base 2015 (même base que le numérateur)."""
    import pandas as pd
    d = pd.read_csv(PIB_CACHE)
    d = d[d["base"] == "base 2015"]
    return {int(a): float(v) for a, v in zip(d["annee"], d["pib_MD"])}


def _nombre(v: float, dec: int = 1) -> str:
    return f"{v:,.{dec}f}".replace(",", "\u202f").replace(".", ",")


def conso():
    d = figtools.series("cnat-produits")
    d = d[(d["famille"] == "consommation_menages") & (d["base"] == "base 2015")]
    d = d.sort_values("edition").groupby(["annee", "cle"]).tail(1)
    out = {}
    for an, g in d.groupby("annee"):
        v = dict(zip(g["cle"], g["valeur_md"]))
        row = {nom: sum(x for c, x in v.items() if c.startswith(pref)) for nom, _, pref in FAMILLES}
        row["Correction territoriale"] = v.get("correction terretoriale", 0.0)
        row["Ensemble (imprimé)"] = v.get("ensemble")
        out[int(an)] = row
    return out


def _barres(pct: bool = False) -> plt.Figure:
    figtools.apply_lang_font()
    c = conso()
    pib = pib_base_2015()
    ans = sorted(a for a in c if not pct or a in pib)
    div = {a: (pib[a] / 100 if pct else 1.0) for a in ans}
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    bas = [0.0] * len(ans)
    for nom, couleur, _ in FAMILLES:
        vals = [c[a][nom] / div[a] for a in ans]
        barres = ax.bar(range(len(ans)), vals, bottom=bas, color=couleur, width=0.66, label=figtools.fig_text(nom))
        for a, b, v in zip(ans, barres, vals):
            figtools.infobulle(b, f"{a} · {nom} · {_nombre(v)}" + (" % du PIB" if pct else ""))
        bas = [x + v for x, v in zip(bas, vals)]
    ax.set_xticks(range(len(ans)))
    ax.set_xticklabels([str(a) for a in ans], fontsize=8)
    ax.set_title(figtools.fig_text("Consommation finale par famille de produits"
                                   + (", en part du PIB" if pct else "")), fontsize=10.5)
    ax.set_ylabel(figtools.fig_text("% du PIB courant (base 2015)" if pct else "millions de dinars courants"), fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    if pct:
        ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=3, frameon=False)
    else:
        ax.legend(fontsize=7.5, loc="upper left", framealpha=0.9)
    fig.tight_layout()
    return fig


def vues_conso():
    return [("Par famille", _barres()), ("En % du PIB", _barres(pct=True))]


def table_conso():
    import pandas as pd
    c = conso()
    pib = pib_base_2015()
    rows = []
    for a in sorted(c):
        tot = c[a]["Ensemble (imprimé)"]
        rows.append({"Année": a, **{k: round(v, 1) if v is not None else None for k, v in c[a].items()},
                     "PIB courant, base 2015 (MD)": pib.get(a),
                     "Ensemble (% du PIB, calculé)": round(100 * tot / pib[a], 1) if tot and a in pib else None})
    return pd.DataFrame(rows)


# --- Consommation finale des ménages et des administrations (comptes de secteur) -------------
# Série `cnat-secteurs` : opération « consommation finale » (P.3), côté emplois, ménages et
# administrations publiques, édition la plus récente qui imprime l'année. Leur somme est égale,
# au dixième près, au total du tableau par produit (série `cnat-produits`).

def menages_apu():
    d = figtools.series("cnat-secteurs")
    d = d[(d["operation"] == "consommation_finale") & (d["cote"] == "emplois") & (d["secteur"].isin(["menages", "apu"]))]
    d = d.sort_values("edition").groupby(["annee", "secteur"]).tail(1)
    p = d.pivot(index="annee", columns="secteur", values="valeur").sort_index()
    t = conso()
    return {int(a): (float(p.loc[a, "menages"]), float(p.loc[a, "apu"]), t.get(int(a), {}).get("Ensemble (imprimé)"))
            for a in p.index}


def _barres_menages(pct: bool = False) -> plt.Figure:
    figtools.apply_lang_font()
    m = menages_apu()
    pib = pib_base_2015()
    ans = sorted(a for a in m if not pct or a in pib)
    div = {a: (pib[a] / 100 if pct else 1.0) for a in ans}
    u = " % du PIB" if pct else ""
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    men = [m[a][0] / div[a] for a in ans]
    apu = [m[a][1] / div[a] for a in ans]
    b1 = ax.bar(range(len(ans)), men, color="#0b4f6c", width=0.66, label=figtools.fig_text("Ménages"))
    b2 = ax.bar(range(len(ans)), apu, bottom=men, color="#bf3989", width=0.66,
                label=figtools.fig_text("Administrations publiques"))
    for a, b, v in zip(ans, b1, men):
        figtools.infobulle(b, f"{a} · ménages · {_nombre(v)}{u}")
    for a, b, v in zip(ans, b2, apu):
        figtools.infobulle(b, f"{a} · administrations · {_nombre(v)}{u}")
    tot = [m[a][2] / div[a] if m[a][2] is not None else None for a in ans]
    ax.plot(range(len(ans)), tot, "o", color="#57606a", ms=4, label=figtools.fig_text("Total du tableau par produit"))
    ax.set_xticks(range(len(ans)))
    ax.set_xticklabels([str(a) for a in ans], fontsize=8)
    ax.set_title(figtools.fig_text("Consommation finale des ménages et des administrations"
                                   + (", en part du PIB" if pct else "")), fontsize=10.5)
    ax.set_ylabel(figtools.fig_text("% du PIB courant (base 2015)" if pct else "millions de dinars courants"), fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    if pct:
        ax.legend(fontsize=7.5, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=3, frameon=False)
    else:
        ax.legend(fontsize=7.5, loc="upper left", framealpha=0.9)
    fig.tight_layout()
    return fig


def vues_menages():
    return [("Ménages et administrations", _barres_menages()), ("En % du PIB", _barres_menages(pct=True))]


def table_menages():
    import pandas as pd
    m = menages_apu()
    pib = pib_base_2015()
    pc = lambda x, a: round(100 * x / pib[a], 1) if a in pib else None
    return pd.DataFrame([{"Année": a, "Ménages (MD)": v[0], "Administrations publiques (MD)": v[1],
                          "Somme": round(v[0] + v[1], 1), "Total du tableau par produit (MD)": v[2],
                          "PIB courant, base 2015 (MD)": pib.get(a),
                          "Ménages (% du PIB, calculé)": pc(v[0], a),
                          "Administrations publiques (% du PIB, calculé)": pc(v[1], a)}
                         for a, v in sorted(m.items())])


def table_transferts_nature(annees=range(2015, 2024)) -> str:
    """Tableau markdown : transferts sociaux en nature (D.63, D.631, D.632) versés par les administrations
    publiques, dépense de consommation finale des ménages (P.3) et consommation finale effective (P.3 + D.63
    reçus), base 2015, édition la plus récente qui imprime l'année."""
    d = figtools.series("cnat-d63")
    d = d[d["base"].astype(str) == "2015"].sort_values("edition")
    s = figtools.series("cnat-secteurs")
    s = s[(s["base"].astype(str) == "2015") & (s["secteur"] == "menages") & (s["operation"] == "consommation_finale")
          & (s["cote"] == "emplois")].sort_values("edition")
    def v(df, an, **f):
        x = df[df["annee"].astype(int) == an]
        for k, val in f.items():
            x = x[x[k].fillna("").astype(str) == val]
        return float(x["valeur"].iloc[-1] if "valeur" in x else x["valeur_md"].iloc[-1]) if len(x) else None
    fr = lambda x: "" if x is None else f"{x:,.1f}".replace(",", " ").replace(".", ",")
    ans = list(annees)
    lignes = {
        "Transferts sociaux en nature reçus par les ménages (D.63)": [v(d, a, operation="transferts_sociaux_nature", cote="ressources") for a in ans],
        "— prestations sociales en nature versées par les administrations (D.631)": [v(d, a, operation="prestations_sociales_nature", cote="emplois", contrepartie="apu") for a in ans],
        "— biens et services individuels non marchands des administrations (D.632)": [v(d, a, operation="transferts_bs_individuels_non_marchands", cote="emplois", contrepartie="apu") for a in ans],
        "Dépense de consommation finale des ménages (P.3)": [v(s, a) for a in ans],
    }
    p3, d63 = lignes["Dépense de consommation finale des ménages (P.3)"], lignes["Transferts sociaux en nature reçus par les ménages (D.63)"]
    lignes["Consommation finale effective des ménages (P.3 + D.63)"] = [None if a is None or b is None else a + b for a, b in zip(p3, d63)]
    out = ["| Millions de dinars | " + " | ".join(str(a) for a in ans) + " |", "|---|" + "--:|" * len(ans)]
    for lib, vals in lignes.items():
        lib = f"**{lib}**" if lib.startswith("Consommation finale effective") else lib
        out.append(f"| {lib} | " + " | ".join(fr(x) for x in vals) + " |")
    return "\n".join(out)


# =====================================================================================
# Chapitres « La consommation finale dans les comptes », « La dépense des ménages selon
# l'enquête » et « Les prix à la consommation » (lot 4, décembre 2026).
#
# D'OÙ VIENNENT LES DONNÉES.
# - `bct-pib-emplois-long` (cache) : série rétrospective de la BCT, tableaux PL203150 et
#   PL203180, consommation privée et publique et PIB aux prix courants, 1974-2024. La BCT relaie
#   les comptes de l'INS en accolant leurs bases sans rétropoler (colonne
#   `base_ins_reproduite`) : les parts du PIB se lisent par segment de base.
# - `releves/ebcnv-*.csv` : tableaux 1 à 7 et 10 de la note de synthèse de l'INS sur l'enquête
#   de 2021 (février 2023), recopiés à la main, page citée par ligne.
# - `releves/ebcnv2021-depense-division-decile.csv` : annexe 3 de l'enquête de 2021, feuille
#   DPA_5Cfiffres, divisions et total, national et dix déciles, copiée de tunisia-data
#   (`ins-enbcnv-2021-depense-produit`), millimes convertis en dinars.
# - `ipc-longue-periode` et `bct-ipc-base2015` (cache), raccordés par `dinars_constants.ipc()`.
# - `releves/ipc-postes-2021-2025.csv` : indices par poste, base 2015, bulletin de la BCT.
# Les agrégats (consommation finale) ne sont jamais déflatés ; les dépenses par personne de
# l'enquête le sont, en dinars de `dinars_constants.ANNEE_BASE`, en regard des dinars courants.
# =====================================================================================
import pandas as pd  # noqa: E402

import dinars_constants as dc  # noqa: E402
from ppg_core.quarto import figure_series  # noqa: E402

RELEVES = Path(__file__).resolve().parents[1] / "releves"
GRIS = "#57606a"
SEGMENTS_BCT = [  # (début, fin, libellé) : base de l'INS reproduite par la BCT
    (1974, 1991, "base non établie"), (1992, 1996, "base 1983"), (1997, 2009, "base 1997"),
    (2010, 2022, "base 2015"), (2023, 2024, "base non établie")]


def _releve(nom: str) -> pd.DataFrame:
    return pd.read_csv(RELEVES / f"{nom}.csv")


def _provenance() -> None:
    figtools.register_provenance(
        "conso-ebcnv-note-synthese",
        titre="Enquête budget-consommation 2021 : dépense par personne, seuils et taux de pauvreté, 2005-2021",
        sources=["ins-ebcnv-2021-note-synthese"], unite="dinars courants par personne et par an ; %",
        perimetre="note de synthèse de l'INS, février 2023, tableaux 1 à 7 et 10, pp. 7-13",
        caveats=("Dépense d'enquête, distincte de la consommation finale des ménages des comptes de la "
                 "nation. Les seuils de 2021 sont ceux de 2015 actualisés par les prix (p. 10)."))
    figtools.register_provenance(
        "conso-ebcnv-2021-deciles",
        titre="Dépense annuelle moyenne par personne selon le produit et le décile, 2021",
        sources=["ins-ebcnv-2021-annexe3"], unite="dinars courants par personne et par an",
        perimetre="annexe 3 de l'enquête de 2021, feuille détaillée, divisions et total, colonnes des déciles",
        caveats="Unité du classeur non écrite : millimes, déduits du total national (5 468 349,59 = 5 468 dinars).")
    figtools.register_provenance(
        "conso-ipc-postes", titre="Indice des prix à la consommation par poste, base 2015, 2021-2025",
        sources=["bct-bsf"], unite="indice, base 100 en 2015",
        caveats="L'intitulé du bulletin (« base 100 = 2010 ») est périmé ; l'indice général redonne celui du rapport annuel de la BCT.")


_provenance()


# --- Longue période : consommation privée et publique en part du PIB (BCT, 1974-2024) -------

def longue() -> pd.DataFrame:
    d = figtools.series("bct-pib-emplois-long")
    d = d[d["indicateur"].isin(["pib_prix_courants", "consommation_privee", "consommation_publique"])]
    p = d.pivot(index="annee", columns="indicateur", values="valeur_md").dropna().sort_index()
    b = d[d["indicateur"] == "pib_prix_courants"].set_index("annee")["base_ins_reproduite"]
    p["privee_pct"] = 100 * p["consommation_privee"] / p["pib_prix_courants"]
    p["publique_pct"] = 100 * p["consommation_publique"] / p["pib_prix_courants"]
    p["base"] = b.reindex(p.index)
    return p


def _seg(annees, valeurs, debut, fin):
    return [v if debut <= a <= fin else None for a, v in zip(annees, valeurs)]


def _ruptures(ax):
    for x in (1991.5, 1996.5, 2009.5, 2022.5):
        ax.axvline(x, color=GRIS, ls=":", lw=0.9)


def _longue_pib() -> plt.Figure:
    figtools.apply_lang_font()
    p = longue()
    a = [int(x) for x in p.index]
    courbes = {}
    for nom, col in (("Consommation privée", "privee_pct"), ("Consommation publique", "publique_pct")):
        for i, (d0, d1, _lib) in enumerate(SEGMENTS_BCT):
            courbes[figtools.fig_text(nom) if i == 0 else f"_{nom}{i}"] = _seg(a, p[col].tolist(), d0, d1)
    fig = figure_series(a, courbes, xlabel="", ylabel=figtools.fig_text("% du PIB courant de la même base"))
    ax = fig.axes[0]
    for ligne in ax.lines:
        ligne.set_color("#0b4f6c" if "publique" not in ligne.get_label().lower() else "#bf3989")
        ligne.set_marker("")
    ax.set_ylim(0, 85)
    _ruptures(ax)
    ax.set_title(figtools.fig_text("Consommation finale privée et publique, en part du PIB"), fontsize=10.5)
    ax.legend([l for l in ax.lines if not l.get_label().startswith("_")],
              [l.get_label() for l in ax.lines if not l.get_label().startswith("_")],
              frameon=False, fontsize="small", loc="lower left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def _longue_niveaux() -> plt.Figure:
    figtools.apply_lang_font()
    p = longue()
    a = [int(x) for x in p.index]
    fig = figure_series(a, {figtools.fig_text("Consommation privée"): (p["consommation_privee"] / 1e3).tolist(),
                            figtools.fig_text("Consommation publique"): (p["consommation_publique"] / 1e3).tolist()},
                        xlabel="", ylabel=figtools.fig_text("milliards de dinars courants"))
    ax = fig.axes[0]
    for ligne, c in zip(ax.lines, ["#0b4f6c", "#bf3989"]):
        ligne.set_color(c)
        ligne.set_marker("")
    _ruptures(ax)
    ax.set_title(figtools.fig_text("Consommation finale privée et publique"), fontsize=10.5)
    ax.legend(frameon=False, fontsize="small", loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def vues_longue():
    return [("En part du PIB", _longue_pib()), ("En millions de dinars", _longue_niveaux())]


def table_longue() -> pd.DataFrame:
    p = longue()
    return pd.DataFrame({
        "Année": [int(x) for x in p.index],
        "PIB aux prix courants (MD)": p["pib_prix_courants"].values,
        "Consommation privée (MD)": p["consommation_privee"].values,
        "Consommation publique (MD)": p["consommation_publique"].values,
        "Consommation privée (% du PIB, calculé)": p["privee_pct"].round(1).values,
        "Consommation publique (% du PIB, calculé)": p["publique_pct"].round(1).values,
        "Base de l'INS reproduite par la BCT": p["base"].values})


# --- Enquête de 2021 : dépense par personne selon le décile ----------------------------

def deciles() -> pd.DataFrame:
    return _releve("ebcnv2021-depense-division-decile")


def _barres_deciles() -> plt.Figure:
    figtools.apply_lang_font()
    d = deciles()
    tot = d[d["libelle"] == "Total"].iloc[0]
    xs = [f"D{i}" for i in range(1, 11)]
    v = [float(tot[f"decile_{i:02d}"]) for i in range(1, 11)]
    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    barres = ax.bar(xs, v, color="#0b4f6c", width=0.62)
    for x, b, y in zip(xs, barres, v):
        figtools.infobulle(b, f"{x} · {_nombre(y, 0)} dinars par personne")
        ax.annotate(_nombre(y, 0), xy=(b.get_x() + b.get_width() / 2, y), xytext=(0, 3),
                    textcoords="offset points", ha="center", fontsize=7.5, color=GRIS)
    ax.axhline(float(tot["national"]), color="#bf3989", ls="--", lw=1)
    ax.annotate(figtools.fig_text(f"moyenne nationale : {_nombre(float(tot['national']), 0)}"),
                xy=(0, float(tot["national"])), xytext=(0, 4), textcoords="offset points",
                fontsize=7.5, color="#bf3989")
    ax.set_title(figtools.fig_text("Dépense annuelle moyenne par personne, par décile, 2021"), fontsize=10.5)
    ax.set_ylabel(figtools.fig_text("dinars courants par personne et par an"), fontsize=9)
    ax.set_xlabel(figtools.fig_text("décile de dépense par personne (D1 : le dixième le plus modeste)"), fontsize=8.5)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def _structure_deciles() -> plt.Figure:
    figtools.apply_lang_font()
    d = deciles()
    tot = d[d["libelle"] == "Total"].iloc[0]
    groupes = [("Alimentation et boissons non alcoolisées", "#2d8c6f", ["PRODUITS ALIMENTAIRES"]),
               ("Logement, eau, énergie", "#c0862b", ["DEPENSES LOGEMENT"]),
               ("Transport et télécommunications", "#0b4f6c", ["TRANSPORT", "TELECOMMUNICATIONS"]),
               ("Hygiène et soins", "#bf3989", ["HYGIENE"]),
               ("Autres divisions", "#8c959f", None)]
    xs = [f"D{i}" for i in range(1, 11)] + ["Ens."]
    cols = [f"decile_{i:02d}" for i in range(1, 11)] + ["national"]
    fig, ax = plt.subplots(figsize=(8.6, 4.6))
    bas = [0.0] * len(cols)
    pris = set()
    for nom, couleur, pref in groupes:
        if pref is None:
            lignes = d[(d["libelle"] != "Total") & ~d.index.isin(pris)]
        else:
            lignes = d[d["libelle"].str.startswith(tuple(pref))]
            pris |= set(lignes.index)
        parts = [100 * lignes[c].sum() / float(tot[c]) for c in cols]
        barres = ax.bar(xs, parts, bottom=bas, color=couleur, width=0.62, label=figtools.fig_text(nom))
        for x, b, y in zip(xs, barres, parts):
            figtools.infobulle(b, f"{x} · {nom} · {_nombre(y)} %")
        bas = [u + w for u, w in zip(bas, parts)]
    ax.set_ylim(0, 100)
    ax.set_ylabel(figtools.fig_text("% de la dépense par personne"), fontsize=9)
    ax.set_title(figtools.fig_text("Structure de la dépense par personne, par décile, 2021"), fontsize=10.5)
    ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=3, frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def vues_deciles():
    niveau = _barres_deciles()
    # Coupe d'une seule année (2021) : la monnaie constante n'ajoute rien à une comparaison
    # entre déciles de la même année.
    niveau.denominateur_exempt = "coupe d'une seule année (2021), comparaison entre déciles"
    return [("Niveau", niveau), ("Structure", _structure_deciles())]


def table_deciles() -> pd.DataFrame:
    d = deciles()
    rows = []
    for r in d.itertuples(index=False):
        row = {"Division": r.libelle.capitalize() if r.libelle != "Total" else "Total",
               "National (D)": round(r.national, 1)}
        for i in range(1, 11):
            row[f"D{i} (D)"] = round(getattr(r, f"decile_{i:02d}"), 1)
        rows.append(row)
    return pd.DataFrame(rows)


def table_quintiles_md() -> str:
    """Dépense par personne par quintile, région et milieu, 2015 et 2021, courants et constants."""
    q = _releve("ebcnv-depense-quintile-region-2015-2021")
    b = dc.ANNEE_BASE
    k = lambda v, an: _nombre(dc.en_dinars_constants(v, an, base=b), 0)
    out = [f"| | 2015<br>(D courants) | 2021<br>(D courants) | 2015<br>(D de {b}) | 2021<br>(D de {b}) | "
           "Croissance annuelle moyenne<br>(% , dinars courants, INS) |",
           "|---|--:|--:|--:|--:|--:|"]
    for dim, titre in (("quintile", "Quintiles"), ("milieu", "Milieux"), ("region", "Régions"), ("national", None)):
        if titre:
            out.append(f"| ***{titre}*** | | | | | |")
        for r in q[q["dimension"] == dim].itertuples(index=False):
            lib = f"**{r.modalite}**" if dim == "national" else r.modalite
            out.append(f"| {lib} | {_nombre(r.dpa_2015_DT, 0)} | {_nombre(r.dpa_2021_DT, 0)} | "
                       f"{k(r.dpa_2015_DT, 2015)} | {k(r.dpa_2021_DT, 2021)} | {_nombre(r.croissance_annuelle_courante_pct)} |")
    return "\n".join(out)


def table_divisions_md() -> str:
    d = _releve("ebcnv-depense-division-2010-2021")
    out = ["| Division | 2010<br>(D courants) | 2015<br>(D courants) | 2021<br>(D courants) | "
           "2010<br>(%) | 2015<br>(%) | 2021<br>(%) |", "|---|--:|--:|--:|--:|--:|--:|"]
    for r in d.itertuples(index=False):
        lib = f"**{r.division}**" if r.division == "Total" else r.division
        out.append(f"| {lib} | {_nombre(r.dpa_2010_DT, 0)} | {_nombre(r.dpa_2015_DT, 0)} | {_nombre(r.dpa_2021_DT, 0)} | "
                   f"{_nombre(r.coef_2010_pct)} | {_nombre(r.coef_2015_pct)} | {_nombre(r.coef_2021_pct)} |")
    return "\n".join(out)


# --- Pauvreté, 2005-2021 ----------------------------------------------------------------

ANS_PAUV = [2005, 2010, 2015, 2021]


def pauvrete() -> pd.DataFrame:
    return _releve("ebcnv-pauvrete-2005-2021")


def _pauv_national() -> plt.Figure:
    figtools.apply_lang_font()
    p = pauvrete()
    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    for ind, zone, coul, ls, lib in (("taux_pauvrete", "Tunisie", "#0b4f6c", "-", "Pauvreté, Tunisie"),
                                     ("taux_pauvrete", "Urbain", "#0b4f6c", "--", "Pauvreté, milieu urbain"),
                                     ("taux_pauvrete", "Rural", "#0b4f6c", ":", "Pauvreté, milieu rural"),
                                     ("taux_pauvrete_extreme", "Tunisie", "#bf3989", "-", "Pauvreté extrême, Tunisie")):
        r = p[(p["indicateur"] == ind) & (p["zone"] == zone)].iloc[0]
        v = [float(r[f"a{a}"]) for a in ANS_PAUV]
        ax.plot(ANS_PAUV, v, color=coul, ls=ls, marker="o", ms=4, label=figtools.fig_text(lib))
        for a, y in zip(ANS_PAUV, v):
            ax.annotate(_nombre(y), xy=(a, y), xytext=(0, 5), textcoords="offset points",
                        ha="center", fontsize=7, color=coul)
    ax.set_xticks(ANS_PAUV)
    ax.set_ylim(0, 45)
    ax.set_ylabel(figtools.fig_text("% de la population"), fontsize=9)
    ax.set_title(figtools.fig_text("Taux de pauvreté et de pauvreté extrême, 2005-2021"), fontsize=10.5)
    ax.legend(fontsize=7.5, frameon=False, loc="upper right")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def _pauv_regions() -> plt.Figure:
    figtools.apply_lang_font()
    p = pauvrete()
    reg = ["Grand Tunis", "Nord-Est", "Nord-Ouest", "Centre-Est", "Centre-Ouest", "Sud-Est", "Sud-Ouest"]
    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    w = 0.2
    couleurs = ["#c9d6df", "#8fb3c9", "#3f7fa3", "#0b4f6c"]
    for j, (a, c) in enumerate(zip(ANS_PAUV, couleurs)):
        v = [float(p[(p["indicateur"] == "taux_pauvrete") & (p["zone"] == r)].iloc[0][f"a{a}"]) for r in reg]
        barres = ax.bar([i + (j - 1.5) * w for i in range(len(reg))], v, width=w, color=c, label=str(a))
        for r, b, y in zip(reg, barres, v):
            figtools.infobulle(b, f"{r} · {a} · {_nombre(y)} %")
    ax.set_xticks(range(len(reg)))
    ax.set_xticklabels([figtools.fig_text(r) for r in reg], fontsize=8)
    ax.set_ylabel(figtools.fig_text("% de la population"), fontsize=9)
    ax.set_title(figtools.fig_text("Taux de pauvreté par grande région, 2005-2021"), fontsize=10.5)
    ax.legend(fontsize=7.5, frameon=False, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def vues_pauvrete():
    return [("Tunisie et milieux", _pauv_national()), ("Grandes régions", _pauv_regions())]


def table_pauvrete() -> pd.DataFrame:
    p = pauvrete()
    noms = {"seuil_pauvrete_extreme": "Seuil de pauvreté extrême (D par habitant et par an)",
            "seuil_pauvrete": "Seuil de pauvreté (D par habitant et par an)",
            "taux_pauvrete_extreme": "Taux de pauvreté extrême (%)", "taux_pauvrete": "Taux de pauvreté (%)",
            "gini": "Indice de Gini de la dépense (%)"}
    return pd.DataFrame([{"Indicateur": noms[r.indicateur], "Zone": r.zone,
                          **{str(a): getattr(r, f"a{a}") for a in ANS_PAUV}, "Source": f"INS, note de synthèse, {r.page}"}
                         for r in p.itertuples(index=False)])


def table_seuils_md() -> str:
    p = pauvrete()
    b = dc.ANNEE_BASE
    out = ["| Seuil (par habitant et par an) | " + " | ".join(f"{a}<br>(D courants)" for a in ANS_PAUV)
           + " | " + " | ".join(f"{a}<br>(D de {b})" for a in ANS_PAUV) + " |",
           "|---|" + "--:|" * 8]
    for ind, lib in (("seuil_pauvrete", "Seuil de pauvreté"), ("seuil_pauvrete_extreme", "Seuil de pauvreté extrême")):
        for zone in ("Urbain", "Rural", "Tunisie"):
            r = p[(p["indicateur"] == ind) & (p["zone"] == zone)].iloc[0]
            cour = [_nombre(float(r[f"a{a}"]), 0) for a in ANS_PAUV]
            cons = [_nombre(dc.en_dinars_constants(float(r[f"a{a}"]), a, base=b), 0) for a in ANS_PAUV]
            out.append(f"| {lib}, {zone.lower() if zone != 'Tunisie' else 'Tunisie'} | " + " | ".join(cour + cons) + " |")
    return "\n".join(out)


# --- Prix à la consommation, 1962-2025 ------------------------------------------------

def ipc_long() -> pd.DataFrame:
    i = dc.ipc()
    a = sorted(i)
    return pd.DataFrame({"annee": a, "indice_base1970": [i[x] for x in a],
                         "inflation_pct": [None] + [100 * (i[y] / i[x] - 1) for x, y in zip(a, a[1:])]})


def _ipc_inflation() -> plt.Figure:
    figtools.apply_lang_font()
    d = ipc_long().dropna()
    fig, ax = plt.subplots(figsize=(8.8, 4.4))
    barres = ax.bar(d["annee"], d["inflation_pct"], color="#0b4f6c", width=0.75)
    for a, b, y in zip(d["annee"], barres, d["inflation_pct"]):
        figtools.infobulle(b, f"{a} · {_nombre(y)} %")
    ax.axvline(1969.5, color=GRIS, ls=":", lw=0.9)
    ax.axvline(1975.5, color=GRIS, ls=":", lw=0.9)
    ax.axvline(2023.5, color=GRIS, ls=":", lw=0.9)
    ax.set_xticks(range(1965, 2030, 5))
    ax.set_ylabel(figtools.fig_text("% par an (moyenne annuelle sur moyenne annuelle)"), fontsize=9)
    ax.set_title(figtools.fig_text("Hausse annuelle des prix à la consommation, 1963-2025"), fontsize=10.5)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def _ipc_indice() -> plt.Figure:
    figtools.apply_lang_font()
    d = ipc_long()
    fig = figure_series(d["annee"].tolist(), {figtools.fig_text("Indice, base 100 en 1970"): d["indice_base1970"].tolist()},
                        xlabel="", ylabel=figtools.fig_text("indice, base 100 en 1970 (échelle logarithmique)"))
    ax = fig.axes[0]
    ax.set_yscale("log")
    ax.lines[0].set_color("#0b4f6c")
    ax.lines[0].set_marker("")
    for x in (1969.5, 1975.5, 2023.5):
        ax.axvline(x, color=GRIS, ls=":", lw=0.9)
    ax.set_title(figtools.fig_text("Indice des prix à la consommation, 1962-2025"), fontsize=10.5)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    return fig


def vues_ipc():
    return [("Hausse annuelle", _ipc_inflation()), ("Indice", _ipc_indice())]


def table_ipc() -> pd.DataFrame:
    d = ipc_long()
    seg = lambda a: ("coût de la vie (BCT), base 1962 ramenée à 1970" if a < 1970 else
                     "coût de la vie (BCT), base 1970" if a <= 1975 else
                     "prix à la consommation familiale (INS), base 1970" if a <= 2023 else
                     "prolongé par la variation de l'indice base 2015 (BCT)")
    return pd.DataFrame({"Année": d["annee"], "Indice (base 100 en 1970)": d["indice_base1970"].round(1),
                         "Hausse annuelle (%, calculée)": d["inflation_pct"].round(2),
                         "Segment": [seg(a) for a in d["annee"]]})


def table_ipc_postes_md() -> str:
    d = _releve("ipc-postes-2021-2025")
    ans = ["2021", "2022", "2023", "2024", "2025"]
    postes = list(dict.fromkeys(d["poste_coicop"]))
    out = ["| Poste | " + " | ".join(ans) + " | Hausse 2021-2025<br>(%, calculée) |", "|---|" + "--:|" * 6]
    for p in postes:
        v = [float(d[(d["poste_coicop"] == p) & (d["periode"].astype(str) == a)]["indice_base100_2015"].iloc[0]) for a in ans]
        lib = f"**{p}**" if p == "Indice général" else p
        out.append(f"| {lib} | " + " | ".join(_nombre(x) for x in v) + f" | {_nombre(100 * (v[-1] / v[0] - 1))} |")
    return "\n".join(out)
