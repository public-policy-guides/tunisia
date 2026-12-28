"""Facette « instrument » (GUI-16, lot 4) engendrée depuis `site/fr/correspondance-instruments.csv`.

Le CSV reste la source des instruments : il nourrit aussi la page de travail des juristes
(`scripts/correspondance.py`), qui rend des colonnes (application, statut, notes) que la page de facette du socle
ne rend pas. Ce script réécrit, dans `facettes.yml`, la facette `instrument` et, dans `sections-facettes.yml`,
les rattachements `instrument` ; la facette `institution` et ses rattachements sont tenus à la main dans ces deux
fichiers et ne sont pas touchés.

    uv run python scripts/facettes_instruments.py           # réécrit les deux registres
    uv run python scripts/facettes_instruments.py --check   # code 1 si les registres ne suivent pas le CSV
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent.parent
CSV = RACINE / "site" / "fr" / "correspondance-instruments.csv"
FACETTES = RACINE / "facettes.yml"
SECTIONS = RACINE / "sections-facettes.yml"

# Identifiants (slugs anglais, INF-16), dans l'ordre du CSV.
IDS = {
    "Impôt sur le revenu des personnes physiques": "personal-income-tax",
    "Impôt sur les sociétés": "corporate-income-tax",
    "Taxe sur la valeur ajoutée": "vat",
    "Droits de consommation": "excise-duties",
    "Droits d'enregistrement et de timbre": "registration-stamp-duties",
    "Droits de douane": "customs-duties",
    "Impôt sur la fortune": "wealth-tax",
    "Régimes d'incitation à l'investissement": "investment-incentives",
    "Impôts locaux (code de la fiscalité locale)": "local-taxes",
    "Organisation des régimes de sécurité sociale": "social-security-organisation",
    "Pensions du secteur privé non agricole": "private-sector-pensions",
    "Pensions des salariés agricoles": "agricultural-employee-pensions",
    "Pensions des non-salariés": "self-employed-pensions",
    "Pensions civiles et militaires": "civil-military-pensions",
    "Prestations familiales du secteur privé": "private-sector-family-benefits",
    "Assurance maladie": "health-insurance",
    "Accidents du travail et maladies professionnelles": "work-injury",
    "Assistance médicale gratuite": "free-medical-assistance",
    "Programme AMEN SOCIAL": "amen-social",
    "Programme national d'aide aux familles nécessiteuses": "pnafn",
    "Code du travail": "labour-code",
    "Salaire minimum interprofessionnel garanti (SMIG) et agricole garanti (SMAG)": "minimum-wage",
    "Statut général des agents de l'État, des collectivités locales et des établissements publics administratifs":
        "civil-service-statute",
    "Prix administrés et compensation": "administered-prices",
    "Entreprises publiques : participations et tutelle de l'État": "public-enterprises",
    "Collectivités locales : code des collectivités locales": "local-authorities-code",
    "Enseignement": "education",
    "Enseignement scolaire": "school-education",
    "Enseignement supérieur": "higher-education",
    "Enseignement supérieur privé": "private-higher-education",
    "Formation professionnelle initiale": "vocational-training",
    "Bourses scolaires": "school-grants",
    "Cantines et foyers scolaires": "school-canteens",
    "Droits d'inscription scolaires et exonération": "school-fees",
    "Bourse nationale et prêt universitaire": "university-grants-loans",
    "Prêt universitaire des caisses de sécurité sociale": "social-security-student-loans",
    "Œuvres universitaires (restauration et logement des étudiants)": "student-welfare",
}

FAMILLES = {   # repris de scripts/correspondance.py (le socle groupe sur la valeur, sans la traduire)
    "fiscal": "Droit fiscal et douanier",
    "secu": "Droit de la sécurité sociale",
    "assistance": "Droit de l'assistance",
    "travail": "Droit du travail et de la fonction publique",
    "publiques": "Finances publiques, entreprises publiques et collectivités",
    "enseignement": "Enseignement et formation",
    "prix": "Prix administrés",
}

# Gestionnaire nommé par le CSV → valeurs de la facette `institution` (seuls les organismes du vocabulaire).
SIGLES = {"CNSS": "cnss", "CNRPS": "cnrps", "CNAM": "cnam", "Caisse générale de compensation": "cgc"}


def _cles(champ: str) -> list[str]:
    """Clés bibliographiques d'un champ du CSV (« clé|locator ; … ») ; les textes libres (« = … ») sont omis."""
    return [x.split("|")[0].strip() for x in champ.split(";") if x.strip() and not x.strip().startswith("=")]


