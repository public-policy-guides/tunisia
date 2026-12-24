#!/usr/bin/env python3
"""Sonde QA — reconstruction de TOUTES les années où l'attendu INS existe.

    uv run python scripts/qa_reconstruction_annees.py

Pour chaque opération du registre `postes-comptables.csv` et chaque année de l'attendu INS
(base 2015, dernière édition publiée pour l'année), reconstruit = somme des lignes du registre
lues SUR LEUR SÉRIE à cette année. Une opération n'est comparée que si TOUTES ses lignes
résolubles sont présentes cette année-là (« complet ») ; sinon la ligne est « partielle » et
la couverture n'est pas interprétable. But : repérer, opération par opération, les années et
les sources qui tiennent (couverture stable proche de 100 %) et celles qui manquent.

Sortie : site/fr/_dev/qa-annees.csv et site/fr/dev-qa-annees.qmd (page dev, hors menu).
"""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

from qa_reconstruction_couverture import ALIAS_OPERATION, SOUS_LIGNES_OPERATION, RANG1, charger_poste, fr
from ppg_core.pages_controle import avertissement

AVERTISSEMENT = avertissement(objet="si les comptes reconstruits retrouvent l'attendu de l'INS")

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
FR = RACINE / "site" / "fr"


FICHIERS_BASE = {"2015": ("cnat-secteurs.csv", "valeur"),
                 "1997": ("cnat-secteurs-base1997.csv", "valeur_md"),
                 "1983": ("cnat-secteurs-base1983.csv", "valeur_md")}


def attendu_toutes_annees(base: str = "2015"):
    """{(operation, annee): (attendu, statut)} — dernière édition par année, côté dominant."""
    fichier, colv = FICHIERS_BASE[base]
    rows = [l for l in csv.DictReader((CACHE / fichier).open(encoding="utf-8"))
            if str(l["base"]) == base and l["sous_ligne"] in SOUS_LIGNES_OPERATION and l["secteur"] in RANG1 and l["code_scn2008"]]
    ed = {}
    for l in rows:
        a = int(l["annee"])
        ed[a] = max(ed.get(a, ""), l["edition"])
    acc = defaultdict(lambda: {"emplois": 0.0, "ressources": 0.0})
    stat = {}
    for l in rows:
        a = int(l["annee"])
        if l["edition"] != ed[a]:
            continue
        acc[(ALIAS_OPERATION.get(l["operation"], l["operation"]), a)][l["cote"]] += float(l[colv])
        stat[a] = l["statut_annee"]
    out = {}
    for (o, a), d in acc.items():
        side = "emplois" if abs(d["emplois"]) >= abs(d["ressources"]) else "ressources"
        out[(o, a)] = (d[side], stat[a])
    return out, sorted(ed)


def classe(pivot, annees, o, statuts=None):
    """Classement sur les années DÉFINITIVES seulement (décision de l'auteur, 29/11 : les années
    provisoires et semi-définitives sont affichées, jamais comptées dans le verdict). Sans `statuts`,
    toutes les années sont prises."""
    cs = [pivot[(o, a)] for a in annees if (o, a) in pivot and (statuts is None or statuts.get(a) == "definitif")]
    if not cs:
        return None
    moy, ecart = sum(cs) / len(cs), max(cs) - min(cs)
    if max(cs) > 300 or moy < 5:
        return ("anomalie d'unité ou de périmètre", moy, ecart, len(cs))
    if ecart <= 6 and abs(moy - 100) <= 6:
        return ("bouclée : source à garder", moy, ecart, len(cs))
    if ecart <= 12:
        return ("stable mais éloignée : écart de périmètre à classer", moy, ecart, len(cs))
    return ("instable : problème de série ou de base", moy, ecart, len(cs))


def analyser(base, ops, series_par_op):
    att, annees = attendu_toutes_annees(base)
    res, pivot, statuts = [], {}, {}
    for o, series in series_par_op.items():
        for a in annees:
            if (o, a) not in att or not series:
                continue
            attendu, statut = att[(o, a)]
            presentes = [(an, s[a]) for an, s in series if a in s]
            recon = sum(v for _, v in presentes)
            complet = len(presentes) == len(series)
            cov = 100 * recon / attendu if attendu else None
            res.append([base, o, a, round(attendu, 1), round(recon, 1), len(presentes), len(series),
                        "complet" if complet else "partiel",
                        round(cov, 1) if cov is not None else "", statut])
            if complet and cov is not None:
                pivot[(o, a)] = cov
                statuts[a] = statut
    return res, pivot, annees, statuts


