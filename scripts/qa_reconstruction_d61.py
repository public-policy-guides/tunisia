#!/usr/bin/env python3
"""Sonde QA — D.61 cotisations sociales : le cas « sale » (plusieurs caisses, plusieurs sources).

    uv run python scripts/qa_reconstruction_d61.py

Reconstruit D.61 année par année (2020-2023) comme somme des « recettes techniques » des trois
caisses (CNSS, CNRPS, CNAM) du rapport du ministère sur les entreprises publiques
(`minfin-ep-caisses`), et la compare à l'attendu INS (somme des secteurs de premier rang, côté
dominant). Honnêteté : « recettes techniques » ≠ cotisations seules (CNRPS : la péréquation en
fait partie) ; le reconstruit est donc un MAJORANT de la cotisation stricte, et la part
non-cotisation est chiffrée là où une série la donne (CNRPS 2019-2020).

Sortie : site/fr/_dev/qa-d61.csv et site/fr/dev-qa-d61.qmd (page dev, hors menu).
"""
from __future__ import annotations

import csv
from pathlib import Path

from qa_reconstruction_couverture import attendu_par_operation, fr
from ppg_core.pages_controle import avertissement

AVERTISSEMENT = avertissement(objet="si les comptes reconstruits retrouvent l'attendu de l'INS")

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
FR = RACINE / "site" / "fr"
CAISSES = ("CNSS", "CNRPS", "CNAM")
ANNEES = (2020, 2021, 2022, 2023)


