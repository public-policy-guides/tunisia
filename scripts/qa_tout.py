#!/usr/bin/env python3
"""Point d'entrée unique de la reconstruction QA : un appel, un bilan de huit lignes.

    uv run python scripts/qa_tout.py            # relance les sondes puis affiche le bilan
    uv run python scripts/qa_tout.py --bilan    # n'affiche que le bilan (lit les CSV déjà écrits)
    uv run python scripts/qa_tout.py --verifier # contrôle les invariants ; sort 1 s'il y en a un de violé

Économie de tokens : ni l'agent ni l'humain ne relit les pages `dev-qa-*.qmd`. Ce script relance
les sondes dans l'ordre, lit leurs CSV (`site/fr/_dev/qa-*.csv`), recoupe la TVA avec le
pipeline existant (`compte-apu-residus-series.csv`, S13) et écrit `site/fr/_dev/qa-bilan.md`.
Il ne modifie aucun registre et n'écrit aucun essai : la ligne du registre des essais
(`qa-essais.csv`) reste une décision de l'agent qui change une méthode.
"""
from __future__ import annotations

import csv
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DEV = RACINE / "site" / "fr" / "_dev"
# Les essais antérieurs au portage (2026-12) citent des commits du précis, dépôt voisin.
PRECIS = RACINE.parent.parent / "precis-socio-fiscal-tunisie"
SONDES = ["qa_reconstruction_tva.py", "qa_reconstruction_couverture.py",
          "qa_nomenclatures.py", "qa_reconstruction_d61.py", "qa_reconstruction_d62.py", "qa_reconstruction_d62_fin.py", "qa_reconstruction_annees.py", "qa_reconstruction_secteurs.py",
          "qa_raccord_bases.py"]  # après annees (il en importe le calcul)


def lancer() -> None:
    for s in SONDES:
        r = subprocess.run([sys.executable, str(RACINE / "scripts" / s)], cwd=RACINE / "scripts",
                           capture_output=True, text=True)
        if r.returncode != 0:
            print(f"ÉCHEC {s} :\n{r.stderr[-800:]}")
            raise SystemExit(1)


def lire(nom):
    return list(csv.DictReader((DEV / nom).open(encoding="utf-8")))


def classe(cs):
    moy, amp = sum(cs) / len(cs), max(cs) - min(cs)
    if max(cs) > 300 or moy < 5:
        return "anomalie"
    if amp <= 6 and abs(moy - 100) <= 6:
        return "bouclée"
    return "stable" if amp <= 12 else "instable"


def bilan() -> list[str]:
    an = [r for r in lire("qa-annees.csv") if r["base"] == "2015" and r["etat"] == "complet" and r["couverture_pct"]
          and r["statut_annee_INS"] == "definitif"]
    par = defaultdict(list)
    for r in an:
        par[r["operation"]].append(float(r["couverture_pct"]))
    cl = defaultdict(list)
    for o, cs in sorted(par.items()):
        cl[classe(cs)].append(f"{o} {sum(cs)/len(cs):.0f} %")
    lignes = [f"Base 2015, {len(an)} cellules complètes sur années définitives, {len(par)} opérations reconstruites (années non définitives exclues du verdict)."]
    for k in ("bouclée", "stable", "instable", "anomalie"):
        if cl[k]:
            lignes.append(f"- {k} : " + " ; ".join(cl[k]))
    d61 = [float(r["couverture_cotisations_seules_pct"]) for r in lire("qa-d61.csv") if r["couverture_cotisations_seules_pct"]]
    d62 = [float(r["couverture_hors_CNAM_pct"]) for r in lire("qa-d62.csv")]
    lignes.append(f"- D.61 cotisations seules {min(d61):.0f}-{max(d61):.0f} % ; D.62 hors CNAM {min(d62):.0f}-{max(d62):.0f} % (2020-2023).")
    sec = defaultdict(list)
    for r in lire("qa-secteurs.csv"):
        if r["statut_annee_INS"] == "definitif":
            sec[(r["operation"], r["cote_INS"][:3], r["secteurs"])].append(float(r["couverture_pct"]))
    bouc = sorted(f"{o} {c}. {s} {sum(v)/len(v):.0f} %" for (o, c, s), v in sec.items()
                  if classe(v) == "bouclée" or (max(v) - min(v) <= 12 and abs(sum(v) / len(v) - 100) <= 8))
    lignes.append(f"- Par secteur ({len(sec)} groupes, années définitives) : proches de l'attendu du secteur : " + " ; ".join(bouc) + ".")
    fin = [float(r["couverture_strict_pct"]) for r in lire("qa-d62-fin.csv")]
    lignes.append(f"- D.62 à grain fin (CNSS par branche + CNRPS + CNAM, 2018-2020) : {min(fin):.1f}-{max(fin):.1f} % de la ligne « sécurité sociale » de l'INS.")
    lc = lire("qa-couverture-lignes.csv")
    nr = sum(1 for r in lc if r["classe"] == "non résolu")
    lignes.append(f"- Lignes du registre : {len(lc)} chiffrées, {nr} non résolues, "
                  f"{sum(1 for r in lc if r['classe']=='millésime périmé')} figées sur une année passée.")
    nom = lire("qa-nomenclatures.csv")
    ex = {(r["base"], r["operation"]) for r in nom if r["changement"] == "à examiner"}
    lignes.append(f"- Nomenclature : {len(ex)} couples (base, opération) aux libellés INS qui changent de sens ou de mots à examiner "
                  f"(`qa-nomenclatures.csv`) ; les codes SCN restent stables.")
    ecarts = recoupement_tva()
    if ecarts:
        lignes.append(f"- Recoupement TVA avec `reconstruire_comptes` (S13) : écart maximal {max(ecarts):.2f} MD sur {len(ecarts)} ans.")
    return lignes