def _ancres(champ: str) -> list[str]:
    """Clés de rattachement des `chapitres` : l'ancre, ou le chemin de la page quand le lien n'a pas d'ancre."""
    out = []
    for ch in champ.split(";"):
        if "|" not in ch:
            continue
        lien = ch.split("|", 1)[1].strip()
        out.append(lien.split("#", 1)[1] if "#" in lien else lien.removesuffix(".html"))
    return out


def construire(lignes: list[dict]) -> tuple[dict, dict[str, list[str]]]:
    """(valeurs de la facette instrument, {clé de section: [instruments]})."""
    valeurs, rattachements = {}, {}
    for r in lignes:
        iid = IDS[r["instrument"]]
        v: dict = {"libelle": {"fr": r["instrument"]}, "famille": FAMILLES[r["famille"]], "categorie": r["categorie"]}
        inst = sorted({code for sigle, code in SIGLES.items() if sigle in r["institution"]})
        if inst:
            v["institution"] = inst
        textes = {k: _cles(r[k]) for k in ("fondateur", "modificatifs", "application") if _cles(r[k])}
        if textes:
            v["textes"] = textes
        if r["institution"].strip():
            v["gestion"] = r["institution"].strip()
        valeurs[iid] = v
        for cle in _ancres(r["chapitres"]):
            rattachements.setdefault(cle, []).append(iid)
    return valeurs, rattachements


ENTETE = ("# GUI-16 (core, ppg_core.facets). Facette institution : tenue à la main ici. Facette instrument :\n"
          "# engendrée depuis site/fr/correspondance-instruments.csv par scripts/facettes_instruments.py.\n")


def _dump(data: dict) -> str:
    return ENTETE + yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=120)


def appliquer(facettes: dict, sections: dict, valeurs: dict, rattachements: dict) -> tuple[dict, dict]:
    facettes = dict(facettes)
    f = dict(facettes.get("facettes") or {})
    ancienne = f.get("instrument") or {}
    f["instrument"] = {"titre": ancienne.get("titre") or {"fr": "Instruments, institutions et textes"},
                       **({"seuil": ancienne["seuil"]} if "seuil" in ancienne else {}), "valeurs": valeurs}
    facettes["facettes"] = f
    secs = {}
    for cle, par in (sections.get("sections") or {}).items():
        reste = {k: v for k, v in (par or {}).items() if k != "instrument"}
        if reste:
            secs[cle] = reste
    for cle, ids in rattachements.items():
        secs.setdefault(cle, {})["instrument"] = ids
    return facettes, {**sections, "sections": secs}


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--check", action="store_true")
    a = p.parse_args(argv)
    with open(CSV, newline="", encoding="utf-8") as fh:
        valeurs, rattachements = construire(list(csv.DictReader(fh)))
    fac = yaml.safe_load(FACETTES.read_text(encoding="utf-8"))
    sec = yaml.safe_load(SECTIONS.read_text(encoding="utf-8"))
    fac2, sec2 = appliquer(fac, sec, valeurs, rattachements)
    if a.check:
        ok = fac2 == fac and sec2 == sec
        print("registres à jour" if ok else "registres en retard sur le CSV : relancer scripts/facettes_instruments.py")
        return 0 if ok else 1
    FACETTES.write_text(_dump(fac2), encoding="utf-8")
    SECTIONS.write_text(_dump(sec2), encoding="utf-8")
    print(f"{len(valeurs)} instruments, {len(rattachements)} sections rattachées")
    return 0


if __name__ == "__main__":
    sys.exit(main())
