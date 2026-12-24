"""Figures du chapitre de l'assistance sociale.

Quatre figures, toutes lues par `figtools.series()` :

  - l'allocation mensuelle du programme national d'aide aux familles nécessiteuses, en dinars
    courants et en dinars constants de l'année de base du déflateur (`pnafn-allocation`), et,
    comme famille à part jamais reliée à elle, les quinze points annuels d'une figure de la
    Banque mondiale (`pnafn-transfert-smig-banque-mondiale`) ;
  - la montée en charge : allocataires et ménages du transfert permanent, 2010-2026, puis
    enfants allocataires par tranche d'âge, 2022-2026, par famille de sources
    (`mas-amen-social-2023-beneficiaires-bruts`, `amen-social-effectifs-suivi`) ;
  - les allocataires du transfert mensuel, stock de décembre, entrées et sorties, 2018-2023
    (`mas-amen-social-2023-beneficiaires-bruts`) ;
  - les crédits affectés au programme Amen social par intervention, 2021-2023
    (`mas-amen-social-2023-credits-bruts`), en millions de dinars puis, pour le total et le
    transfert mensuel, en part du PIB aux prix courants des comptes de la nation
    (`cnat-pib-nominal`) : les trois années relèvent de la seule base 2015, rien n'est chaîné.

Le déflateur est celui du volume « Le marché du travail » : le module est chargé PAR SON
CHEMIN, sans être déplacé (deux paquets `figures` portent le même nom ; un import par
`sys.path` les confondrait). Quand il sera partagé sous `scripts/`, seule `_deflateur()`
change.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

_SCRIPTS = Path(__file__).resolve().parents[4] / "scripts"
sys.path.insert(0, str(_SCRIPTS))
import figtools  # noqa: E402
import openfisca_tables as ot  # noqa: E402

HERE = Path(__file__).resolve().parent
SERIE_PNAFN = "pnafn-allocation"
SERIE_ALLOCATAIRES = "mas-amen-social-2023-beneficiaires-bruts"
SERIE_CREDITS = "mas-amen-social-2023-credits-bruts"
SERIE_PIB = "cnat-pib-nominal"
SERIE_PNAFN_BM = "pnafn-transfert-smig-banque-mondiale"
SERIE_ETUDES = "pnafn-montants-etudes"
SERIE_ALLOCATAIRES_TABLEAU = "amen-social-allocataires-tableau"
SERIE_SUIVI = "amen-social-effectifs-suivi"
# Dernière année où le montant du dernier palier est constaté par un texte : l'arrêté conjoint
# du 10 juillet 2024 dit l'allocation « fixée à 180 dinars » à la date de sa publication.
ANNEE_CONSTAT = 2024

GRIS, ORANGE, BLEU, VERT, ROUGE, VIOLET = (
    "#8b949e", "#b45309", "#1f6feb", "#2da44e", "#cf222e", "#8250df")


def _deflateur():
    """Le déflateur du volume « Le marché du travail », chargé par son chemin."""
    chemin = HERE.parents[1] / "marche_travail" / "figures" / "deflateur.py"
    spec = importlib.util.spec_from_file_location("deflateur_marche_travail", chemin)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


DEFLATEUR = _deflateur()
ANNEE_BASE = DEFLATEUR.ANNEE_BASE
SERIES_IPC = DEFLATEUR.SERIES_IPC

figtools.register_provenance(
    SERIE_PNAFN,
    titre="Allocation mensuelle du programme national d'aide aux familles nécessiteuses",
    titre_ar="المنحة الشهرية للبرنامج الوطني لمساعدة العائلات المعوزة",
    sources=["arrete-2024-07-10-allocation-pauvres"],
    unite=f"dinars par mois (prix courants et constants de {ANNEE_BASE})",
    unite_ar=f"دينار في الشهر (بالأسعار الجارية والثابتة لسنة {ANNEE_BASE})",
    perimetre="montant mensuel de l'allocation du programme, onze paliers de 1987 à 2018",
    perimetre_ar="المبلغ الشهري لمنحة البرنامج، أحد عشر مستوى من 1987 إلى 2018",
    caveats=("Les dates de tous les paliers et les montants antérieurs à 180 dinars restent à "
             "fiabiliser. Le montant de 180 dinars est constaté par l'arrêté conjoint du "
             "10 juillet 2024 à la date de sa publication. Le pouvoir d'achat est calculé "
             "avec l'indice annuel moyen des prix à la consommation."),
    caveats_ar=("لا تزال تواريخ جميع المستويات والمبالغ السابقة لمبلغ 180 دينارًا بحاجة إلى "
                "توثيق. وتُحسب القوة الشرائية بمؤشر أسعار الاستهلاك السنوي المتوسط."),
)


figtools.register_provenance(
    SERIE_ETUDES,
    titre="Montants mensuels de l'allocation du programme national d'aide aux familles nécessiteuses rapportés par des études, des documents et la presse",
    sources=["mas-bm-ciblage-2021", "bad-2013-subventions-aides-directes",
             "unicef-2019-garantie-allocation-enfants", "economiste-maghrebin-2018-01-15"],
    unite="dinars par mois (prix courants)",
    perimetre=("montants mensuels cités par quatre documents, chacun une famille distincte, "
               "jamais raccordée à une autre ; aucun ne cite de texte de droit"),
    caveats=("Quatre familles : le rapport de ciblage de la Banque mondiale pour le ministère "
             "(2021, p. 50, six montants), la version provisoire du rapport de la BAD et du CRES "
             "(30 mars 2013, p. 12, 100 dinars en 2012), le rapport du ministère et de l'UNICEF "
             "(décembre 2019, p. 18, 180 dinars en janvier 2018) et un article de presse "
             "(15 janvier 2018, propos du ministre et ordre du chef du gouvernement). Aucune ne "
             "cite le texte qui fixe le montant ; les dates sont celles des documents, au mois ou "
             "à l'année. Le plafond de 585 dinars de revenu annuel moyen ajusté de la circulaire "
             "du 27 mai 2011 et les 10 dinars par enfant scolarisé sont d'autres grandeurs : "
             "hors figure. Le pouvoir d'achat est calculé avec l'indice annuel moyen des prix à "
             "la consommation de l'année de la date citée."),
)


figtools.register_provenance(
    SERIE_ALLOCATAIRES_TABLEAU,
    titre="Allocataires de l'aide monétaire permanente, par date et par source, 2010-2026",
    sources=["mas-amen-social-2023", "banquemondiale2021pad4414", "banquemondiale2022pad4815",
             "banquemondiale2026ppiaf000292", "banquemondiale2025isr04716",
             "banquemondiale2026isr08116"],
    unite="allocataires (individus ou familles) ou ménages",
    perimetre=("stocks de décembre 2018 à 2023 du ministère des Affaires sociales et décomptes de "
               "ménages rapportés par cinq documents de la Banque mondiale, une valeur par ligne "
               "du tableau « Allocataires de l'aide monétaire permanente, par date et par source »"),
    caveats=("Deux grandeurs distinctes : des allocataires, individus ou familles, au sens de "
             "l'arrêté conjoint du 19 mai 2020, pour le ministère, et des ménages pour la Banque "
             "mondiale, dont les décomptes sont ceux du ministère rapportés ; leurs dates, "
             "arrêtés au jour, au mois ou à l'année, diffèrent. Chaque document est une famille "
             "à part, jamais raccordée à une autre. Un même mois d'avril 2026 porte deux totaux "
             "(386 351 et 387 668) dans le même rapport. Le fichier reprend à l'identique les "
             "valeurs du tableau du chapitre."),
)


def _fr(nombre: float, decimales: int = 0) -> str:
    """Nombre à la française : espace insécable fine entre les milliers, virgule décimale."""
    texte = f"{nombre:,.{decimales}f}".replace(",", " ").replace(".", ",")
    return texte


# --- l'allocation du programme d'aide aux familles nécessiteuses -------------------------------

def _paliers() -> list[tuple[str, float]]:
    df = figtools.series(SERIE_PNAFN)
    return [(str(d)[:10], float(v)) for d, v in zip(df["date"], df["montant"])]


def _abscisse(date_iso: str) -> float:
    return int(date_iso[:4]) + (int(date_iso[5:7]) - 1) / 12


def serie_aide_permanente() -> list[tuple[str, float, float, bool]]:
    """(date, montant courant, montant en dinars de l'année de base, est un palier).

    Une ligne par palier et une par début d'année, de 1987 à l'année du constat de 2024.
    """
    paliers = _paliers()
    ipc = DEFLATEUR.ipc()
    dates_paliers = {d for d, _ in paliers}
    debut = int(paliers[0][0][:4])
    dates = sorted(dates_paliers | {f"{a}-01-01" for a in range(debut, ANNEE_CONSTAT + 1)})
    lignes = []
    for date in dates:
        montant = next(m for d, m in reversed(paliers) if d <= date)
        annee = int(date[:4])
        lignes.append((date, montant, montant * ipc[ANNEE_BASE] / ipc[annee],
                       date in dates_paliers))
    return lignes


def points_banque_mondiale() -> list[tuple[int, float, float]]:
    """(année, transfert mensuel en dinars courants, en dinars de l'année de base) : les
    étiquettes des barres d'une figure de la Banque mondiale, une valeur par année, quinze
    années irrégulières. Famille à part : jamais reliée aux paliers, rien n'est interpolé."""
    df = figtools.series(SERIE_PNAFN_BM)
    df = df[df["grandeur"] == "transfert_mensuel_pnafn"]
    ipc = DEFLATEUR.ipc()
    return sorted((int(a), float(v), float(v) * ipc[ANNEE_BASE] / ipc[int(a)])
                  for a, v in zip(df["date_reference"], df["valeur"]))


SERIE_CHAPITRE = "Série du chapitre (paliers sans texte)"
SERIE_BANQUE = "Banque mondiale, figure de 2022 (valeur de l'année)"
ARRETE_2024 = ("arrete-2024-07-10-allocation-pauvres", 2024 + 6.5 / 12)

# Les familles d'études : (libellé, couleur, marque). Chacune a sa couleur et sa marque, et
# n'est jamais reliée à une autre ni à la série du chapitre.
VERT_FONCE, CYAN = "#0f766e", "#0891b2"
FAMILLES = {
    "ciblage-2021": ("Rapport de ciblage Banque mondiale / ministère, 2021, p. 50", VERT_FONCE, "D"),
    "bad-cres-2013": ("BAD et CRES, version provisoire de mars 2013, p. 12", ROUGE, "^"),
    "unicef-2019": ("Ministère et UNICEF, décembre 2019, p. 18", VIOLET, "v"),
    "presse-2018": ("L'Économiste maghrébin, 15 janvier 2018", CYAN, "P"),
}
# Tailles distinctes : à valeur égale (180 D en 2018) les marques s'emboîtent et restent lisibles.
TAILLES = {"ciblage-2021": 70, "bad-cres-2013": 80, "unicef-2019": 150, "presse-2018": 110}
FAMILLE_BM2022 = ("Banque mondiale, figure de 2022 (une valeur par année)", BLEU, "s")
LIBELLE_FAMILLE = {cle: v[0] for cle, v in FAMILLES.items()}


def points_etudes() -> list[dict]:
    """Les montants des études : une ligne par valeur, avec abscisse et pouvoir d'achat."""
    df = figtools.series(SERIE_ETUDES)
    ipc = DEFLATEUR.ipc()
    lignes = []
    for r in df.itertuples():
        annee = int(str(r.date_reference)[:4])
        lignes.append({
            "famille": r.famille, "date": str(r.date_reference), "precision": r.precision_date,
            "x": _place(str(r.date_reference), r.precision_date), "courant": float(r.valeur),
            "reel": float(r.valeur) * ipc[ANNEE_BASE] / ipc[annee], "source": r.source,
            "page": "" if str(r.page) == "nan" else str(r.page).replace(".0", ""),
            "citation": r.citation, "remarque": r.remarque, "nature": r.nature})
    return lignes


def table_aide_permanente():
    import pandas as pd
    lignes = [
        {"Série": SERIE_CHAPITRE,
         "Date de l'état": ot.formate_date(d, figtools.lang()),
         "Allocation mensuelle (D courants)": ot.formate_dinars(m),
         f"Pouvoir d'achat (D de {ANNEE_BASE})": ot.formate_dinars(round(r, 1)),
         "Point de mesure": "Changement de palier, sans texte" if p else "Repère annuel",
         "Source": "—"}
        for d, m, r, p in serie_aide_permanente()]
    ipc = DEFLATEUR.ipc()
    lignes.append(
        {"Série": "Arrêté conjoint du 10 juillet 2024",
         "Date de l'état": "juillet 2024 (publication)",
         "Allocation mensuelle (D courants)": ot.formate_dinars(180.0),
         f"Pouvoir d'achat (D de {ANNEE_BASE})": ot.formate_dinars(round(180.0 * ipc[ANNEE_BASE] / ipc[2024], 1)),
         "Point de mesure": "Montant constaté par un texte", "Source": ARRETE_2024[0]})
    lignes += [
        {"Série": SERIE_BANQUE,
         "Date de l'état": str(a),
         "Allocation mensuelle (D courants)": ot.formate_dinars(m),
         f"Pouvoir d'achat (D de {ANNEE_BASE})": ot.formate_dinars(round(r, 1)),
         "Point de mesure": "Étiquette de la figure, année entière",
         "Source": "banquemondiale2022pad4815"}
        for a, m, r in points_banque_mondiale()]
    lignes += [
        {"Série": LIBELLE_FAMILLE[q["famille"]],
         "Date de l'état": _date_lisible(q["date"], q["precision"]),
         "Allocation mensuelle (D courants)": ot.formate_dinars(q["courant"]),
         f"Pouvoir d'achat (D de {ANNEE_BASE})": ot.formate_dinars(round(q["reel"], 1)),
         "Point de mesure": ("Annonce rapportée" if q["nature"] == "annonce"
                             else "Montant rapporté, sans texte cité"),
         "Source": q["source"] + (f", p. {q['page']}" if q["page"] else "")}
        for q in points_etudes()]
    return pd.DataFrame(lignes)


def _place_infobulle(artiste, texte):
    figtools.infobulle(artiste, texte)


def _vue_aide(reel: bool):
    """Une vue : dinars courants (reel=False) ou pouvoir d'achat en dinars de l'année de base."""
    figtools.apply_lang_font()
    ft = figtools.fig_text
    serie = serie_aide_permanente()
    x = [_abscisse(d) for d, *_ in serie] + [ANNEE_CONSTAT + 0.55]
    idx = 2 if reel else 1
    y = [ligne[idx] for ligne in serie] + [serie[-1][idx]]
    fig, ax = plt.subplots(figsize=(9.8, 5.8))
    ax.step(x, y, where="post", color=GRIS, lw=1.6, ls=":",
            label=ft("Série du chapitre : paliers sans texte (marque creuse)"), zorder=2)
    for xi, (d, m, r, est_palier) in zip(x, serie):
        if not est_palier:
            continue
        v = r if reel else m
        pt = ax.scatter([xi], [v], facecolors="white", edgecolors=GRIS, marker="o", s=44,
                        linewidths=1.6, zorder=4)
        _place_infobulle(pt, f"Palier de la série du chapitre, sans texte : {_fr(m, 1)} D "
                             f"depuis le {ot.formate_date(d, 'fr')}"
                             + (f" ; {_fr(r, 1)} D de {ANNEE_BASE}" if reel else ""))
    # Le seul montant constaté par un texte : l'arrêté conjoint du 10 juillet 2024.
    ipc = DEFLATEUR.ipc()
    v24 = 180.0 * ipc[ANNEE_BASE] / ipc[2024] if reel else 180.0
    pt = ax.scatter([ARRETE_2024[1]], [v24], color="#24292f", marker="s", s=58, zorder=7,
                    label=ft("Montant constaté par un texte : arrêté conjoint du 10 juillet 2024"))
    _place_infobulle(pt, "Arrêté conjoint du 10 juillet 2024 : allocation fixée à 180 D à la "
                         "date de sa publication")
    # La famille de la Banque mondiale de 2022 : points seuls, au milieu de leur année.
    lib, coul, marque = FAMILLE_BM2022
    for a, m, r in points_banque_mondiale():
        v = r if reel else m
        pt = ax.scatter([a + 0.5], [v], marker=marque, s=46, facecolors="none", edgecolors=coul,
                        linewidths=1.5, zorder=6)
        _place_infobulle(pt, f"{lib} : {_fr(m, 1)} D en {a}")
    ax.scatter([], [], marker=marque, s=46, facecolors="none", edgecolors=coul, linewidths=1.5,
               label=ft(lib))
    # Chaque étude : sa couleur, sa marque, jamais reliée.
    pts = points_etudes()
    for cle, (lib, coul, marque) in FAMILLES.items():
        for q in [q for q in pts if q["famille"] == cle]:
            v = q["reel"] if reel else q["courant"]
            pt = ax.scatter([q["x"]], [v], marker=marque, s=TAILLES[cle], facecolors="none",
                            edgecolors=coul, linewidths=1.6, zorder=6)
            _place_infobulle(pt, f"{lib} : {_fr(q['courant'], 1)} D "
                                 f"({_date_lisible(q['date'], q['precision'])})"
                                 + (f" ; {_fr(q['reel'], 1)} D de {ANNEE_BASE}" if reel else ""))
        ax.scatter([], [], marker=marque, s=60, facecolors="none", edgecolors=coul,
                   linewidths=1.6, label=ft(lib))
    # Deux dates qui divergent : repère et infobulle.
    ax.set_ylim(0, max(ax.get_ylim()[1], 0) * 1.08)
    ymax = ax.get_ylim()[1]

    def repere(x0, x1, montant, texte, bulle, frac):
        def v(m, xx):
            return m * ipc[ANNEE_BASE] / ipc[int(xx)] if reel else m
        y0, y1 = v(montant, x0), v(montant, x1)
        seg, = ax.plot([x0, x1], [y0, y1], color="#57606a", lw=1.6, zorder=3)
        _place_infobulle(seg, bulle)
        ax.annotate(ft(texte), xy=((x0 + x1) / 2, (y0 + y1) / 2), xytext=(2016.2, frac * ymax),
                    textcoords="data", ha="left", va="center", fontsize=7.8, color="#57606a",
                    arrowprops={"arrowstyle": "-", "color": "#8c959f", "lw": 0.6})
    repere(2014.5, 2015.0, 150, "150 D : 2014 (rapport de ciblage)\nou 1er janvier 2015 (série)",
           "150 D : l'année 2014 selon le rapport de ciblage, le 1er janvier 2015 selon la "
           "série du chapitre ; aucun texte ne tranche", 0.56)
    repere(2018 + 1.5 / 12, 2018.25, 180, "180 D : février 2018 (rapport de ciblage)\n"
           "ou 1er avril 2018 (série)",
           "180 D : février 2018 selon le rapport de ciblage, le 1er avril 2018 selon la série "
           "du chapitre ; aucun texte ne tranche", 0.38)
    ax.set_xlim(1986, ANNEE_CONSTAT + 1.5)
    unite = f"Dinars par mois de {ANNEE_BASE}" if reel else "Dinars courants par mois"
    ax.set_ylabel(ft(unite))
    ax.set_xlabel(ft("Année"))
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left", fontsize=7.8)
    fig.tight_layout()
    return fig


def vues_aide_permanente():
    return [("Dinars courants", _vue_aide(False)),
            (f"Pouvoir d'achat (dinars de {ANNEE_BASE})", _vue_aide(True))]


def fig_aide_permanente():
    return _vue_aide(False)


# --- les allocataires du transfert mensuel, 2018-2023 -----------------------------------------

def _valeurs(serie: str, indicateur: str, dimension: str) -> dict[int, float]:
    df = figtools.series(serie)
    lignes = df[(df["indicateur"] == indicateur) & (df["dimension"] == dimension)]
    return {int(a): float(v) for a, v in zip(lignes["annee"], lignes["valeur"])}


def donnees_allocataires() -> dict[str, dict[int, float]]:
    return {
        "stock": _valeurs(SERIE_ALLOCATAIRES, "bénéficiaires du transfert mensuel",
                          "stock décembre"),
        "entrees": _valeurs(SERIE_ALLOCATAIRES, "entrées", "transfert mensuel"),
        "sorties": _valeurs(SERIE_ALLOCATAIRES, "sorties", "transfert mensuel"),
        "solde": _valeurs(SERIE_ALLOCATAIRES, "solde net", "transfert mensuel"),
    }


# Une famille par document : (libellé, couleur, marque). Les décomptes de ménages de la Banque
# mondiale ont une marque creuse, les allocataires du ministère un trait plein.
PIECES_MENAGES = {
    "banquemondiale2021pad4414": ("Banque mondiale, document d'évaluation, mars 2021", VERT, "D"),
    "banquemondiale2022pad4815": ("Banque mondiale, financement additionnel, mars 2022", ROUGE, "^"),
    "banquemondiale2026ppiaf000292": ("Banque mondiale, second financement additionnel, mars 2026",
                                      VIOLET, "v"),
    "banquemondiale2025isr04716": ("Banque mondiale, rapport d'exécution, novembre 2025",
                                   "#0891b2", "P"),
    "banquemondiale2026isr08116": ("Banque mondiale, rapport d'exécution, juillet 2026",
                                   ORANGE, "X"),
}


def donnees_tableau() -> list[dict]:
    """Les lignes du tableau des allocataires : une valeur, sa date, sa grandeur, sa source."""
    df = figtools.series(SERIE_ALLOCATAIRES_TABLEAU)
    lignes = []
    for r in df.itertuples():
        d = str(r.date_reference)
        lignes.append({"date": d, "precision": r.precision_date, "x": _place(d, r.precision_date),
                       "grandeur": r.grandeur, "valeur": float(r.valeur), "unite": r.unite,
                       "source": r.source, "emplacement": r.emplacement})
    return sorted(lignes, key=lambda q: (q["x"], q["grandeur"], q["valeur"]))


def table_allocataires():
    """Onglet Données : toutes les valeurs du tableau, puis les flux de la seconde vue."""
    import pandas as pd
    lignes = [{"Date": _date_lisible(q["date"], q["precision"]),
               "Grandeur": ("Allocataires selon le ministère (individus ou familles)"
                            if q["grandeur"] == "allocataires_ministere"
                            else "Ménages selon la Banque mondiale"),
               "Valeur": _fr(q["valeur"]),
               "Source": f"{q['source']}, {q['emplacement']}"} for q in donnees_tableau()]
    d = donnees_allocataires()
    for cle, nom in (("entrees", "Entrées de l'année (ministère)"),
                     ("sorties", "Sorties de l'année (ministère)"),
                     ("solde", "Solde de l'année (ministère)")):
        lignes += [{"Date": str(a), "Grandeur": nom, "Valeur": _fr(d[cle][a]),
                    "Source": "mas-amen-social-2023, tabl. 4 et 13"} for a in sorted(d[cle])]
    for r in points_part_menages():
        nature = ("interpolé entre les recensements de l'INS (calcul du guide)" if r["interpole"]
                  else "recensement de l'INS")
        lignes.append({"Date": _date_lisible(r["date"], r["precision"]),
                       "Grandeur": f"Ménages de la Banque mondiale, en % des ménages du pays "
                                   f"({_fr(r['menages_pays'])} en {r['annee']}, {nature})",
                       "Valeur": _fr(r["part"], 1),
                       "Source": f"{r['source']}, {r['emplacement']} ; ins-menages-recensements"})
    return pd.DataFrame(lignes)


def _fig_stock():
    figtools.apply_lang_font()
    ft = figtools.fig_text
    q = donnees_tableau()
    fig, ax = plt.subplots(figsize=(10, 5.4))
    mini = [r for r in q if r["grandeur"] == "allocataires_ministere"]
    ax.plot([r["x"] for r in mini], [r["valeur"] / 1000 for r in mini], color=BLEU, lw=2,
            zorder=3, label=ft("Ministère des Affaires sociales : allocataires en décembre "
                               "(individus ou familles)"))
    for r in mini:
        pt = ax.scatter([r["x"]], [r["valeur"] / 1000], color=BLEU, s=34, zorder=5)
        figtools.infobulle(pt, f"Ministère, {_date_lisible(r['date'], r['precision'])} : "
                               f"{_fr(r['valeur'])} allocataires")
        ax.annotate(_fr(r["valeur"]), xy=(r["x"], r["valeur"] / 1000), xytext=(0, 8),
                    textcoords="offset points", ha="center", fontsize=8, color=BLEU)
    for cle, (lib, coul, marque) in PIECES_MENAGES.items():
        pts = [r for r in q if r["source"] == cle]
        for r in pts:
            pt = ax.scatter([r["x"]], [r["valeur"] / 1000], marker=marque, s=70,
                            facecolors="none", edgecolors=coul, linewidths=1.7, zorder=6)
            figtools.infobulle(pt, f"{lib}, {_date_lisible(r['date'], r['precision'])} : "
                                   f"{_fr(r['valeur'])} ménages ({r['emplacement']})")
        ax.scatter([], [], marker=marque, s=70, facecolors="none", edgecolors=coul,
                   linewidths=1.7, label=ft(f"{lib} : ménages"))
    ax.set_ylim(0, max(r["valeur"] for r in q) / 1000 * 1.15)
    ax.set_xlim(2009.3, 2027.2)
    ax.set_xticks(range(2010, 2027, 2))
    ax.set_ylabel(ft("Allocataires ou ménages (milliers)"))
    ax.set_xlabel(ft("Date du décompte"))
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left", fontsize=7.8)
    fig.tight_layout()
    return fig


def _fig_flux():
    figtools.apply_lang_font()
    ft = figtools.fig_text
    d = donnees_allocataires()
    annees = sorted(d["entrees"])
    largeur = 0.38
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    ax.bar([a - largeur / 2 for a in annees], [d["entrees"][a] / 1000 for a in annees],
           largeur, color=VERT, label=ft("Entrées"))
    ax.bar([a + largeur / 2 for a in annees], [d["sorties"][a] / 1000 for a in annees],
           largeur, color=ROUGE, label=ft("Sorties"))
    for a in annees:
        ax.annotate(_fr(d["entrees"][a]), xy=(a - largeur / 2, d["entrees"][a] / 1000),
                    xytext=(0, 3), textcoords="offset points", ha="center", fontsize=8)
        ax.annotate(_fr(d["sorties"][a]), xy=(a + largeur / 2, d["sorties"][a] / 1000),
                    xytext=(0, 3), textcoords="offset points", ha="center", fontsize=8)
    ax.set_xticks(annees)
    ax.set_ylabel(ft("Allocataires (milliers)"))
    ax.set_xlabel(ft("Année"))
    ax.grid(True, axis="y", alpha=0.3)
    ax.legend(loc="upper left", fontsize=8.5)
    fig.tight_layout()
    return fig


def _effectifs(vues):
    """Décomptes de personnes ou de ménages : la série citée mêle des millions de dinars
    à ses effectifs (unité « selon la ligne »), qui ne disent pas la nature de la figure."""
    vues[0][1].denominateur_nature = "effectif"
    return vues


_L_MENAGES = {
    "vue": figtools.LIB_MENAGES,
    "y": {"fr": "Ménages comptés, en % des ménages du pays",
          "ar": "الأسر المحصاة، % من مجموع أسر البلاد"},
    "recense": {"fr": "année de recensement (dénominateur imprimé par l'INS)",
                "ar": "سنة تعداد (القاسم كما نشره المعهد الوطني للإحصاء)"},
    "interpole": {"fr": "dénominateur interpolé entre deux recensements (calcul du guide)",
                  "ar": "قاسم مستكمَل بين تعدادين (حساب الدليل)"},
    "x": {"fr": "Date du décompte", "ar": "تاريخ الإحصاء"},
}


def _lm(cle: str) -> str:
    return _L_MENAGES[cle][figtools.lang()]


def points_part_menages() -> list[dict]:
    """Décomptes de ménages de la Banque mondiale rapportés au nombre de ménages de leur année
    (recensements INS ; entre deux recensements, interpolation géométrique, marquée). Les
    allocataires du ministère (individus ou familles) ne sont pas rapportés : ce ne sont pas des
    ménages. Décompte postérieur au dernier recensement (2024) : aucun dénominateur, pas de point."""
    annuel = figtools.menages_annuels()
    out = []
    for q in donnees_tableau():
        if q["grandeur"] != "menages_banque_mondiale":
            continue
        an = int(q["date"][:4])
        if an not in annuel:
            continue
        menages, interpole = annuel[an]
        out.append({**q, "annee": an, "menages_pays": menages, "interpole": interpole,
                    "part": q["valeur"] / menages * 100})
    return out


def _fig_part_menages():
    figtools.apply_lang_font()
    ft = figtools.fig_text
    pts = points_part_menages()
    fig, ax = plt.subplots(figsize=(10, 5.4))
    for cle, (lib, coul, marque) in PIECES_MENAGES.items():
        for r in (r for r in pts if r["source"] == cle):
            pt = ax.scatter([r["x"]], [r["part"]], marker=marque, s=70,
                            facecolors="none" if r["interpole"] else coul, edgecolors=coul,
                            linewidths=1.7, zorder=6)
            figtools.infobulle(pt, f"{lib}, {_date_lisible(r['date'], r['precision'])} : "
                                   f"{_fr(r['valeur'])} ménages sur {_fr(r['menages_pays'])} "
                                   f"({'interpolé' if r['interpole'] else 'recensement'}), "
                                   f"{_fr(r['part'], 1)} %")
            ax.annotate(_fr(r["part"], 1), xy=(r["x"], r["part"]), xytext=(0, 8),
                        textcoords="offset points", ha="center", fontsize=8, color=coul)
        if any(r["source"] == cle for r in pts):
            ax.scatter([], [], marker=marque, s=70, facecolors="none", edgecolors=coul,
                       linewidths=1.7, label=ft(lib))
    ax.scatter([], [], marker="o", s=50, color="0.4", label=ft(_lm("recense")))
    ax.scatter([], [], marker="o", s=50, facecolors="none", edgecolors="0.4",
               label=ft(_lm("interpole")))
    ax.set_ylim(0, max(r["part"] for r in pts) * 1.2)
    ax.set_xlim(2009.3, 2027.2)
    ax.set_xticks(range(2010, 2027, 2))
    ax.set_ylabel(ft(_lm("y")))
    ax.set_xlabel(ft(_lm("x")))
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left", fontsize=7.8)
    fig.tight_layout()
    return fig


def vues_allocataires():
    # Seuls les décomptes de ménages (Banque mondiale) sont rapportés au nombre de ménages des
    # recensements INS : les allocataires du ministère sont des individus ou des familles.
    return _effectifs([("Allocataires en décembre", _fig_stock()),
                       ("Entrées et sorties de l'année", _fig_flux()),
                       (_lm("vue"), _fig_part_menages())])


# --- la montée en charge, 2010-2026 -----------------------------------------------------------

MINISTERE = "ministère des Affaires sociales"
BANQUE = "décomptes du ministère rapportés par la Banque mondiale"
UNICEF = "données du programme rapportées par l'UNICEF"
PIECES = {
    "banquemondiale2021pad4414": "Banque mondiale, document d'évaluation du projet, 2021",
    "banquemondiale2022pad4815": "Banque mondiale, premier financement additionnel, 2022",
    "banquemondiale2026ppiaf000292": "Banque mondiale, second financement additionnel, 2026",
    "banquemondiale2025isr04716": "Banque mondiale, rapport d'exécution de novembre 2025",
    "banquemondiale2026isr08116": "Banque mondiale, rapport d'exécution de juillet 2026",
    "unicef2024allocations618": "UNICEF, rapport sur l'allocation des 6 à 18 ans, 2024",
    "mas-amen-social-2023": "Ministère des Affaires sociales, rapport pour 2023",
}
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre",
        "octobre", "novembre", "décembre"]
# Dates de droit : (abscisse, numéro, libellé). Elles situent les décomptes dans le temps du
# droit ; elles n'établissent aucun lien de cause.
DROIT = [
    (2020 + (4 + 20 / 31) / 12, "1", "21 mai 2020 : prestations de l'Amen social ouvertes"),
    (2022 + (3 + 7 / 30) / 12, "2", "8 avril 2022 : allocation des moins de six ans "
     "(arrêté publié) ; programme pilote des 6 à 18 ans la même année"),
    (2025.0, "3", "1er janvier 2025 : allocation des 6 à 18 ans instituée"),
    (2025 + (10 + 4 / 30) / 12, "4", "5 novembre 2025 : montant de l'allocation des 6 à 18 ans "
     "exécutoire"),
]
# Rupture de série : l'indicateur des 6 à 18 ans des rapports d'exécution est créé le
# 27 mars 2026, à zéro ; avant, le programme pilote financé par un don.
RUPTURE_6_18 = 2026 + (2 + 26 / 31) / 12


def _place(date_ref: str, precision: str) -> float:
    """Abscisse d'un décompte : à son jour quand il est daté au jour, au milieu de son mois
    quand il l'est au mois, au milieu de son année quand il ne l'est qu'à l'année."""
    annee = int(date_ref[:4])
    if precision == "annee":
        return annee + 0.5
    mois = int(date_ref[5:7])
    if precision == "mois":
        return annee + (mois - 0.5) / 12
    return annee + (mois - 1 + (int(date_ref[8:10]) - 0.5) / 31) / 12


def _date_lisible(date_ref: str, precision: str) -> str:
    if precision == "annee":
        return date_ref[:4]
    mois = MOIS[int(date_ref[5:7]) - 1]
    if precision == "mois":
        return f"{mois} {date_ref[:4]}"
    jour = int(date_ref[8:10])
    return f"{'1er' if jour == 1 else jour} {mois} {date_ref[:4]}"


def _decomptes_rapportes(grandeur: str) -> list[dict]:
    """Décomptes d'une grandeur dans la série des rapports, une ligne par attestation ; deux
    attestations de même date et de même valeur n'en font qu'une, leurs pièces réunies."""
    df = figtools.series(SERIE_SUIVI)
    df = df[df["grandeur"] == grandeur]
    points: dict[tuple, dict] = {}
    for r in df.itertuples():
        qualificatif = "" if str(r.qualificatif) == "nan" else str(r.qualificatif)
        dimension = "" if str(r.dimension) == "nan" else str(r.dimension)
        date_ref, precision = str(r.date_reference), str(r.precision_date)
        cle = (date_ref, float(r.valeur), qualificatif)
        famille = UNICEF if str(r.source).startswith("unicef") else BANQUE
        if float(r.valeur) == 0:
            remarque = "valeur de départ d'un indicateur créé à cette date : non tracée"
        elif qualificatif:
            remarque = f"borne (« {qualificatif} »), non une valeur : non tracée"
        elif "départ" in dimension:
            remarque = "valeur de départ du projet"
        else:
            remarque = ""
        point = points.setdefault(cle, {
            "date": date_ref, "precision": precision, "x": _place(date_ref, precision),
            "valeur": float(r.valeur), "famille": famille, "pieces": [],
            "trace": float(r.valeur) > 0 and not qualificatif, "remarque": remarque})
        piece = PIECES.get(str(r.source), str(r.source))
        if piece not in point["pieces"]:
            point["pieces"].append(piece)
    return sorted(points.values(), key=lambda p: (p["x"], p["valeur"]))


def _decomptes_ministere(indicateur: str) -> list[dict]:
    """Stocks de décembre du rapport du ministère pour 2023, placés au milieu de décembre."""
    valeurs = _valeurs(SERIE_ALLOCATAIRES, indicateur, "stock décembre")
    return [{"date": f"{a}-12", "precision": "mois", "x": _place(f"{a}-12", "mois"),
             "valeur": v, "famille": MINISTERE, "pieces": [PIECES["mas-amen-social-2023"]],
             "trace": True, "remarque": ""} for a, v in sorted(valeurs.items())]


# (libellé de la grandeur, unité, décomptes) — dans l'ordre du tableau des données.
def donnees_montee_en_charge() -> list[tuple[str, str, list[dict]]]:
    return [
        ("Transfert monétaire permanent", "allocataires (individus ou familles)",
         _decomptes_ministere("bénéficiaires du transfert mensuel")),
        ("Transfert monétaire permanent", "ménages",
         _decomptes_rapportes("menages_transfert_permanent")),
        ("Allocation des enfants de moins de six ans", "enfants",
         _decomptes_ministere("allocation moins de 6 ans, bénéficiaires")
         + _decomptes_rapportes("enfants_0_5_allocataires")),
        ("Allocation des enfants de 6 à 18 ans", "enfants",
         _decomptes_ministere("allocation 6-18 ans, bénéficiaires")
         + _decomptes_rapportes("enfants_6_18_allocataires")),
    ]


# Enfants allocataires rapportés à la population (INS, milieu de l'année du décompte, 1995-2025) :
# les seuls décomptes de PERSONNES de la figure ; les allocataires du transfert permanent
# (individus ou familles) et les ménages ne sont pas rapportés à des habitants.
_LIB_POP = {
    "vue": {"fr": "Enfants allocataires, en % de la population",
            "ar": "الأطفال المنتفعون، % من السكان"},
    "y": {"fr": "Enfants allocataires, en % de la population",
          "ar": "الأطفال المنتفعون، % من السكان"},
    "col": {"fr": "En % de la population", "ar": "% من السكان"},
}


def _lib_pop(cle: str) -> str:
    return _LIB_POP[cle].get(figtools.lang(), _LIB_POP[cle]["fr"])


def _part_pop(p: dict):
    """Décompte en % de la population de son année ; None hors 1995-2025."""
    return figtools.part_population([int(p["x"])], [p["valeur"]])[0]


def table_montee_en_charge():
    import pandas as pd
    lignes = []
    for grandeur, unite, points in donnees_montee_en_charge():
        for p in sorted(points, key=lambda q: (q["x"], q["valeur"])):
            pop = _part_pop(p) if unite == "enfants" and p["trace"] else None
            lignes.append({
                "Grandeur": grandeur,
                "Date du décompte": _date_lisible(p["date"], p["precision"]),
                "Valeur": _fr(p["valeur"]),
                "Unité": unite,
                "Famille de sources": p["famille"],
                "Pièce": " ; ".join(p["pieces"]),
                "Remarque": p["remarque"],
                _lib_pop("col"): None if pop is None else round(pop, 2)})
    return pd.DataFrame(lignes)


def _traits_de_droit(ax, numeros: tuple[str, ...], xmin: float, xmax: float):
    """Traits verticaux fins et numérotés pour les dates de droit ; renvoie les libellés."""
    ft = figtools.fig_text
    libelles = []
    for x, numero, libelle in DROIT:
        if numero not in numeros or not xmin <= x <= xmax:
            continue
        ax.axvline(x, color="#24292f", lw=0.9, ls=(0, (1, 2)), zorder=1)
        ax.annotate(numero, xy=(x, 1.0), xycoords=("data", "axes fraction"), xytext=(0, 4),
                    textcoords="offset points", ha="center", va="bottom", fontsize=8.5,
                    color="#24292f",
                    bbox={"boxstyle": "circle,pad=0.25", "fc": "white", "ec": "#24292f",
                          "lw": 0.8})
        libelles.append(f"{numero}  {libelle}")
    return [ft(t) for t in libelles]


def _pied(fig, lignes: list[str]):
    """Légende des traits, sous le graphique."""
    fig.text(0.07, 0.012, "\n".join(lignes), ha="left", va="bottom", fontsize=8,
             color="#24292f", linespacing=1.5)


def _fig_montee_transfert():
    figtools.apply_lang_font()
    ft = figtools.fig_text
    d = donnees_montee_en_charge()
    ministere = d[0][2]
    banque = [p for p in d[1][2] if p["trace"]]
    fig, ax = plt.subplots(figsize=(9.5, 5.9))
    ax.plot([p["x"] for p in ministere], [p["valeur"] / 1000 for p in ministere], color=BLEU,
            lw=2, marker="o", ms=6, zorder=4,
            label=ft("Ministère des Affaires sociales : allocataires (individus ou familles), "
                     "décembre"))
    ax.scatter([p["x"] for p in banque], [p["valeur"] / 1000 for p in banque], marker="s",
               s=48, facecolors="none", edgecolors=ORANGE, linewidths=1.6, zorder=5,
               label=ft("Décomptes du ministère rapportés par la Banque mondiale : ménages "
                        "(points non reliés)"))

    def etiquette(texte, x, y, dx, dy, ha="center", couleur=ORANGE):
        ax.annotate(ft(texte), xy=(x, y), xytext=(dx, dy), textcoords="offset points", ha=ha,
                    fontsize=8, color=couleur)

    def groupe(debut, fin):
        return [p for p in banque if debut <= p["x"] < fin]

    # (début, fin, libellé de la période, décalage, alignement, lignes séparées)
    for debut, fin, quand, dx, dy, ha, empile in [
            (2010, 2011, "2010", 0, 10, "center", False),
            (2020, 2022, "2020-2021", -12, -30, "center", False),
            (2024, 2025, "30 nov. 2024", -9, -12, "right", False),
            (2025, 2026, "2025", -2, 12, "center", False),
            (2026, 2027, "avril-mai 2026", 10, -16, "left", True)]:
        pts = groupe(debut, fin)
        if not pts:
            continue
        valeurs = sorted({p["valeur"] for p in pts})
        if len(valeurs) == 1:
            texte = _fr(valeurs[0])
        elif len(valeurs) == 2:
            texte = f"{_fr(valeurs[0])} ou{chr(10) if empile else ' '}{_fr(valeurs[1])}"
        else:
            texte = f"{_fr(valeurs[0])} à {_fr(valeurs[-1])}"
        xs = [p["x"] for p in pts]
        x = max(xs) if ha == "left" else min(xs) if ha == "right" else sum(xs) / len(xs)
        etiquette(f"{texte}\n({quand})", x,
                  max(valeurs) / 1000 if dy >= 0 else min(valeurs) / 1000, dx, dy, ha)
    etiquette(f"{_fr(ministere[0]['valeur'])}\n(déc. {ministere[0]['date'][:4]})",
              ministere[0]["x"], ministere[0]["valeur"] / 1000, -7, 6, "right", BLEU)
    etiquette(f"{_fr(ministere[-1]['valeur'])}\n(déc. {ministere[-1]['date'][:4]})",
              ministere[-1]["x"], ministere[-1]["valeur"] / 1000, 8, -24, "left", BLEU)
    ax.set_xlim(2009.5, 2028.7)
    ax.set_ylim(0, 460)
    ax.set_xticks(range(2010, 2027, 2))
    ax.set_ylabel(ft("Allocataires ou ménages du transfert permanent (milliers)"))
    ax.set_xlabel(ft("Année"))
    ax.grid(True, alpha=0.3)
    pied = _traits_de_droit(ax, ("1", "2", "3", "4"), 2009.5, 2028.7)
    ax.legend(loc="lower right", fontsize=8)
    fig.tight_layout(rect=(0, 0.031 * len(pied) + 0.02, 1, 1))
    _pied(fig, pied)
    return fig


def _fig_montee_enfants(part: bool = False):
    """`part` : décomptes en % de la population de leur année (INS, 1995-2025) ; les décomptes
    de 2026 n'ont pas de population et ne sont pas tracés."""
    figtools.apply_lang_font()
    ft = figtools.fig_text
    d = donnees_montee_en_charge()
    fig, ax = plt.subplots(figsize=(9.5, 6.2))
    marques = {MINISTERE: ("o", True), BANQUE: ("s", False), UNICEF: ("^", False)}
    noms = {MINISTERE: "ministère, décembre",
            BANQUE: "Banque mondiale (décomptes rapportés)",
            UNICEF: "UNICEF (données du programme)"}
    for (grandeur, _, points), couleur, tranche in [(d[2], VIOLET, "Moins de six ans"),
                                                   (d[3], VERT, "6 à 18 ans")]:
        for famille in (MINISTERE, UNICEF, BANQUE):
            pts = [p for p in points if p["famille"] == famille and p["trace"]]
            if part:
                pts = [dict(p, part=_part_pop(p)) for p in pts]
                pts = [p for p in pts if p["part"] is not None]
            if not pts:
                continue
            marque, plein = marques[famille]

            def y(p):
                return p["part"] if part else p["valeur"] / 1000
            xs, ys = [p["x"] for p in pts], [y(p) for p in pts]
            libelle = ft(f"{tranche} : {noms[famille]}")
            if famille == MINISTERE and len(pts) > 1:
                ax.plot(xs, ys, color=couleur, lw=2, marker=marque, ms=6.5, zorder=4,
                        label=libelle)
            else:
                ax.scatter(xs, ys, marker=marque, s=58 if plein else 62,
                           facecolors=couleur if plein else "none", edgecolors=couleur,
                           linewidths=1.6, zorder=5, label=libelle)
            for p in pts:
                # Décembre 2023, 6 à 18 ans : deux décomptes à 141 enfants d'écart, l'un au-dessus
                # du point, l'autre au-dessous.
                dessous = famille == MINISTERE and grandeur.endswith("18 ans")
                ax.annotate(_fr(p["part"], 2) if part else _fr(p["valeur"]), xy=(p["x"], y(p)),
                            xytext=(0, -15 if dessous else 8), textcoords="offset points",
                            ha="center", fontsize=8, color=couleur)
    ax.axvline(RUPTURE_6_18, color=ROUGE, lw=1.4, ls="-.", zorder=2,
               label=ft("Rupture de série, 6 à 18 ans : indicateur créé le 27 mars 2026"))
    ax.set_xlim(2022.0, 2026.75)
    ax.set_ylim(0, 4.5 if part else 540)
    ax.set_xticks(range(2022, 2027))
    ax.set_ylabel(ft(_lib_pop("y") if part else "Enfants allocataires (milliers)"))
    ax.set_xlabel(ft("Année (graduation au 1er janvier)"))
    ax.grid(True, alpha=0.3)
    pied = _traits_de_droit(ax, ("2", "3", "4"), 2022.0, 2026.75)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.11), ncol=2, fontsize=8,
              frameon=False)
    fig.tight_layout(rect=(0, 0.031 * len(pied) + 0.02, 1, 1))
    _pied(fig, pied)
    return fig


