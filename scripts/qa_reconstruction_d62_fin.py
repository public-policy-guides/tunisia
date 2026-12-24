#!/usr/bin/env python3
"""Sonde QA — D.62 à grain fin, 2018-2020 : branches de la CNSS, dépenses de la CNRPS, indemnités de la CNAM.

    uv run python scripts/qa_reconstruction_d62_fin.py

Remplace le proxy « charges d'exploitation hors personnel » (D.62, essai E10, qui surestime la
CNSS de 315 à 350 MD) par des séries de prestations : pensions, assurances sociales en espèces et
prestations familiales de la CNSS (planche des dépenses, 2018-2020), dépenses du régime général
de la CNRPS (rapport d'activité 2019-2020, états financiers 2018, cache `cnrps-regime-general-finances`)
et indemnités de maladie et de couches de la CNAM. Comparé à la ligne « prestations de sécurité
sociale en espèces » de l'INS (`qa-attendu-decompose.csv`), pas au total de D.62.
Les valeurs collectées sont dans `site/fr/_dev/qa-sources-collectees.csv` (source par ligne).
Deux variantes pour la CNSS : stricte (pensions, assurances sociales, prestations familiales) et
large (avec actions sociales et protection sociale des travailleurs, dont le classement en D.62 est
à trancher).

Sortie : site/fr/_dev/qa-d62-fin.csv et site/fr/dev-qa-d62-fin.qmd.
"""
from __future__ import annotations

import csv
from pathlib import Path

from qa_reconstruction_couverture import fr
from ppg_core.pages_controle import avertissement

AVERTISSEMENT = avertissement(objet="si les comptes reconstruits retrouvent l'attendu de l'INS")

RACINE = Path(__file__).resolve().parent.parent
FR = RACINE / "site" / "fr"
CACHE = RACINE / "data" / "seriescache"
STRICT = ("cnss_pensions", "cnss_assurances_sociales_especes", "cnss_prestations_familiales")
LARGE = STRICT + ("cnss_actions_sociales", "cnss_protection_travailleurs")