def main() -> int:
    ep = list(csv.DictReader((CACHE / "minfin-ep-caisses.csv").open(encoding="utf-8")))
    rt = {(l["caisse"], int(l["annee"])): (float(l["valeur_md"]), l["statut"])
          for l in ep if l["indicateur"] == "recettes techniques"}
    # Part non-cotisation du CNRPS (série du rapport d'activité, 2019-2020)
    cn = {(l["indicateur"], int(l["annee"])): float(l["valeur"])
          for l in csv.DictReader((CACHE / "cnrps-regime-general-finances.csv").open(encoding="utf-8"))
          if l["annee"].isdigit() and l["valeur"]}
    tot_ra = {a: v for (i, a), v in cn.items() if i.startswith("recettes : total du régime général")}
    cot_ra = {a: v for (i, a), v in cn.items() if i.startswith("recettes : cotisations seules") and v < 1e5}

    rows = []
    for an in ANNEES:
        att = attendu_par_operation(an).get("cotisations_sociales")
        if not att:
            continue
        side = "emplois" if abs(att["emplois"]) >= abs(att["ressources"]) else "ressources"
        attendu = att[side]
        parts = {c: rt[(c, an)] for c in CAISSES if (c, an) in rt}
        recon = sum(v for v, _ in parts.values())
        statuts = "/".join(sorted({s for _, s in parts.values()}))
        rows.append({"annee": an, "attendu": attendu, **{c: parts.get(c, (None,))[0] for c in CAISSES},
                     "recon": recon, "recon_strict": None, "ecart": attendu - recon, "couv": 100 * recon / attendu,
                     "statuts": statuts})

    # Variante « cotisations seules » : CNRPS ramenée aux cotisations seules. 2019-2020 : série du
    # rapport d'activité ; 2021-2023 : HYPOTHÈSE, part de 2020 (cotisations seules / recettes
    # techniques du ministère) supposée constante.
    part = cot_ra[2020] / rt[("CNRPS", 2020)][0] if 2020 in cot_ra and ("CNRPS", 2020) in rt else None
    for r in rows:
        an = r["annee"]
        if an in cot_ra:
            cnrps_s, nature = cot_ra[an], "mesuré"
        elif part is not None:
            cnrps_s, nature = part * r["CNRPS"], "hypothèse (part 2020)"
        else:
            continue
        r["recon_strict"] = r["recon"] - r["CNRPS"] + cnrps_s
        r["couv_strict"] = 100 * r["recon_strict"] / r["attendu"]
        r["nature_strict"] = nature

    with (FR / "_dev" / "qa-d61.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["annee", "attendu_INS_D61_MDT", "CNSS_rt", "CNRPS_rt", "CNAM_rt",
                    "reconstruit_MDT", "ecart_MDT", "couverture_pct", "reconstruit_cotisations_seules_MDT", "couverture_cotisations_seules_pct", "nature_cnrps_seules", "statuts_minfin"])
        for r in rows:
            w.writerow([r["annee"], r["attendu"], r["CNSS"], r["CNRPS"], r["CNAM"],
                        round(r["recon"], 1), round(r["ecart"], 1), round(r["couv"], 1),
                        round(r["recon_strict"], 1) if r["recon_strict"] else "", round(r["couv_strict"], 1) if r["recon_strict"] else "",
                        r.get("nature_strict", ""), r["statuts"]])

    L = ["---", 'title: "QA — D.61 cotisations sociales (cas sale)"',
         'subtitle: "Page de développement : attendu INS, trois caisses, écart et nature"',
         "format:", "  html:", "    include-in-header: _socle_accueil.html", "---", "", AVERTISSEMENT, "",
         "Page **hors menu**, sonde du chantier 1. Reconstruit = somme des *recettes techniques* de la "
         "CNSS, de la CNRPS et de la CNAM (rapport du ministère sur les entreprises publiques). "
         "C'est un **majorant** de la cotisation stricte : la CNRPS y inclut la péréquation.", "",
         "| Année | Attendu INS | CNSS | CNRPS | CNAM | Reconstruit | Écart | Couverture | Statut (minfin) |",
         "|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    for r in rows:
        L.append(f"| {r['annee']} | {fr(r['attendu'])} | {fr(r['CNSS'])} | {fr(r['CNRPS'])} | "
                 f"{fr(r['CNAM'])} | {fr(r['recon'])} | {fr(r['ecart'])} | {r['couv']:.1f} % | {r['statuts']} |")
    L += ["", "Montants en millions de dinars courants.", "",
          "### Variante : CNRPS ramenée aux cotisations seules", "",
          "| Année | Reconstruit (cotisations seules) | Couverture | Nature de la valeur CNRPS |", "|---|---:|---:|---|"]
    for r in rows:
        if r["recon_strict"]:
            L.append(f"| {r['annee']} | {fr(r['recon_strict'])} | {r['couv_strict']:.1f} % | {r['nature_strict']} |")
    dec = {r["annee"]: r for r in csv.DictReader((FR / "_dev" / "qa-attendu-decompose.csv").open(encoding="utf-8"))}
    L += ["", "### Attendu décomposé : cotisations effectives et imputées (INS)", "",
          "L'INS publie la ventilation (tableau « Opérations agrégées (suite) », clé `ins-cnat-2015`, "
          "`docs/notes/qa-collecte-autres-regimes-2026-11-29.md`). Les cotisations imputées ne passent "
          "par aucune caisse : le terme de comparaison des caisses est la ligne des cotisations effectives.", "",
          "| Année | Attendu | dont effectives | dont imputées | Recettes techniques / effectives | Cotisations seules / effectives |",
          "|---|---:|---:|---:|---:|---:|"]
    for r in rows:
        d = dec.get(str(r["annee"]))
        if d and r["recon_strict"]:
            eff = float(d["D61_effectives"])
            L.append(f"| {r['annee']} | {fr(float(d['D61_total']))} | {fr(eff)} | {fr(float(d['D61_imputees']))} | "
                     f"{100*r['recon']/eff:.1f} % | {100*r['recon_strict']/eff:.1f} % |")
    L += ["", "Les deux colonnes de couverture encadrent les cotisations effectives : les recettes techniques "
          "sont un majorant, les cotisations seules (2021-2023 sous hypothèse) un minorant probable.", "",
          "## Nature de l'écart", ""]
    if tot_ra and cot_ra:
        a = max(set(tot_ra) & set(cot_ra))
        L.append(f"- **Cotisation stricte vs recettes totales (CNRPS, {a})** : cotisations seules "
                 f"{fr(cot_ra[a])} MD sur {fr(tot_ra[a])} MD de recettes du régime général, soit "
                 f"{100*cot_ra[a]/tot_ra[a]:.0f} % ; le reste est la péréquation et d'autres produits. "
                 "Le reconstruit ci-dessus ne retranche pas cette part : il surestime donc la cotisation stricte.")
    L += ["- **Ce que l'attendu inclut en plus** (à documenter, non quantifié ici) : cotisations des "
          "régimes hors CNSS, CNRPS et CNAM, et cotisations imputées. D'où un écart de signe opposé.",
          "- **Millésime** : le registre fige CNSS et CNAM sur 2020 et le CNRPS sur 2019-2020 ; "
          "cette page lit chaque caisse à l'année de l'attendu.",
          "- **Imputées** : l'écart à l'attendu contient les cotisations sociales imputées (1 001 MD en 2020, "
          "soit 7,5 %), publiées par l'INS ; avec elles écartées, les caisses couvrent les cotisations "
          "effectives à 92-96 % (cotisations seules) et 101-106 % (recettes techniques).",
          "- **Verdict** : en recettes techniques la couverture est de 92 à 96 % (majorant) ; ramenée "
          "aux cotisations seules du CNRPS elle tombe à 83-87 % (2020 mesuré, 2021-2023 sous hypothèse "
          "de part constante). Le reste, de l'ordre de 13 à 17 % de l'attendu, tient à un périmètre : "
          "régimes hors CNSS, CNRPS et CNAM, cotisations imputées. D.61 ne boucle PAS à tolérance "
          "faible ; ces deux blocs sont à chiffrer (annuaires des régimes, compte des administrations).", ""]
    (FR / "dev-qa-d61.qmd").write_text("\n".join(L), encoding="utf-8")
    for r in rows:
        print(f"{r['annee']}  attendu {fr(r['attendu']):>10}  recon {fr(r['recon']):>10}  couv {r['couv']:5.1f} %  [{r['statuts']}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