def vues_montee_en_charge():
    return _effectifs([("Transfert permanent, 2010-2026", _fig_montee_transfert()),
                       ("Enfants allocataires, 2022-2026", _fig_montee_enfants()),
                       (_lib_pop("vue"), _fig_montee_enfants(part=True))])


# --- les crédits affectés, 2021-2023 ----------------------------------------------------------

# (indicateur de la série, libellé, couleur) — dans l'ordre d'empilement.
INTERVENTIONS = [
    ("transfert mensuel direct", "Transfert mensuel", BLEU),
    ("allocation enfants de moins de 6 ans", "Allocation des enfants de moins de six ans",
     VIOLET),
    ("transferts fêtes et occasions", "Aides des fêtes", ORANGE),
    ("aides rentrée scolaire et universitaire", "Aides de rentrée scolaire et universitaire",
     VERT),
    ("transport gratuit enfants des familles pauvres", "Transport des enfants", "#bf8700"),
    ("microprojets familles pauvres et modestes",
     "Projets des familles pauvres et à revenu limité", ROUGE),
    ("microprojets personnes handicapées", "Projets des personnes handicapées", GRIS),
]
TOTAL = "total crédits Amen social"
TRANSFERT = "transfert mensuel direct"


def donnees_credits() -> dict[str, dict[int, float]]:
    """Crédits affectés par intervention, en millions de dinars ; une année absente de la
    source reste absente (aucun zéro n'est créé)."""
    d = {ind: {a: v / 1000 for a, v in
               _valeurs(SERIE_CREDITS, ind, "crédits affectés").items()}
         for ind, _, _ in INTERVENTIONS}
    d[TOTAL] = {a: v / 1000 for a, v in
                _valeurs(SERIE_CREDITS, TOTAL, "crédits affectés").items()}
    return d


