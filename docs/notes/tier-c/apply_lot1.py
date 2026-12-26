"""Insère au modèle les références vérifiées du lot 1 du tier C (juriste, 27/12).

Métadonnées seulement : ajoute des clés de date à `metadata.reference` (mapping daté), à leur
place chronologique ; vérifie après coup que l'arbre rechargé ne diffère que par ces clés.
"""
import copy
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path

import yaml

P = Path(sys.argv[1]) / "openfisca_tunisia/parameters"
DRY = "--dry-run" in sys.argv


def q(s):
    return json.dumps(s, ensure_ascii=False)


def entries():
    out = {}  # file -> {date: entry}
    for f in ("lot1a-resultats.csv", "lot1b-resultats.csv"):
        for r in csv.DictReader(open(Path(__file__).parent / f)):
            fichier = r["file"]
            if not fichier.endswith(".yaml") or "prix_administres" in fichier:
                continue
            if r["status"] == "verifie":
                title = r["proposed_reference_title"]
                art = r["article"]
                if art and art.split(" (")[0].replace("art. ", "article ") not in title:
                    title = f"{title}, {art}"
                note = r["jort"].rstrip(".") + "."
                if r["value_date"] == "2020-05-25":
                    note += (" Fin de la valeur du PNAFN : l'arrêté conjoint, exécutoire le 25 mai 2020"
                             " (dépôt le 20 mai), prend le relais dans amen_social.")
                e = {"title": title, "href": r["href"], "note": note}
            elif r["status"] == "convention" and "produits_subventionnes" in fichier:
                e = None  # recopie de l'entrée du même tableau, plus bas
            else:
                continue
            out.setdefault(fichier, {})[r["value_date"]] = e
    return out


def bloc_reference(lines):
    i = next(k for k, l in enumerate(lines) if l.rstrip() == "  reference:")
    j = i + 1
    while j < len(lines) and (lines[j].strip() == "" or len(lines[j]) - len(lines[j].lstrip()) > 2):
        j += 1
    while j > i + 1 and lines[j - 1].strip() == "":
        j -= 1
    return i, j


def ajoute(fichier, nouv):
    p = P / fichier
    texte = p.read_text(encoding="utf-8")
    avant = yaml.safe_load(texte)
    ref = avant["metadata"]["reference"]
    lines = texte.split("\n")
    i, j = bloc_reference(lines)
    if "title" in ref:  # référence non datée : elle devient l'entrée de la première date
        raise SystemExit(f"non daté : {fichier}")
    cles = [(k, l) for k, l in enumerate(lines[i + 1:j], start=i + 1)
            if re.match(r"^\s+'?\d{4}-\d{2}-\d{2}'?:\s*$", l)]
    ind = len(cles[0][1]) - len(cles[0][1].lstrip())
    attendu = copy.deepcopy(avant)
    for d, e in sorted(nouv.items()):
        dd = dt.date.fromisoformat(d)
        if dd in ref:
            print(f"  déjà couvert {fichier} {d}")
            continue
        if e is None:  # même tableau que l'entrée existante la plus proche avant
            prev = max(k for k in ref if k < dd)
            src = ref[prev] if isinstance(ref[prev], list) else [ref[prev]]
            e = {"title": src[0]["title"], "href": src[0]["href"],
                 "note": "Même tableau annuel du ministère du Commerce ; valeur portée au 1er janvier, "
                         "date conventionnelle (aucun arrêté de prix au JORT après 1991)."}
        bloc = [f"{' ' * ind}{d}:", f"{' ' * ind}- title: {q(e['title'])}",
                f"{' ' * ind}  href: {e['href']}", f"{' ' * ind}  note: {q(e['note'])}"]
        pos = next((k for k, l in cles if dt.date.fromisoformat(l.strip().strip(":'")) > dd), j)
        lines[pos:pos] = bloc
        cles = [(k + len(bloc) if k >= pos else k, l) for k, l in cles]
        j += len(bloc)
        attendu["metadata"]["reference"][dd] = [e]
    nouveau = "\n".join(lines)
    if yaml.safe_load(nouveau) != attendu:
        raise SystemExit(f"arbre inattendu : {fichier}")
    if not DRY:
        p.write_text(nouveau, encoding="utf-8")
    return len(attendu["metadata"]["reference"]) - len(ref)


n = 0
for fichier, nouv in sorted(entries().items()):
    try:
        k = ajoute(fichier, nouv)
        n += k
        print(f"{k:3d} {fichier}")
    except SystemExit as ex:
        print("  SAUTÉ", ex)
print("total", n)
