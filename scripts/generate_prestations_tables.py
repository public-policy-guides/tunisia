"""Régénère les snapshots Markdown des tableaux de paramètres du livre « Prestations sociales ».

Le build du site n'exécute PAS ce script : il lit les fichiers qu'il produit, versionnés dans
`site/{fr,ar}/prestations_sociales/tables/` (tableaux et `*.liens.yml`) et `data/seriescache/`
(`pnafn-allocation.csv`, `prestations-familiales-parametres.{csv,liens.fr.yml,liens.ar.yml}`).

LANCEMENT (depuis la racine du guide ; le modèle et le socle sont pris dans les dépôts voisins,
le socle verrouillé par le guide ne portant pas encore `socle.param_tables`) :

    uv run --no-project --with-editable ../../socle-socio-fiscal \
        --with-editable ../../openfisca-tunisia python scripts/generate_prestations_tables.py

Écrit sur `socle.param_tables` (tableaux datés `history_table`, à la date `state_table`, relevé des
liens `read_ledger`/`note`/`write_links`, rendu `to_markdown`), `socle.format` et
`socle.openfisca_params` : il remplace la version du précis, écrite sur `openfisca_tables.py`, dont
il reproduit les sorties à l'octet. Les histoires sont lues dans le modèle instancié
(`CountryTaxBenefitSystem`), non plus dans les YAML. Restent ici, faute d'équivalent au socle :
l'URL de la base législative, la bascule pist.tn français -> arabe, les mois arabes tunisiens,
les formateurs en dinars et l'écriture de la série longue (`ecrire_serie_parametres`).
Seul écart voulu avec la version du précis : le libellé arabe `afnc` suit le glossaire du guide
(« غير القائمة على الاشتراكات », commit 8cc8d327), déjà porté par `amen_vs_afnc` en arabe.

Les deux langues sont produites ici, et non par la pipeline de traduction : ces tableaux
sont des données, pas de la prose. Les traduire ferait passer des montants et des dates par
un modèle de langue, avec le risque de voir « 122 D » ou « 1er mai 1986 » réécrits. Seuls
les en-têtes et les libellés changent d'une langue à l'autre ; les valeurs, elles, sortent
du même paramètre.

Exige openfisca-tunisia >= 0.76 : c'est la version où les prestations familiales ont été
datées sur leurs textes (PR #392), où les prestations d'assistance ont été corrigées et
sourcées (PR #393), et où la borne basse d'âge du supplément par enfant a été ajoutée
(PR #395). Avant elles, toute la branche contributive était un cliché unique daté de 1960
dont aucune valeur ne datait de 1960.

Ne sont PAS générés, faute de contrepartie dans le modèle : les tableaux de structure
juridique (conditions d'âge de l'enfant à charge, congés de maternité, multiplicateurs du
capital décès, tarifs de l'aide médicale, matrice régime × prestation). Les aides
ponctuelles de l'Amen social sont désormais générées avec leur référence à l'arrêté de 2022.
"""

from __future__ import annotations

import csv
import re
import urllib.parse
from fractions import Fraction
from pathlib import Path
from typing import NamedTuple

from socle import format as fmt
from socle import openfisca_params as ofp
from socle import param_tables as pt

