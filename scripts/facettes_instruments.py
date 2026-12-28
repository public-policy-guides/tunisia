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

FAMILLES = {   # repris de scripts/correspondance.py ; libellés de groupe de la page (socle : familles)
    "fiscal": "Droit fiscal et douanier",
    "secu": "Droit de la sécurité sociale",
    "assistance": "Droit de l'assistance",
    "travail": "Droit du travail et de la fonction publique",
    "publiques": "Finances publiques, entreprises publiques et collectivités",
    "enseignement": "Enseignement et formation",
    "prix": "Prix administrés",
}

# Libellés arabes (traduction de la session, à relire par un arabophone), par identifiant.
AR = {
    "personal-income-tax": "الضريبة على دخل الأشخاص الطبيعيين",
    "corporate-income-tax": "الضريبة على الشركات",
    "vat": "الأداء على القيمة المضافة",
    "excise-duties": "معلوم الاستهلاك",
    "registration-stamp-duties": "معاليم التسجيل والطابع الجبائي",
    "customs-duties": "المعاليم الديوانية",
    "wealth-tax": "الضريبة على الثروة",
    "investment-incentives": "أنظمة حوافز الاستثمار",
    "local-taxes": "الجباية المحلية (مجلة الجباية المحلية)",
    "social-security-organisation": "تنظيم أنظمة الضمان الاجتماعي",
    "private-sector-pensions": "جرايات القطاع الخاص غير الفلاحي",
    "agricultural-employee-pensions": "جرايات الأجراء الفلاحيين",
    "self-employed-pensions": "جرايات العملة غير الأجراء",
    "civil-military-pensions": "الجرايات المدنية والعسكرية",
    "private-sector-family-benefits": "المنح العائلية في القطاع الخاص",
    "health-insurance": "التأمين على المرض",
    "work-injury": "حوادث الشغل والأمراض المهنية",
    "free-medical-assistance": "المساعدة الطبية المجانية",
    "amen-social": "برنامج الأمان الاجتماعي",
    "pnafn": "البرنامج الوطني لإعانة العائلات المعوزة",
    "labour-code": "مجلة الشغل",
    "minimum-wage": "الأجر الأدنى المهني المضمون والأجر الأدنى الفلاحي المضمون",
    "civil-service-statute": "النظام الأساسي العام لأعوان الدولة والجماعات المحلية والمؤسسات العمومية ذات الصبغة الإدارية",
    "administered-prices": "الأسعار المؤطرة والدعم",
    "public-enterprises": "المنشآت العمومية: المساهمات وإشراف الدولة",
    "local-authorities-code": "الجماعات المحلية: مجلة الجماعات المحلية",
    "education": "التعليم",
    "school-education": "التعليم المدرسي",
    "higher-education": "التعليم العالي",
    "private-higher-education": "التعليم العالي الخاص",
    "vocational-training": "التكوين المهني الأساسي",
    "school-grants": "المنح المدرسية",
    "school-canteens": "المطاعم والمبيتات المدرسية",
    "school-fees": "معاليم التسجيل المدرسي والإعفاء منها",
    "university-grants-loans": "المنحة الوطنية والقرض الجامعي",
    "social-security-student-loans": "القرض الجامعي لصناديق الضمان الاجتماعي",
    "student-welfare": "الخدمات الجامعية (الإطعام والسكن الجامعي)",
}

FAMILLES_AR = {
    "fiscal": "القانون الجبائي والديواني",
    "secu": "قانون الضمان الاجتماعي",
    "assistance": "قانون الإعانة الاجتماعية",
    "travail": "قانون الشغل والوظيفة العمومية",
    "publiques": "المالية العمومية والمنشآت العمومية والجماعات المحلية",
    "enseignement": "التعليم والتكوين",
    "prix": "الأسعار المؤطرة",
}

# Présentation de la page (socle : intro, familles, attributs).
INTRO = {
    "fr": "Chaque instrument renvoie aux sections du guide qui le décrivent, avec l'organisme qui le gère. La "
          "[table de correspondance](correspondance-instruments.html), version de travail "
          "pour un lecteur juriste, donne ses textes fondateurs, modificatifs et d'application, et leur statut.",
    "ar": "تُحيل كل أداة إلى أقسام الدليل التي تصفها، مع الهيكل الذي يتولى التصرف فيها (بالفرنسية). "
          "ويقدّم [جدول التطابق](../fr/correspondance-instruments.html) (النسخة الفرنسية)، وهو نسخة عمل موجّهة "
          "إلى القارئ القانوني، نصوصها المؤسِّسة والمنقِّحة ونصوص التطبيق ووضعيتها.",
}
ATTRIBUTS = {
    "gestion": {"titre": {"fr": "Gestion", "ar": "التصرّف"}},
    # Textes rendus en citations : la page de facette lit les bibliographies des volumes (core#401).
    "fondateur": {"titre": {"fr": "Textes fondateurs", "ar": "النصوص المؤسِّسة"}, "forme": "citation"},
    "modificatifs": {"titre": {"fr": "Textes modificatifs", "ar": "النصوص المنقِّحة"}, "forme": "citation"},
    "application": {"titre": {"fr": "Textes d'application", "ar": "نصوص التطبيق"}, "forme": "citation"},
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
        v: dict = {"libelle": {"fr": r["instrument"], "ar": AR[iid]}, "famille": r["famille"],
                   "categorie": r["categorie"]}
        inst = sorted({code for sigle, code in SIGLES.items() if sigle in r["institution"]})
        if inst:
            v["institution"] = inst
        if r["institution"].strip():
            v["gestion"] = r["institution"].strip().strip("*")
        for role in ("fondateur", "modificatifs", "application"):
            if _cles(r[role]):
                v[role] = _cles(r[role])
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
    f["instrument"] = {"titre": ancienne.get("titre") or {"fr": "Index par instrument"},
                       **({"seuil": ancienne["seuil"]} if "seuil" in ancienne else {}), "intro": INTRO,
                       "familles": {k: {"libelle": {"fr": FAMILLES[k], "ar": FAMILLES_AR[k]}} for k in FAMILLES},
                       "attributs": ATTRIBUTS, "valeurs": valeurs}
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
