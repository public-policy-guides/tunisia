#!/usr/bin/env python3
"""Sonde QA — D.62 prestations sociales en espèces (cas sale), par PROXY.

    uv run python scripts/qa_reconstruction_d62.py

Le rapport du ministère (`minfin-ep-caisses`) ne publie pas les prestations seules : on prend
« total des charges d'exploitation − charges de personnel » des trois caisses (CNSS, CNRPS,
CNAM), qui comprend les prestations ET d'autres charges techniques (soins en nature à la
CNAM, dotations). C'est un MAJORANT, comparé à l'attendu INS D.62 (côté dominant, secteurs de
premier rang). Honnêteté : un dépassement de 100 % n'est pas une erreur, c'est le périmètre.

Sortie : site/fr/_dev/qa-d62.csv, site/fr/dev-qa-d62.qmd (page dev, hors menu).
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
    ep = {(l["caisse"], int(l["annee"]), l["indicateur"]): (float(l["valeur_md"]), l["statut"])
          for l in csv.DictReader((CACHE / "minfin-ep-caisses.csv").open(encoding="utf-8"))}
    rows = []
    for an in ANNEES:
        att = attendu_par_operation(an).get("prestations_especes")
        if not att:
            continue
        side = "emplois" if abs(att["emplois"]) >= abs(att["ressources"]) else "ressources"
        attendu = att[side]
        parts, st = {}, set()
        for c in CAISSES:
            ch = ep.get((c, an, "total des charges d'exploitation"))
            pe = ep.get((c, an, "charges de personnel"))
            if ch and pe:
                parts[c] = ch[0] - pe[0]
                st.add(ch[1])
        recon = sum(parts.values())
        hors_cnam = recon - parts.get("CNAM", 0.0)
        rows.append({"annee": an, "attendu": attendu, **{c: parts.get(c) for c in CAISSES},
                     "recon": recon, "couv": 100 * recon / attendu,
                     "hors_cnam": hors_cnam, "couv_hc": 100 * hors_cnam / attendu, "statuts": "/".join(sorted(st))})
    with (FR / "_dev" / "qa-d62.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["annee", "attendu_INS_D62_MDT", "CNSS_proxy", "CNRPS_proxy", "CNAM_proxy",
                    "reconstruit_proxy_MDT", "couverture_pct", "hors_CNAM_MDT", "couverture_hors_CNAM_pct", "statuts_minfin"])
        for r in rows:
            w.writerow([r["annee"], r["attendu"], r["CNSS"], r["CNRPS"], r["CNAM"],
                        round(r["recon"], 1), round(r["couv"], 1), round(r["hors_cnam"], 1), round(r["couv_hc"], 1), r["statuts"]])
    L = ["---", 'title: "QA — D.62 prestations en espèces (proxy)"',
         'subtitle: "Page de développement : attendu INS contre charges d\'exploitation hors personnel"',
         "format:", "  html:", "    include-in-header: _socle_accueil.html", "---", "", AVERTISSEMENT, "",
         "Page **hors menu**, sonde du chantier 1. Les prestations seules ne sont pas publiées par le "
         "rapport du ministère ; le proxy est le **total des charges d'exploitation moins les charges de "
         "personnel** de la CNSS, de la CNRPS et de la CNAM. C'est un **majorant** : il comprend les "
         "soins en nature de la CNAM et d'autres charges techniques.", "",
         "| Année | Attendu INS | CNSS | CNRPS | CNAM | Proxy 3 caisses | Couverture | Proxy hors CNAM | Couverture hors CNAM | Statut (minfin) |",
         "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for r in rows:
        L.append(f"| {r['annee']} | {fr(r['attendu'])} | {fr(r['CNSS'])} | {fr(r['CNRPS'])} | "
                 f"{fr(r['CNAM'])} | {fr(r['recon'])} | {r['couv']:.1f} % | {fr(r['hors_cnam'])} | {r['couv_hc']:.1f} % | {r['statuts']} |")
    dec = {r["annee"]: r for r in csv.DictReader((FR / "_dev" / "qa-attendu-decompose.csv").open(encoding="utf-8"))}
    L += ["", "### Attendu décomposé (INS)", "",
          "L'attendu D.62 se ventile en prestations de sécurité sociale en espèces, assurance sociale "
          "(assureurs), assurance directe d'employeur et autres (tableau « Opérations agrégées (suite) », "
          "clé `ins-cnat-2015`). Les caisses se comparent à la première ligne.", "",
          "| Année | Attendu | Sécurité sociale | Assurance sociale | Directe d'employeur | Autres | Proxy hors CNAM / sécurité sociale |",
          "|---|---:|---:|---:|---:|---:|---:|"]
    for r in rows:
        d = dec.get(str(r["annee"]))
        if d:
            L.append(f"| {r['annee']} | {fr(float(d['D62_total']))} | {fr(float(d['D62_securite_sociale']))} | "
                     f"{fr(float(d['D62_assurance_sociale']))} | {fr(float(d['D62_assurance_directe_employeur']))} | "
                     f"{fr(float(d['D62_autres']))} | {100*r['hors_cnam']/float(d['D62_securite_sociale']):.1f} % |")
    L += ["", "Montants en millions de dinars courants.", "", "## Nature de l'écart", "",
          "- **La CNAM n'est pas dans D.62** : ses remboursements de soins sont des prestations sociales "
          "en nature (D.632 en comptabilité nationale) ; seules ses indemnités journalières relèvent de "
          "D.62. La colonne « hors CNAM » est donc le périmètre le plus proche, par défaut.",
          "- **Hors CNAM, le proxy tombe sous l'attendu** (de l'ordre de 86 à 92 %) : manquent les "
          "prestations en espèces des autres régimes, les indemnités journalières de la CNAM et "
          "l'assistance sociale en espèces de l'État (programmes sociaux, transferts non contributifs).",
          "- **Verdict** : D.62 ne boucle pas ; l'écart est un périmètre et se classe en trois blocs "
          "nommés (autres régimes, IJ de la CNAM, assistance). Il faut les prestations seules des "
          "caisses (rapports d'activité) et les lignes d'assistance du budget pour les chiffrer.", ""]
    (FR / "dev-qa-d62.qmd").write_text("\n".join(L), encoding="utf-8")
    for r in rows:
        print(f"{r['annee']} attendu {fr(r['attendu']):>10} proxy {fr(r['recon']):>10} couv {r['couv']:5.1f} % [{r['statuts']}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