AF = "parameters/prestations/contributives/prestations_familiales"
NC = "parameters/prestations/non_contributives"
RACINE = Path(__file__).parent.parent
SITE = RACINE / "site"
CACHE = RACINE / "data" / "seriescache"
LANGUES = ("fr", "ar")
VERSION_MINIMALE = (0, 171)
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
# clés de citation — est identique dans les deux langues.
MOTS = {
    "fr": {
        "effet": "Effet", "date_etat": "Date de l'état", "texte": "Texte",
        "parametre": "Paramètre", "valeur": "Valeur",
        "rang1": "1^er^", "rang2": "2^e^", "rang3": "3^e^", "rang4": "4^e^",
        "rangs_servis": "Rangs servis",
        # Libellés des liens vers la base législative, où l'en-tête seul ne dit rien.
        "taux_rang": "Taux pour le {rang} enfant",
        "assiette_plafond": "Assiette trimestrielle, plafond",
        "su1": "Un enfant à charge", "su2": "Deux enfants à charge",
        "su3": "Trois enfants à charge ou plus",
        "creche_montant": "Montant, par enfant et par mois",
        "creche_duree": "Durée de service, par an",
        "creche_age_min": "Âge minimal de l'enfant",
        "creche_age_max": "Âge maximal de l'enfant",
        "creche_plaf": "Plafond de revenu de la mère",
        "pnafn": "Allocation mensuelle",
        "amen_base": "Allocation de base mensuelle",
        "occasion": "Occasion", "montant": "Montant", "unite": "Unité",
        "ramadan": "Mois de Ramadan", "fitr": "Aïd al-Fitr", "adha": "Aïd al-Idha",
        "rentree_scolaire": "Rentrée scolaire",
        "rentree_universitaire": "Rentrée universitaire",
        "par_famille": "individu ou famille",
        "par_enfant_scolarise": "par enfant scolarisé",
        "par_enfant_superieur": "par enfant dans le supérieur",
        "supp": "Supplément mensuel", "handicap": "Carte de handicap",
        "age_min": "Âge minimal", "age_max": "Âge maximal",
        "age_etudiant": "Âge maximal en études, apprentissage ou formation",
        "amen_transfert": "Base mensuelle du transfert de l'Amen social",
        "afnc": "Allocation familiale non contributive, par enfant de moins de 6 ans",
        "afnc_6_18": "Allocation familiale, par enfant de 6 à 18 ans",
        "gluten": "Montant par mois et par personne",
        "gluten_lien": "Allocation pour allergie au gluten, par mois et par personne",
        "menage": "Composition du ménage", "plafond_revenu": "Plafond de revenu mensuel",
        "menage1": "Individu", "menage2": "2 personnes", "menage34": "3 ou 4 personnes",
        "menage5": "5 personnes et plus",
        "plafond_menage": "Plafond de revenu mensuel — {menage}",
    },
    "ar": {
        "effet": "بداية السريان", "date_etat": "تاريخ الحالة", "texte": "النصّ",
        "parametre": "المعيار", "valeur": "القيمة",
        "rang1": "الأوّل", "rang2": "الثاني", "rang3": "الثالث", "rang4": "الرابع",
        "rangs_servis": "الترتيبات المصروفة",
        "taux_rang": "النسبة للطفل {rang}",
        "assiette_plafond": "الوعاء الثلاثي، الحدّ الأقصى",
        "su1": "طفل واحد متكفَّل به", "su2": "طفلان متكفَّل بهما",
        "su3": "ثلاثة أطفال متكفَّل بهم أو أكثر",
        "creche_montant": "المبلغ عن كلّ طفل وكلّ شهر",
        "creche_duree": "مدّة الصرف في السنة",
        "creche_age_min": "السنّ الدنيا للطفل",
        "creche_age_max": "السنّ القصوى للطفل",
        "creche_plaf": "سقف دخل الأمّ",
        "pnafn": "المنحة الشهرية",
        "amen_base": "المنحة القاعدية الشهرية",
        "occasion": "المناسبة", "montant": "المبلغ", "unite": "الوحدة",
        "ramadan": "شهر رمضان", "fitr": "عيد الفطر", "adha": "عيد الأضحى",
        "rentree_scolaire": "العودة المدرسية",
        "rentree_universitaire": "العودة الجامعية",
        "par_famille": "عن الفرد أو العائلة",
        "par_enfant_scolarise": "عن كلّ طفل متمدرس",
        "par_enfant_superieur": "عن كلّ طفل بالتعليم العالي",
        "supp": "الزيادة الشهرية", "handicap": "بطاقة إعاقة",
        "age_min": "السنّ الدنيا", "age_max": "السنّ القصوى",
        "age_etudiant": "السنّ القصوى في حالة الدراسة أو التمهين أو التكوين",
        "amen_transfert": "القاعدة الشهرية لتحويل الأمان الاجتماعي",
        "afnc": "المنحة العائلية غير القائمة على الاشتراكات عن كلّ طفل دون 6 سنوات",
        "afnc_6_18": "المنحة العائلية عن كلّ طفل بين 6 سنوات و18 سنة",
        "gluten": "المبلغ عن كلّ شخص وكلّ شهر",
        "gluten_lien": "منحة حساسية دابوق القمح، عن كلّ شخص وكلّ شهر",
        "menage": "تركيبة الأسرة", "plafond_revenu": "سقف الدخل الشهري",
        "menage1": "فرد", "menage2": "شخصان", "menage34": "3 أو 4 أشخاص",
        "menage5": "5 أشخاص فأكثر",
        "plafond_menage": "سقف الدخل الشهري — {menage}",
    },
}