def recoupement_tva() -> list[float]:
    """Écarts absolus (MD) entre les montants de la sonde et ceux de `reconstruire_comptes`
    (S13) pour la TVA : même attendu, même reconstruit, donc écart nul attendu."""
    apu = {r["annee"]: (float(r["ins_md"]), float(r["postes_md"])) for r in csv.DictReader(
        (RACINE / "site/fr/compte-apu-residus-series.csv").open(encoding="utf-8"))
        if r["operation"] == "tva" and r["secteur"] == "S13"}
    mien = {r["annee"]: (float(r["attendu_MDT"]), float(r["reconstruit_MDT"])) for r in lire("qa-annees.csv")
            if r["operation"] == "tva" and r["base"] == "2015" and r["etat"] == "complet"}
    return [max(abs(apu[a][0] - mien[a][0]), abs(apu[a][1] - mien[a][1])) for a in sorted(set(apu) & set(mien))]


def verifier() -> list[str]:
    """Invariants ; renvoie la liste des violations (vide = sain)."""
    bad = []
    ann = lire("qa-annees.csv")
    cles = [(r["base"], r["operation"], r["annee"]) for r in ann]
    if len(cles) != len(set(cles)):
        bad.append("qa-annees.csv : lignes en double (base, opération, année)")
    for r in ann:
        if r["etat"] == "complet" and r["couverture_pct"] == "":
            bad.append(f"qa-annees.csv : cellule complète sans couverture ({r['operation']} {r['annee']})")
            break
    ec = recoupement_tva()
    if not ec:
        bad.append("recoupement TVA : aucune année commune avec reconstruire_comptes")
    elif max(ec) > 0.2:
        bad.append(f"recoupement TVA : écart {max(ec):.2f} MD avec reconstruire_comptes (tolérance 0,2)")
    for r in lire("qa-attendu-decompose.csv"):
        if abs(float(r["D61_effectives"]) + float(r["D61_imputees"]) - float(r["D61_total"])) > 0.3:
            bad.append(f"qa-attendu-decompose.csv : D.61 effectives + imputées ≠ total en {r['annee']}")
        comp = sum(float(r[k]) for k in ("D62_securite_sociale", "D62_assurance_sociale", "D62_assurance_directe_employeur", "D62_autres"))
        if abs(comp - float(r["D62_total"])) > 0.3:
            bad.append(f"qa-attendu-decompose.csv : D.62 composantes ≠ total en {r['annee']}")
        if abs(float(r["D61_imputees"]) - float(r["D62_assurance_directe_employeur"])) > 0.05:
            bad.append(f"qa-attendu-decompose.csv : imputées ≠ assurance directe d'employeur en {r['annee']}")
    for r in lire("qa-sources-collectees.csv"):
        try:
            float(r["valeur_MD"]); int(r["annee"])
        except (ValueError, TypeError, KeyError):
            bad.append(f"qa-sources-collectees.csv : ligne illisible ({r.get('serie')} {r.get('annee')})")
        if not r.get("source"):
            bad.append(f"qa-sources-collectees.csv : valeur sans source ({r.get('serie')} {r.get('annee')})")
    from qa_questions_html import verifier as verifier_questions
    bad += verifier_questions()
    ess = lire("qa-essais.csv")
    mal = [r.get("id", "?") for r in ess if None in r or any(v is None for v in r.values())]
    if mal:
        bad.append(f"qa-essais.csv : ligne(s) mal formée(s) (colonnes manquantes ou en trop) : {mal}")
        return bad
    ids = [r["id"] for r in ess]
    if len(ids) != len(set(ids)):
        bad.append("qa-essais.csv : identifiants en double")
    superficiel = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=RACINE,
                                 capture_output=True, text=True).stdout.strip() != "false"
    for r in ess:
        c = r["commit"]
        if c and superficiel and not re.fullmatch(r"[0-9a-f]{7,40}", c):
            bad.append(f"qa-essais.csv : commit mal formé {c} ({r['id']})")
        elif c and not superficiel and PRECIS.is_dir() and not any(
                subprocess.run(["git", "cat-file", "-e", f"{c}^{{commit}}"], cwd=d,
                               capture_output=True).returncode == 0
                for d in (RACINE, PRECIS)):
            # Sans le dépôt voisin du précis (CI, worktree hors de ~/projets), un commit qui y vit est invérifiable :
            # on ne contrôle alors que la forme (ci-dessous), pas l'existence (CI en historique complet, core#508).
            bad.append(f"qa-essais.csv : commit inconnu {c} ({r['id']})")
        elif c and not superficiel and not PRECIS.is_dir() and not re.fullmatch(r"[0-9a-f]{7,40}", c):
            bad.append(f"qa-essais.csv : commit mal formé {c} ({r['id']})")
        for cible in filter(None, r["remplace"].split(";")):
            if cible not in ids:
                bad.append(f"qa-essais.csv : {r['id']} remplace {cible}, absent")
    return bad


def main() -> int:
    if "--verifier" in sys.argv:
        bad = verifier()
        print("\n".join(bad) if bad else "QA : invariants respectés.")
        return 1 if bad else 0
    if "--bilan" not in sys.argv:
        lancer()
    b = bilan()
    (DEV / "qa-bilan.md").write_text("# Bilan de la reconstruction QA (engendré par scripts/qa_tout.py)\n\n"
                                     + "\n".join(b) + "\n", encoding="utf-8")
    print("\n".join(b))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
