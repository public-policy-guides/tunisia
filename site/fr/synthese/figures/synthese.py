"""Figures et tableaux du livre *La synthèse* (chapitres des comptes des administrations).

    from figures import synthese as sy

D'OÙ VIENNENT LES DONNÉES. Séries du cache du dépôt, lues par `figtools.series()` :

  - ``cnat-secteurs`` — les comptes des secteurs institutionnels de l'INS en base 2015
    (*Les comptes de la nation*, éditions 2015-2020 à 2021-2025). Chaque année est lue dans la
    DERNIÈRE édition qui la publie (convention de la page « Le compte reconstruit des
    administrations publiques »). Valeurs lues, jamais recalculées ; les seules opérations
    faites ici sont des sommes de lignes publiées et des rapports au PIB.
  - ``cnat-pib-nominal`` — le PIB aux prix courants, base 2015, même convention d'édition :
    numérateur et dénominateur viennent donc de la même édition chaque année.
  - ``budget-solde-dette`` — le déficit budgétaire publié par le ministère des Finances
    (classeur des indicateurs des finances publiques), 1986-2025.
  - ``cnat-recoupements`` — les six rapprochements entre comptes et séries budgétaires.

Base 1983 et base 1997 : jamais chaînées à la base 2015 ; ce module ne les lit pas.
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.ticker import MultipleLocator  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "scripts"))
import figtools  # noqa: E402

FR = Path(__file__).resolve().parents[2]
AN_MIN, AN_MAX = 2015, 2024  # 2025 provisoire : écarté
AN_REF = 2023  # dernière année définitive dans l'édition 2021-2025
SOUS = [("apu_centrale", "Administration centrale"), ("apu_locale", "Collectivités locales"),
        ("apu_secu", "Sécurité sociale")]
COULEURS = ["#0b4f6c", "#c0392b", "#2e8b57", "#d4a017", "#6c5b7b", "#57606a", "#e67e22"]


def nb(v, dec: int = 1) -> str:
    if v is None or pd.isna(v):
        return "—"
    s = f"{v:,.{dec}f}".replace(",", "\u202f").replace(".", ",")
    return s.replace("-", "−")


# --------------------------------------------------------------------------- données


def _secteurs() -> pd.DataFrame:
    d = figtools.series("cnat-secteurs")
    d = d[d["secteur"].astype(str).str.startswith("apu")].copy()
    d["annee"] = d["annee"].astype(int)
    # Une seule édition par année, la plus récente qui la publie : jamais de ligne reprise d'une
    # édition antérieure quand la dernière ne l'imprime pas (la case reste vide).
    d = d[d["edition"] == d.groupby("annee")["edition"].transform("max")]
    d = d.groupby(["secteur", "annee", "compte", "cote", "operation"]).head(1)
    d = d[(d["annee"] >= AN_MIN) & (d["annee"] <= AN_MAX)]
    return d.sort_values("annee")


def statuts() -> dict[int, str]:
    d = _secteurs()
    d = d[d["secteur"] == "apu"]
    return {int(a): str(g["statut_annee"].iloc[0]) for a, g in d.groupby("annee")}


def editions() -> dict[int, str]:
    d = _secteurs()
    d = d[d["secteur"] == "apu"]
    return {int(a): str(g["edition"].iloc[0]) for a, g in d.groupby("annee")}


def pib() -> pd.Series:
    p = figtools.series("cnat-pib-nominal")
    p = p[p["base"] == "base 2015"].copy()
    p["annee"] = p["annee"].astype(int)
    p = p[p["edition"] == p.groupby("annee")["edition"].transform("max")]
    p = p[(p["annee"] >= AN_MIN) & (p["annee"] <= AN_MAX)]
    return p.set_index("annee")["valeur"].astype(float)


def valeur(secteur: str, operation: str, cote: str, compte: str | None = None) -> pd.Series:
    d = _secteurs()
    m = (d["secteur"] == secteur) & (d["operation"] == operation) & (d["cote"] == cote)
    if compte:
        m &= d["compte"] == compte
    g = d[m]
    if g.empty:
        return pd.Series(dtype=float)
    return g.groupby("annee")["valeur"].first().astype(float)


# --------------------------------------------------------------------------- le compte


LIGNES_COMPTE = [
    # (libellé, code, opération, côté, compte, lien vers le volume)
    ("Production", "P.1", "production", "ressources", "Compte de production"),
    ("Consommation intermédiaire", "P.2", "consommation_intermediaire", "emplois", "Compte de production"),
    ("Valeur ajoutée brute", "B.1g", "valeur_ajoutee_brute", "emplois", "Compte de production"),
    ("Rémunération des salariés versée", "D.1", "remuneration_salaries", "emplois", "Compte d'exploitation"),
    ("Impôts sur la production et les importations reçus", "D.2", "impots_production_importations", "ressources",
     "Compte d'affectation des revenus primaires"),
    ("Subventions versées (signe de l'INS)", "D.3", "subventions", "ressources",
     "Compte d'affectation des revenus primaires"),
    ("Revenus de la propriété reçus", "D.4", "revenus_propriete", "ressources",
     "Compte d'affectation des revenus primaires"),
    ("Revenus de la propriété versés (dont intérêts)", "D.4", "revenus_propriete", "emplois",
     "Compte d'affectation des revenus primaires"),
    ("Solde des revenus primaires", "B.5g", "solde_revenus_primaires", "emplois",
     "Compte d'affectation des revenus primaires"),
    ("Impôts courants sur le revenu et le patrimoine reçus", "D.5", "impots_courants", "ressources",
     "Compte de distribution secondaire du revenu"),
    ("Cotisations sociales reçues", "D.61", "cotisations_sociales", "ressources",
     "Compte de distribution secondaire du revenu"),
    ("Prestations sociales en espèces versées", "D.62", "prestations_especes", "emplois",
     "Compte de distribution secondaire du revenu"),
    ("Autres transferts courants reçus", "D.7", "autres_transferts_courants", "ressources",
     "Compte de distribution secondaire du revenu"),
    ("Autres transferts courants versés", "D.7", "autres_transferts_courants", "emplois",
     "Compte de distribution secondaire du revenu"),
    ("dont transferts entre administrations", "D.73", "transferts_entre_administrations", "emplois",
     "Compte de distribution secondaire du revenu"),
    ("Revenu disponible brut", "B.6g", "revenu_disponible_brut", "emplois",
     "Compte de distribution secondaire du revenu"),
    ("Consommation finale", "P.3", "consommation_finale", "emplois", "Compte d'utilisation du revenu disponible"),
    ("Épargne brute", "B.8g", "epargne_brute", "emplois", "Compte d'utilisation du revenu disponible"),
    ("Transferts en capital reçus", "D.9", "transferts_capital", "ressources", "Compte de capital"),
    ("Transferts en capital versés", "D.9", "transferts_capital", "emplois", "Compte de capital"),
    ("Formation brute de capital fixe", "P.51g", "fbcf", "emplois", "Compte de capital"),
    ("Capacité (+) ou besoin (−) de financement", "B.9", "capacite_financement", "emplois", "Compte de capital"),
]


def _volumes() -> dict[tuple[str, str], str]:
    """Lien vers le volume qui porte l'opération, d'après la correspondance des comptes."""
    c = pd.read_csv(FR / "correspondance-comptes.csv")
    c = c[c["secteur"] == "apu"]
    out = {}
    for _, r in c.iterrows():
        if not isinstance(r["pages"], str) or r["couverture"] == "solde":
            continue
        vs, ps = str(r["volumes"]).split(" ; "), r["pages"].split(" ; ")
        out[(r["operation"], r["cote"])] = " ; ".join(f"[{v}](../{p})" for v, p in zip(vs, ps))
    return out


def compte_md(annee: int = AN_REF) -> str:
    d = _secteurs()
    d = d[d["annee"] == annee]
    y = pib().get(annee)
    vols = _volumes()
    out = ["| Opération | Code | " + " | ".join(n for _, n in SOUS)
           + " | Administrations publiques | APU<br>(% du PIB) | Volume |",
           "|---|---|" + "--:|" * (len(SOUS) + 2) + "---|"]
    for lib, code, op, cote, compte in LIGNES_COMPTE:
        cells = []
        for s in [s for s, _ in SOUS] + ["apu"]:
            g = d[(d["secteur"] == s) & (d["operation"] == op) & (d["cote"] == cote) & (d["compte"] == compte)]
            cells.append(float(g["valeur"].iloc[0]) if not g.empty else None)
        part = nb(100 * cells[-1] / y) if cells[-1] is not None and y else "—"
        gras = code.startswith("B.")
        l = f"**{lib}**" if gras else lib
        out.append(f"| {l} | {code} | " + " | ".join(nb(c) for c in cells) + f" | {part} | {vols.get((op, cote), '')} |")
    return "\n".join(out)


# --------------------------------------------------------------------------- figures


def _axes(figsize=(8.6, 4.4)):
    figtools.apply_lang_font()
    fig, ax = plt.subplots(figsize=figsize)
    ax.xaxis.set_major_locator(MultipleLocator(1))  # séries de 10 à 11 ans : une graduation par année
    ax.grid(axis="y", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    return fig, ax


def _marque_2020(ax):
    ax.axvline(2020, color="#999999", lw=0.8, ls=":")
    ax.annotate("2020", xy=(2020, 1), xycoords=("data", "axes fraction"), xytext=(3, -12),
                textcoords="offset points", fontsize=8, color="#666666")


DEPENSES = [
    ("Rémunération des salariés (D.1)", "remuneration_salaries", "emplois", "Compte d'exploitation", 1),
    ("Prestations sociales en espèces (D.62)", "prestations_especes", "emplois",
     "Compte de distribution secondaire du revenu", 1),
    ("Subventions (D.3)", "subventions", "ressources", "Compte d'affectation des revenus primaires", -1),
    ("Intérêts versés (D.41)", "interets", "emplois", "Compte d'affectation des revenus primaires", 1),
    ("Formation brute de capital fixe (P.51g)", "fbcf", "emplois", "Compte de capital", 1),
]


def table_depenses() -> pd.DataFrame:
    y = pib()
    df = pd.DataFrame({"annee": y.index, "pib_md": y.values})
    for lib, op, cote, compte, signe in DEPENSES:
        v = signe * valeur("apu", op, cote, compte)
        df[f"{op}_md"] = df["annee"].map(v)
        df[f"{op}_pct_pib"] = (100 * df[f"{op}_md"] / df["pib_md"]).round(2)
    df["statut"] = df["annee"].map(statuts())
    df["edition"] = df["annee"].map(editions())
    return df


def fig_depenses():
    df = table_depenses()
    fig, ax = _axes()
    for i, (lib, op, *_r) in enumerate(DEPENSES):
        ax.plot(df["annee"], df[f"{op}_pct_pib"], marker="o", ms=3.5, color=COULEURS[i], label=lib)
    _marque_2020(ax)
    ax.set_ylabel("% du PIB (base 2015)")
    ax.set_ylim(bottom=0)
    ax.legend(fontsize=8, frameon=False, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    fig.tight_layout()
    return fig


PRELEVEMENTS = [
    ("TVA (D.211)", [("tva", "ressources", "Compte d'affectation des revenus primaires")]),
    ("Autres impôts sur les produits et les importations (D.212 à D.214)",
     [("impots_importations", "ressources", "Compte d'affectation des revenus primaires"),
      ("impots_exportations", "ressources", "Compte d'affectation des revenus primaires"),
      ("autres_impots_produits", "ressources", "Compte d'affectation des revenus primaires")]),
    ("Autres impôts sur la production (D.29)",
     [("autres_impots_production", "ressources", "Compte d'affectation des revenus primaires")]),
    ("Impôts courants sur le revenu et le patrimoine (D.5)",
     [("impots_courants", "ressources", "Compte de distribution secondaire du revenu")]),
    ("Impôts en capital (D.91)", [("impots_capital", "ressources", "Compte de capital")]),
    ("Cotisations sociales (D.61)",
     [("cotisations_sociales", "ressources", "Compte de distribution secondaire du revenu")]),
]
CLES_PO = ["tva", "autres_produits", "autres_production", "impots_courants", "impots_capital", "cotisations"]


def table_prelevements() -> pd.DataFrame:
    y = pib()
    df = pd.DataFrame({"annee": y.index, "pib_md": y.values})
    for cle, (lib, ops) in zip(CLES_PO, PRELEVEMENTS):
        s = sum(valeur("apu", op, cote, compte).reindex(y.index) for op, cote, compte in ops)
        df[f"{cle}_md"] = s.values
    cols = [f"{c}_md" for c in CLES_PO]
    df["total_md"] = df[cols].sum(axis=1)
    for c in CLES_PO + ["total"]:
        df[f"{c}_pct_pib"] = (100 * df[f"{c}_md"] / df["pib_md"]).round(2)
    df["statut"] = df["annee"].map(statuts())
    df["edition"] = df["annee"].map(editions())
    return df


def fig_prelevements():
    df = table_prelevements()
    fig, ax = _axes()
    bas = pd.Series(0.0, index=df.index)
    for i, (cle, (lib, _)) in enumerate(zip(CLES_PO, PRELEVEMENTS)):
        v = df[f"{cle}_pct_pib"]
        ax.bar(df["annee"], v, bottom=bas, color=COULEURS[i], width=0.7, label=lib)
        bas = bas + v
    for a, t in zip(df["annee"], df["total_pct_pib"]):
        ax.annotate(nb(t), xy=(a, t), xytext=(0, 3), textcoords="offset points", ha="center", fontsize=7.5)
    ax.set_ylabel("% du PIB (base 2015)")
    ax.legend(fontsize=8, frameon=False, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    fig.tight_layout()
    return fig


def table_soldes() -> pd.DataFrame:
    y = pib()
    df = pd.DataFrame({"annee": y.index, "pib_md": y.values})
    for s, _ in SOUS + [("apu", "")]:
        v = valeur(s, "capacite_financement", "emplois", "Compte de capital")
        df[f"b9_{s}_md"] = df["annee"].map(v)
        df[f"b9_{s}_pct_pib"] = (100 * df[f"b9_{s}_md"] / df["pib_md"]).round(2)
    b = figtools.series("budget-solde-dette").copy()
    b["annee"] = b["annee"].astype(int)
    b = b.set_index("annee")
    df["deficit_budget_md"] = df["annee"].map(b["deficit_MDT"])
    df["deficit_budget_pct_pib"] = (100 * df["deficit_budget_md"] / df["pib_md"]).round(2)
    df["deficit_budget_pct_pib_publie"] = df["annee"].map(b["deficit_pct_pib"])
    df["ecart_b9_etat_moins_budget_md"] = (df["b9_apu_centrale_md"] - df["deficit_budget_md"]).round(1)
    df["statut"] = df["annee"].map(statuts())
    df["edition"] = df["annee"].map(editions())
    return df


def fig_soldes_secteurs():
    df = table_soldes()
    fig, ax = _axes()
    noms = SOUS + [("apu", "Administrations publiques (somme)")]
    for i, (s, lib) in enumerate(noms):
        ax.plot(df["annee"], df[f"b9_{s}_pct_pib"], marker="o", ms=3.5, color=COULEURS[i],
                lw=2.4 if s == "apu" else 1.4, label=lib)
    ax.axhline(0, color="black", lw=0.8)
    _marque_2020(ax)
    ax.set_ylabel("% du PIB (base 2015)")
    ax.legend(fontsize=8, frameon=False, loc="lower left")
    fig.tight_layout()
    return fig


def _trace_soldes_budget(df: pd.DataFrame, pct: bool):
    fig, ax = _axes()
    b9, dfc = df["b9_apu_centrale_md"], df["deficit_budget_md"]
    if pct:
        b9, dfc = 100 * b9 / df["pib_md"], 100 * dfc / df["pib_md"]
    else:
        b9, dfc = b9 / 1000, dfc / 1000
    ax.plot(df["annee"], b9, marker="o", ms=3.5, color=COULEURS[0],
            label="Besoin de financement de l'administration centrale (comptes, B.9)")
    ax.plot(df["annee"], dfc, marker="s", ms=3.5, color=COULEURS[1], ls="--",
            label="Déficit du budget de l'État (ministère des Finances)")
    ax.axhline(0, color="black", lw=0.8)
    _marque_2020(ax)
    ax.set_ylabel("% du PIB (base 2015)" if pct else "milliards de dinars courants")
    ax.legend(fontsize=8, frameon=False, loc="lower left")
    fig.tight_layout()
    return fig


def fig_soldes_budget():
    """Vues : milliards de dinars courants, puis % du PIB (base 2015, même PIB pour les deux soldes)."""
    df = table_soldes()
    vues = [("Milliards de dinars", _trace_soldes_budget(df, False)),
            ("En % du PIB", _trace_soldes_budget(df, True))]
    # Un solde se lit en % du PIB seulement, sans part des dépenses de l'État (décision du 24/12).
    vues[0][1].denominateur_budgetaire = False
    return vues


# --------------------------------------------------------------------------- recoupements


def table_recoupements() -> pd.DataFrame:
    d = figtools.series("cnat-recoupements").copy()
    d["annee"] = d["annee"].astype(int)
    return d


def fig_recoupements():
    d = table_recoupements()
    fig, ax = _axes()
    for i, (objet, g) in enumerate(d.groupby("objet", sort=False)):
        ax.plot(g["annee"], g["ecart_pct"], marker="o", ms=3.5, color=COULEURS[i], label=objet)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_ylabel("écart, en % de la série budgétaire")
    ax.legend(fontsize=8, frameon=False, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    fig.tight_layout()
    return fig


def recoupements_resume() -> pd.DataFrame:
    """Par grandeur : années, écart minimal, maximal, médian (en % de la série budgétaire)."""
    d = table_recoupements().dropna(subset=["ecart_pct"])
    g = d.groupby("objet", sort=False)["ecart_pct"]
    r = pd.DataFrame({"an0": d.groupby("objet", sort=False)["annee"].min(),
                      "an1": d.groupby("objet", sort=False)["annee"].max(),
                      "min": g.min(), "max": g.max(), "med": g.median()})
    return r


def manques_apu_md() -> str:
    c = pd.read_csv(FR / "correspondance-comptes.csv")
    c = c[(c["secteur"] == "apu") & (c["couverture"] == "vide")]
    out = ["| Opération | Code | Côté | Niveau<br>(millions de dinars courants) | Année |", "|---|---|---|--:|---|"]
    for _, r in c.iterrows():
        out.append(f"| {r['libelle']} | {r['code_scn2008']} | {r['cote']} | {nb(r['niveau_md'])} | {int(r['annee'])} |")
    return "\n".join(out)


def couverture_resume() -> dict[str, int]:
    c = pd.read_csv(FR / "correspondance-comptes.csv")
    c = c[c["secteur"] == "apu"]
    return c["couverture"].value_counts().to_dict()
