#!/usr/bin/env python3
"""Engendre le « sommaire par les comptes » : la Vue A au niveau OPÉRATION, avec couverture.

    uv run python scripts/vues.py

Pour chaque opération des comptes nationaux, la page affiche trois chiffres :
  - ATTENDU   : le montant publié par l'INS (cache `cnat-secteurs`, dernière édition, dernière
                année définitive), somme des secteurs de premier rang {snf, sf, apu, menages, rdm}
                du côté dominant — ni double compte (les sous-secteurs sont exclus), ni oubli du
                reste du monde ;
  - RECONSTRUIT : la somme des montants des sections du recueil rattachées à l'opération
                (registre `postes-comptables.csv`), lu à l'année de l'attendu ; une valeur « figée » est la
                photo d'une année antérieure, non réalignée ;
  - COUVERTURE : reconstruit / attendu, indicatif (un montant du registre peut ne couvrir qu'un
                secteur ou un sous-composant ; au-delà de 100 %, le reconstruit repose sur une base
                différente de l'INS — l'écart est l'information utile).

Le sélecteur est celui des pages de plan, engendrées par ppg-structure (`plans:` du manifeste). Cette vue
descend sous le volume : elle range par CASE DES COMPTES, ce qu'aucune table des matières ne fait.

Sortie : site/fr/vue-comptes.qmd (page générale, rendue par build.sh).
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

from ppg_core.structure import charger, selecteur_vues
from qa_reconstruction_couverture import ALIAS_OPERATION, SOUS_LIGNES_OPERATION, charger_poste

RACINE = Path(__file__).resolve().parent.parent
FR = RACINE / "site" / "fr"
CACHE = RACINE / "data" / "seriescache"
MANIFESTE = RACINE / "structure-fr.yml"

# Secteurs de premier rang : exhaustifs et disjoints (apu = centrale+locale+secu, etc.).
RANG1 = {"snf", "sf", "apu", "menages", "rdm"}

# Ordre canonique des comptes (séquence des comptes nationaux).
ORDRE_COMPTES = [
    "Compte de production",
    "Compte d'exploitation",
    "Compte d'affectation des revenus primaires",
    "Compte de distribution secondaire du revenu",
    "Compte de redistribution du revenu en nature",
    "Compte d'utilisation du revenu disponible",
    "Compte de capital",
    "Compte financier",
    "Compte extérieur des biens et services",
    "Compte extérieur des revenus primaires",
    "Compte extérieur des transferts courants",
]


def fr(v) -> str:
    return f"{v:,.1f}".replace(",", " ").replace(".", ",")


def lien_section(p: dict) -> str:
    v, ch, a = p["volume"], p["chapitre"], p["ancre"]
    if not ch:
        return f"{v}.html#{a}"          # page générale (annexe…)
    if ch == "index":
        return f"{v}/index.html#{a}"
    return f"{v}/{ch}.html#{a}"


def titres_sections() -> dict[str, str]:
    """Ancre → titre de la section, lus dans les `.qmd` français (le lecteur voit un titre, pas une ancre)."""
    motif = re.compile(r"^#{1,6} (.*?) \{#([\w-]+)")
    out: dict[str, str] = {}
    for qmd in FR.rglob("*.qmd"):
        if "_site" in qmd.parts or "_freeze" in qmd.parts:
            continue
        for ligne in qmd.read_text(encoding="utf-8").splitlines():
            m = motif.match(ligne)
            if m:
                out.setdefault(m.group(2), m.group(1).strip())
    return out


def titres_volumes() -> dict[str, str]:
    """Dossier de volume → titre, lus dans le manifeste du site."""
    m = yaml.safe_load(MANIFESTE.read_text(encoding="utf-8"))
    return {v["slug"]: v["titre"] for p in m["parties"] for v in p["volumes"]}


# Secteurs du registre → noms lus par le lecteur.
NOMS_SECTEURS = {
    "snf": "sociétés non financières", "sf": "sociétés financières",
    "apu_centrale": "administration centrale", "apu_locale": "administrations locales",
    "apu_secu": "administrations de sécurité sociale", "menages": "ménages", "rdm": "reste du monde",
}
# Sources du registre sans notice dans references.json : libellé de repli.
SOURCES_SANS_NOTICE = {
    "cnam-etats-financiers-2011-2015": "états financiers de la CNAM, 2011-2015",
    "cnrps-guides-rapports": "guides et rapports de la CNRPS",
}


def cles_references() -> set[str]:
    j = json.loads((FR / "references.json").read_text(encoding="utf-8"))
    return {x["id"] for x in (j["items"] if isinstance(j, dict) else j)}


def titre_page(nom: str) -> str:
    """Titre d'une page générale (`annexe-budget-etat` → son `title:`), sinon le nom."""
    f = FR / f"{nom}.qmd"
    if f.exists():
        m = re.search(r'^title:\s*["\']?(.*?)["\']?\s*$', f.read_text(encoding="utf-8"), re.M)
        if m:
            return m.group(1)
    return nom


