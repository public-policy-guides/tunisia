"""Figures et tableaux de la page du site « Séries longues des finances publiques et des
paiements extérieurs » (`precis/fr/series-longues.qmd`).

    from figures import series_longues as sl
    sl.fig_reglement(), sl.table_reglement(), sl.md_reglement()   # lois de règlement
    sl.vues_recettes(), sl.table_recettes(), sl.md_recettes()     # recettes ordinaires (BCT)
    sl.fig_bdp(), sl.table_bdp(), sl.md_bdp(), sl.md_mbp5()       # balance des paiements (BCT)

D'OÙ VIENNENT LES DONNÉES. Trois séries de `tunisia-data`, lues par `figtools.series()` :

  - `jort-lois-reglement-1954-1985` : exécution du budget de l'État arrêtée par les lois de
    règlement, montants imprimés en dinars ;
  - `bct-ra-recettes-ordinaires` (et ses contrôles) : recettes ordinaires de l'État par
    catégorie, tableau du rapport annuel de la BCT, éditions 1961-1984 ;
  - `bct-ra-bdp-1978-1996` (contrôles, raccord) : principaux soldes de la balance des
    paiements, rapports annuels de la BCT, présentation antérieure au MBP5.

RÈGLES.

  - **Rien ne se chaîne** : ni les présentations successives d'une même série (tracées en
    segments distincts), ni les séries entre elles, ni avec les comptes de la nation.
  - **Une valeur retenue par poste et par année** (édition la plus récente) ; les postes d'une
    même année peuvent venir d'éditions différentes : aucune somme entre postes retenus, aucun
    empilement.
  - **Les ruptures se lisent dans les données** (édition où un poste apparaît ou disparaît,
    valeur d'un même exercice dans deux éditions) : aucun nombre n'est écrit en dur ici.

La catégorie « sources » du catalogue de la série des lois de règlement est vide : les clés
`reglement-<gestion>` du précis sont rattachées ici à la provenance de l'entrepôt, loi par loi,
d'après la colonne `loi` de la série (voir `CLES_REGLEMENT`).
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
sys.path.insert(0, "../../scripts")
import figtools  # noqa: E402

S_REGL = "jort-lois-reglement-1954-1985"
S_REC = "bct-ra-recettes-ordinaires"
S_REC_CTL = "bct-ra-recettes-ordinaires-controles"
S_BDP = "bct-ra-bdp-1978-1996"
S_BDP_CTL = "bct-ra-bdp-1978-1996-controles"
S_BDP_RAC = "bct-ra-bdp-1978-1996-raccord"

GRIS = "#57606a"


# --- édition arabe -------------------------------------------------------------
# Branche arabe (figtools.lang() == "ar", rendu depuis site/ar) : libellés des figures et des
# tableaux traduits ; la sortie française est inchangée (fig_text est l'identité en français).
def _ar() -> bool:
    return figtools.lang() == "ar"


_AR = {
    # lois de règlement
    "budget unique": "الميزانية الموحّدة",
    "budget général": "الميزانية العامة",
    "titre I": "العنوان الأول",
    "budget unique d'exercice": "الميزانية الموحّدة حسب الدورة المالية",
    "titre I (budget ordinaire)": "العنوان الأول (الميزانية الاعتيادية)",
    "budget général et budgets annexes": "الميزانية العامة والميزانيات الملحقة",
    "titre I (budget ordinaire) seul": "العنوان الأول (الميزانية الاعتيادية) وحده",
    "titres I et II": "العنوانان الأول والثاني",
    "exercice": "دورة مالية",
    "gestion": "تصرّف",
    "gestion de 9 mois": "تصرّف لمدّة 9 أشهر",
    "recouvrements": "المقابيض المستخلصة",
    "paiements": "الدفوعات",
    "paiements, titre II (sections I et II)": "الدفوعات، العنوان الثاني (القسمان الأول والثاني)",
    "9 mois": "9 أشهر",
    "millions de dinars courants": "ملايين الدنانير الجارية",
    "millions de dinars courants (soldes)": "ملايين الدنانير الجارية (أرصدة)",
    # recettes ordinaires
    "Recettes fiscales et total": "المداخيل الجبائية والمجموع",
    "Recettes non fiscales et budgets annexes": "المداخيل غير الجبائية والميزانيات الملحقة",
    "monopoles au budget": "إدراج الاحتكارات في الميزانية",
    "budgets annexes hors du tableau": "خروج الميزانيات الملحقة من الجدول",
    "en % du PIB": "٪ من الناتج المحلي الإجمالي",
    "soldes, en % du PIB": "الأرصدة، ٪ من الناتج المحلي الإجمالي",
}


def _l(s: str) -> str:
    """Libellé de tableau dans la langue du rendu."""
    return _AR.get(s, s) if _ar() else s


def _f(s: str) -> str:
    """Libellé de figure dans la langue du rendu (mise en forme RTL en arabe)."""
    return figtools.fig_text(_l(s))


# --- formats -----------------------------------------------------------------
def nb(v: float, nd: int = 1) -> str:
    """Nombre à la française, espace insécable des milliers, signe moins typographique."""
    return f"{v:,.{nd}f}".replace(",", "&nbsp;").replace(".", ",").replace("-", "−")


def _cell(v, nd: int = 1) -> str:
    return "" if pd.isna(v) else nb(float(v), nd)


# =============================================================================
# 1. Lois de règlement
# =============================================================================
# Clé du précis pour chaque loi de la série (references.json, `reglement-<gestion>`).
CLES_REGLEMENT = {
    "66-2": "reglement-1954-55", "66-3": "reglement-1955-56", "66-4": "reglement-1956-57",
    "66-5": "reglement-1957-58", "66-6": "reglement-1958-59", "66-7": "reglement-1959-60",
    "66-8": "reglement-1960", "66-9": "reglement-1961", "66-10": "reglement-1962",
    "66-11": "reglement-1963", "66-14": "reglement-1964", "83-88": "reglement-1962-64",
    "83-89": "reglement-1965", "83-90": "reglement-1966", "83-91": "reglement-1967",
    "83-92": "reglement-1968", "83-93": "reglement-1969", "83-94": "reglement-1970",
    "84-31": "reglement-1971", "84-32": "reglement-1972", "84-33": "reglement-1973",
    "84-34": "reglement-1974", "84-35": "reglement-1975", "86-48": "reglement-1976",
    "86-49": "reglement-1977", "86-50": "reglement-1978", "86-51": "reglement-1979",
    "86-68": "reglement-1980", "87-13": "reglement-1981", "88-28": "reglement-1982",
    "88-29": "reglement-1983", "88-138": "reglement-1984", "90-27": "reglement-1985",
}


def _declarer_reglement() -> None:
    m = dict(figtools.meta(S_REGL))
    lois = list(dict.fromkeys(figtools.series(S_REGL)["loi"]))
    manquantes = [l for l in lois if l not in CLES_REGLEMENT]
    if manquantes:
        raise KeyError(f"lois de règlement sans clé : {manquantes}")
    m["sources"] = [CLES_REGLEMENT[l] for l in lois]
    m.pop("id", None)
    figtools.register_provenance(S_REGL, **m)


_declarer_reglement()

# bloc principal de chaque présentation (budget de l'État)
_BLOC_PRINCIPAL = {"BU": "budget unique", "BG": "budget général", "T1": "titre I"}


def reglement() -> pd.DataFrame:
    return figtools.series(S_REGL)


def _etat(d: pd.DataFrame) -> pd.DataFrame:
    return d[d.entite == "etat"]


def gestions_annuelles() -> list[str]:
    """Gestions dans l'ordre de la série, hors agrégat pluriannuel du titre II."""
    d = reglement()
    g = d[d.bloc.isin(list(_BLOC_PRINCIPAL))][["gestion"]].drop_duplicates()
    return g.gestion.tolist()


