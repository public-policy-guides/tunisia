#!/usr/bin/env python
"""Extrait les commentaires TODO du volume fiscalité et les classe (triage, lecture seule).

Usage : uv run python scripts/extraire_todos_fiscalite.py
Écrit docs/notes/todo-fiscalite.csv (ne modifie aucun .qmd).
"""
from __future__ import annotations

import csv
import re
from dataclasses import dataclass, field
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
DOSSIER = RACINE / "site" / "fr" / "fiscalite"
SORTIE = RACINE / "docs" / "notes" / "todo-fiscalite.csv"

RE_HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
RE_TODO_START = re.compile(r"<!--\s*TODO\b")

FICHIERS = sorted(DOSSIER.glob("_*.qmd")) + [DOSSIER / "index.qmd"]
FICHIERS = [f for f in FICHIERS if f.exists()]


@dataclass
class Todo:
    fichier: str
    ligne: int
    role: str
    section: str
    texte: str


def extraire_todos(chemin: Path) -> list[Todo]:
    texte_source = chemin.read_text(encoding="utf-8")
    lignes = texte_source.splitlines()
    todos: list[Todo] = []

    # Pile de titres courants : {niveau: libellé}
    titres_courants: dict[int, str] = {}

    i = 0
    n = len(lignes)
    while i < n:
        ligne = lignes[i]
        m_heading = RE_HEADING.match(ligne.strip())
        if m_heading:
            niveau = len(m_heading.group(1))
            libelle = m_heading.group(2).strip()
            # Retire les titres de niveau >= niveau courant (nouvelle sous-section remplace)
            for k in list(titres_courants):
                if k >= niveau:
                    del titres_courants[k]
            titres_courants[niveau] = libelle
            i += 1
            continue

        if RE_TODO_START.search(ligne):
            ligne_debut = i + 1  # 1-indexed
            bloc = [ligne]
            j = i
            while "-->" not in bloc[-1]:
                j += 1
                if j >= n:
                    break
                bloc.append(lignes[j])
            texte_brut = "\n".join(bloc).strip()
            i = j + 1

            # Extraire le rôle entre parenthèses juste après TODO, s'il existe.
            m_role = re.match(
                r"<!--\s*TODO\s*(?:\(([^)]*)\))?\s*(clos)?\s*:?",
                texte_brut,
            )
            role = ""
            if m_role and m_role.group(1):
                role = m_role.group(1).strip()
            elif m_role and m_role.group(2):
                role = "clos"

            # Section englobante : titre le plus profond disponible, sinon le chapitre (niveau 1)
            if titres_courants:
                niveau_max = max(titres_courants)
                section = titres_courants[niveau_max]
            else:
                section = ""

            todos.append(
                Todo(
                    fichier=chemin.name,
                    ligne=ligne_debut,
                    role=role,
                    section=section,
                    texte=texte_brut,
                )
            )
            continue

        i += 1

    return todos


# --- Heuristiques de classement ---------------------------------------------------

# Heuristique volontairement étroite : seul le marqueur explicite "TODO clos" (capturé via
# le rôle) déclenche l'obsolescence automatique. "RÉSOLU", "sans objet" etc. apparaissent
# aussi dans des TODO partiellement traités mais encore ouverts (ex. _impot_revenu.qmd:518,
# :1876) : ils sont classés normalement puis relus un par un (cf. OVERRIDES ci-dessous).

MOTS_SOURCE = [
    "JORT",
    "Journal officiel",
    "journal officiel",
    "art.",
    "article",
    "loi n°",
    "décret",
    "arrêté",
    "note commune",
    "notes communes",
    "fascicule",
    "corpus",
    "lu(e)s? à l'image",
    "vérifier sur",
    "confirmer sur",
    "non dépouillé",
    "non vérifié",
]

MOTS_DONNEES = [
    "série",
    "tableau",
    "SMIG",
    "tunisia-data",
    "millions de dinars",
    "MD par an",
    "en part du PIB",
    "fig-",
    "@fig-",
    "chiffre",
    "évolution",
    "rendement",
]

MOTS_VERIFICATION = [
    "vérifier",
    "à confirmer",
    "n'ont pas été vérifiés",
    "non vérifiée",
    "à vérifier",
    "exact",
]

