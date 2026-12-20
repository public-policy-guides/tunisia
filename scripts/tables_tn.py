"""Conventions tunisiennes communes aux générateurs de tableaux de paramètres (D14).

Couche mince au-dessus de `socle.param_tables`, `socle.format` et `socle.openfisca_params` : ce que le
socle laisse en paramètre (mois arabes tunisiens, bascule pist.tn fr -> ar, URL de la base législative,
unité du dinar), la lecture des histoires dans le modèle instancié et l'écriture de la série longue.
Reprise à l'identique du pilote `generate_prestations_tables.py` (parité à l'octet avec le précis).
"""

from __future__ import annotations

import csv
import re
import urllib.parse
from pathlib import Path
from typing import NamedTuple

from socle import format as fmt
from socle import openfisca_params as ofp
from socle import param_tables as pt

RACINE = Path(__file__).parent.parent
SITE = RACINE / "site"
CACHE = RACINE / "data" / "seriescache"
LANGUES = ("fr", "ar")
VIDE = pt.MISSING

# ------------------------------------------------ conventions tunisiennes (restent au pays)
#
# Ce que le socle laisse en paramètre : noms des mois arabes en usage en Tunisie, bascule des
# liens pist.tn de l'édition française à l'arabe, URL de la base législative, unité du dinar.