def table_credits():
    import pandas as pd
    d = donnees_credits()
    annees = sorted(d[TOTAL])
    lignes = [{"Crédits affectés (MD courants, sauf mention)": lib,
               **{str(a): (_fr(d[ind][a], 1) if a in d[ind] else "—")
                  for a in annees}}
              for ind, lib, _ in INTERVENTIONS]
    lignes.append({"Crédits affectés (MD courants, sauf mention)": "Total",
                   **{str(a): _fr(d[TOTAL][a], 1) for a in annees}})
    pib, base = pib_credits()
    parts = parts_pib_credits()
    lignes.append({"Crédits affectés (MD courants, sauf mention)":
                   f"PIB aux prix courants, comptes de la nation, base {base} (MD)",
                   **{str(a): _fr(pib[a], 1) for a in annees}})
    for cle, lib in ((TOTAL, "Total"), (TRANSFERT, "Transfert mensuel")):
        lignes.append({"Crédits affectés (MD courants, sauf mention)":
                       f"{lib}, en % du PIB (base {base})",
                       **{str(a): _fr(parts[cle][a], 2) for a in annees}})
    dep = parts_depenses_credits()
    for cle, lib in ((TOTAL, "Total"), (TRANSFERT, "Transfert mensuel")):
        lignes.append({"Crédits affectés (MD courants, sauf mention)":
                       f"{lib}, en % des dépenses de l'État hors dette",
                       **{str(a): (_fr(dep[cle][a], 2) if a in dep[cle] else "—")
                          for a in annees}})
    return pd.DataFrame(lignes)