def table_reglement() -> pd.DataFrame:
    """Une ligne par gestion : recouvrements et paiements du budget de l'État (bloc principal),
    paiements du titre II (sections I et II) ; millions de dinars et texte imprimé."""
    d = _etat(reglement())
    lignes = []
    for g in gestions_annuelles():
        x = d[d.gestion == g]
        princ = x[x.bloc.isin(list(_BLOC_PRINCIPAL))]
        bloc = princ.bloc.iloc[0]

        def v(bl, poste, col="valeur_md"):
            s = x[(x.bloc == bl) & (x.poste == poste)][col]
            return s.iloc[0] if len(s) else None

        lignes.append({
            "gestion": g, "duree": x.duree.iloc[0], "presentation": x.presentation.iloc[0],
            "loi": x.loi.iloc[0], "jort": princ.jort.iloc[0], "bloc": _BLOC_PRINCIPAL[bloc],
            "recouvrements_md": v(bloc, "recouvrements"), "paiements_md": v(bloc, "paiements"),
            "recouvrements_imprime": v(bloc, "recouvrements", "texte_lu"),
            "paiements_imprime": v(bloc, "paiements", "texte_lu"),
            "t2s1_paiements_md": v("T2S1", "paiements"), "t2s2_paiements_md": v("T2S2", "paiements"),
            "t2s1_paiements_imprime": v("T2S1", "paiements", "texte_lu"),
            "t2s2_paiements_imprime": v("T2S2", "paiements", "texte_lu"),
        })
    t = pd.DataFrame(lignes)
    t["t2_paiements_md"] = t.t2s1_paiements_md + t.t2s2_paiements_md
    return t


def triennie() -> pd.DataFrame:
    """Le titre II des gestions de la triennie, réglé en un seul agrégat."""
    d = _etat(reglement())
    return d[d.duree == "triennie"]


def presentations() -> list[tuple[str, str, str]]:
    """(présentation, première gestion, dernière gestion), dans l'ordre."""
    t = table_reglement()
    out = []
    for p, g in t.groupby("presentation", sort=False):
        out.append((p, g.gestion.iloc[0], g.gestion.iloc[-1]))
    return out


def premiere_gestion_t2() -> str:
    t = table_reglement()
    return t[t.t2_paiements_md.notna()].gestion.iloc[0]


