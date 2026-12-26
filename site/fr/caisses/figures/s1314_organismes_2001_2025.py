"""Figure « comptes des organismes de sécurité sociale (S1314), 2001-2025 » (source INS).

    from figures import s1314_organismes_2001_2025 as og
    og.fig_vue("flux")        # cotisations reçues vs prestations versées, MD courants
    og.fig_vue("solde")       # capacité (+) / besoin (-) de financement, MD courants
    og.fig_vue("solde_pib")   # capacité / besoin de financement, % du PIB
    og.fig_vue("transferts")  # transferts courants entre APU, reçus et versés, MD courants
    og.vues()                 # les quatre, pour figtools.figure_tabs
    og.table()                # format long, une ligne par année

D'OÙ VIENNENT LES DONNÉES. Le tableau « Comptes des organismes de sécurité sociale » (secteur
S1314, administrations de sécurité sociale) des éditions des comptes de la nation de l'INS,
série `ins-comptes-organismes-securite-sociale` de tunisia-data, snapshotée dans
`precis/_seriescache/`. Vue « série retenue » : une valeur par année, arbitrage « édition la
plus récente dans sa base ». Comptes consolidés de l'ensemble du sous-secteur, SANS ventilation
par caisse (CNSS/CNRPS/CNAM) ni par branche. Grandeurs ici tracées, en millions de dinars
courants : cotisations sociales reçues (ressources), prestations sociales versées (emplois ;
« prestations sociales » en base 1983 jusqu'en 2004, « prestations sociales en espèces » ensuite),
transferts courants entre administrations publiques reçus (ressources) et versés (emplois),
capacité (+) ou besoin (−) de financement (emplois).

TROIS SEGMENTS, JAMAIS RACCORDÉS. Chaque année prend la base de l'INS la plus récente qui la
couvre, lue dans la colonne `base` de la série (tunisia-data#204) : aujourd'hui base 1983
(2001-2004), base 1997 (2005-2014), base 2015 (2015-2025). Chaque segment est tracé séparément,
sans trait de jonction, et chaque changement de base est marqué ; aucune rupture n'est corrigée.
Les transferts courants entre APU ne sont isolés qu'à partir de 2005 (versés) et 2006 (reçus) :
avant, les éditions les fondent dans « autres transferts courants ». 2024 est semi-définitif,
2025 provisoire.

PIB AU DÉNOMINATEUR : EXCEPTION DOCUMENTAIRE au PIB de normalisation du guide. Le solde de chaque
année est divisé par le PIB de la MÊME BASE de l'INS (série `pib-courant-par-base`, une ligne
par année et par base), qui vient de la même édition des comptes de la nation que le compte
S1314 de l'année (vérifié le 27/12/2026 pour 2001-2025). Jamais un PIB d'une autre base, ni un
PIB rétropolé dans une base postérieure (2001-2004 ne sont pas divisés par la base 1997).
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "scripts"))
import figtools  # noqa: E402

SERIE = "ins-comptes-organismes-securite-sociale"
# PIB de même base que le compte de l'année (exception documentaire au PIB de normalisation).
SERIE_PIB = "pib-courant-par-base"
VUES = ("flux", "solde", "solde_pib", "transferts", "transferts_dep")

BLEU, ORANGE, VERT, GRIS = "#08519c", "#bc4c00", "#1a7f37", "#6e7781"

# Intitulés de l'opération à retenir, d'une édition à l'autre (la nomenclature change avec
# l'édition 2005-2009, première en base 1997).
OPS = {
    "cotisations": ("ressources", ("Cotisations sociales",)),
    "prestations": ("emplois", ("Prestations sociales", "Prestations sociales en espece")),
    "solde": ("emplois", ("Capacité (+) ou besoin (-) de financement",
                          "Capacité + ou besoin - de financement",
                          "Capacité ou besoin de financement")),
    "transf_recus": ("ressources", ("Transferts courants entre admini. publiques",)),
    "transf_verses": ("emplois", ("Transferts courants entre admini. publiques",)),
}

_L = {
    "titre": {"fr": "Comptes des organismes de sécurité sociale (secteur S1314), 2001-2025",
              "ar": "حسابات هياكل الضمان الاجتماعي (القطاع S1314)، 2001-2025"},
    "st_flux": {"fr": "Cotisations reçues et prestations versées, millions de dinars courants",
                "ar": "المساهمات المقبوضة والمنافع المصروفة، بملايين الدنانير الجارية"},
    "st_solde": {"fr": "Capacité (+) ou besoin (−) de financement, millions de dinars courants",
                 "ar": "القدرة (+) أو الحاجة (−) للتمويل، بملايين الدنانير الجارية"},
    "st_solde_pib": {"fr": "Capacité (+) ou besoin (−) de financement, % du PIB de même base",
                     "ar": "القدرة (+) أو الحاجة (−) للتمويل، % من الناتج المحلي الإجمالي "
                           "من نفس الأساس"},
    "st_transferts": {"fr": "Transferts courants entre administrations publiques, "
                            "millions de dinars courants",
                      "ar": "التحويلات الجارية بين الإدارات العمومية، بملايين الدنانير الجارية"},
    "st_transferts_dep": {"fr": "Transferts courants entre administrations publiques, "
                                "% des dépenses de l'État hors dette",
                          "ar": "التحويلات الجارية بين الإدارات العمومية، "
                                "% من نفقات الدولة دون الدين"},
    "vue_transferts_dep": {"fr": "Transferts, % des dépenses de l'État",
                           "ar": "التحويلات، % من نفقات الدولة"},
    "ib_dep": {"fr": "{grandeur}, {a} : {v} % des dépenses de l'État{st}",
               "ar": "{grandeur}، {a}: {v} % من نفقات الدولة{st}"},
    "col_transf_recus_dep": {"fr": "Transferts entre APU reçus (% des dépenses de l'État)",
                             "ar": "التحويلات المقبوضة (% من نفقات الدولة)"},
    "vue_flux": {"fr": "Cotisations et prestations", "ar": "المساهمات والمنافع"},
    "vue_solde": {"fr": "Solde, millions de dinars", "ar": "الرصيد، بملايين الدنانير"},
    "vue_solde_pib": {"fr": "Solde, % du PIB", "ar": "الرصيد، % من الناتج"},
    "vue_transferts": {"fr": "Transferts entre administrations publiques",
                       "ar": "التحويلات بين الإدارات العمومية"},
    "cotisations": {"fr": "Cotisations reçues", "ar": "المساهمات المقبوضة"},
    "prestations": {"fr": "Prestations versées", "ar": "المنافع المصروفة"},
    "lg_solde": {"fr": "Capacité (+) ou besoin (−) de financement",
                 "ar": "قدرة (+) أو حاجة (−) التمويل"},
    "transf_recus": {"fr": "Transferts reçus", "ar": "التحويلات المقبوضة"},
    "transf_verses": {"fr": "Transferts versés", "ar": "التحويلات المصروفة"},
    "rupture": {"fr": "base des\ncomptes", "ar": "أساس\nالحسابات"},
    "lg_provisoire": {"fr": "2024 semi-définitif, 2025 provisoire (points évidés)",
                      "ar": "2024 شبه نهائي، 2025 وقتي (نقاط مفرّغة)"},
    "ib_flux": {"fr": "{grandeur}, {a} : {v} MD{st}", "ar": "{grandeur}، {a}: {v} م.د{st}"},
    "ib_solde": {"fr": "{a} : {v} MD{st}", "ar": "{a}: {v} م.د{st}"},
    "ib_solde_pib": {"fr": "{a} : {v} % du PIB{st}", "ar": "{a}: {v} % من الناتج{st}"},
    "st_semidef": {"fr": " (semi-définitif)", "ar": " (شبه نهائي)"},
    "st_prov": {"fr": " (provisoire)", "ar": " (وقتي)"},
    "col_annee": {"fr": "Année", "ar": "السنة"},
    "col_base": {"fr": "Base des comptes", "ar": "أساس الحسابات"},
    "col_statut": {"fr": "Statut du compte", "ar": "حالة الحساب"},
    "col_cotisations": {"fr": "Cotisations reçues (MD)", "ar": "المساهمات المقبوضة (م.د)"},
    "col_prestations": {"fr": "Prestations versées (MD)", "ar": "المنافع المصروفة (م.د)"},
    "col_solde": {"fr": "Capacité (+) / besoin (−) de financement (MD)",
                  "ar": "القدرة (+) / الحاجة (−) للتمويل (م.د)"},
    "col_solde_pib": {"fr": "Capacité / besoin (% du PIB)",
                      "ar": "القدرة / الحاجة (% من الناتج)"},
    "col_transf_recus": {"fr": "Transferts entre APU reçus (MD)",
                         "ar": "التحويلات بين الإدارات العمومية المقبوضة (م.د)"},
    "col_transf_verses": {"fr": "Transferts entre APU versés (MD)",
                          "ar": "التحويلات بين الإدارات العمومية المصروفة (م.د)"},
    "col_pib": {"fr": "PIB de même base, INS (MD)",
                "ar": "الناتج المحلي الإجمالي من نفس الأساس، المعهد الوطني للإحصاء (م.د)"},
    "base_1983": {"fr": "base 1983", "ar": "أساس 1983"},
    "base_1997": {"fr": "base 1997", "ar": "أساس 1997"},
    "base_2015": {"fr": "base 2015", "ar": "أساس 2015"},
    "statut_definitif": {"fr": "définitif", "ar": "نهائي"},
    "statut_semi_definitif": {"fr": "semi-définitif", "ar": "شبه نهائي"},
    "statut_provisoire": {"fr": "provisoire", "ar": "وقتي"},
}


def _lab(key: str) -> str:
    return _L[key].get(figtools.lang(), _L[key]["fr"])


def _lignes(key: str) -> str:
    return "\n".join(figtools.fig_text(l) for l in _lab(key).split("\n"))


def _nombre(v: float, dec: int = 1) -> str:
    if round(v, dec) == 0:
        v = 0.0  # ni « -0,00 » ni « -0,0 »
    return f"{v:,.{dec}f}".replace(",", " ").replace(".", ",")


def _grandeur(key: str) -> dict[int, tuple[float, int, str]]:
    """{année: (MD, base, statut)} pour une grandeur, lue sur les opérations retenues."""
    import pandas as pd
    cote, ops = OPS[key]
    d = figtools.series(SERIE)
    d = d[(d["cote"] == cote) & (d["operation"].isin(ops))]
    out = {}
    for r in d.itertuples():
        a = int(r.annee)
        assert a not in out, f"{key} : deux valeurs pour {a}"
        out[a] = (float(r.valeur_md), int(r.base), str(r.statut))
    return out


def _bases() -> dict[int, int]:
    """{année: base} du compte S1314 retenu (colonne `base` de la série)."""
    return {a: b for a, (_, b, _) in _grandeur("solde").items()}


def _pib() -> dict[int, float]:
    """{année: PIB nominal en MD} dans la MÊME BASE que le compte S1314 de l'année (exception
    documentaire : série `pib-courant-par-base`, une ligne par année et base). Une année dont la
    base n'a pas de PIB est absente (jamais de repli sur une autre base)."""
    import pandas as pd
    d = figtools.series(SERIE_PIB)
    par_base = {(int(r.annee), str(r.base)): float(r.pib_MD)
                for r in d.itertuples() if not pd.isna(r.pib_MD)}
    return {a: par_base[(a, f"base {b}")] for a, b in _bases().items()
            if (a, f"base {b}") in par_base}