def secteurs(code: str) -> str:
    return ", ".join(NOMS_SECTEURS.get(c, c) for c in code.split(";")) if code else "—"


def sources(code: str, cles: set[str]) -> str:
    """`a;b` → citation Pandoc `[@a; @b]` pour les clés connues, libellé de repli sinon."""
    ks = [k for k in code.split(";") if k]
    cites = [f"@{k}" for k in ks if k in cles]
    autres = [SOURCES_SANS_NOTICE.get(k, k) for k in ks if k not in cles]
    return " ; ".join(([f"[{'; '.join(cites)}]"] if cites else []) + autres)


def main() -> int:
    sections, volumes, cles = titres_sections(), titres_volumes(), cles_references()
    postes = list(csv.DictReader((FR / "postes-comptables.csv").open(encoding="utf-8")))
    cache = [l for l in csv.DictReader((CACHE / "cnat-secteurs.csv").open(encoding="utf-8")) if str(l["base"]) == "2015"]
    defin = [l for l in cache if l["statut_annee"] == "definitif"]
    ed = max(l["edition"] for l in defin)
    an = max(int(l["annee"]) for l in defin if l["edition"] == ed)
    lig = [l for l in cache if l["edition"] == ed and int(l["annee"]) == an and l["sous_ligne"] in SOUS_LIGNES_OPERATION]

    # Attendu INS par opération : secteurs de premier rang, côté dominant.
    att = defaultdict(lambda: {"emplois": 0.0, "ressources": 0.0, "lib": "", "code": "", "compte": ""})
    for l in lig:
        if l["secteur"] in RANG1 and l["code_scn2008"]:
            o = ALIAS_OPERATION.get(l["operation"], l["operation"])
            att[o][l["cote"]] += float(l["valeur"])
            att[o]["lib"] = att[o]["lib"] or l["libelle_ins"]
            att[o]["code"] = l["code_scn2008"]
            att[o]["compte"] = att[o]["compte"] or l["compte"]

    # Reconstruit par opération : sections du registre. Chaque montant est lu SUR SA SÉRIE à
    # l'année de l'attendu quand la série se résout ; sinon on garde `montant_reference`, marqué
    # « figé » (c'est une photo d'une année passée, pas la valeur de l'année de l'attendu).
    recon = defaultdict(list)
    for p in postes:
        mr = p["montant_reference"]
        p["_valeur"], p["_etat"] = None, "non chiffré"
        if mr:
            ann = charger_poste(p)
            if ann and an in ann:
                p["_valeur"], p["_etat"] = ann[an], f"{an}"
            else:
                p["_valeur"], p["_etat"] = float(mr), "figé"
        recon[p["operation"]].append(p)

    # Compte d'une opération documentée : celui de l'INS, sinon celui d'un poste.
    def compte_de(o: str) -> str:
        return att[o]["compte"] if o in att and att[o]["compte"] else (recon[o][0]["compte"] if recon.get(o) else "Autres")

    par_compte = defaultdict(list)
    for o in recon:
        par_compte[compte_de(o)].append(o)

    # sélecteur commun aux vues (manifeste, `site.vues`) : pages de plan engendrées par le socle
    selecteur = selecteur_vues(charger(MANIFESTE), "vue-comptes")

    out = []
    out.append("---")
    out.append('title: "La vue par opération des comptes"')
    out.append('subtitle: "Chaque opération : l\'attendu de l\'INS, ce que le recueil reconstruit, la couverture"')
    out.append("format:")
    out.append("  html:")
    out.append("    include-in-header: _socle_accueil.html")
    out.append("---")
    out.append("")
    out.append(selecteur)
    out.append("")
    out.append(
        f"Les sections du recueil, rangées par **case des comptes nationaux** et non par volume. "
        f"Pour chaque opération : l'**attendu** de l'INS (éd. {ed}, année {an}, secteurs résidents et "
        f"reste du monde), le **reconstruit** (somme des montants des sections documentées), et la "
        f"**couverture**. La couverture est *indicative* : un montant peut ne couvrir qu'un secteur ou "
        f"un sous-composant ; au-delà de 100 %, le reconstruit repose sur une base différente de l'INS, "
        f"et l'écart est l'information utile. La page vaut ce que vaut le registre des sections "
        f"chiffrées, encore partiel ({len(recon)} opérations documentées)."
    )
    out.append("")

    comptes_tries = [c for c in ORDRE_COMPTES if c in par_compte] + [c for c in par_compte if c not in ORDRE_COMPTES]
    for compte in comptes_tries:
        out.append(f"## {compte}")
        out.append("")
        ops = sorted(par_compte[compte], key=lambda o: (att[o]["code"] or "zz", o))
        for o in ops:
            a = att.get(o, {})
            code = a.get("code") or recon[o][0]["code_scn"]
            lib = a.get("lib") or o.replace("_", " ")
            side = "emplois" if abs(a.get("emplois", 0.0)) >= abs(a.get("ressources", 0.0)) else "ressources"
            attendu = a.get(side, 0.0)
            chiffres = [p["_valeur"] for p in recon[o] if p["_valeur"] is not None]
            n_fige = sum(1 for p in recon[o] if p["_etat"] == "figé")
            reconstruit = sum(p["_valeur"] for p in recon[o] if p["_valeur"] is not None and p["_etat"] != "figé")
            fige = sum(p["_valeur"] for p in recon[o] if p["_etat"] == "figé")
            if attendu:
                pct = 100 * reconstruit / attendu
                badge = f"couverture **{pct:.0f} %**"
                if pct > 115:
                    badge += " · ⚠ le reconstruit dépasse l'INS (bases différentes)"
                att_txt = f"attendu INS **{fr(attendu)} MD**"
            else:
                badge = "couverture **—** (attendu INS non disponible sur cette base)"
                att_txt = "attendu INS **—**"
            n_ch = len(chiffres)
            n_tot = len(recon[o])
            out.append(
                f"### {code} · {lib}\n\n"
                f"{att_txt} · reconstruit **{fr(reconstruit)} MD**{f' (+ {fr(fige)} MD figés sur une autre année, hors couverture)' if n_fige else ''} "
                f"({n_ch}/{n_tot} section{'s' if n_tot > 1 else ''} chiffrée{'s' if n_ch > 1 else ''}"
                f"{f', dont {n_fige} figée' + ('s' if n_fige > 1 else '') + ' sur une année antérieure' if n_fige else ''}) · {badge}\n"
            )
            for p in recon[o]:
                m = (f"{fr(p['_valeur'])} MD ({p['_etat']})" if p["_valeur"] is not None else "non chiffré")
                src = f" · source : {sources(p['source'], cles)}" if p["source"] else ""
                flux = f"{secteurs(p['secteur_verse'])} → {secteurs(p['secteur_recoit'])}"
                titre = sections.get(p["ancre"], p["ancre"])
                vol = volumes.get(p["volume"]) or titre_page(p["volume"])
                out.append(f"- [{titre}]({lien_section(p)}) · {vol} · {flux} · {m}{src}")
            out.append("")

    (FR / "vue-comptes.qmd").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"→ site/fr/vue-comptes.qmd  ({len(recon)} opérations, {len(comptes_tries)} comptes)")
    ecrire_selecteurs()
    return 0


