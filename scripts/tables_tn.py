"""Conventions tunisiennes des générateurs de tableaux de paramètres (D14) : fine couche sur
`socle.generateurs`.

Les réglages du pays (modèle openfisca-tunisia, base législative parameters.tn.tax-benefit.org,
dinar à trois décimales, mois arabes tunisiens, bascule pist.tn fr -> ar, langues) sont dans
`socle.toml` (`[modele]`, `[format]`, `[tables]`) ; ce module construit les `Conventions` du socle
et garde les noms français qu'emploient les générateurs, plus le formateur propre au pays
(`part_smig`). Parité à l'octet avec le précis.
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

from ppg_core import generateurs as gen
from ppg_core import param_tables as pt

RACINE = Path(__file__).parent.parent
VIDE = gen.MISSING
# Le salaire minimum auquel une fraction se rapporte, tel que l'écrivent les textes.
DU_SMIG = {"fr": "du SMIG", "ar": "من الأجر الأدنى المضمون"}


class Formateurs(gen.Formatters):
    """Les formateurs du socle sous leurs noms français, et `part_smig` : `dinars` élague les
    zéros de queue (« 1 500 D »), `millimes` garde trois décimales (« 7,600 D »), comme le
    Journal officiel écrit les indemnités et les pensions."""

    def __init__(self, langue: str = "fr", conventions: gen.Conventions | None = None):
        super().__init__(langue, conventions or CONVENTIONS)
        self.langue, self.unite = langue, self.currency

    taux, dinars, millimes = gen.Formatters.rate, gen.Formatters.amount, gen.Formatters.amount_fixed
    entier, duree, coefficient = gen.Formatters.integer, gen.Formatters.duration, gen.Formatters.multiple

    def part_smig(self, v):
        """« 2/3 du SMIG » : les textes écrivent « les deux tiers », non « 66,67 % »."""
        if v is None:
            return VIDE
        fraction = Fraction(v).limit_denominator(12)
        return f"{fraction.numerator}/{fraction.denominator} {DU_SMIG[self.langue]}"


CONVENTIONS = gen.Conventions.from_config(RACINE, formatter_class=Formateurs)
_C = CONVENTIONS

SITE, CACHE, LANGUES = _C.site, _C.cache, _C.languages
MOIS_AR = _C.format_settings.mois_de("ar")
UNITE_DINAR = _C.format_settings.monnaie
PIST = _C.tables_settings.textes_officiels

formate_date, lien, url_parametre = _C.format_date, _C.link, _C.parameter_url
formate_dinars, formate_taux = _C.format_amount, _C.format_rate
modele, histoire, dates_effet, etat_a_la_date = _C.model, _C.history, _C.effective_dates, _C.state_at
lignes_bareme, bareme_a_la_date = _C.scale_rows, _C.scale_at
metadonnees_brutes, serie_brute = _C.raw_metadata, _C.raw_series   # lectures capturables (D14 T7)
lecture_modele = _C.read_model   # lecture générique capturable (`historiques.LECTURES`)
formateur_nomme, ecrire_dans_livres = _C.named_formatter, _C.write_in_books
compte, annees, cles_manquantes, ecrire_csv = gen.count, gen.years, gen.missing_citation_keys, gen.write_csv
gabarit = pt.template


def modele_utilisable(version_minimale: tuple[int, int] | None = None,
                      generateur: str | None = None) -> bool:
    """Le modèle est-il assez récent ? Minimum : `version_minimale`, sinon celui du générateur
    (`[tables] versions_minimales` de `socle.toml`), sinon `[modele] version_minimale`."""
    return _C.model_usable(version_minimale, generateur)


def tableau_evolution_datee(specs, cles=None, langue="fr", colonne_periode="Effet",
                            colonne_texte="Texte"):
    return _C.dated_table(specs, cles, langue, colonne_periode, colonne_texte)


def tableau_a_la_date(specs, date, cles=None, entetes=("Paramètre", "Valeur", "Texte"),
                      colonne_effet=None, langue="fr"):
    return _C.state_table(specs, date, cles, entetes, colonne_effet, langue)


def Lecture(chemin: str, date: str, formateur="taux", libelle=None) -> pt.Reading:
    return _C.reading(chemin, date, formateur, libelle)


def tableau_gabarit(entetes, lignes, langue="fr", lire=None):
    return _C.template_table(entetes, lignes, langue, lire)


def ecrire_tableau(chemin: Path, lignes, liens, langue: str, entete: str = "",
                   a_gauche: bool = False) -> None:
    _C.write_table(chemin, lignes, liens, langue, entete, a_gauche)


def ecrire_liens_serie(nom: str, liens, langue: str, cache: Path = CACHE) -> None:
    _C.write_series_links(nom, liens, langue, cache)


def ecrire_serie(nom: str, parametres, colonne: str = "parametre", avec_textes: bool = True,
                 cache: Path = CACHE) -> int:
    return _C.write_series(nom, parametres, colonne, avec_textes, cache)


class ParametreDate(gen.DatedParameter):
    """`socle.generateurs.DatedParameter` sous ses noms français (`cle`, `chemin`, `libelle`,
    `format`, `lien` ; `rendre`, `serie`)."""

    def __init__(self, cle: str, chemin: str, libelle: dict[str, str] | None = None,
                 format="taux", lien: dict[str, str] | None = None):
        super().__init__(cle, chemin, libelle, format, lien, conventions=CONVENTIONS)

    cle = property(lambda self: self.key)
    chemin = property(lambda self: self.path)
    libelle = property(lambda self: self.label)
    lien = property(lambda self: self.link_label)

    def rendre(self, valeur, langue: str) -> str:
        return self.render(valeur, langue)

    def serie(self) -> list:
        return self.series()
