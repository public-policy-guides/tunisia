"""Régénère les instantanés des tableaux de la redevance et du minimum de perception, depuis openfisca.

Le build du site n'exécute PAS ce script : il lit les fichiers qu'il produit, versionnés. Fichiers
produits (édition française seulement) :

- `site/fr/fiscalite/tables/droits_douane_redevance.md` et `.liens.yml` ;
- `site/fr/fiscalite/tables/droits_douane_minimum_perception.md` et `.liens.yml`.

Les tableaux arabes `site/ar/fiscalite/tables/droits_douane_*` sont des traductions des tableaux
français (en-tête « Édition arabe : traduction de … ») : ce script ne les écrit pas ; à reprendre à
la main si la source française change.

Lancement, depuis la racine du dépôt :

    uv run -q --no-project --with-editable ../../socle-socio-fiscal \
        --with-editable ../../openfisca-tunisia python scripts/generate_douane_tables.py

DEUX SOURCES, COMME POUR LE DROIT DE CONSOMMATION. Les montants et les taux viennent des
paramètres de `fiscalite_indirecte/droits_douane/` (versés par openfisca-tunisia#516, version
0.156) ; le relevé `site/fr/fiscalite/douane/tarifs-releves-droits-douane.csv` garde ce que
les paramètres ne portent pas : les dates en lettres, la prose de l'assiette, la citation de
chaque ligne. La génération échoue si une valeur lue diverge de la cellule du relevé : un
tableau faux doit casser la génération, jamais s'imprimer.

CE QUI EST LU, CE QUI NE L'EST PAS.
- `redevance` : la colonne « Minimum » (minimum de perception par article, à l'importation, et
  à l'exportation quand la ligne le dit) ; les taux à l'importation et à l'exportation et les
  100 D du transit terrestre, que la prose de l'assiette énonce et que le script contrôle. Les
  10 % du produit affectés aux agents des douanes (1994-2013) ne sont pas un paramètre : la
  phrase vient du relevé.
- `minimum-perception` : les deux colonnes, taux général et biens d'équipement. La nuance
  « au plus » de 1987 (un plafond, non un plancher) est du relevé.
- Restent au relevé, faute de paramètre (openfisca-tunisia#517) : les tables de
  correspondance, les bandes du tarif, le registre des lois de finances récentes, l'état du droit.

Réécrit sur le socle (`socle.param_tables`) et `tables_tn` (D14), à parité d'octet avec le
générateur du précis.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import tables_tn as tn  # noqa: E402
import tarifs as releves  # noqa: E402

CSV_RELEVE = tn.SITE / "fr" / "fiscalite" / "douane" / "tarifs-releves-droits-douane.csv"
BRANCHE = "parameters/fiscalite_indirecte/droits_douane"
RED = f"{BRANCHE}/redevance_prestations_douanieres"
MIN_IMPORT = f"{RED}/importation/minimum_par_article.yaml"
MIN_EXPORT = f"{RED}/exportation/minimum_par_article.yaml"
TAUX_IMPORT = f"{RED}/importation/taux_sur_droits_et_taxes.yaml"
TAUX_EXPORT = f"{RED}/exportation/taux_sur_valeur_en_douane.yaml"
TRANSIT = f"{RED}/transit_terrestre/par_declaration.yaml"
MIN_GENERAL = f"{BRANCHE}/minimum_perception/taux_general.yaml"
MIN_EQUIPEMENT = f"{BRANCHE}/minimum_perception/biens_equipement.yaml"

# Libellé du lien « Base législative » de chaque paramètre lu par le tableau de la redevance.
LIBELLES_REDEVANCE = {
    TAUX_IMPORT: "Redevance de prestations douanières — taux à l'importation",
    MIN_IMPORT: "Redevance de prestations douanières — minimum par article à l'importation",
    TAUX_EXPORT: "Redevance de prestations douanières — taux à l'exportation",
    MIN_EXPORT: "Redevance de prestations douanières — minimum par article à l'exportation",
    TRANSIT: "Redevance de prestations douanières — transit terrestre",
}

# Tableau du relevé -> fichier sous `site/fr/fiscalite/tables/`.
TABLEAUX = {
    "redevance": "droits_douane_redevance.md",
    "minimum-perception": "droits_douane_minimum_perception.md",
}

# L'en-tête est celui des instantanés versionnés, chemin du relevé dans le précis compris
# (parité d'octet).
ENTETE = (
    "<!-- Généré par scripts/generate_douane_tables.py — ne pas éditer à la main.\n"
    f"     Cases lues dans {BRANCHE} ; les autres viennent du relevé\n"
    "     precis/fr/fiscalite/douane/tarifs-releves-droits-douane.csv, qui sert de "
    "garde-fou. -->\n\n"
)


class Releve:
    """Les paramètres lus par un tableau, dans l'ordre de leur première lecture, avec leur
    libellé de lien (un libellé explicite l'emporte). Parité : `openfisca_tables.releve_note`.
    Candidat au partage dans `tables_tn` (tout tableau tiré d'un relevé contrôlé)."""

    def __init__(self):
        self._liens: dict[str, str | None] = {}

    def note(self, chemin: str, libelle: str | None = None) -> None:
        if libelle:
            libelle = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", libelle).strip()
        if libelle or chemin not in self._liens:
            self._liens[chemin] = libelle or self._liens.get(chemin)

    def liens(self) -> list[tuple[str, str | None]]:
        return list(self._liens.items())


def _nombre(valeur: float) -> str:
    """1.5 -> « 1,5 » ; 20.0 -> « 20 »."""
    return f"{valeur:g}".replace(".", ",")


def _pourcentage(fraction: float) -> str:
    """0.015 -> « 1,5 » : les paramètres portent la fraction, les textes le pourcentage."""
    return _nombre(round(fraction * 100, 4))


def _a(chemin: str, date: str) -> float:
    """Valeur du paramètre en vigueur à `date` ; échoue s'il n'y en a pas."""
    valeur = tn.etat_a_la_date(chemin, date)
    if valeur is None:
        raise ValueError(f"{chemin} : aucune valeur en vigueur au {date}")
    return valeur


def _lignes(nom: str) -> list[dict]:
    with CSV_RELEVE.open(encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(f) if r["tableau"] == nom]


def _controle_minimum(r: dict, publiee: str) -> None:
    """Le minimum du relevé doit être celui des paramètres à la date d'effet de la ligne."""
    date = r["date_effet"]
    importation = _nombre(_a(MIN_IMPORT, date))
    exportation = _nombre(_a(MIN_EXPORT, date))
    if "exportation" in publiee:
        attendu = {f"{importation} D à l'importation ; {exportation} D à l'exportation"}
    else:
        attendu = {f"{importation} D par article", f"{importation} D"}
    if publiee not in attendu:
        raise ValueError(f"redevance / {date} / minimum : les paramètres rendent "
                         f"« {' ou '.join(sorted(attendu))} », le relevé « {publiee} »")


def _controle_assiette(r: dict) -> None:
    """Les taux et le transit que la prose énonce doivent être ceux des paramètres."""
    date, texte = r["date_effet"], r["produit"]
    if "droits et taxes liquidés" in texte:
        attendu = f"{_pourcentage(_a(TAUX_IMPORT, date))} % des droits et taxes liquidés"
        if attendu not in texte:
            raise ValueError(f"redevance / {date} : le taux à l'importation est "
                             f"« {attendu} » dans les paramètres, le relevé dit « {texte} »")
    if "de la valeur" in texte:
        attendu = f"{_pourcentage(_a(TAUX_EXPORT, date))} % de la valeur"
        if attendu not in texte:
            raise ValueError(f"redevance / {date} : le taux à l'exportation est "
                             f"« {attendu} » dans les paramètres, le relevé dit « {texte} »")
    if "transit terrestre" in texte:
        attendu = f"{_nombre(_a(TRANSIT, date))} D par déclaration de transit terrestre"
        if attendu not in texte:
            raise ValueError(f"redevance / {date} : le transit est « {attendu} » dans les "
                             f"paramètres, le relevé dit « {texte} »")


def _controle_minimum_perception(r: dict, publiee: str) -> None:
    chemin = MIN_GENERAL if r["colonne"] == "Minimum de perception" else MIN_EQUIPEMENT
    attendu = _pourcentage(_a(chemin, r["date_effet"]))
    nombre = publiee.split(" %")[0]
    if nombre != attendu:
        raise ValueError(f"minimum-perception / {r['date_effet']} / {r['colonne']} : le "
                         f"paramètre rend « {attendu} % », le relevé « {publiee} »")


def tableau(nom_releve: str, releve: Releve) -> tuple[list[dict], int]:
    """Un tableau du relevé, rendu après contrôle contre les paramètres : (lignes, cases lues)."""
    spec = releves.TABLEAUX[nom_releve]
    lignes: dict[int, dict[str, str]] = {}
    lus = 0
    for r in _lignes(nom_releve):
        publiee = releves.recompose(r["valeur"], r["unite"], r["statut"])
        if r["statut"] == "lu":
            if nom_releve == "redevance":
                _controle_minimum(r, publiee)
                _controle_assiette(r)
                for chemin, libelle in LIBELLES_REDEVANCE.items():
                    if chemin != TRANSIT or "transit" in r["produit"]:
                        releve.note(chemin, libelle)
            else:
                _controle_minimum_perception(r, publiee)
                releve.note(MIN_GENERAL if r["colonne"] == "Minimum de perception"
                            else MIN_EQUIPEMENT, r["colonne"])
            lus += 1
        ligne = lignes.setdefault(int(r["ordre"]), {"position": r["position"],
                                                    "produit": r["produit"]})
        ligne[r["colonne"]] = publiee
        if r.get("texte"):
            ligne.setdefault("@texte", "[@" + r["texte"]
                             + (", " + r["article"] if r.get("article") else "") + "]")
    rangs = [dict(zip(spec["entetes"], (lignes[o].get(c, "") for c in spec["champs"])))
             for o in sorted(lignes)]
    return rangs, lus


def main() -> int:
    if not tn.modele_utilisable(generateur="douane"):
        return 1
    for nom_releve, fichier in TABLEAUX.items():
        releve = Releve()
        try:
            rangs, lus = tableau(nom_releve, releve)
        except ValueError as erreur:
            print(f"Les paramètres ne correspondent plus au relevé du guide : {erreur}",
                  file=sys.stderr)
            return 1
        sortie = tn.SITE / "fr" / "fiscalite" / "tables" / fichier
        tn.ecrire_tableau(sortie, rangs, releve.liens(), "fr", entete=ENTETE, a_gauche=True)
        print(f"  {sortie.relative_to(tn.RACINE)} : {len(rangs)} lignes, {lus} cases lues")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