def fig_reglement():
    t = table_reglement()
    x = range(len(t))
    t = t.assign(x=list(x))
    figtools.apply_lang_font()
    fig, ax = plt.subplots(figsize=(9, 4.6))
    styles = {"BU": "o", "BG": "s", "T1": "D"}
    noms = {"BU": "budget unique d'exercice", "BG": "budget général",
            "T1": "titre I (budget ordinaire)"}
    for bloc_lib, g in t.groupby("bloc", sort=False):
        cle = [k for k, v in _BLOC_PRINCIPAL.items() if v == bloc_lib][0]
        ax.plot(g.x, g.recouvrements_md, color="#1f4e79", marker=styles[cle], ms=3.5, lw=1.6,
                label=(figtools.fig_text(f"{_l('recouvrements')}، {_l(noms[cle])}") if _ar()
                       else f"recouvrements, {noms[cle]}"))
        ax.plot(g.x, g.paiements_md, color="#c0392b", marker=styles[cle], ms=3.5, lw=1.6,
                ls="--", label=(figtools.fig_text(f"{_l('paiements')}، {_l(noms[cle])}") if _ar()
                                else f"paiements, {noms[cle]}"))
    t2 = t[t.t2_paiements_md.notna()]
    ax.plot(t2.x, t2.t2_paiements_md, color="#1a9850", marker="^", ms=3.5, lw=1.6,
            label=_f("paiements, titre II (sections I et II)"))
    # ruptures de présentation, entre deux gestions
    for p in t.presentation.drop_duplicates().iloc[1:]:
        i = int(t[t.presentation == p].x.iloc[0])
        ax.axvline(i - 0.5, color=GRIS, ls=(0, (2, 2)), lw=1, zorder=1)
    neuf = t[t.duree.str.contains("9 mois")]
    for _, r in neuf.iterrows():
        ax.annotate(_f("9 mois"), xy=(r.x, r.recouvrements_md), xytext=(0, 8),
                    textcoords="offset points", ha="center", fontsize=7, color=GRIS)
    ax.set_xticks(list(t.x))
    ax.set_xticklabels(t.gestion, rotation=90, fontsize=7)
    ax.set_ylabel(_f("millions de dinars courants"))
    ax.grid(axis="y", alpha=0.3)
    ax.legend(fontsize=7, loc="upper left", frameon=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    return fig


def _pib_long() -> dict[int, float]:
    """PIB courant publié, valeurs accolées base par base (1961-) : `figtools.denominateur`."""
    return figtools.denominateur("pib_long")


def _annee_civile(g: str) -> int | None:
    """Année d'une gestion calendaire de douze mois (« 1961 »), None sinon (exercices à
    cheval, gestion de 9 mois de 1960 : leur rapport au PIB d'une année n'aurait pas de sens)."""
    return int(g) if str(g).isdigit() else None


def fig_reglement_pib():
    """Recouvrements et paiements des gestions calendaires, en % du PIB publié de l'année."""
    t = table_reglement()
    pib = _pib_long()
    t = t.assign(annee=[_annee_civile(g) for g in t.gestion])
    t = t[[a is not None and a in pib and "9 mois" not in str(d)
           for a, d in zip(t.annee, t.duree)]]
    figtools.apply_lang_font()
    fig, ax = plt.subplots(figsize=(9, 4.6))
    for col, coul, ls, lib in (("recouvrements_md", "#1f4e79", "-", "recouvrements"),
                               ("paiements_md", "#c0392b", "--", "paiements"),
                               ("t2_paiements_md", "#1a9850", "-",
                                "paiements, titre II (sections I et II)")):
        u = t[t[col].notna()]
        ax.plot(u.annee, [100 * v / pib[int(a)] for a, v in zip(u.annee, u[col])], color=coul,
                ls=ls, marker="o", ms=3, lw=1.6, label=_f(lib))
    ax.set_ylabel(_f("en % du PIB"))
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.grid(axis="y", alpha=0.3)
    ax.legend(fontsize=7, loc="upper left", frameon=False)
    for s_ in ("top", "right"):
        ax.spines[s_].set_visible(False)
    fig.tight_layout()
    return fig


def vues_reglement():
    vues = [(_f("millions de dinars courants"), fig_reglement()),
            (_f("en % du PIB"), fig_reglement_pib())]
    vues[0][1].denominateur_exempt = ("recouvrements et paiements du budget de l'État eux-mêmes "
                                      "(le dénominateur de la part de l'État) ; vue en % du PIB")
    return vues


def _jort_ar(j: str) -> str:
    """« JORT 1966 n° 5, p. 150 » -> « الرائد الرسمي 1966 عدد 5، ص 150 »."""
    import re
    m = re.fullmatch(r"JORT (\d{4}) n° ([^,]+), p\. (.+)", str(j))
    return f"الرائد الرسمي {m.group(1)} عدد {m.group(2)}، ص {m.group(3)}" if m else str(j)


def _md_reglement_ar(t: pd.DataFrame) -> str:
    lignes = ["| التصرّف | العرض | القانون (الرائد الرسمي) | المقابيض المستخلصة | الدفوعات | "
              "العنوان الثاني، القسم الأول: الدفوعات | العنوان الثاني، القسم الثاني: الدفوعات |",
              "|---|---|---|--:|--:|--:|--:|"]
    for _, r in t.iterrows():
        g = r.gestion + (f" ({_l(r.duree)})" if "mois" in r.duree else "")
        lignes.append(
            f"| {g} | {_l(r.bloc)} | عدد {r.loi} ({_jort_ar(r.jort)}) | {r.recouvrements_imprime} | "
            f"{r.paiements_imprime} | {r.t2s1_paiements_imprime or ''} | "
            f"{r.t2s2_paiements_imprime or ''} |")
    return "\n".join(lignes)


def md_reglement() -> str:
    t = table_reglement()
    if _ar():
        return _md_reglement_ar(t)
    lignes = ["| Gestion | Présentation | Loi (JORT) | Recouvrements | Paiements | "
              "Titre II, section I : paiements | Titre II, section II : paiements |",
              "|---|---|---|--:|--:|--:|--:|"]
    for _, r in t.iterrows():
        g = r.gestion + (f" ({r.duree})" if "mois" in r.duree else "")
        lignes.append(
            f"| {g} | {r.bloc} | n° {r.loi} ({r.jort}) | {r.recouvrements_imprime} | "
            f"{r.paiements_imprime} | {r.t2s1_paiements_imprime or ''} | "
            f"{r.t2s2_paiements_imprime or ''} |")
    return "\n".join(lignes)


# =============================================================================
# 2. Recettes ordinaires (rapports annuels de la BCT)
# =============================================================================
LIB_REC = {
    "impots_directs": "Impôts directs",
    "impots_indirects": "Impôts indirects",
    "autres_droits_taxes": "Autres droits et taxes",
    "total_recettes_fiscales": "Recettes fiscales",
    "produits_domaine": "Produits du domaine",
    "produits_concessions": "Produits des concessions",
    "revenus_domaine_services": "Revenus du domaine et des services payants",
    "participations_financieres": "Produits des participations financières",
    "produits_divers": "Produits divers",
    "total_recettes_non_fiscales": "Recettes non fiscales",
    "budget_annexe_ptt": "Budget annexe des PTT",
    "budget_annexe_rtt": "Budget annexe de la RTT",
    "budget_annexe_monopoles": "Budget annexe des monopoles",
    "total": "Total des recettes ordinaires",
}
LIB_REC_AR = {
    "impots_directs": "الأداءات المباشرة",
    "impots_indirects": "الأداءات غير المباشرة",
    "autres_droits_taxes": "معاليم وأداءات أخرى",
    "total_recettes_fiscales": "المداخيل الجبائية",
    "produits_domaine": "مداخيل الأملاك",
    "produits_concessions": "مداخيل اللزمات",
    "revenus_domaine_services": "مداخيل الأملاك والخدمات بمقابل",
    "participations_financieres": "مداخيل المساهمات المالية",
    "produits_divers": "مداخيل مختلفة",
    "total_recettes_non_fiscales": "المداخيل غير الجبائية",
    "budget_annexe_ptt": "الميزانية الملحقة للبريد والبرق والهاتف",
    "budget_annexe_rtt": "الميزانية الملحقة للإذاعة والتلفزة التونسية",
    "budget_annexe_monopoles": "الميزانية الملحقة للاحتكارات",
    "total": "مجموع المداخيل الاعتيادية",
}


def lib_rec(poste: str) -> str:
    return (LIB_REC_AR if _ar() else LIB_REC)[poste]


VUE_FISCALE = ["total", "impots_indirects", "impots_directs", "autres_droits_taxes"]
VUE_AUTRES = ["participations_financieres", "revenus_domaine_services", "produits_domaine",
              "produits_concessions", "produits_divers", "budget_annexe_ptt",
              "budget_annexe_monopoles", "budget_annexe_rtt"]
_COUL = ["#1f4e79", "#c0392b", "#1a9850", "#e08214", "#6a3d9a", "#7f7f7f", "#8c564b", "#17becf"]


def recettes() -> pd.DataFrame:
    return figtools.series(S_REC)


def recettes_retenues() -> pd.DataFrame:
    d = recettes()
    return d[d.retenu.astype(str).str.lower() == "true"]


def _vue(postes, titre):
    r = recettes_retenues()
    figtools.apply_lang_font()
    fig, ax = plt.subplots(figsize=(9, 4.4))
    for p, c in zip(postes, _COUL):
        s = r[r.poste == p].sort_values("annee")
        if s.empty:
            continue
        ax.plot(s.annee, s.valeur_mdt, marker="o", ms=2.5, lw=2.2 if p == "total" else 1.5,
                color=c, label=figtools.fig_text(lib_rec(p)))
    rp = ruptures_recettes()
    figtools.marque_rupture(ax, rp["monopoles_premier_exercice"], _f("monopoles au budget"))
    figtools.marque_rupture(ax, rp["annexes_premier_exercice_sans"], _f("budgets annexes hors du tableau"))
    ax.set_ylabel(_f("millions de dinars courants"))
    ax.grid(axis="y", alpha=0.3)
    ax.legend(fontsize=7, loc="upper left", bbox_to_anchor=(0, 0.9), frameon=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_title(_f(titre), fontsize=9, loc="right" if _ar() else "left")
    fig.tight_layout()
    return fig


def fig_recettes_pib():
    """Total et recettes fiscales, exercices de douze mois, en % du PIB publié de l'année."""
    r = recettes_retenues()
    r = r[~r.exercice.astype(str).str.contains("mois")]
    pib = _pib_long()
    figtools.apply_lang_font()
    fig, ax = plt.subplots(figsize=(9, 4.4))
    for p, c in zip(VUE_FISCALE, _COUL):
        s_ = r[(r.poste == p) & r.annee.isin(pib)].sort_values("annee")
        if s_.empty:
            continue
        ax.plot(s_.annee, [100 * v / pib[int(a)] for a, v in zip(s_.annee, s_.valeur_mdt)],
                marker="o", ms=2.5, lw=2.2 if p == "total" else 1.5, color=c,
                label=figtools.fig_text(lib_rec(p)))
    ax.set_ylabel(_f("en % du PIB"))
    ax.grid(axis="y", alpha=0.3)
    ax.legend(fontsize=7, loc="upper left", frameon=False)
    for s_ in ("top", "right"):
        ax.spines[s_].set_visible(False)
    fig.tight_layout()
    return fig


def vues_recettes():
    vues = [(_l("Recettes fiscales et total"), _vue(VUE_FISCALE, "Recettes fiscales et total")),
            (_l("Recettes non fiscales et budgets annexes"),
             _vue(VUE_AUTRES, "Recettes non fiscales et budgets annexes")),
            (_f("en % du PIB"), fig_recettes_pib())]
    vues[0][1].denominateur_exempt = ("recettes du budget de l'État elles-mêmes (le dénominateur "
                                      "de la part de l'État) ; vue en % du PIB")
    return vues


# Colonnes de l'onglet « Données » : la page et le mode de lecture du fichier restent dans le
# figdata téléchargeable, pas dans la page.
COLONNES_RECETTES = ["annee", "exercice", "poste", "libelle_imprime", "valeur_mdt",
                     "valeur_imprimee", "unite_imprimee", "edition"]


def table_recettes() -> pd.DataFrame:
    r = recettes_retenues()
    t = r[["annee", "exercice", "poste", "libelle_imprime", "valeur_mdt", "valeur_imprimee",
           "unite_imprimee", "edition", "page_fichier", "lecture"]].copy()
    return t.sort_values(["annee", "poste"]).reset_index(drop=True)


def ruptures_recettes() -> dict:
    """Les ruptures de présentation, lues dans la série (éditions et valeurs)."""
    d = recettes()
    out = {}
    # Monopoles : dernier exercice où le budget annexe figure ; impôts indirects de cet
    # exercice dans les deux éditions qui l'impriment.
    mono = d[d.poste == "budget_annexe_monopoles"]
    ex = int(mono.annee.max())
    out["monopoles_dernier_exercice"] = ex
    out["monopoles_premier_exercice"] = ex + 1
    ii = d[(d.poste == "impots_indirects") & (d.annee == ex)].sort_values("edition")
    out["monopoles_ii"] = list(zip(ii.edition.astype(int), ii.valeur_mdt))
    out["monopoles_annexe"] = float(mono[mono.annee == ex].sort_values("edition").valeur_mdt.iloc[-1])
    # SITEP : l'exercice dont les impôts directs s'écartent le plus de la valeur retenue d'une
    # édition à l'autre (l'édition antérieure les imprime « déduction faite » du versement).
    idir = d[d.poste == "impots_directs"]
    exs = int(idir.loc[idir.ecart_au_retenu_mdt.abs().idxmax()].annee)
    x = idir[idir.annee == exs].sort_values("edition")
    out["sitep_exercice"] = exs
    out["sitep"] = list(zip(x.edition.astype(int), x.valeur_mdt))
    # Budgets annexes : dernière édition qui les imprime, première qui ne les imprime plus.
    ann = d[d.poste.str.startswith("budget_annexe")]
    eds = sorted(d.edition.unique())
    der = int(ann.edition.max())
    out["annexes_derniere_edition"] = der
    out["annexes_premiere_edition_sans"] = int(min(e for e in eds if e > der))
    out["annexes_premier_exercice_sans"] = int(ann.annee.max()) + 1
    # Gestion de neuf mois
    out["neuf_mois"] = d[d.exercice.str.contains("9 mois")].exercice.iloc[0]
    out["premier_exercice"] = int(d.annee.min())
    out["dernier_exercice"] = int(d.annee.max())
    out["editions"] = [int(e) for e in eds]
    return out


def controles_recettes() -> dict:
    c = figtools.series(S_REC_CTL)
    vc = c.resultat.value_counts()
    return {"n": len(c), **{k: int(v) for k, v in vc.items()}}


def md_recettes() -> str:
    r = recettes_retenues()
    cols = ["impots_directs", "impots_indirects", "autres_droits_taxes",
            "participations_financieres", "revenus_domaine_services", "produits_divers",
            "budget_annexe_ptt", "budget_annexe_monopoles", "total"]
    p = r.pivot_table(index=["annee", "exercice"], columns="poste", values="valeur_mdt",
                      aggfunc="first")
    e = r.pivot_table(index=["annee", "exercice"], columns="poste", values="edition",
                      aggfunc="first")
    if _ar():
        entete = "| السنة المالية | " + " | ".join(lib_rec(c) for c in cols) + " | الطبعات |"
    else:
        entete = "| Exercice | " + " | ".join(LIB_REC[c] for c in cols) + " | Éditions |"
    lignes = [entete, "|---|" + "--:|" * len(cols) + "---|"]
    for (an, ex), row in p.iterrows():
        eds = sorted({int(v) for v in e.loc[(an, ex)].dropna()})
        if _ar():
            ex = ex.replace("mois", "أشهر")
        lignes.append(f"| {ex} | " + " | ".join(_cell(row.get(c), 3) for c in cols)
                      + f" | {', '.join(map(str, eds))} |")
    return "\n".join(lignes)


# =============================================================================
# 3. Balance des paiements (rapports annuels de la BCT)
# =============================================================================
LIB_BDP = {
    "paiements_courants": "Paiements courants",
    "marchandises": "Marchandises (FOB)",
    "services": "Services",
    "revenus": "Revenus",
    "transferts": "Transferts",
    "mouvements_capitaux": "Mouvements de capitaux",
    "solde_general": "Solde général",
}


LIB_BDP_AR = {
    "paiements_courants": "المدفوعات الجارية",
    "marchandises": "البضائع (فوب)",
    "services": "الخدمات",
    "revenus": "المداخيل",
    "transferts": "التحويلات",
    "mouvements_capitaux": "حركة رؤوس الأموال",
    "solde_general": "الرصيد العام",
}


def lib_bdp(poste: str) -> str:
    return (LIB_BDP_AR if _ar() else LIB_BDP)[poste]


def bdp() -> pd.DataFrame:
    return figtools.series(S_BDP)


def soldes_retenus() -> pd.DataFrame:
    d = bdp()
    return d[(d.retenu.astype(str).str.lower() == "true") & (d.source == "ra")
             & (d.tableau == "soldes")]


def vues_bdp():
    vues = [(_f("millions de dinars courants"), fig_bdp()), (_f("en % du PIB"), fig_bdp(pib=True))]
    # « recettes » et « dépenses » de la balance des paiements : crédits et débits des
    # opérations avec l'extérieur, non des flux du budget de l'État.
    vues[0][1].denominateur_budgetaire = False
    return vues


def fig_bdp(pib: bool = False):
    r = soldes_retenus()
    if pib:
        den = _pib_long()
        r = r[r.annee.isin(den)].copy()
        r["valeur_md"] = [100 * v / den[int(a)] for a, v in zip(r.annee, r.valeur_md)]
    figtools.apply_lang_font()
    fig, ax = plt.subplots(figsize=(9, 4.6))
    styles = {"paiements_courants": ("#1f4e79", 2.4, "-"), "solde_general": ("#000000", 2.0, "-"),
              "mouvements_capitaux": ("#1a9850", 1.6, "-"), "marchandises": ("#c0392b", 1.4, "--"),
              "services": ("#e08214", 1.4, "--"), "revenus": ("#6a3d9a", 1.4, "--"),
              "transferts": ("#7f7f7f", 1.4, "--")}
    for p, (c, lw, ls) in styles.items():
        s = r[r.poste == p].sort_values("annee")
        ax.plot(s.annee, s.valeur_md, color=c, lw=lw, ls=ls, marker="o", ms=2.5,
                label=figtools.fig_text(lib_bdp(p)))
    ax.axhline(0, color=GRIS, lw=0.8)
    ax.set_ylabel(_f("soldes, en % du PIB") if pib else _f("millions de dinars courants (soldes)"))
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))  # années entières (pas 1977,5)
    ax.grid(axis="y", alpha=0.3)
    ax.legend(fontsize=7, loc="lower left", frameon=False, ncol=2)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    return fig