def pib_credits() -> tuple[dict[int, float], int]:
    """({année: PIB aux prix courants, en MD}, base) pour les années des crédits : l'édition
    la plus récente des comptes de la nation qui porte l'année. Les années doivent relever
    d'UNE SEULE base : aucune base n'est chaînée, et un changement de base arrête le calcul."""
    df = figtools.series(SERIE_PIB).copy()
    df["fin"] = df["edition"].str[-4:].astype(int)
    df = df.sort_values("fin").groupby("annee").last()
    annees = sorted(donnees_credits()[TOTAL])
    bases = {int(str(df.loc[a, "base"]).split()[-1]) for a in annees}
    if len(bases) != 1:
        raise ValueError(f"PIB des années {annees} : plusieurs bases {sorted(bases)}")
    return {a: float(df.loc[a, "valeur"]) for a in annees}, bases.pop()


def parts_pib_credits() -> dict[str, dict[int, float]]:
    """Crédits affectés en % du PIB : total du programme et transfert mensuel."""
    d = donnees_credits()
    pib, _ = pib_credits()
    return {cle: {a: 100 * d[cle][a] / pib[a] for a in pib} for cle in (TOTAL, TRANSFERT)}


def parts_depenses_credits() -> dict[str, dict[int, float]]:
    """Crédits affectés en % des dépenses de l'État hors service de la dette (réalisations)."""
    d = donnees_credits()
    dep = figtools.denominateur("depenses_etat")
    return {cle: {a: 100 * v / dep[a] for a, v in d[cle].items() if a in dep}
            for cle in (TOTAL, TRANSFERT)}