# Signaux forts seulement : éviter les mots trop génériques (« section », « plan ») qui
# apparaissent dans des phrases sans rapport (ex. « VIIe plan », contexte économique).
MOTS_STRUCTURE = [
    r"déplacer (cette|la) section",
    r"ancre (cassée|manquante|à corriger)",
    r"lien (mort|cassé|à corriger)",
    r"renommer l'ancre",
    r"réorganiser (le|cette) (plan|section|chapitre)",
    r"fusionner (cette|les) sections?",
]

MOTS_REDACTION = [
    "rédiger",
    "écrire",
    "exposer",
    "présenter",
    "Non écrit",
    "à reprendre",
    "développer",
    "compléter le texte",
    "ajouter un paragraphe",
]

MOTS_MODELE = [
    "openfisca",
    "OpenFisca",
    "paramètre interne",
    "ot.table",
    "tbs-explorer",
    "simulation",
]


def contient(motifs: list[str], texte: str) -> bool:
    return any(re.search(m, texte, flags=re.IGNORECASE) for m in motifs)


# Mots indiquant qu'un TODO de rédacteur a quand même besoin d'une recherche documentaire
# (texte juridique à identifier/confirmer) plutôt que de la seule prose.
MOTS_BESOIN_SOURCE = [
    "JORT",
    "identifier",
    "rechercher",
    "attribué",
    "références? à identifier",
    "note commune",
    "doctrine",
]


def classer(todo: Todo) -> tuple[str, str, str, str]:
    """Retourne (categorie, faisable_sans_recherche, priorite, note).

    Logique : le rôle entre parenthèses (qui a écrit le TODO) est le signal le plus fiable
    sur la nature du travail restant ; le contenu affine ou corrige ce premier classement.
    """
    texte = todo.texte
    role = todo.role

    if role == "clos":
        return ("obsolete", "oui", "1", "Marqué « TODO clos » par l'auteur : point traité, commentaire à retirer.")

    if contient(MOTS_MODELE, texte):
        return ("modele", "non", "2", "Dépend d'openfisca-tunisia (paramétrage interne).")

    if contient(MOTS_STRUCTURE, texte):
        return ("structure", "oui", "1", "Déplacement, lien, ancre ou frise à corriger/ajouter (signal explicite).")

    if role == "documentaliste":
        # Le documentaliste signale presque toujours un texte JORT à trouver/confirmer,
        # une série à compléter, ou un chiffre à vérifier : rarement faisable sans recherche.
        if contient(MOTS_DONNEES, texte) and not contient(MOTS_SOURCE, texte):
            return ("donnees", "non", "2", "Série ou figure à construire/compléter (documentaliste).")
        if contient(MOTS_VERIFICATION, texte) and not contient(["lire", "dépouiller", "rechercher", "chercher"], texte):
            return ("verification", "non", "2", "Chiffre ou date à vérifier auprès d'une source JORT.")
        return ("source", "non", "2", "Référence, texte JORT ou contexte historique à rechercher/confirmer.")

    if role == "rédacteur":
        # Motif récurrent et mécanique : remplacer un tableau Markdown manuel par un appel
        # à scripts/openfisca_tables.py (fonctions tableau_serie/tableau_bareme/...). Aucune
        # recherche documentaire requise ; reste à vérifier que le paramètre existe déjà.
        if re.search(r"remplacer par un tableau engendré", texte, flags=re.IGNORECASE):
            return (
                "donnees",
                "oui",
                "1",
                "Motif mécanique (23 occurrences quasi identiques, surtout _timbre_enregistrement.qmd) : "
                "substituer le tableau manuel par scripts/openfisca_tables.py si le paramètre existe déjà — "
                "pas de recherche JORT, lot scriptable en une passe.",
            )
        # Le rédacteur écrit en général à partir d'une matière déjà recueillie : faisable
        # sans recherche nouvelle, sauf si le texte signale explicitement un manque de source.
        if contient(MOTS_BESOIN_SOURCE, texte) or contient(MOTS_SOURCE, texte):
            return ("source", "non", "2", "Rédaction qui suppose une référence encore à identifier/confirmer.")
        if contient(MOTS_DONNEES, texte):
            return ("donnees", "non", "2", "Série ou chiffrage à construire avant rédaction.")
        return ("redaction", "oui", "1", "Prose à écrire, matière déjà présente à proximité (rôle rédacteur).")

    if role in ("économiste", "figures", "rédacteur, données"):
        return ("donnees", "non", "2", "Série, figure ou chiffrage à construire.")

    if role == "bibliographe":
        return ("source", "non", "2", "Référence bibliographique à identifier.")

    if role == "vérification":
        return ("verification", "non", "2", "Chiffre ou date à vérifier.")

    if role == "terminologue":
        return ("redaction", "oui", "1", "Arbitrage terminologique à rendre à partir du texte existant (rôle terminologue).")

    if role == "modéliste":
        return ("modele", "non", "2", "Dépend du paramétrage openfisca-tunisia (rôle modéliste).")

    # Rôle absent : classement par le seul contenu.
    if contient(MOTS_SOURCE, texte):
        if contient(MOTS_VERIFICATION, texte) and not contient(["lire", "dépouiller", "rechercher"], texte):
            return ("verification", "non", "2", "Chiffre/date à vérifier auprès d'une source JORT.")
        return ("source", "non", "2", "Référence ou texte JORT à rechercher/confirmer.")

    if contient(MOTS_DONNEES, texte):
        return ("donnees", "non", "2", "Série ou figure à construire/compléter.")

    if contient(MOTS_REDACTION, texte):
        return ("redaction", "oui", "2", "Prose à écrire, matière déjà présente à proximité.")

    if contient(MOTS_VERIFICATION, texte):
        return ("verification", "non", "2", "Chiffre ou date à vérifier.")

    # Par défaut : redaction, à relire manuellement
    return ("redaction", "non", "3", "Catégorie par défaut (heuristique incertaine, sans rôle) — à relire.")