# Vues écrites à la main (Q270 b) : le sélecteur leur est servi par un fragment inclus en tête.
PAGES_ECRITES = ("correspondance-instruments", "index-institutions")


def fragment_selecteur(page: str) -> Path:
    return FR / f"_selecteur-{page}.md"


def ecrire_selecteurs() -> None:
    m = charger(MANIFESTE)
    for page in PAGES_ECRITES:
        texte = ("<!-- Engendré par scripts/vues.py depuis site.vues du manifeste : ne pas éditer. -->\n\n"
                 + selecteur_vues(m, page) + "\n")
        fragment_selecteur(page).write_text(texte, encoding="utf-8")


def verifier(cibles: list[Path], moteur) -> int:
    """Régénère `cibles` par `moteur`, compare à l'état précédent, restaure ; 1 si une page est périmée."""
    avant = {c: c.read_bytes() if c.exists() else None for c in cibles}
    try:
        moteur()
        perimees = [c for c in cibles if c.read_bytes() != avant[c]]
    finally:
        for c, b in avant.items():
            if b is not None:
                c.write_bytes(b)
    for c in perimees:
        print(f"périmée : {c.relative_to(RACINE)} (relancer le script qui l'engendre)")
    return 1 if perimees else 0


if __name__ == "__main__":
    if "--verifier" in sys.argv:
        raise SystemExit(verifier([FR / "vue-comptes.qmd"] + [fragment_selecteur(p) for p in PAGES_ECRITES],
                                  main))
    raise SystemExit(main())