def _segments(annees: list[int]) -> list[list[int]]:
    """Découpe les années présentes en segments de même base (années consécutives d'une base)."""
    bases = _bases()
    segs: list[list[int]] = []
    for a in sorted(annees):
        if segs and bases[a] == bases[segs[-1][-1]]:
            segs[-1].append(a)
        else:
            segs.append([a])
    return segs


def _ruptures() -> list[int]:
    """Premières années de chaque nouvelle base (2005 et 2015 aujourd'hui)."""
    return [s[0] for s in _segments(list(_bases()))[1:]]


def _statut_suffixe(statut: str) -> str:
    return {"semi_definitif": _lab("st_semidef"),
            "provisoire": _lab("st_prov")}.get(statut, "")


def _trace_ligne(ax, serie: dict[int, tuple[float, int, str]], couleur: str, label: str,
                 ib_key: str, grandeur: str = "", pib: dict | None = None):
    """Trace une grandeur en lignes par segment ; points évidés pour les comptes non
    définitifs ; infobulle par point."""
    ft = figtools.fig_text
    for i, seg in enumerate(_segments(sorted(serie))):
        xs, ys = [], []
        for a in seg:
            v, _, _ = serie[a]
            y = 100 * v / pib[a] if pib is not None else v
            xs.append(a)
            ys.append(y)
        ax.plot(xs, ys, "-", color=couleur, lw=1.6,
                label=ft(_lab(label)) if i == 0 else None, zorder=2)
        for a, y in zip(xs, ys):
            v, _, statut = serie[a]
            evide = statut != "definitif"
            p, = ax.plot([a], [y], "o", color=couleur, ms=4.5,
                         mfc="white" if evide else couleur, zorder=3)
            v_aff = y if pib is not None else v
            dec = 2 if pib is not None else 1
            texte = _lab(ib_key).format(a=a, v=_nombre(v_aff, dec),
                                        grandeur=ft(_lab(grandeur)) if grandeur else "",
                                        st=_statut_suffixe(statut))
            figtools.infobulle(p, texte)


