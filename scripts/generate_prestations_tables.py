"""Régénère les snapshots Markdown des tableaux de paramètres du livre « Prestations sociales ».

Le build du site n'exécute PAS ce script : il lit les fichiers qu'il produit, versionnés dans
`site/{fr,ar}/prestations_sociales/tables/` (tableaux et `*.liens.yml`) et `data/seriescache/`
(`pnafn-allocation.csv`, `prestations-familiales-parametres.{csv,liens.fr.yml,liens.ar.yml}`).

LANCEMENT (depuis la racine du guide ; le modèle et le socle sont pris dans les dépôts voisins,
le `.venv` du guide n’ayant ni openfisca ni un socle à jour) :

    uv run --no-project --with-editable ../../socle-socio-fiscal \
        --with-editable ../../openfisca-tunisia python scripts/generate_prestations_tables.py

Les onze tableaux sont DÉCLARÉS dans `tables/prestations.yml` (D14, T5 : chemins, libellés fr/ar,
citations, redatations) et produits par `socle.tables_specs` ; restent ici les formateurs du livre
(`formateurs_par_nom`, nommés dans la spécification), la série longue des prestations familiales et
le CSV de l'allocation PNAFN lu par la figure.

Écrit sur `socle.param_tables` (tableaux datés `history_table`, à la date `state_table`, relevé des
liens `read_ledger`/`note`/`write_links`, rendu `to_markdown`), `socle.format` et
`socle.openfisca_params` : il remplace la version du précis, écrite sur `openfisca_tables.py`, dont
il reproduit les sorties à l'octet. Les histoires sont lues dans le modèle instancié
(`CountryTaxBenefitSystem`), non plus dans les YAML. Restent ici, faute d'équivalent au socle :
l'URL de la base législative, la bascule pist.tn français -> arabe, les mois arabes tunisiens,
les formateurs en dinars et l'écriture de la série longue (`ecrire_serie`).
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

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from ppg_core import format as fmt  # noqa: E402
from ppg_core import tables_specs  # noqa: E402
from tables_tn import (  # noqa: E402
    CACHE, CONVENTIONS, LANGUES, RACINE, VIDE, ParametreDate, ecrire_serie, UNITE_DINAR, histoire,
    modele_utilisable,
)

AF = "parameters/prestations/contributives/prestations_familiales"
NC = "parameters/prestations/non_contributives"
SPEC = RACINE / "tables" / "prestations.yml"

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


def formateurs_par_nom(langue):
    """Les formateurs du livre sous les noms qu'emploie `tables/prestations.yml`."""
    noms = ("montant", "taux", "entier", "mois", "ans", "smig", "coefficient", "part_smig")
    return dict(zip(noms, formateurs(langue), strict=True))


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
    if not modele_utilisable(generateur="prestations"):
        return 1
    if tables_specs.Producteur(tables_specs.lire(SPEC), CONVENTIONS).ecrire():
        return 1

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
    return ecrire_serie(SERIE_PF, parametres_prestations_familiales())


if __name__ == "__main__":
    raise SystemExit(main())
