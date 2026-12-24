#!/usr/bin/env python3
"""Sonde QA — écart entre bases de l'INS sur les années communes (aucun raccord appliqué).

    uv run python scripts/qa_raccord_bases.py

Décision de l'auteur (29/11, QC6, réponse C) : mesurer d'abord l'écart entre bases sur les années où
deux bases publient la même année, puis décider. Pour chaque opération (attendu = somme des secteurs
de premier rang, côté dominant) et chaque année commune, rapport base récente / base ancienne :
2015 contre 1997 (années 2015-2017) et 1997 contre 1983 (années 2005-2008). Un rapport proche de
1 et stable d'une année à l'autre autorise un raccord par coefficient ; un rapport qui varie signale
un changement de contenu (nomenclature, périmètre) et interdit le raccord de cette opération.

Sortie : site/fr/_dev/qa-raccord-bases.csv et site/fr/dev-qa-raccord-bases.qmd.
"""
from __future__ import annotations

import csv
from pathlib import Path

from qa_reconstruction_annees import attendu_toutes_annees
from qa_reconstruction_couverture import fr
from ppg_core.pages_controle import avertissement

AVERTISSEMENT = avertissement(objet="si les comptes reconstruits retrouvent l'attendu de l'INS")

RACINE = Path(__file__).resolve().parent.parent
FR = RACINE / "site" / "fr"
PAIRES = (("2015", "1997"), ("1997", "1983"))


def main() -> int:
    rows = []
    for nouv, anc in PAIRES:
        an_n, _ = attendu_toutes_annees(nouv)
        an_a, _ = attendu_toutes_annees(anc)
        communes = sorted({a for (_, a) in an_n} & {a for (_, a) in an_a})
        ops = sorted({o for (o, _) in an_n} & {o for (o, _) in an_a})
        for o in ops:
            for a in communes:
                if (o, a) in an_n and (o, a) in an_a:
                    vn, vo = an_n[(o, a)][0], an_a[(o, a)][0]
                    # Décision QC4 : seules les années définitives dans LES DEUX bases comptent ; les
                    # années provisoires d'une base ancienne sont révisées, pas comparables (impôts
                    # courants 2017 : 7 650,1 imprimé en base 1997, provisoire, contre 8 650,1 en base 2015).
                    definitif = an_n[(o, a)][1] == "definitif" and an_a[(o, a)][1] == "definitif"
                    if vo:
                        rows.append([nouv, anc, o, a, round(vn, 1), round(vo, 1), round(vn / vo, 4), "definitif" if definitif else "non définitif"])
    with (FR / "_dev" / "qa-raccord-bases.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["base_recente", "base_ancienne", "operation", "annee", "attendu_recente_MD", "attendu_ancienne_MD", "rapport", "statut_commun"])
        w.writerows(rows)

    def lecture(rs):
        r = [x[6] for x in rs]
        moy, amp = sum(r) / len(r), max(r) - min(r)
        if len(r) < 3:
            return ("non testable : moins de trois années définitives communes" + (f" (rapport {moy:.3f})" if len(r) else ""), moy, amp)
        if abs(moy - 1) <= 0.02 and amp <= 0.02:
            return "raccord possible : bases quasi identiques", moy, amp
        if amp <= 0.03:
            return "coefficient stable : raccord par coefficient envisageable", moy, amp
        return "rapport instable : raccord interdit pour cette opération", moy, amp

    L = ["---", 'title: "QA — écart entre bases de l\'INS sur les années communes"',
         'subtitle: "Page de développement : aucun raccord appliqué, mesure seulement"',
         "format:", "  html:", "    include-in-header: _socle_accueil.html", "---", "", AVERTISSEMENT, "",
         "Page **hors menu**, sonde du chantier 1 (décision de l'auteur du 29/11, QC6 : mesurer d'abord). "
         "Rapport entre l'attendu de la base récente et celui de la base ancienne, opération par opération, "
         "sur les années où les deux bases publient. Montants en millions de dinars courants.", ""]
    resume = []
    for nouv, anc in PAIRES:
        tous = [x for x in rows if x[0] == nouv and x[1] == anc]
        sel = [x for x in tous if x[7] == "definitif"]
        annees_def = sorted({x[3] for x in sel})
        annees_all = sorted({x[3] for x in tous})
        L += [f"## Base {nouv} contre base {anc}", "",
              f"Années communes : {', '.join(str(a) for a in annees_all)} ; **définitives dans les deux bases : "
              f"{', '.join(str(a) for a in annees_def) or 'aucune'}**. Le rapport n'est interprété que sur ces dernières ; "
              f"avec moins de trois années, la stabilité d'un rapport n'est **pas testable**.", ""]
        if not sel:
            continue
        annees = annees_def
        L += ["| Opération | " + " | ".join(str(a) for a in annees) + " | Moyenne | Amplitude | Lecture |",
              "|---|" + "---:|" * len(annees) + "---:|---:|---|"]
        for o in sorted({x[2] for x in sel}):
            rs = [x for x in sel if x[2] == o]
            if len(rs) < 2:
                continue
            d = {x[3]: x[6] for x in rs}
            lec, moy, amp = lecture(rs)
            L.append(f"| {o} | " + " | ".join(f"{d[a]:.3f}" if a in d else "—" for a in annees)
                     + f" | {moy:.3f} | {amp:.3f} | {lec} |")
            resume.append((nouv, anc, o, lec))
        L.append("")
    (FR / "dev-qa-raccord-bases.qmd").write_text("\n".join(L), encoding="utf-8")
    from collections import Counter
    for nouv, anc in PAIRES:
        c = Counter(lec.split(" :")[0] for n, a, o, lec in resume if (n, a) == (nouv, anc))
        print(f"base {nouv} / {anc} : {dict(c)}")
    for n, a, o, lec in resume:
        if o in ("tva", "impots_courants", "remuneration_salaries", "cotisations_sociales", "prestations_especes", "fbcf", "interets", "importations_biens"):
            print(f"  {n}/{a} {o:24s} {lec}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