UNITES = {
    "fr": {"dinar": " D", "aucune": "aucune",
           "smig": "{n} fois le salaire minimum garanti",
           "part_smig": "{n} × salaire minimum", "vide": "—"},
    "ar": {"dinar": " د", "aucune": "لا شيء",
           "smig": "{n} ضعف الأجر الأدنى المضمون",
           "part_smig": "{n} × الأجر الأدنى", "vide": "—"},
}

def formateurs(langue):
    """Les formateurs du livre, sur `socle.format` (parité : `openfisca_tables.Formateurs`)."""
    u = UNITES[langue]
    dinar = UNITE_DINAR[langue]

    def montant(v):
        """Les prestations s'écrivent en millimes, mais seulement s'il y en a : « 50 D », « 18,750 D »."""
        if v is None:
            return VIDE
        if float(v).is_integer():
            return fmt.number(int(v), thousands=" ") + dinar
        return fmt.number(v, decimals=3, thousands=" ") + dinar

    def taux(v):
        return fmt.rate(v, percent=" %", thousands="")

    def entier(v):
        return VIDE if v is None else str(int(v))

    def mois(v):
        return VIDE if v is None else fmt.counted(int(v), "months", langue)

    def ans(v):
        if v is None:
            return u["vide"]
        return u["aucune"] if int(v) == 0 else fmt.counted(int(v), "years", langue)

    def smig(v):
        if v is None:
            return u["vide"]
        n = str(int(v)) if float(v).is_integer() else str(v).replace(".", ",")
        return u["smig"].format(n=n)

    def coefficient(v):
        return u["vide"] if v is None else f"× {int(v)}"

    def part_smig(v):
        """Un multiple du salaire minimum qui peut être une fraction : le texte dit « deux
        tiers », le paramètre porte 0,666… — la case rend 2/3, non un développement décimal."""
        if v is None:
            return u["vide"]
        fraction = Fraction(float(v)).limit_denominator(12)
        if fraction.denominator == 1:
            n = str(fraction.numerator)
        elif fraction.denominator == 3:
            n = f"{fraction.numerator}/{fraction.denominator}"
        else:
            n = f"{float(v):g}".replace(".", ",")
        return u["part_smig"].format(n=n)

    return montant, taux, entier, mois, ans, smig, coefficient, part_smig