def table_bdp() -> pd.DataFrame:
    r = soldes_retenus()
    return r[["annee", "poste", "libelle_imprime", "valeur_md", "edition", "page_fichier",
              "page_imprimee"]].sort_values(["annee", "poste"]).reset_index(drop=True)


def bornes_bdp() -> dict:
    d = bdp()
    ra = d[d.source == "ra"]
    p106 = d[d.source == "pub106"]
    red = ra[ra.poste == "redevance"]
    return {"premiere_annee": int(d.annee.min()), "derniere_annee": int(d.annee.max()),
            "ed_ra": (int(ra.edition.min()), int(ra.edition.max())),
            "ed_106": (int(p106.edition.min()), int(p106.edition.max())),
            "redevance_premiere_edition": int(red.edition.min())}


def md_bdp() -> str:
    r = soldes_retenus()
    cols = list(LIB_BDP)
    p = r.pivot_table(index="annee", columns="poste", values="valeur_md", aggfunc="first")
    e = r.pivot_table(index="annee", columns="poste", values="edition", aggfunc="first")
    if _ar():
        lignes = ["| السنة | " + " | ".join(lib_bdp(c) for c in cols) + " | الطبعة |",
                  "|---|" + "--:|" * len(cols) + "---|"]
    else:
        lignes = ["| Année | " + " | ".join(LIB_BDP[c] for c in cols) + " | Édition |",
                  "|---|" + "--:|" * len(cols) + "---|"]
    for an, row in p.iterrows():
        eds = sorted({int(v) for v in e.loc[an, cols].dropna()})
        lignes.append(f"| {an} | " + " | ".join(_cell(row.get(c), 0) for c in cols)
                      + f" | {', '.join(map(str, eds))} |")
    return "\n".join(lignes)