def fig_credits_pib(mesure: str = "pib"):
    """Total et transfert mensuel en % du PIB ("pib") ou des dépenses de l'État ("dep")."""
    figtools.apply_lang_font()
    ft = figtools.fig_text
    parts = parts_pib_credits() if mesure == "pib" else parts_depenses_credits()
    _, base = pib_credits()
    annees = sorted(parts[TOTAL])
    fig, ax = plt.subplots(figsize=(9.5, 5))
    largeur = 0.32
    for cle, lib, couleur, decalage in (
            (TOTAL, "Total des crédits affectés au programme", GRIS, -largeur / 2),
            (TRANSFERT, "dont transfert mensuel", BLEU, largeur / 2)):
        ax.bar([a + decalage for a in annees], [parts[cle][a] for a in annees], largeur,
               color=couleur, label=ft(lib))
        for a in annees:
            ax.annotate(_fr(parts[cle][a], 2) + " %", xy=(a + decalage, parts[cle][a]),
                        xytext=(0, 4), textcoords="offset points", ha="center", fontsize=9)
    ax.set_xticks(annees)
    ax.set_ylim(0, max(parts[TOTAL].values()) * 1.15)
    ax.set_ylabel(ft(f"Crédits affectés, en % du PIB aux prix courants (base {base})"
                     if mesure == "pib" else
                     "Crédits affectés, en % des dépenses de l'État hors dette"))
    ax.set_xlabel(ft("Année"))
    ax.grid(True, axis="y", alpha=0.3)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2, fontsize=8,
              frameon=False)
    fig.tight_layout()
    return fig