# Clés de citation du précis, par date d'effet : elles raccrochent chaque rupture à la
# bibliographie du livre, identique dans les deux langues. À défaut, la colonne « Texte »
# reprend le titre porté par le paramètre lui-même — en français, faute de mieux.
CLES_AF = {
    "1961-04-01": "loi60-30, art. 52, 61 et 130",
    "1976-01-01": "loi75-82, art. 1-2",
    "1986-05-01": "loi86-75, art. 1-2",
    "1989-01-01": "loi88-38, art. 1 et 5",
}
CLES_CRECHE = {
    f"{AF}/creche/montant.yaml": "decret95-114, art. 1",
    f"{AF}/creche/duree.yaml": "loi94-88, art. 4",
    f"{AF}/creche/age_min.yaml": "loi94-88, art. 4",
    f"{AF}/creche/age_max.yaml": "loi94-88, art. 4",
    f"{AF}/creche/plaf.yaml": "decret95-114, art. 1",
}
CLES_SALAIRE_UNIQUE = dict.fromkeys(
    (f"{AF}/salaire_unique/enf{i}.yaml" for i in (1, 2, 3)), "loi80-36, art. 1"
)
# Les textes de mai 2020 n'ont pas de clause d'effet : le décret-loi n° 2020-1 (art. 2) les rend
# exécutoires le lendemain de leur publication électronique (JORT n° 45 du 20 mai 2020), soit
# le 21 mai 2020. Le modèle openfisca-tunisia date encore ces paramètres du 25 mai 2020
# (ancienne règle, loi n° 93-64) : les clés ci-dessous restent celles du modèle, et
# `REDATATIONS` corrige la date affichée.
# Date du modèle -> date d'effet du précis, tant que le modèle n'est pas redaté.
# 2020-05-25 -> 21 mai 2020 : arrêté du 19 mai 2020 et décret n° 2020-317, JORT n° 45 du 20 mai 2020.
# 2025-11-09 -> 5 novembre 2025 : arrêté du 3 novembre 2025, JORT n° 132 du 4 novembre 2025.
REDATATIONS = {"2020-05-25": "2020-05-21", "2025-11-09": "2025-11-05"}
CLES_AMEN = {
    "2020-05-25": "arrete-2020-05-19-transferts, art. 2",
    "2022-01-01": "arrete-2022-04-01-transferts, art. 1",
    "2023-01-01": "arrete-2023-04-03-transferts, art. 1-2",
    "2024-01-01": "arrete-2024-02-28-transferts, art. 1-2",
    "2025-01-01": "arrete-2025-01-29-transferts, art. 1-2",
    "2026-01-01": "arrete-2026-04-21-transferts, art. 1-2",
}
CLES_SUPPLEMENT = {
    "2020-05-25": "arrete-2020-05-19-transferts, art. 2",
    "2022-02-01": "arrete-2022-04-01-transferts, art. 1",
}
CLE_APPUI = "arrete-2022-12-08-appui-occasionnel, art. 4"
CLES_APPUI = dict.fromkeys(
    (
        f"{NC}/amen_social/aides_ponctuelles/fetes_religieuses/ramadan.yaml",
        f"{NC}/amen_social/aides_ponctuelles/fetes_religieuses/aid_al_fitr.yaml",
        f"{NC}/amen_social/aides_ponctuelles/fetes_religieuses/aid_al_adha.yaml",
        f"{NC}/amen_social/aides_ponctuelles/scolarite/rentree_scolaire.yaml",
        f"{NC}/amen_social/aides_ponctuelles/scolarite/rentree_universitaire.yaml",
    ),
    CLE_APPUI,
)
# L'allocation familiale des moins de six ans naît le 8 avril 2022 et celle des 6 à 18 ans
# reçoit son montant le 5 novembre 2025 (9 novembre dans le modèle), l'une et l'autre entre deux revalorisations du
# transfert : leurs lignes ont leur propre clé.
CLES_AMEN_ET_AFNC = dict(
    CLES_AMEN, **{
        "2022-04-08": "arrete-2022-04-01-allocation-familiale, art. 2-3",
        "2025-11-09": "arrete-2025-11-03-allocation-familiale-6-18, art. 2",
    }
)
# Allocation pour les patients allergiques au gluten : lois de finances pour 2025 (art. 26) et
# pour 2026 (art. 35, deuxième alinéa). Les dates sont celles que les lois énoncent (art. 84
# et 110 : 1er janvier), reprises telles quelles.
CLES_GLUTEN = {
    "2025-01-01": "lf-2025, art. 26",
    "2026-01-01": "lf-2026, art. 35",
}
# Plafonds de ressources de l'article 5 du décret gouvernemental n° 2020-317. Les mêmes
# plafonds majorés pour un membre lourdement handicapé (`eligibilite/handicap_lourd/`) ne
# sont PAS engendrés : la portée de la majoration attend une lecture du documentaliste.
ELIGIBILITE = f"{NC}/amen_social/eligibilite"
CLES_ELIGIBILITE = dict.fromkeys(
    (f"{ELIGIBILITE}/{nom}.yaml" for nom in
     ("un_membre", "deux_membres", "trois_quatre_membres", "plus_de_cinq_membres")),
    "decret-gouv-2020-317-amen, art. 5",
)