MOIS_AR = ("جانفي", "فيفري", "مارس", "أفريل", "ماي", "جوان",
           "جويلية", "أوت", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر")
_PIST_FR_AR = re.compile(r"(/jort/\d{4}/\d{4})F(/)Jo(\w+\.pdf)$")
BASE_LEGISLATIVE = "https://parameters.tn.tax-benefit.org"
UNITE_DINAR = {"fr": " D", "ar": " د"}


def formate_date(iso: str, langue: str) -> str:
    """« 1^er^ mai 1980 », « 1 ماي 1980 » (parité : `openfisca_tables.formate_date`)."""
    return fmt.date(iso, langue, months=MOIS_AR if langue == "ar" else None, errors="keep")


def lien(titre: str, href: str, langue: str) -> str:
    """Lien Markdown vers le texte ; en arabe, l'édition arabe du JORT sur pist.tn."""
    bascule = (lambda h: _PIST_FR_AR.sub(r"\1A\2Ja\3", h)) if langue == "ar" else None
    return pt.reference_link(titre, href, langue, rewrite=bascule)


def url_parametre(chemin: str, langue: str) -> str:
    """Vue en tableau d'un paramètre : `parameters/a/b.yaml` -> `…/parameters/a.b/table/`."""
    nom = chemin.removeprefix("parameters/").removesuffix(".yaml").replace("/", ".")
    prefixe = "/ar" if langue == "ar" else ""
    return f"{BASE_LEGISLATIVE}{prefixe}/parameters/{urllib.parse.quote(nom)}/table/"


_TBS = None
_HISTOIRES: dict[str, list] = {}


def modele():
    global _TBS
    if _TBS is None:
        from openfisca_tunisia import CountryTaxBenefitSystem
        _TBS = CountryTaxBenefitSystem()
    return _TBS


def histoire(chemin: str) -> list:
    """Histoire datée d'un paramètre scalaire, ou du taux d'un barème à une tranche ; [] si absent."""
    if chemin not in _HISTOIRES:
        try:
            h = pt.model_history(modele(), chemin)
        except (KeyError, AttributeError, ValueError, TypeError):
            h = []
        if not h:
            try:
                h = [pt.DatedValue(*x) for x in ofp.single_rate_history(modele(), chemin)]
            except (KeyError, AttributeError):
                h = []
        _HISTOIRES[chemin] = h
    return _HISTOIRES[chemin]


def tableau_evolution_datee(specs, cles=None, langue="fr", colonne_periode="Effet",
                            colonne_texte="Texte"):
    """Une ligne par date d'effet (`pt.history_table`) ; None si un paramètre manque."""
    pspecs = [pt.ParameterSpec(c, e, f) for c, e, f in specs]
    try:
        return pt.history_table(pspecs, {s.key: histoire(s.key) for s in pspecs}, lang=langue,
                                citations=cles, period_column=colonne_periode,
                                text_column=colonne_texte, date_format=formate_date, link=lien)
    except ValueError:
        return None


def tableau_a_la_date(specs, date, cles=None, entetes=("Paramètre", "Valeur", "Texte"),
                      colonne_effet=None, langue="fr"):
    """Un paramètre par ligne, à `date` (`pt.state_table`) ; None si un paramètre manque."""
    pspecs = [pt.ParameterSpec(c, e, f) for c, e, f in specs]
    try:
        return pt.state_table(pspecs, {s.key: histoire(s.key) for s in pspecs}, date, lang=langue,
                              citations=cles, headers=entetes, effect_column=colonne_effet,
                              date_format=formate_date, link=lien)
    except ValueError:
        return None


def ecrire_tableau(chemin: Path, lignes, liens, langue: str) -> None:
    """Le snapshot Markdown et, à côté, ses liens vers la base législative (`<nom>.liens.yml`)."""
    chemin.write_text(pt.to_markdown(lignes), encoding="utf-8")
    pt.write_links(chemin.with_suffix(".liens.yml"), liens, url_for=url_parametre, lang=langue)

# En-têtes de colonnes et libellés de lignes. Le reste du tableau — valeurs, dates,


class ParametreDate(NamedTuple):
    """Un paramètre de la série longue : clé courte, chemin du modèle, {langue: libellé du lien}."""
    cle: str
    chemin: str
    lien: dict


def lignes_serie_longue(series) -> list[dict]:
    """Une ligne par paramètre et par date d'effet, avec le texte au Journal officiel qui la fonde ;
    une date sans texte sur pist.tn lève (parité : `openfisca_tables.lignes_serie_longue`)."""
    lignes = []
    for cle, serie in series:
        for date, valeur, titre, href in serie:
            if not titre or not href.startswith("https://www.pist.tn/"):
                raise ValueError(f"{cle} au {date} sans texte au Journal officiel.")
            lignes.append({"parametre": cle, "date_effet": date,
                           "valeur": None if valeur is None else round(valeur, 6),
                           "texte": titre, "lien": href})
    return lignes


def ecrire_serie_parametres(nom: str, parametres: list[ParametreDate], cache: Path) -> int:
    """La série longue `<cache>/<nom>.csv` et ses liens `<nom>.liens.<langue>.yml` ; 0, ou 1 en
    disant pourquoi elle n'est pas écrite (parité : `openfisca_tables.ecrire_serie_parametres`)."""
    series = [(p.cle, histoire(p.chemin)) for p in parametres]
    vides = [p.chemin for p, (_c, s) in zip(parametres, series) if not s]
    if vides:
        print(f"✗ {nom} : paramètre introuvable ou vide : {vides}")
        return 1
    try:
        lignes = lignes_serie_longue(series)
    except ValueError as erreur:
        print(f"✗ {nom} : {erreur}")
        return 1
    cache.mkdir(parents=True, exist_ok=True)
    with (cache / f"{nom}.csv").open("w", encoding="utf-8", newline="") as f:
        ecrivain = csv.DictWriter(f, fieldnames=list(lignes[0]), lineterminator="\n")
        ecrivain.writeheader()
        for ligne in lignes:
            ecrivain.writerow({c: "" if v is None else v for c, v in ligne.items()})
    for langue in LANGUES:
        pt.write_links(cache / f"{nom}.liens.{langue}.yml",
                       [(p.chemin, p.lien[langue]) for p in parametres],
                       url_for=url_parametre, lang=langue)
    print(f"✓ série {nom} : {len(lignes)} lignes, {len(parametres)} paramètres")
    return 0



def modele_utilisable(version_minimale: tuple[int, int]) -> bool:
    """Vrai si openfisca-tunisia est importable et assez récent ; sinon le dit et rend False."""
    if ofp.model_usable("openfisca-tunisia", version_minimale, "openfisca_tunisia"):
        return True
    print(
        "openfisca-tunisia indisponible ou trop ancien (version "
        f"{ofp.model_version('openfisca-tunisia', 'openfisca_tunisia')}, minimum {version_minimale})."
        " Les snapshots existants sont conservés."
    )
    return False