def controles_bdp() -> dict:
    c = figtools.series(S_BDP_CTL)
    vc = c.resultat.value_counts()
    ec = c[c.resultat == "écart"]
    return {"n": len(c), **{k: int(v) for k, v in vc.items()}, "ecarts": ec}


def raccord() -> pd.DataFrame:
    return figtools.series(S_BDP_RAC)


def raccord_pub106() -> dict:
    d = raccord()
    p = d[d.reference == "pub106"]
    out = {}
    for comp in ("meme_edition", "retenu"):
        x = p[p.comparaison == comp]
        out[comp] = (int((x.resultat == "égal").sum()), len(x))
    return out


LIB_MBP5 = {"paiements_courants": "Paiements courants (solde)",
            "marchandises": "Marchandises (solde)", "services": "Services (solde)",
            "revenus": "Revenus (solde)", "transferts": "Transferts (solde)",
            "recettes": "Recettes courantes", "depenses": "Dépenses courantes"}


LIB_MBP5_AR = {"paiements_courants": "المدفوعات الجارية (الرصيد)",
               "marchandises": "البضائع (الرصيد)", "services": "الخدمات (الرصيد)",
               "revenus": "المداخيل (الرصيد)", "transferts": "التحويلات (الرصيد)",
               "recettes": "المقابيض الجارية", "depenses": "النفقات الجارية"}