def tableaux(langue):
    m = MOTS[langue]
    dinars, taux, entier, mois, ans, smig, coefficient, part_smig = formateurs(langue)
    entetes_verticales = (m["parametre"], m["valeur"], m["texte"])

    def af_evolution():
        """Taux par rang, plafond de l'assiette trimestrielle et rangs servis, depuis 1961."""
        df = tableau_evolution_datee(
            [
                (f"{AF}/af/taux/enf1.yaml", m["rang1"], taux),
                (f"{AF}/af/taux/enf2.yaml", m["rang2"], taux),
                (f"{AF}/af/taux/enf3.yaml", m["rang3"], taux),
                (f"{AF}/af/taux/enf4.yaml", m["rang4"], taux),
                (f"{AF}/af/plaf_trim.yaml", m["assiette_plafond"], dinars),
                (f"{AF}/af/nb_enfants_max.yaml", m["rangs_servis"], entier),
            ],
            cles=CLES_AF, langue=langue,
            colonne_periode=m["effet"], colonne_texte=m["texte"],
        )
        # Les en-têtes de rang ne nomment pas seuls la grandeur : le lien vers la base
        # législative reçoit un libellé explicite.
        for i in (1, 2, 3, 4):
            pt.note(f"{AF}/af/taux/enf{i}.yaml",
                    m["taux_rang"].format(rang=m[f"rang{i}"]))
        # L'assiette n'a qu'un plafond : la loi n° 60-30 écarte la part des gains qui
        # dépasse 52 D, 500 par trimestre (art. 61), il n'y a pas de plancher.
        return df

    def aides_ponctuelles():
        """Les cinq aides, avec l'unité à laquelle chacune se rapporte.

        L'unité n'est pas dans les paramètres et ne peut pas y être : ce n'est pas une
        valeur datée mais la définition du montant — 50 dinars « par enfant scolarisé »
        n'est pas 50 dinars par famille. Elle est donc portée ici, en regard du
        paramètre dont elle qualifie la valeur.
        """
        base = f"{NC}/amen_social/aides_ponctuelles"
        df = tableau_a_la_date(
            [
                (f"{base}/fetes_religieuses/ramadan.yaml", m["ramadan"], dinars),
                (f"{base}/fetes_religieuses/aid_al_fitr.yaml", m["fitr"], dinars),
                (f"{base}/fetes_religieuses/aid_al_adha.yaml", m["adha"], dinars),
                (f"{base}/scolarite/rentree_scolaire.yaml", m["rentree_scolaire"], dinars),
                (f"{base}/scolarite/rentree_universitaire.yaml",
                 m["rentree_universitaire"], dinars),
            ],
            "2022-12-14",  # jour où l'arrêté du 8 décembre 2022 devient exécutoire
            cles=CLES_APPUI,
            entetes=(m["occasion"], m["montant"], m["texte"]),
        )
        if df is None:
            return None
        unites = [
            m["par_famille"], m["par_famille"], m["par_famille"],
            m["par_enfant_scolarise"], m["par_enfant_superieur"],
        ]
        # La colonne « Unité » s'insère en troisième position, avant le texte.
        return [dict([*list(ligne.items())[:2], (m["unite"], unite), *list(ligne.items())[2:]])
                for ligne, unite in zip(df, unites, strict=True)]

    def pnafn_allocation():
        """Série importante conservée, sans attribuer aux dates une source qui ne les établit pas."""
        df = tableau_evolution_datee(
            [(f"{NC}/pnafn/allocation.yaml", m["pnafn"], dinars)],
            langue=langue, colonne_periode=m["date_etat"], colonne_texte=m["texte"],
        )
        for ligne in df or []:
            ligne[m["texte"]] = VIDE
        return df

    def amen_plafonds_ressources():
        """Plafonds de ressources de l'Amen social selon la taille du ménage (art. 5)."""
        lignes = [
            ("un_membre", "menage1"), ("deux_membres", "menage2"),
            ("trois_quatre_membres", "menage34"), ("plus_de_cinq_membres", "menage5"),
        ]
        df = tableau_a_la_date(
            [(f"{ELIGIBILITE}/{nom}.yaml", m[cle], part_smig) for nom, cle in lignes],
            "2020-05-25", cles=CLES_ELIGIBILITE, colonne_effet=m["effet"], langue=langue,
            entetes=(m["menage"], m["plafond_revenu"], m["texte"]),
        )
        # « Individu » ne nomme pas seul la grandeur : le lien vers la base législative
        # reçoit un libellé explicite.
        for nom, cle in lignes:
            pt.note(f"{ELIGIBILITE}/{nom}.yaml",
                    m["plafond_menage"].format(menage=m[cle]))
        return df

    def gluten_montant():
        df = tableau_evolution_datee(
            [(f"{NC}/allergie_gluten.yaml", m["gluten"], dinars)],
            cles=CLES_GLUTEN, langue=langue,
            colonne_periode=m["effet"], colonne_texte=m["texte"],
        )
        # L'en-tête ne nomme pas seul la prestation : le lien reçoit un libellé explicite.
        pt.note(f"{NC}/allergie_gluten.yaml", m["gluten_lien"])
        return df

    return {
        "af_evolution.md": af_evolution,
        "aides_ponctuelles.md": aides_ponctuelles,
        "salaire_unique.md": lambda: tableau_a_la_date(
            [
                (f"{AF}/salaire_unique/enf1.yaml", m["su1"], dinars),
                (f"{AF}/salaire_unique/enf2.yaml", m["su2"], dinars),
                (f"{AF}/salaire_unique/enf3.yaml", m["su3"], dinars),
            ],
            "1980-05-01", cles=CLES_SALAIRE_UNIQUE, entetes=entetes_verticales,
        ),
        "creche.md": lambda: tableau_a_la_date(
            [
                (f"{AF}/creche/montant.yaml", m["creche_montant"], dinars),
                (f"{AF}/creche/duree.yaml", m["creche_duree"], mois),
                (f"{AF}/creche/age_min.yaml", m["creche_age_min"], mois),
                (f"{AF}/creche/age_max.yaml", m["creche_age_max"], mois),
                (f"{AF}/creche/plaf.yaml", m["creche_plaf"], smig),
            ],
            "1994-10-01", cles=CLES_CRECHE, entetes=entetes_verticales,
        ),
        "pnafn_allocation.md": pnafn_allocation,
        "amen_plafonds_ressources.md": amen_plafonds_ressources,
        "amen_base.md": lambda: tableau_evolution_datee(
            [(f"{NC}/amen_social/allocation_base.yaml", m["amen_base"], dinars)],
            cles=CLES_AMEN, langue=langue,
            colonne_periode=m["date_etat"], colonne_texte=m["texte"],
        ),
        "amen_supplement_enfant.md": lambda: tableau_evolution_datee(
            [
                (f"{NC}/amen_social/supplements/enfant_a_charge.yaml", m["supp"], dinars),
                (f"{NC}/amen_social/supplements/handicap.yaml", m["handicap"], coefficient),
                (f"{NC}/amen_social/supplements/age_min_enfant.yaml", m["age_min"], ans),
                (f"{NC}/amen_social/supplements/limite_age_enfant.yaml", m["age_max"], ans),
                (f"{NC}/amen_social/supplements/limite_age_etudiant.yaml",
                 m["age_etudiant"], ans),
            ],
            cles=CLES_SUPPLEMENT, langue=langue,
            colonne_periode=m["date_etat"], colonne_texte=m["texte"],
        ),
        "gluten_montant.md": gluten_montant,
        "amen_vs_afnc.md": lambda: tableau_evolution_datee(
            [
                (f"{NC}/amen_social/allocation_base.yaml", m["amen_transfert"], dinars),
                (f"{NC}/allocation_familiale.yaml", m["afnc"], dinars),
                (f"{NC}/allocation_familiale_6_18.yaml", m["afnc_6_18"], dinars),
            ],
            cles=CLES_AMEN_ET_AFNC, langue=langue,
            colonne_periode=m["date_etat"], colonne_texte=m["texte"],
        ),
    }


