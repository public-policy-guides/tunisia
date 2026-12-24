#!/usr/bin/env python3
"""Sonde QA — reconstruction PAR SECTEUR (décision de l'auteur, 29/11, QC28).

    uv run python scripts/qa_reconstruction_secteurs.py

Une ligne du registre `postes-comptables.csv` décrit une opération PROPRE À UN SECTEUR (la dette de
l'État, les rémunérations des collectivités locales…). La comparer à l'attendu de l'économie totale
sous-estime sa couverture (intérêts : 26 %). Ici, chaque groupe de lignes (opération, côté, secteur)
est comparé à l'attendu du MÊME secteur et du même côté : côté `emplois` → secteur payeur
(`secteur_verse`), côté `ressource` → secteur bénéficiaire (`secteur_recoit`). Les secteurs sont
lus au grain le plus fin du cache (`apu_centrale`, `apu_locale`, `apu_secu`, `sf_credit`…), la
« Correction SIFIM » est comptée avec les intérêts, les lignes `sous_ligne` 0 et 1 sont prises.
Base 2015, dernière édition de chaque année, verdict sur années définitives (décision QC4).

Sortie : site/fr/_dev/qa-secteurs.csv et site/fr/dev-qa-secteurs.qmd.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

from qa_reconstruction_annees import classe
from qa_reconstruction_couverture import ALIAS_OPERATION, SOUS_LIGNES_OPERATION, charger_poste, fr
from ppg_core.pages_controle import avertissement

AVERTISSEMENT = avertissement(objet="si les comptes reconstruits retrouvent l'attendu de l'INS")

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "data" / "seriescache"
FR = RACINE / "site" / "fr"


def attendu_secteurs():
    """{(operation, côté, secteur, année): valeur} et {année: statut}, base 2015, dernière édition par année."""
    rows = [l for l in csv.DictReader((CACHE / "cnat-secteurs.csv").open(encoding="utf-8"))
            if str(l["base"]) == "2015" and l["sous_ligne"] in SOUS_LIGNES_OPERATION and l["code_scn2008"]]
    ed = {}
    for l in rows:
        a = int(l["annee"])
        ed[a] = max(ed.get(a, ""), l["edition"])
    att, stat = defaultdict(float), {}
    for l in rows:
        a = int(l["annee"])
        if l["edition"] != ed[a]:
            continue
        o = ALIAS_OPERATION.get(l["operation"], l["operation"])
        att[(o, l["cote"], l["secteur"], a)] += float(l["valeur"])
        stat[a] = l["statut_annee"]
    return att, stat


def secteurs_de(ligne: dict) -> tuple[str, list[str]]:
    """Côté INS et secteurs de comparaison d'une ligne du registre."""
    if ligne["cote"].startswith("emploi"):
        return "emplois", [s for s in ligne["secteur_verse"].split(";") if s]
    return "ressources", [s for s in ligne["secteur_recoit"].split(";") if s]


def main() -> int:
    att, stat = attendu_secteurs()
    annees = sorted(stat)
    secteurs_cache = {k[2] for k in att}
    postes = list(csv.DictReader((FR / "postes-comptables.csv").open(encoding="utf-8")))
    groupes = defaultdict(list)
    for p in postes:
        if not (p["montant_reference"] and p["serie"] and p["colonne"]):
            continue
        s = charger_poste(p)
        if not s:
            continue
        cote, secs = secteurs_de(p)
        if not secs or any(x not in secteurs_cache for x in secs):
            continue
        groupes[(p["operation"], cote, ";".join(sorted(secs)))].append((p["ancre"], s))
    rows, pivot = [], {}
    for (o, cote, secs), lignes in sorted(groupes.items()):
        for a in annees:
            if not all(a in s for _, s in lignes):
                continue
            attendu = sum(att.get((o, cote, x, a), 0.0) for x in secs.split(";"))
            if not attendu:
                continue
            recon = sum(s[a] for _, s in lignes)
            cov = 100 * recon / attendu
            rows.append([o, cote, secs, a, round(attendu, 1), round(recon, 1), len(lignes), round(cov, 1), stat[a]])
            pivot[((o, cote, secs), a)] = cov
    with (FR / "_dev" / "qa-secteurs.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["operation", "cote_INS", "secteurs", "annee", "attendu_secteur_MD", "reconstruit_MD",
                    "lignes", "couverture_pct", "statut_annee_INS"])
        w.writerows(rows)

    L = ["---", 'title: "QA — reconstruction par secteur"',
         'subtitle: "Page de développement : chaque groupe de lignes comparé à l\'attendu de son secteur"',
         "format:", "  html:", "    include-in-header: _socle_accueil.html", "---", "", AVERTISSEMENT, "",
         "Page **hors menu**, sonde du chantier 1 (décision de l'auteur du 29/11, QC28). Chaque groupe de lignes du "
         "registre (opération, côté, secteur payeur ou bénéficiaire) est comparé à l'attendu de l'INS pour le **même "
         "secteur** et le même côté, base 2015, dernière édition. Le classement ne porte que sur les années "
         "définitives ; une étoile marque une année non définitive. Choix commentés : "
         "`docs/notes/qa-choix-pour-le-comptable-national.md`.", "",
         "| Opération | Côté | Secteurs | " + " | ".join(str(a) for a in annees) + " | Lecture |",
         "|---|---|---|" + "---:|" * len(annees) + "---|"]
    bilan = defaultdict(list)
    for g in sorted({k[0] for k in pivot}):
        cells = [(f"{pivot[(g, a)]:.0f} %" + ("" if stat[a] == "definitif" else " *")) if (g, a) in pivot else "—" for a in annees]
        c = classe({(g, a): v for (gg, a), v in pivot.items() if gg == g}, annees, g, stat)
        lec = c[0].split(" :")[0] if c else "aucune année définitive"
        bilan[lec].append(f"{g[0]} {g[1][:3]}. {g[2]} {c[1]:.0f} %" if c else g[0])
        L.append(f"| {g[0]} | {g[1]} | {g[2]} | " + " | ".join(cells) + f" | {lec} |")
    L.append("")
    (FR / "dev-qa-secteurs.qmd").write_text("\n".join(L), encoding="utf-8")
    for k, v in sorted(bilan.items()):
        print(f"{k} ({len(v)}) : " + " ; ".join(v))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