def mbp5() -> pd.DataFrame:
    d = raccord()
    return d[d.reference == "mbp5"].copy()


def md_mbp5() -> str:
    m = mbp5()
    ans = sorted(m.annee.unique())
    if _ar():
        lignes = ["| البند | " + " | ".join(f"{a}: التقرير السنوي / MBP5 / الفارق" for a in ans) + " |",
                  "|---|" + "--:|" * len(ans)]
    else:
        lignes = ["| Poste | " + " | ".join(f"{a} : rapport annuel / MBP5 / écart" for a in ans) + " |",
                  "|---|" + "--:|" * len(ans)]
    for p, lib in (LIB_MBP5_AR if _ar() else LIB_MBP5).items():
        x = m[m.poste == p].set_index("annee")
        cells = []
        for a in ans:
            if a not in x.index:
                cells.append("")
                continue
            r = x.loc[a]
            if pd.isna(r.valeur_reference_md):
                cells.append(f"{nb(r.valeur_ra_md, 0)} / — / —")
            else:
                cells.append(f"{nb(r.valeur_ra_md, 0)} / {nb(r.valeur_reference_md, 1)} / "
                             f"{nb(r.ecart_md, 1)}")
        lignes.append(f"| {lib} | " + " | ".join(cells) + " |")
    return "\n".join(lignes)


def plages_mbp5() -> dict:
    """Écarts au MBP5 (valeur absolue), par poste : (min, max), lignes comparées seulement."""
    m = mbp5().dropna(subset=["ecart_md"])
    return {p: (float(g.ecart_md.abs().min()), float(g.ecart_md.abs().max()))
            for p, g in m.groupby("poste")}


# =============================================================================
# 4. Recouvrement des deux mesures budgétaires
# =============================================================================
def recouvrement_bct_reglement() -> dict | None:
    """Gestion la plus récente commune au total BCT et aux recouvrements de la loi de règlement."""
    r = recettes_retenues()
    tot = r[r.poste == "total"].set_index("annee")
    t = table_reglement()
    t = t[t.gestion.str.fullmatch(r"\d{4}")]
    t = t.assign(annee=t.gestion.astype(int)).set_index("annee")
    communs = sorted(set(tot.index) & set(t.index))
    if not communs:
        return None
    a = communs[-1]
    return {"annee": int(a), "communs": (int(communs[0]), int(a)), "n": len(communs),
            "bct": float(tot.loc[a].valeur_mdt), "bct_edition": int(tot.loc[a].edition),
            "reglement": float(t.loc[a].recouvrements_md), "loi": t.loc[a].loi,
            "bloc": t.loc[a].bloc,
            "ecart": float(tot.loc[a].valeur_mdt) - float(t.loc[a].recouvrements_md)}


# =============================================================================
# 5. Le budget du Protectorat (1893-1955) et la série de Cogneau, Dupraz et Mesplé-Somps
# =============================================================================
# Trois séries de tunisia-data (fiche sources/protectorat-finances-publiques.md) :
#   - `protectorat-recettes-publiees` : recettes fiscales publiées par exercice (documents de
#     l'époque, page imprimée dans `source`), présentation A/C/B, calendrier, série de Cogneau
#     et al. en regard (convertie en millions de francs courants par la chaîne) et années
#     absentes de la série comblées par calcul (`serie_estimee_MF`) ;
#   - `protectorat-raccord-bct` : exercices de la BCT 1958/59-1969 contre la série ;
#   - `protectorat-monopoles-cogneau` : timbre et enregistrement (`TE_MF`) et monopoles.
# La série de Cogneau et al. est sous CC BY-SA 4.0 (licence dans le catalogue).
S_PROT = "protectorat-recettes-publiees"
S_PROT_RAC = "protectorat-raccord-bct"
S_PROT_MON = "protectorat-monopoles-cogneau"