# ----------------------------- prestations familiales : la série longue des figures
#
# Les grandeurs en dinars et en taux des prestations familiales, à chaque date d'effet, avec
# le texte et le lien au Journal officiel que porte chaque date : taux par rang, plafond de
# l'assiette trimestrielle et rangs servis des allocations familiales ; majoration pour
# salaire unique ; contribution aux frais de crèche ; indemnités à caractère familial du
# secteur public. Les figures du chapitre (`figures/prestations_familiales.py`) la lisent par
# `figtools.series()` et en tirent ce qu'elles tracent — l'allocation maximale est un taux
# multiplié par le plafond, calculé par la figure et non écrit ici.
SERIE_PF = "prestations-familiales-parametres"
INDEMNITES_PUBLIC = "parameters/retraite/cnrps/accessoires/indemnites_familiales"
_RANGS = {"fr": ("1ᵉʳ", "2ᵉ", "3ᵉ", "4ᵉ"), "ar": ("الأوّل", "الثاني", "الثالث", "الرابع")}
_LIBELLES_PF = {
    "taux": {"fr": "Allocations familiales — taux pour le {rang} enfant",
             "ar": "المنح العائلية — النسبة للطفل {rang}"},
    "plafond": {"fr": "Allocations familiales — plafond de l'assiette trimestrielle",
                "ar": "المنح العائلية — الحدّ الأقصى للوعاء الثلاثي"},
    "rangs": {"fr": "Allocations familiales — nombre de rangs servis",
              "ar": "المنح العائلية — عدد الترتيبات المصروفة"},
    "msu": {"fr": "Majoration pour salaire unique — {n} enfant(s) à charge",
            "ar": "الزيادة بعنوان الأجر الوحيد — {n} طفل متكفَّل به"},
    "creche": {"fr": "Contribution aux frais de crèche — montant par enfant et par mois",
               "ar": "المساهمة في مصاريف المحاضن — المبلغ عن كلّ طفل وكلّ شهر"},
    "public": {"fr": "Indemnité à caractère familial du secteur public — {rang} enfant",
               "ar": "المنحة ذات الصبغة العائلية بالقطاع العمومي — الطفل {rang}"},
}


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