def vues_credits():
    return [("En millions de dinars", fig_credits()), ("En % du PIB", fig_credits_pib()),
            ("En % des dépenses de l'État", fig_credits_pib("dep"))]


def fig_credits():
    figtools.apply_lang_font()
    ft = figtools.fig_text
    d = donnees_credits()
    annees = sorted(d[TOTAL])
    fig, ax = plt.subplots(figsize=(9.5, 5))
    bas = {a: 0.0 for a in annees}
    for ind, lib, couleur in INTERVENTIONS:
        hauteurs = [d[ind].get(a, 0.0) for a in annees]
        ax.bar(annees, hauteurs, 0.55, bottom=[bas[a] for a in annees], color=couleur,
               label=ft(lib))
        for a, h in zip(annees, hauteurs):
            if h >= 25:
                ax.annotate(_fr(h, 1), xy=(a, bas[a] + h / 2), ha="center", va="center",
                            fontsize=8, color="white")
            bas[a] += h
    for a in annees:
        ax.annotate(ft(f"Total : {_fr(d[TOTAL][a], 1)} MD"), xy=(a, d[TOTAL][a]),
                    xytext=(0, 5), textcoords="offset points", ha="center", fontsize=9)
    ax.set_xticks(annees)
    ax.set_ylim(0, max(d[TOTAL].values()) * 1.12)
    ax.set_ylabel(ft("Crédits affectés (millions de dinars courants)"))
    ax.set_xlabel(ft("Année"))
    ax.grid(True, axis="y", alpha=0.3)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2, fontsize=8,
              frameon=False)
    fig.tight_layout()
    return fig