# présentations du budget des recettes, dans l'ordre (caveats de la série)
LIB_PRES = {"A": "recettes publiées, chapitres I et II (monopoles au chapitre III)",
            "C": "recettes publiées, classement de transition",
            "B": "recettes publiées, chapitres I et II moins les monopoles"}
LIB_PRES_AR = {"A": "المداخيل المنشورة، الفصلان الأول والثاني (الاحتكارات في الفصل الثالث)",
               "C": "المداخيل المنشورة، تبويب انتقالي",
               "B": "المداخيل المنشورة، الفصلان الأول والثاني مطروحًا منهما الاحتكارات"}
_AR.update({
    "série de Cogneau et al.": "سلسلة كونيو وآخرين",
    "série de Cogneau et al., années comblées par calcul": "سلسلة كونيو وآخرين، سنوات مكمَّلة بالحساب",
    "millions de francs courants (échelle logarithmique)": "ملايين الفرنكات الجارية (سلّم لوغاريتمي)",
    "15 mois": "15 شهرًا",
})


def _declarer_protectorat() -> None:
    """Réserves publiées sans le renvoi à la fiche de l'entrepôt (chemin interne)."""
    import re
    for sid in (S_PROT, S_PROT_RAC, S_PROT_MON):
        m = dict(figtools.meta(sid))
        m["caveats"] = re.sub(r"\s*Fiche : \S+\.?\s*$", "", m.get("caveats", ""))
        m.pop("fiche", None)
        m.pop("id", None)
        figtools.register_provenance(sid, **m)


_declarer_protectorat()


def lib_pres(p: str) -> str:
    return (LIB_PRES_AR if _ar() else LIB_PRES)[p]


def protectorat() -> pd.DataFrame:
    return figtools.series(S_PROT).sort_values("annee").reset_index(drop=True)


def _duree(cal) -> str | None:
    """« exercice de 15 mois (…) » -> « 15 mois » ; None si l'exercice n'est pas d'une durée
    particulière."""
    import re
    m = re.search(r"de (\d+) mois", str(cal)) if isinstance(cal, str) else None
    return f"{m.group(1)} mois" if m else None


def bornes_protectorat() -> dict:
    """Bornes, présentations, calendrier, années comblées et écarts, lus dans la série."""
    d = protectorat()
    pres = [(p, int(g.annee.min()), int(g.annee.max()))
            for p, g in d.groupby("presentation", sort=False)]
    comp = d[d.statut == "comparée"]
    ecarts = {p: (float(g.ecart_pct.min()), float(g.ecart_pct.max()))
              for p, g in comp.groupby("presentation", sort=False)}
    cal = d[d.calendrier.notna()][["annee", "calendrier"]]
    a = comp[comp.presentation == pres[0][0]]
    return {
        "premier": int(d.annee.min()), "dernier": int(d.annee.max()), "n": len(d),
        "presentations": pres, "ecarts": ecarts, "n_comparees": len(comp),
        "comblees": [int(v) for v in d[d.serie_estimee_MF.notna()].annee],
        "n_premiere": len(a), "n_premiere_sous": int((a.ecart_pct < 0).sum()),
        "calendrier": list(cal.itertuples(index=False, name=None)),
        "premier_publie": float(d.fiscal_publie_MF.iloc[0]),
        "dernier_publie": float(d.fiscal_publie_MF.iloc[-1]),
    }


def fig_protectorat():
    fig = _fig_protectorat()
    fig.denominateur_exempt = ("recettes publiées en francs sous le Protectorat : aucun PIB de la "
                               "période dans les séries du précis")
    return fig