def priorite_finale(categorie: str, faisable: str, priorite_heuristique: str) -> str:
    if categorie == "obsolete":
        return "1"
    if faisable == "oui":
        return "1" if priorite_heuristique != "3" else "2"
    return priorite_heuristique


# Correctifs manuels après relecture des cas ambigus repérés par l'heuristique
# (texte contenant « RÉSOLU » ou « sans objet » sans être un TODO clos) : la classification
# automatique les aurait mal classés ou faussement marqués obsolètes.
OVERRIDES: dict[tuple[str, int], tuple[str, str, str, str]] = {
    ("_droits_consommation.qmd", 194): (
        "source",
        "non",
        "2",
        "« sans objet » porte sur une hypothèse interne au TODO (rapport annexe/tableau), pas sur le TODO lui-même : toujours ouvert.",
    ),
    ("_impot_revenu.qmd", 518): (
        "source",
        "non",
        "2",
        "Mécanisme élucidé (notes communes DGI) mais le TODO reste ouvert : RESTE à inventorier la collection complète des notes de barèmes.",
    ),
    ("_impot_revenu.qmd", 1876): (
        "redaction",
        "non",
        "2",
        "Vingt notions sur vingt et une sont déjà vérifiées (« sans objet » ne porte que sur elles) ; reste un arbitrage terminologique à rendre sur « revenu annuel global net ».",
    ),
}


def main() -> None:
    lignes_csv: list[dict] = []
    for chemin in FICHIERS:
        for todo in extraire_todos(chemin):
            categorie, faisable, priorite, note = classer(todo)
            priorite = priorite_finale(categorie, faisable, priorite)
            if (todo.fichier, todo.ligne) in OVERRIDES:
                categorie, faisable, priorite, note = OVERRIDES[(todo.fichier, todo.ligne)]
            lignes_csv.append(
                {
                    "fichier": todo.fichier,
                    "ligne": todo.ligne,
                    "role": todo.role,
                    "section": todo.section,
                    "texte": todo.texte,
                    "categorie": categorie,
                    "faisable_sans_recherche": faisable,
                    "priorite": priorite,
                    "note": note,
                }
            )

    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    with SORTIE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "fichier",
                "ligne",
                "role",
                "section",
                "texte",
                "categorie",
                "faisable_sans_recherche",
                "priorite",
                "note",
            ],
        )
        writer.writeheader()
        writer.writerows(lignes_csv)

    print(f"{len(lignes_csv)} TODO extraits -> {SORTIE}")


if __name__ == "__main__":
    main()