def fig_vue(vue: str = "flux"):
    """Une vue : "flux" (cotisations et prestations, MD), "solde" (capacité/besoin, MD),
    "solde_pib" (capacité/besoin, % du PIB) ou "transferts" (reçus et versés entre APU, MD)."""
    figtools.apply_lang_font()
    ft = figtools.fig_text
    fig, ax = plt.subplots(figsize=(9, 5.2))
    pib = _pib() if vue == "solde_pib" else None
    dep = figtools.denominateur("depenses_etat") if vue == "transferts_dep" else None

    if vue == "flux":
        _trace_ligne(ax, _grandeur("cotisations"), BLEU, "cotisations", "ib_flux",
                     grandeur="cotisations")
        _trace_ligne(ax, _grandeur("prestations"), ORANGE, "prestations", "ib_flux",
                     grandeur="prestations")
    elif vue in ("solde", "solde_pib"):
        ax.axhline(0, color="#57606a", lw=0.8)
        _trace_ligne(ax, _grandeur("solde"), VERT, "lg_solde",
                     "ib_solde" if vue == "solde" else "ib_solde_pib", pib=pib)
    elif vue == "transferts":
        _trace_ligne(ax, _grandeur("transf_recus"), BLEU, "transf_recus", "ib_flux",
                     grandeur="transf_recus")
        _trace_ligne(ax, _grandeur("transf_verses"), ORANGE, "transf_verses", "ib_flux",
                     grandeur="transf_verses")
    elif vue == "transferts_dep":
        _trace_ligne(ax, _grandeur("transf_recus"), BLEU, "transf_recus", "ib_dep",
                     grandeur="transf_recus", pib=dep)
        _trace_ligne(ax, _grandeur("transf_verses"), ORANGE, "transf_verses", "ib_dep",
                     grandeur="transf_verses", pib=dep)
    else:
        raise ValueError(vue)

    ans = sorted(_grandeur("cotisations"))
    ax.set_xlim(ans[0] - 0.7, ans[-1] + 0.7)
    ax.set_xticks([a for a in ans if a % 2 == 1])
    ax.tick_params(axis="x", labelsize=8, rotation=45)
    ax.tick_params(axis="y", labelsize=8)
    ax.grid(True, axis="y", alpha=0.3)
    for an in _ruptures():
        figtools.marque_rupture(ax, an, texte=_lab("rupture"))

    poignees = ax.get_legend_handles_labels()[0]
    poignees.append(Line2D([], [], color=GRIS, marker="o", lw=0, mfc="white",
                           label=ft(_lab("lg_provisoire"))))
    ax.legend(handles=poignees, loc="best", fontsize=8, frameon=False)
    fig.suptitle(_lignes("titre") + "\n" + _lignes(f"st_{vue}"), fontsize=11)
    fig.tight_layout(rect=(0, 0, 1, 0.98))
    return fig


