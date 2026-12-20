"""Conventions tunisiennes communes aux générateurs de tableaux de paramètres (D14).

Couche mince au-dessus de `socle.param_tables`, `socle.format` et `socle.openfisca_params` : ce que le
socle laisse en paramètre (mois arabes tunisiens, bascule pist.tn fr -> ar, URL de la base législative,
unité du dinar), la lecture des histoires dans le modèle instancié, et les helpers partagés par au
moins deux générateurs de tableaux : formateurs de cases (`Formateurs`, `compte`…), gabarits
(`Lecture`, `tableau_gabarit`), contrôle des clés de citation et écriture des tableaux
(`ecrire_tableau`, `ecrire_dans_livres`), paramètre daté et série longue (`ParametreDate`,
`ecrire_serie`, `ecrire_csv`). Parité à l'octet avec le précis.
"""

from __future__ import annotations

import csv
import json
import re
import urllib.parse
from fractions import Fraction
from pathlib import Path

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


def dates_effet(*chemins: str) -> list[str]:
    """Union triée des dates d'effet des paramètres : l'ordre des lignes d'un tableau daté."""
    return sorted({d for c in chemins for d, *_ in histoire(c)})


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
    """Un paramètre par ligne, à `date` (`pt.state_table`) ; un tuple de chemins fait une seule
    ligne (les classes de revenus d'un régime). None si un paramètre manque."""
    items = [tuple(pt.ParameterSpec(c, e, f) for c in chemins) if isinstance(chemins, tuple)
             else pt.ParameterSpec(chemins, e, f) for chemins, e, f in specs]
    cles_lues = [c for chemins, *_ in specs
                 for c in (chemins if isinstance(chemins, tuple) else (chemins,))]
    try:
        return pt.state_table(items, {c: histoire(c) for c in cles_lues}, date, lang=langue,
                              citations=cles, headers=entetes, effect_column=colonne_effet,
                              date_format=formate_date, link=lien)
    except ValueError:
        return None


def etat_a_la_date(chemin_ou_serie, date: str):
    """Valeur en vigueur à `date` d'un paramètre (son chemin) ou d'une histoire déjà lue ; None
    avant la première date ou après une abrogation (valeur nulle)."""
    serie = histoire(chemin_ou_serie) if isinstance(chemin_ou_serie, str) else chemin_ou_serie
    point = pt.in_force(serie, date)
    return None if point is None else point[1]


_LIGNES_BAREME: dict[str, list] = {}


def lignes_bareme(chemin: str) -> list:
    """Les lignes datées d'un barème à tranches du modèle (`ofp.scale_rows`), mises en cache."""
    if chemin not in _LIGNES_BAREME:
        _LIGNES_BAREME[chemin] = ofp.scale_rows(modele(), chemin, "bareme")
    return _LIGNES_BAREME[chemin]


def bareme_a_la_date(chemin: str, date) -> list[tuple[float, float]]:
    """Barème en vigueur à `date` (ISO ou `datetime.date`) : [(seuil, taux)] par seuil croissant."""
    return pt.scale_at(lignes_bareme(chemin), str(date))


# ------------------------------------------------ formateurs de cases

# Le salaire minimum auquel une fraction se rapporte, tel que l'écrivent les textes.
DU_SMIG = {"fr": "du SMIG", "ar": "من الأجر الأدنى المضمون"}
# Unités comptées des livres -> clés de `socle.format.COUNTED_NOUNS` (mêmes formes).
_UNITES_COMPTEES = {"ans": "years", "mois": "months", "trimestres": "quarters", "jours": "days",
                    "heures": "hours"}


def compte(n: int, unite, langue: str = "fr") -> str:
    """« 120 mois », « 1 an », « 40 ثلاثية », « 10 ثلاثيات » (`fmt.counted`) ; `unite` : une clé
    de `_UNITES_COMPTEES`, une clé du socle, ou les formes elles-mêmes (tuple)."""
    return fmt.counted(n, _UNITES_COMPTEES.get(unite, unite) if isinstance(unite, str) else unite,
                       langue)


def annees(n: int, langue: str = "fr") -> str:
    return compte(n, "ans", langue)


def formate_dinars(montant: float) -> str:
    """1500.0 -> « 1 500 » ; 52.5 -> « 52,5 » : trois décimales au plus, zéros de queue élagués."""
    return fmt.number(montant, decimals=3, trim=True, thousands=" ")


def formate_taux(taux: float) -> str:
    """0.15 -> « 15 % » ; 0.005 -> « 0,5 % »."""
    return fmt.rate(taux, percent=" %", thousands="")