def parametres_prestations_familiales() -> list:
    def libelle(cle, **mots):
        return {l: _LIBELLES_PF[cle][l].format(**{k: (v[l] if isinstance(v, dict) else v)
                                                 for k, v in mots.items()}) for l in LANGUES}

    rang = [{l: _RANGS[l][i] for l in LANGUES} for i in range(4)]
    return (
        [ParametreDate(f"taux_rang{i + 1}", f"{AF}/af/taux/enf{i + 1}.yaml", libelle("taux", rang=rang[i]))
         for i in range(4)]
        + [ParametreDate("plafond_trimestriel", f"{AF}/af/plaf_trim.yaml", libelle("plafond")),
           ParametreDate("rangs_servis", f"{AF}/af/nb_enfants_max.yaml", libelle("rangs"))]
        + [ParametreDate(f"salaire_unique_{i}", f"{AF}/salaire_unique/enf{i}.yaml",
                         libelle("msu", n=("3 et plus" if i == 3 else str(i)))) for i in (1, 2, 3)]
        + [ParametreDate("creche_montant", f"{AF}/creche/montant.yaml", libelle("creche"))]
        + [ParametreDate(f"public_rang{i + 1}", f"{INDEMNITES_PUBLIC}/rang_{i + 1}.yaml",
                         libelle("public", rang=rang[i])) for i in range(4)]
    )


def main() -> int:
    if not ofp.model_usable("openfisca-tunisia", VERSION_MINIMALE, "openfisca_tunisia"):
        print(
            "openfisca-tunisia indisponible ou trop ancien (version "
            f"{ofp.model_version('openfisca-tunisia', 'openfisca_tunisia')}, minimum {VERSION_MINIMALE})."
            " Les snapshots existants sont conservés."
        )
        return 1
    for langue in LANGUES:
        sortie = SITE / langue / "prestations_sociales" / "tables"
        sortie.mkdir(parents=True, exist_ok=True)
        redatations = {formate_date(ancienne, langue): formate_date(nouvelle, langue)
                       for ancienne, nouvelle in REDATATIONS.items()}
        for nom, fabrique in tableaux(langue).items():
            with pt.read_ledger() as releve:
                lignes = fabrique()
            if not lignes:
                print(f"✗ {langue}/{nom} : paramètre introuvable ou vide.")
                return 1
            lignes = [{c: redatations.get(v, v) for c, v in ligne.items()} for ligne in lignes]
            ecrire_tableau(sortie / nom, lignes, releve.links, langue)
        print(f"✓ {langue} : {len(tableaux(langue))} tableaux")

    # La figure lit un snapshot brut afin que le rendu du site reste autonome.
    serie = [
        (date, valeur, "non")
        for date, valeur, _titre, _lien in histoire(f"{NC}/pnafn/allocation.yaml")
        if valeur is not None
    ]
    if not serie:
        print("✗ pnafn-allocation : série vide, snapshot conservé.")
        return 1
    CACHE.mkdir(parents=True, exist_ok=True)
    (CACHE / "pnafn-allocation.csv").write_text(
        "date,montant,atteste\n"
        + "".join(f"{date},{valeur},{atteste}\n" for date, valeur, atteste in serie),
        encoding="utf-8",
    )
    print(f"✓ série pnafn-allocation : {len(serie)} paliers")
    return ecrire_serie_parametres(SERIE_PF, parametres_prestations_familiales(), CACHE)


if __name__ == "__main__":
    raise SystemExit(main())