# --- les plafonds de ressources en dinars -----------------------------------------------------

SERIE_SMIG = "marche-travail-smig-smag"
# (composition du ménage, multiple du salaire minimum, libellé du multiple) — article 5 du
# décret gouvernemental n° 2020-317 ; les multiples sont ceux du tableau engendré des plafonds.
PLAFONDS = [("Individu", 2 / 3, "2/3"), ("2 personnes", 1.0, "1"),
            ("3 ou 4 personnes", 1.5, "1,5"), ("5 personnes et plus", 2.0, "2")]


def _smig_mensuel(date_iso: str) -> tuple[float, float]:
    """Salaire minimum mensuel en vigueur à la date : (régime de 48 heures, de 40 heures)."""
    df = figtools.series(SERIE_SMIG)
    lignes = df[df["date"].astype(str).str[:10] <= date_iso]
    derniere = lignes.iloc[-1]
    return float(derniere["smig_48h_mensuel"]), float(derniere["smig_40h_mensuel"])


def markdown_plafonds_dinars(dates: tuple[str, ...] = ("2020-05-21", "2026-01-01")) -> str:
    """Tableau Markdown : plafonds de ressources en dinars par mois, aux deux régimes du
    salaire minimum, à chaque date."""
    entete = ["Composition du ménage", "Plafond<br>(salaires minimums)"]
    for d in dates:
        jour = ot.formate_date(d, figtools.lang())
        entete += [f"{jour}, régime de 48 heures<br>(D par mois)",
                   f"{jour}, régime de 40 heures<br>(D par mois)"]
    lignes = ["| " + " | ".join(entete) + " |",
              "|---|---:|" + "---:|" * (2 * len(dates))]
    for composition, multiple, libelle in PLAFONDS:
        cellules = [composition, libelle]
        for d in dates:
            cellules += [_fr(multiple * s, 1) for s in _smig_mensuel(d)]
        lignes.append("| " + " | ".join(cellules) + " |")
    return "\n".join(lignes)