def main() -> int:
    col = {}
    for l in csv.DictReader((FR / "_dev" / "qa-sources-collectees.csv").open(encoding="utf-8")):
        col[(l["serie"], int(l["annee"]))] = float(l["valeur_MD"])
    dec = {int(r["annee"]): r for r in csv.DictReader((FR / "_dev" / "qa-attendu-decompose.csv").open(encoding="utf-8"))}
    dep = {}
    for l in csv.DictReader((CACHE / "cnrps-regime-general-finances.csv").open(encoding="utf-8")):
        if l["indicateur"].startswith("dépenses : total du régime général") and l["valeur"]:
            v = float(l["valeur"])
            dep[int(l["annee"])] = v / 1e6 if l["unite"] == "dinars" else v   # dinars -> MD
    rows = []
    for an in (2018, 2019, 2020):
        cnss_s = sum(col[(s, an)] for s in STRICT)
        cnss_l = sum(col[(s, an)] for s in LARGE)
        cnrps = dep[an]
        ij = col[("cnam_indemnites_maladie_couches", an)]
        att = float(dec[an]["D62_securite_sociale"])
        rows.append({"annee": an, "attendu": att, "cnss_s": cnss_s, "cnss_l": cnss_l, "cnrps": cnrps, "ij": ij,
                     "recon_s": cnss_s + cnrps + ij, "recon_l": cnss_l + cnrps + ij})
    with (FR / "_dev" / "qa-d62-fin.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["annee", "attendu_securite_sociale_MD", "cnss_stricte", "cnss_large", "cnrps_depenses_regime_general",
                    "cnam_indemnites", "reconstruit_strict", "couverture_strict_pct", "reconstruit_large", "couverture_large_pct"])
        for r in rows:
            w.writerow([r["annee"], r["attendu"], round(r["cnss_s"], 1), round(r["cnss_l"], 1), round(r["cnrps"], 1),
                        r["ij"], round(r["recon_s"], 1), round(100 * r["recon_s"] / r["attendu"], 1),
                        round(r["recon_l"], 1), round(100 * r["recon_l"] / r["attendu"], 1)])
    L = ["---", 'title: "QA — D.62 à grain fin (2018-2020)"',
         'subtitle: "Page de développement : prestations par caisse contre la ligne « sécurité sociale » de l\'INS"',
         "format:", "  html:", "    include-in-header: _socle_accueil.html", "---", "", AVERTISSEMENT, "",
         "Page **hors menu**, sonde du chantier 1. Le proxy hors personnel (essai E10) est remplacé par des "
         "séries de prestations (voir l'en-tête de `scripts/qa_reconstruction_d62_fin.py`). Montants en millions "
         "de dinars courants ; sources ligne à ligne dans `site/fr/_dev/qa-sources-collectees.csv`.", "",
         "| Année | INS, sécurité sociale | CNSS stricte | CNSS large | CNRPS dépenses | CNAM indemnités | Reconstruit strict | Couverture | Reconstruit large | Couverture |",
         "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in rows:
        L.append(f"| {r['annee']} | {fr(r['attendu'])} | {fr(r['cnss_s'])} | {fr(r['cnss_l'])} | {fr(r['cnrps'])} | "
                 f"{fr(r['ij'])} | {fr(r['recon_s'])} | {100*r['recon_s']/r['attendu']:.1f} % | {fr(r['recon_l'])} | "
                 f"{100*r['recon_l']/r['attendu']:.1f} % |")
    # Amen social : crédits affectés 2021-2023 (pas des réalisations), face aux « autres prestations
    # sociales en espèces » de l'INS. Indicateur seul : aucune conclusion, périmètres non établis.
    amen = {}
    for l in csv.DictReader((CACHE / "mas-amen-social-2023-credits-bruts.csv").open(encoding="utf-8")):
        if l["indicateur"] == "sous-total transferts directs":
            amen[int(l["annee"])] = float(l["valeur"]) / 1000.0   # milliers de dinars -> MD
    with (FR / "_dev" / "qa-amen-social.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["annee", "credits_transferts_directs_MD", "ins_autres_prestations_en_especes_MD", "rapport_pct"])
        for an in sorted(amen):
            autres = float(dec[an]["D62_autres"])
            w.writerow([an, round(amen[an], 1), autres, round(100 * amen[an] / autres, 1)])
    L += ["", "### Amen social (indicateur, crédits et non réalisations)", "",
          "Crédits affectés du programme Amen social, sous-total des transferts directs (MAS, suivi et "
          "évaluation 2023, tableau 1, `mas-amen-social-2023-credits-bruts`), face à la ligne « autres "
          "prestations sociales en espèces » de l'INS. Les crédits ne sont pas des réalisations et "
          "le périmètre de la ligne de l'INS n'est pas établi : aucune conclusion.", "",
          "| Année | Crédits Amen social, transferts directs | INS, autres prestations en espèces | Rapport |", "|---|---:|---:|---:|"]
    for an in sorted(amen):
        autres = float(dec[an]["D62_autres"])
        L.append(f"| {an} | {fr(amen[an])} | {fr(autres)} | {100*amen[an]/autres:.0f} % |")
    L += ["", "## Nature de l'écart", "",
          "- **Dépenses du régime général de la CNRPS** : total des dépenses du régime, pensions et allocations "
          "comprises ; la part de prestations strictement en espèces n'est pas isolée (hypothèse : l'essentiel).",
          "- **Autres régimes de sécurité sociale** (régimes spéciaux, caisses non couvertes) : non reconstruits.",
          "- **Indemnités de la CNAM** : seules les indemnités de maladie et de couches sont lues ; les prestations "
          "en espèces des accidents du travail et maladies professionnelles sont introuvables (S3).",
          "- **Verdict** : sur 2018-2020 l'écart à la ligne de l'INS est d'un petit nombre de points ; il reste à "
          "classer entre autres régimes, AT-MP et part non strictement en espèces des dépenses de la CNRPS.", ""]
    (FR / "dev-qa-d62-fin.qmd").write_text("\n".join(L), encoding="utf-8")
    for r in rows:
        print(f"{r['annee']} INS {fr(r['attendu']):>9}  strict {fr(r['recon_s']):>9} ({100*r['recon_s']/r['attendu']:.1f} %)  large {fr(r['recon_l']):>9} ({100*r['recon_l']/r['attendu']:.1f} %)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