def _fig_protectorat():
    d = protectorat()
    figtools.apply_lang_font()
    fig, ax = plt.subplots(figsize=(9, 4.8))
    marques = {"A": "o", "C": "s", "B": "D"}
    for p, g in d.groupby("presentation", sort=False):
        ax.plot(g.annee, g.fiscal_publie_MF, color="#1f4e79", marker=marques.get(p, "o"),
                ms=3, lw=1.6, label=figtools.fig_text(lib_pres(p)))
    # série de Cogneau et al. : les années absentes coupent le trait
    ax.plot(d.annee, d.serie_tax_revenue_MF, color="#c0392b", lw=1.4, ls="--",
            marker=".", ms=3, label=_f("série de Cogneau et al."))
    e = d[d.serie_estimee_MF.notna()]
    ax.plot(e.annee, e.serie_estimee_MF, ls="none", marker="o", ms=5, mfc="white",
            mec="#c0392b", mew=1.2, label=_f("série de Cogneau et al., années comblées par calcul"))
    # changements de présentation, entre deux exercices
    for p in d.presentation.drop_duplicates().iloc[1:]:
        a = int(d[d.presentation == p].annee.iloc[0])
        ax.axvline(a - 0.5, color=GRIS, ls=(0, (2, 2)), lw=1, zorder=1)
    # exercices d'une durée autre que douze mois
    for _, r in d.iterrows():
        du = _duree(r.calendrier)
        if du:
            haut = int(du.split()[0]) > 12  # plus long qu'une année : au-dessus, plus court : dessous
            ax.annotate(_f(du), xy=(r.annee, r.fiscal_publie_MF), xytext=(0, 9 if haut else -14),
                        textcoords="offset points", ha="center", fontsize=7, color=GRIS)
    ax.set_yscale("log")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", "\u202f")))
    ax.set_ylabel(_f("millions de francs courants (échelle logarithmique)"))
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.grid(axis="y", alpha=0.3, which="both")
    ax.legend(fontsize=7, loc="upper left", frameon=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    return fig


COLONNES_PROTECTORAT = ["annee", "presentation", "calendrier", "fiscal_publie_MF",
                        "serie_tax_revenue_MF", "ecart_pct", "serie_estimee_MF", "statut",
                        "source"]


def table_protectorat() -> pd.DataFrame:
    return protectorat()


def md_protectorat() -> str:
    d = protectorat()
    if _ar():
        lignes = ["| السنة المالية | طريقة العرض | المداخيل الجبائية المنشورة | سلسلة كونيو وآخرين | "
                  "الفارق (%) | المصدر |", "|---|---|--:|--:|--:|---|"]
    else:
        lignes = ["| Exercice | Présentation | Recettes fiscales publiées | Série de Cogneau et al. | "
                  "Écart (%) | Source |", "|---|---|--:|--:|--:|---|"]
    for _, r in d.iterrows():
        ex = str(r.annee) + (f" ({_l(_duree(r.calendrier))})" if _duree(r.calendrier) else "")
        if pd.notna(r.serie_tax_revenue_MF):
            serie = nb(r.serie_tax_revenue_MF, 2)
        elif pd.notna(r.serie_estimee_MF):
            serie = f"*{nb(r.serie_estimee_MF, 2)}*"
        else:
            serie = ""
        lignes.append(f"| {ex} | {r.presentation} | {nb(r.fiscal_publie_MF, 2)} | {serie} | "
                      f"{_cell(r.ecart_pct, 1)} | {r.source} |")
    return "\n".join(lignes)


def raccord_protectorat() -> pd.DataFrame:
    return figtools.series(S_PROT_RAC)


def bornes_raccord() -> dict:
    """Pour chaque exercice de la BCT, l'alignement (année a ou a+1 de la série) le plus
    proche ; plages d'écart par alignement."""
    r = raccord_protectorat()
    r = r.assign(abs_ecart=r.ecart_pct.abs(), ex=r.exercice_bct.str.split(",").str[0])
    deux = r[r.groupby("ex").alignement.transform("nunique") == 2]  # comparé aux deux années
    proche = deux.loc[deux.groupby("ex", sort=False).abs_ecart.idxmin()]
    plages = {a: (float(g.ecart_pct.min()), float(g.ecart_pct.max()))
              for a, g in r.groupby("alignement")}
    # monopoles : alignement principal (a+1), l'exercice de neuf mois à part
    mono = r[(r.alignement == "a+1")].dropna(subset=["monopoles_ratio"])
    neuf = mono[mono.ex.str.contains("9 mois")]
    mono_12 = mono[~mono.ex.str.contains("9 mois")]
    return {"n_exercices": r.ex.nunique(), "n_deux": deux.ex.nunique(), "plages": plages,
            "proche": proche.alignement.value_counts().to_dict(),
            "proche_a": [e.split(" ")[0] for e in proche[proche.alignement == "a"].ex],
            "neuf_mois": r[r.ex.str.contains("9 mois")].ex.iloc[0].split(" ")[0],
            "premiere_serie": int(r.annee_serie.min()), "derniere_serie": int(r.annee_serie.max()),
            "premier_ex": r.exercice_bct.iloc[0].split(",")[0],
            "dernier_ex": r.exercice_bct.iloc[-1].split(",")[0],
            "mono_ratio": (float(mono_12.monopoles_ratio.min()), float(mono_12.monopoles_ratio.max())),
            "mono_ratio_neuf": float(neuf.monopoles_ratio.iloc[0]),
            "mono_dernier": mono.exercice_bct.iloc[-1].split(",")[0]}


def md_raccord() -> str:
    r = raccord_protectorat()
    if _ar():
        lignes = ["| السنة المالية للبنك المركزي (الطبعة، الصفحة) | سنة السلسلة | المحاذاة | "
                  "الأداءات المباشرة وغير المباشرة (البنك المركزي) | المداخيل الجبائية (السلسلة) | "
                  "الفارق (%) | الاحتكارات (البنك المركزي، ميزانية ملحقة) | الاحتكارات (السلسلة) |",
                  "|---|---|---|--:|--:|--:|--:|--:|"]
    else:
        lignes = ["| Exercice de la BCT (édition, page) | Année de la série | Alignement | "
                  "Impôts directs et indirects (BCT) | Recettes fiscales (série) | Écart (%) | "
                  "Monopoles (BCT, budget annexe) | Monopoles (série) |",
                  "|---|---|---|--:|--:|--:|--:|--:|"]
    for _, x in r.iterrows():
        ex = x.exercice_bct
        if _ar():
            ex = ex.replace("mois", "أشهر").replace("RA", "ت.س.").replace("p.", "ص")
        lignes.append(f"| {ex} | {x.annee_serie} | {x.alignement} | {nb(x.bct_dir_ind_MD, 3)} | "
                      f"{nb(x.serie_tax_MD, 3)} | {nb(x.ecart_pct, 1)} | "
                      f"{_cell(x.bct_monopoles_MD, 3)} | {nb(x.serie_monopoles_MD, 3)} |")
    return "\n".join(lignes)


SEUIL_TE_MF = 1.5  # tolérance du rapprochement, en millions de francs (choix de méthode)


def timbre_enregistrement() -> dict:
    """Timbre et enregistrement contre la série (exercices où les règlements sont sommés par
    article) : part dans les recettes fiscales de la série ; écart de la série aux chapitres I
    et II publiés, une fois ôtés le timbre et l'enregistrement ; supplément des monopoles de la
    série sur le chapitre III et le timbre et l'enregistrement. Calculs sur valeurs lues."""
    m = figtools.series(S_PROT_MON).set_index("annee")
    p = protectorat().set_index("annee")
    x = m.join(p[["fiscal_publie_MF", "serie_tax_revenue_MF"]])
    x["part_te"] = x.TE_MF / x.serie_tax_revenue_MF * 100
    x["cote_impots"] = x.serie_tax_revenue_MF - (x.fiscal_publie_MF - x.TE_MF)
    proches = x[x.cote_impots.abs() <= SEUIL_TE_MF]
    return {"annees": [int(a) for a in x.index], "n": len(x),
            "premier": int(x.index.min()), "dernier": int(x.index.max()),
            "te": (float(x.TE_MF.min()), float(x.TE_MF.max())),
            "part_te": (float(x.part_te.min()), float(x.part_te.max())),
            "seuil": SEUIL_TE_MF, "n_proches": len(proches),
            "hors": [int(a) for a in x.index if a not in proches.index],
            "supplement": (float(x.reste_III_TE_MF.min()), float(x.reste_III_TE_MF.max())),
            "ratio": (float(x.auteurs_sur_monop.min()), float(x.auteurs_sur_monop.max())),
            "table": x}