def vues() -> list[tuple[str, object]]:
    """Les cinq vues de la figure, pour `figtools.figure_tabs`."""
    return [(_lab(f"vue_{v}"), fig_vue(v)) for v in VUES]


def table():
    import pandas as pd
    cot, pre = _grandeur("cotisations"), _grandeur("prestations")
    sol = _grandeur("solde")
    tr, tv = _grandeur("transf_recus"), _grandeur("transf_verses")
    pib = _pib()
    dep = figtools.denominateur("depenses_etat")
    lignes = []
    for a in sorted(cot):
        base = sol[a][1]
        statut = sol[a][2]
        ligne = {
            _lab("col_annee"): a,
            _lab("col_base"): _lab(f"base_{base}"),
            _lab("col_statut"): _lab(f"statut_{statut}"),
            _lab("col_cotisations"): round(cot[a][0], 1) if a in cot else None,
            _lab("col_prestations"): round(pre[a][0], 1) if a in pre else None,
            _lab("col_solde"): round(sol[a][0], 1),
            _lab("col_solde_pib"): round(100 * sol[a][0] / pib[a], 2) if a in pib else None,
            _lab("col_transf_recus"): round(tr[a][0], 1) if a in tr else None,
            _lab("col_transf_verses"): round(tv[a][0], 1) if a in tv else None,
            _lab("col_transf_recus_dep"): round(100 * tr[a][0] / dep[a], 2)
            if a in tr and a in dep else None,
            _lab("col_pib"): round(pib[a], 1) if a in pib else None,
        }
        lignes.append(ligne)
    return pd.DataFrame(lignes)