def main() -> int:
    postes = list(csv.DictReader((FR / "postes-comptables.csv").open(encoding="utf-8")))
    ops = defaultdict(list)
    for p in postes:
        ops[p["operation"]].append(p)
    series_par_op, resolubles = {}, {}
    for o, ps in ops.items():
        series = []
        for p in ps:
            if not (p.get("montant_reference") and p.get("serie") and p.get("colonne")):
                continue
            s = charger_poste(p)
            if s:
                series.append((p["ancre"], s))
        series_par_op[o] = series
        resolubles[o] = (len(series), sum(1 for p in ps if p.get("montant_reference")))

    tout = []
    L = ["---", 'title: "QA — reconstruction année par année"',
         'subtitle: "Page de développement : couverture par opération et par année, lignes complètes seulement"',
         "format:", "  html:", "    include-in-header: _socle_accueil.html", "---", "", AVERTISSEMENT, "",
         "Page **hors menu**, sonde du chantier 1. Pour chaque base de l'INS (2015, 1997, 1983), chaque "
         "opération et chaque année de l'attendu (dernière édition), le reconstruit est la somme des lignes "
         "du registre lues sur leur série. Une cellule n'est remplie que si **toutes** les lignes résolubles "
         "de l'opération existent cette année-là ; un tiret signale une année non reconstruite. Montants en "
         "dinars courants ; les bases ne sont **pas** raccordées entre elles. Une couverture stable proche de "
         "100 % désigne une bonne source ; stable mais éloignée, un écart de périmètre ; qui bouge, un "
         "problème de série. Une étoile (*) marque une année non définitive de l'INS (semi-définitive ou provisoire) : "
         "elle est affichée mais **exclue du classement** (révisions mesurées sur les administrations publiques, base 2015 : "
         "jusqu'à 13 % pour D.62 et 8 % pour D.61 d'une édition à l'autre ; au plus 2,7 % pour la TVA, D.5, D.1 et la FBCF). Choix commentés : `docs/notes/qa-choix-pour-le-comptable-national.md`.", ""]
    for base in ("2015", "1997", "1983"):
        res, pivot, annees, statuts = analyser(base, ops, series_par_op)
        tout += res
        L += [f"## Base {base}, années {annees[0]}-{annees[-1]}", ""]
        L.append("| Opération | Lignes résolubles | " + " | ".join(str(a) for a in annees) + " |")
        L.append("|---|---:|" + "---:|" * len(annees))
        for o in sorted(ops):
            cells = [(f"{pivot[(o, a)]:.0f} %" + ("" if statuts.get(a) == "definitif" else " *")) if (o, a) in pivot else "—" for a in annees]
            if any(c != "—" for c in cells):
                n, tot = resolubles[o]
                L.append(f"| {o} | {n}/{tot} | " + " | ".join(cells) + " |")
        L += ["", f"### Lecture automatique, base {base}", "",
              "| Opération | Années complètes | Couverture moyenne | Amplitude | Lecture |", "|---|---:|---:|---:|---|"]
        for o in sorted(ops):
            c = classe(pivot, annees, o, statuts)
            if c:
                L.append(f"| {o} | {c[3]} | {c[1]:.0f} % | {c[2]:.0f} pts | {c[0]} |")
        L.append("")
        print(f"== base {base} : {len(pivot)} cellules complètes, {annees[0]}-{annees[-1]}")
        for o in sorted(ops):
            c = classe(pivot, annees, o, statuts)
            if c:
                cs = " ".join(f"{pivot[(o, a)]:.0f}" if (o, a) in pivot else "-" for a in annees)
                print(f"  {o:32s} {c[0][:22]:22s} moy {c[1]:4.0f}  amp {c[2]:3.0f} | {cs}")

    sans = [o for o in ops if not any(r[1] == o and r[7] == "complet" for r in tout)]
    L += ["## Opérations sans aucune année reconstruite, toutes bases", ""]
    for o in sorted(sans):
        n, tot = resolubles[o]
        L.append(f"- **{o}** : {n} ligne(s) résoluble(s) sur {tot} chiffrée(s)")
    L.append("")
    (FR / "dev-qa-annees.qmd").write_text("\n".join(L), encoding="utf-8")
    with (FR / "_dev" / "qa-annees.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["base", "operation", "annee", "attendu_MDT", "reconstruit_MDT", "lignes_presentes",
                    "lignes_resolubles", "etat", "couverture_pct", "statut_annee_INS"])
        w.writerows(tout)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