class Formateurs:
    """Les formateurs de cellules nommés, dans une langue (« — » pour une case sans valeur) :
    `dinars` élague les zéros de queue (« 1 500 D »), `millimes` garde trois décimales
    (« 7,600 D »), comme le Journal officiel écrit les indemnités et les pensions."""

    def __init__(self, langue: str = "fr"):
        self.langue = langue
        self.unite = UNITE_DINAR[langue]

    def taux(self, v):
        return VIDE if v is None else formate_taux(v)

    def dinars(self, v):
        return VIDE if v is None else formate_dinars(v) + self.unite

    def millimes(self, v):
        return VIDE if v is None else fmt.number(v, decimals=3, thousands=" ") + self.unite

    def entier(self, v):
        return VIDE if v is None else str(int(v))

    def age(self, v):
        return VIDE if v is None else annees(int(v), self.langue)

    def duree(self, unite: str):
        return lambda v: VIDE if v is None else compte(int(v), unite, self.langue)

    def part_smig(self, v):
        """« 2/3 du SMIG » : les textes écrivent « les deux tiers », non « 66,67 % »."""
        if v is None:
            return VIDE
        fraction = Fraction(v).limit_denominator(12)
        return f"{fraction.numerator}/{fraction.denominator} {DU_SMIG[self.langue]}"

    def coefficient(self, v):
        """Un multiple d'un salaire minimum : « 2/3 », « 1 », « 1,5 », « 18 »."""
        if v is None:
            return VIDE
        fraction = Fraction(v).limit_denominator(12)
        if fraction.denominator == 1:
            return str(fraction.numerator)
        if fraction.denominator == 3:
            return f"{fraction.numerator}/3"
        return f"{v:g}".replace(".", ",")


def formateur_nomme(nom: str):
    """Formateur `(valeur, langue) -> texte` d'un nom de `Formateurs` ou de « duree:<unité> »."""
    def formateur(v, langue):
        f = Formateurs(langue)
        if nom.startswith("duree:"):
            return f.duree(nom.split(":", 1)[1])(v)
        return getattr(f, nom)(v)
    return formateur


# ------------------------------------------------ gabarits

gabarit = pt.template


def Lecture(chemin: str, date: str, formateur="taux", libelle=None) -> pt.Reading:
    """Valeur d'un paramètre à une date, pour un gabarit. `formateur` : une fonction
    `(valeur, langue) -> texte`, le nom d'un formateur (« taux », « age »…) ou « duree:<unité> »."""
    return pt.Reading(chemin, date, formateur if callable(formateur) else formateur_nomme(formateur),
                      libelle)


def tableau_gabarit(entetes, lignes, langue="fr", lire=histoire):
    """Tableau mixte (`pt.template_table`) : chaque lecture est lue par `lire(chemin)` (par
    défaut l'histoire numérique du modèle)."""
    chemins = {r.path for cases in lignes for c in cases if isinstance(c, pt.Template)
               for r in c.readings.values()}
    return pt.template_table(entetes, lignes, {c: lire(c) for c in chemins}, lang=langue)


# ------------------------------------------------ écriture des tableaux

_CITATION = re.compile(r"@([\w:.#$%&+?<>~/-]+?)(?=[,;\]\s]|$)")


def cles_manquantes(lignes, dossier_livre: Path) -> list[str]:
    """Clés `[@clé]` du tableau absentes de la bibliographie du livre (son `references.json`
    et celui, partagé, de sa langue) : sinon la citation s'imprime telle quelle dans la page."""
    connues: set[str] = set()
    for fichier in (dossier_livre / "references.json", dossier_livre.parent / "references.json"):
        if fichier.is_file():
            donnees = json.loads(fichier.read_text(encoding="utf-8"))
            entrees = donnees.get("items", []) if isinstance(donnees, dict) else donnees
            connues |= {e.get("id") for e in entrees}
    citees = {c for ligne in lignes for v in ligne.values() for c in _CITATION.findall(str(v))}
    return sorted(citees - connues)


def ecrire_tableau(chemin: Path, lignes, liens, langue: str, entete: str = "",
                   a_gauche: bool = False) -> None:
    """Le snapshot Markdown (précédé de son commentaire d'en-tête et suivi d'une ligne vide s'il
    en a un) et, à côté, ses liens vers la base législative (`<nom>.liens.yml`)."""
    corps = pt.to_markdown(lignes, align_left=a_gauche)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(f"{entete}{corps}\n" if entete else corps, encoding="utf-8")
    pt.write_links(chemin.with_suffix(".liens.yml"), liens, url_for=url_parametre, lang=langue)


