"""Shim mince : l'outillage riche de figures vient du socle (`socle.figtools_riche`).

Tout le code (figures en onglets, itables, infobulles SVG, figdata sourcé, i18n, sources
détaillées, escalier) est au socle. Ce fichier ne garde que l'**irréductible au pays** :
- le résolveur de langue (détection d'édition FR par cwd ; l'arabe est dans `site-ar/figtools.py`) ;
- le chemin du cache riche versionné du dépôt (`data/seriescache/`) ;
- le chemin de la police arabe embarquée (dans `site-ar/fonts/`) ;
- l'indice des prix de la figure en escalier constant (série tunisienne) ;
- l'en-tête exact du figdata (identité à l'octet avec les CSV déjà publiés) ;
- les libellés de monnaie de l'escalier (dinars ; le socle est neutre par défaut).

Les 120+ chunks `import figtools; figtools.figure_tabs(fig, df, *ids, slug=, caption=)` marchent
sans changement : `from socle.figtools_riche import *` ré-expose les mêmes noms.
"""
from __future__ import annotations

from pathlib import Path

from socle.figtools_riche import *  # noqa: F401,F403 — ré-export pour `figtools.<nom>`
from socle.figtools_riche import (  # noms « privés » utilisés par les chapitres / l'injection
    _DECLAREES,  # noqa: F401 — registre des provenances (volumes éducation, etc.)
    _image_vue,  # noqa: F401 — rendu d'une vue en image (volumes éducation, etc.)
    _ref_index,  # noqa: F401
    set_cache_dir,
    set_denominateurs,
    set_entete_figdata,
    set_font_ar,
    set_ipc_escalier,
    set_lang_resolver,
    set_ui,
)

_RACINE = Path(__file__).resolve().parent.parent


def _lang() -> str:
    """Édition en cours, déduite du cwd de rendu. Ici : FR (l'arabe est dans `site-ar/`)."""
    p = Path.cwd().as_posix()
    if "/ar/" in p or p.endswith("/ar") or p.endswith("-ar") or "-ar/" in p:
        return "ar"
    return "fr"


# --- injections du contexte tunisien dans le socle (une fois, à l'import) ---
set_lang_resolver(_lang)
set_cache_dir(_RACINE / "data" / "seriescache")
set_font_ar(Path(__file__).resolve().parent / "fonts" / "NotoNaskhArabic-Regular.ttf")
set_ipc_escalier(("ipc-longue-periode", "annee", "indice_base1970"))
# Dénominateurs des vues rapportées (`figtools.vues_rapportees`) : PIB (base 2015, raccords
# documentés dans la série) et dépenses de l'État hors service de la dette (réalisations).
set_denominateurs({
    "pib": ("denominateurs-depenses-etat-pib", "annee", "pib_MDT"),
    "depenses_etat": ("denominateurs-depenses-etat-pib", "annee", "depenses_etat_hors_dette_MDT"),
    # Recettes totales de l'État (réalisations, 1986-) : appelable, pour que la série reste une
    # donnée de nature budgétaire dans les figures du budget qui la tracent.
    "recettes_etat": lambda: {
        int(a): float(v) for a, v in series("budget-recettes-totales")[
            ["annee", "recettes_totales_MDT"]].dropna().itertuples(index=False)},
    # PIB courant publié sur longue période (1961-), valeurs accolées base par base sans
    # rétropolation (`pib-courant-enchaine`, variante « accolee ») : pour les séries antérieures
    # à 1986, que le PIB en base 2015 ne couvre pas. Les changements de base y restent des ruptures.
    # Population au milieu de l'année, en habitants (INS) : `population_habitants` ci-dessous.
    "population": lambda: population_habitants(),
    # Nombre de ménages : recensements INS, interpolation géométrique entre deux recensements
    # (`menages_annuels` ci-dessous ; valeurs intercensitaires calculées, à marquer).
    "menages": lambda: {a: v for a, (v, _) in menages_annuels().items()},
    "pib_long": lambda: {
        int(a): float(v) for a, v, var in series("pib-courant-enchaine")[
            ["annee", "pib_MD", "variante"]].dropna(subset=["pib_MD"]).itertuples(index=False)
        if var == "accolee"},
}, autres_series=(
    # Séries qui ne servent que de dénominateur ou de déflateur dans les figures : leur titre
    # (« dépenses de l'État », « indice des prix ») ne dit rien de la nature de la figure.
    # Pas `budget-vote-realise` : c'est aussi la donnée des figures du budget.
    "pib-courant-par-base", "pib-courant-enchaine", "echanges-pib-par-base",
    "ipc-longue-periode", "bct-ipc-base2015", "ins-population-estimations",
    "ins-menages-recensements",
))

SERIE_POPULATION = "ins-population-estimations"


def population_habitants() -> dict[int, float]:
    """{année: habitants} — population au milieu de l'année selon l'INS, 1995-2025.

    Comptes de la nation (ligne « POPULATION » du tableau « Taux et ratios par habitant »,
    édition la plus récente de chaque année, 2001-2025) ; avant 2001, population au 1er juillet
    de l'Annuaire statistique 1995-2001 (même date de référence : les deux s'accordent à
    0,4 millier en 2001). Pas les estimations au 1er janvier, autre date de référence."""
    s = series(SERIE_POPULATION)
    out = {int(r.annee): float(r.valeur) * 1000 for r in s.itertuples()
           if r.famille == "annuaire_1er_juillet"}
    out.update({int(r.annee): float(r.valeur) * 1000 for r in s.itertuples()
                if r.famille == "comptes_de_la_nation" and r.retenu == "oui"})
    return out


def part_population(annees, effectifs, echelle: float = 100.0) -> list:
    """Effectifs (en personnes) rapportés à la population de l'année × `echelle` (100 : en % ;
    100 000 : pour 100 000 habitants). Année sans population ou effectif manquant : None."""
    den = denominateur("population")
    out = []
    for a, v in zip(annees, effectifs):
        p = den.get(int(a)) if a is not None else None
        out.append(None if p is None or v is None or v != v else float(v) / p * echelle)
    return out


SERIE_MENAGES = "ins-menages-recensements"


def menages_recensements() -> dict[int, int]:
    """{année du recensement: ménages} — lecture retenue de chaque recensement (INS)."""
    s = series(SERIE_MENAGES)
    return {int(r.recensement): int(r.menages) for r in s.itertuples() if r.retenu == "oui"}


def menages_annuels() -> dict[int, tuple[float, bool]]:
    """{année: (ménages, interpolé)} — nombre de ménages des recensements INS ; entre deux
    recensements, INTERPOLATION GÉOMÉTRIQUE (taux de croissance annuel constant), calcul du guide
    et non de l'INS : `interpolé` = True. Rien avant le premier ni après le dernier recensement
    (aucune extrapolation). Les recensements sont rattachés à leur année civile."""
    rec = menages_recensements()
    ans = sorted(rec)
    out: dict[int, tuple[float, bool]] = {a: (float(rec[a]), False) for a in ans}
    for a0, a1 in zip(ans, ans[1:]):
        taux = (rec[a1] / rec[a0]) ** (1 / (a1 - a0))
        for a in range(a0 + 1, a1):
            out[a] = (rec[a0] * taux ** (a - a0), True)
    return dict(sorted(out.items()))


def part_menages(annees, effectifs, echelle: float = 100.0) -> list:
    """Effectifs (en ménages) rapportés au nombre de ménages de l'année × `echelle`.
    Année hors 1975-dernier recensement ou effectif manquant : None."""
    den = denominateur("menages")
    out = []
    for a, v in zip(annees, effectifs):
        m = den.get(int(a)) if a is not None else None
        out.append(None if m is None or v is None or v != v else float(v) / m * echelle)
    return out


LIB_MENAGES = {"fr": "En % des ménages", "ar": "% من الأسر"}
LIB_POPULATION = {"fr": "En % de la population", "ar": "% من السكان"}
LIB_POUR_100K = {"fr": "Pour 100 000 habitants", "ar": "لكل 100 ألف ساكن"}
set_entete_figdata("Figure-data du précis socio-fiscal tunisien — généré le {stamp}",
                   "séries (tunisia_data)")
set_ui(
    esc_courants={"fr": "Dinars courants", "ar": "بالدينار الجاري", "en": "Current dinars"},
    esc_constants={"fr": "Dinars de {base}", "ar": "بدينار سنة {base}", "en": "{base} dinars"},
    esc_moyenne={"fr": "Montant en vigueur, moyenne de l'année (dinars courants)",
                 "ar": "المبلغ الجاري به العمل، معدّل السنة (بالدينار الجاري)",
                 "en": "Amount in force, annual average (current dinars)"},
    esc_reel={"fr": "Montant en dinars de {base}", "ar": "المبلغ بدينار سنة {base}",
              "en": "Amount in {base} dinars"},
    # Barème année par année (`socle.bareme_reel`).
    rr_vue_seuils={"fr": "Seuils en dinars de {base}", "ar": "العتبات بدينار {base}",
                   "en": "Thresholds in {base} dinars"},
    rr_revenu_ref={"fr": "Revenu de {r} D de {base}", "ar": "دخل بقيمة {r} د من {base}",
                   "en": "Income of {r} {base} dinars"},
    rr_y_seuil={"fr": "Seuil (D)", "ar": "العتبة (د)", "en": "Threshold (D)"},
    rr_courants={"fr": "dinars courants", "ar": "بالدينار الجاري", "en": "current dinars"},
    rr_constants={"fr": "dinars de {base}", "ar": "بدينار {base}", "en": "{base} dinars"},
    rr_c_marg_ref={"fr": "Taux marginal à {r} D de {base}",
                   "ar": "النسبة الحدية عند {r} د من {base}",
                   "en": "Marginal rate at {r} {base} dinars"},
    rr_c_moyen_ref={"fr": "Taux moyen à {r} D de {base}",
                    "ar": "النسبة المتوسّطة عند {r} د من {base}",
                    "en": "Average rate at {r} {base} dinars"},
    rr_u_courants={"fr": "D courants", "ar": "د جارية", "en": "current D"},
    rr_u_constants={"fr": "D de {base}", "ar": "د {base}", "en": "{base} D"},
)