def ecrire_dans_livres(langue: str, livres: tuple[str, ...], nom: str, lignes, liens) -> str | None:
    """Écrit un tableau dans `site/<langue>/<livre>/tables/` pour chaque livre, après avoir
    contrôlé que ses clés de citation résolvent dans chacun ; rend le message d'erreur, ou None."""
    for livre in livres:
        absentes = cles_manquantes(lignes, SITE / langue / livre)
        if absentes:
            return (f"✗ {langue}/{livre}/{nom} : clés absentes de la bibliographie — "
                    f"{', '.join(absentes)}")
    for livre in livres:
        ecrire_tableau(SITE / langue / livre / "tables" / nom, lignes, liens, langue)
    return None


# ------------------------------------------------ séries longues

PIST = "https://www.pist.tn/"


class ParametreDate:
    """Un paramètre daté de la série longue et des tableaux aux dates repères.

    `cle` : identifiant court dans la série ; `chemin` : `parameters/…/x.yaml` ; `libelle` :
    {langue: libellé de ligne} ; `format` : nom d'un formateur de `Formateurs` (« taux »,
    « dinars »…) ou fonction `(valeur, langue) -> texte` ; `lien` : {langue: libellé du lien
    « Base législative »}, à défaut le libellé de ligne.
    """

    def __init__(self, cle: str, chemin: str, libelle: dict[str, str] | None = None,
                 format="taux", lien: dict[str, str] | None = None):
        self.cle, self.chemin, self.libelle = cle, chemin, libelle
        self.format, self.lien = format, lien or libelle

    def rendre(self, valeur, langue: str) -> str:
        """La case : la valeur dans son unité, ou « — » quand le paramètre n'existe pas."""
        if valeur is None:
            return VIDE
        if callable(self.format):
            return self.format(valeur, langue)
        return getattr(Formateurs(langue), self.format)(valeur)

    def serie(self) -> list:
        """(date d'effet, valeur, titre, lien), lus dans le modèle instancié."""
        return histoire(self.chemin)


def ecrire_csv(fichier: Path, lignes, colonnes: list[str] | None = None) -> None:
    """Une série brute en CSV, écrite comme `pandas.DataFrame.to_csv(index=False)` l'écrivait :
    une valeur absente en case vide, un nombre par sa représentation Python. `colonnes` : à
    défaut, les clés de la première ligne (des dictionnaires)."""
    colonnes = list(lignes[0]) if colonnes is None else colonnes
    fichier.parent.mkdir(parents=True, exist_ok=True)
    with fichier.open("w", encoding="utf-8", newline="") as f:
        ecrivain = csv.writer(f, lineterminator="\n")
        ecrivain.writerow(colonnes)
        for ligne in lignes:
            valeurs = [ligne[c] for c in colonnes] if isinstance(ligne, dict) else ligne
            ecrivain.writerow(["" if v is None else v for v in valeurs])


def ecrire_liens_serie(nom: str, liens: list[tuple[str, str]], langue: str,
                       cache: Path = CACHE) -> None:
    pt.write_links(cache / f"{nom}.liens.{langue}.yml", liens, url_for=url_parametre, lang=langue)


def ecrire_serie(nom: str, parametres: list[ParametreDate], colonne: str = "parametre",
                 avec_textes: bool = True, cache: Path = CACHE) -> int:
    """La série longue `<cache>/<nom>.csv` (une ligne par paramètre et par date d'effet, avec le
    texte au Journal officiel qui la fonde si `avec_textes`) et ses liens
    `<nom>.liens.<langue>.yml` ; 0, ou 1 en disant pourquoi elle n'est pas écrite."""
    vides = [p.chemin for p in parametres if not histoire(p.chemin)]
    if vides:
        print(f"✗ {nom} : paramètre introuvable ou vide : {vides}")
        return 1
    lignes = []
    for p in parametres:
        for date, valeur, titre, href in histoire(p.chemin):
            ligne = {colonne: p.cle, "date_effet": date,
                     "valeur": None if valeur is None else round(valeur, 6)}
            if avec_textes:
                if not titre or not href.startswith(PIST):
                    print(f"✗ {nom} : {p.cle} au {date} sans texte au Journal officiel.")
                    return 1
                ligne["texte"], ligne["lien"] = titre, href
            lignes.append(ligne)
    ecrire_csv(cache / f"{nom}.csv", lignes)
    for langue in LANGUES:
        ecrire_liens_serie(nom, [(p.chemin, p.lien[langue]) for p in parametres], langue, cache)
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
