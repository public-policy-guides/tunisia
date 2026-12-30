"""Vérifie les entrées semées de sources/citations-jo.yml contre la couche texte des fascicules locaux.

Règle (celle de ppg-corpus verify --promote) : une entrée passe à verifie quand le numéro du texte est retrouvé à
l'identique dans la couche texte du fascicule conservé ; page_constatee = page PDF de la première occurrence.
Fascicules 1999-2004 à police décalée (+29) : le numéro est cherché aussi sous sa forme décalée.
Édition ciblée du YAML (lignes ajoutées sous chaque entrée), le reste du fichier intact.
"""
import re
import subprocess
import sys
from pathlib import Path

RACINE = Path.home() / "data/policy-guides-sources"
JORT = RACINE / "tunisia/legislation-pdfs/JORT"
REG = Path("sources/citations-jo.yml")
AUJ = "2026-12-30"

URL = re.compile(r"pist\.tn/jort/(\d{4})/\d{4}([FA])/(J[oa]\w+\.pdf)")
NUM = re.compile(r"n[°o]\s*(\d{2,4}-\d{1,4})")


def q(cle: str, val: str) -> str:
    return f"  {cle}: '" + val.replace("'", "''") + "'"


def pages(pdf: Path) -> list[str]:
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf)], capture_output=True,
                                                        text=True).stdout).group(1))
    out = []
    for p in range(1, n + 1):
        out.append(subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), str(pdf), "-"],
                                  capture_output=True).stdout.decode("utf-8", "replace"))
    return out


def cherche(textes: list[str], num: str) -> int | None:
    decale = "".join(chr(ord(c) - 29) for c in num)
    motifs = [re.compile(r"(?<![\d-])" + re.escape(num) + r"(?![\d])"), re.compile(re.escape(decale))]
    for i, t in enumerate(textes, 1):
        if any(m.search(t) for m in motifs):
            return i
    return None


def main() -> None:
    lignes = REG.read_text(encoding="utf-8").split("\n")
    # bornes des entrées : lignes commençant par "- "
    debuts = [i for i, l in enumerate(lignes) if l.startswith("- ")] + [len(lignes)]
    ajouts: dict[int, list[str]] = {}
    remplacements: dict[int, str] = {}
    bilan = {"verifie": 0, "absent_local": 0, "numero_absent": 0, "sans_numero": 0}
    for a, b in zip(debuts, debuts[1:]):
        bloc = lignes[a:b]
        texte = "\n".join(bloc)
        if "statut: a_verifier" not in texte:
            continue
        m = URL.search(texte)
        titre = next((l for l in bloc if "texte_cite:" in l), "")
        # texte_cite peut continuer sur la ligne suivante
        k = next((j for j, l in enumerate(bloc) if "texte_cite:" in l), None)
        if k is not None and k + 1 < len(bloc) and bloc[k + 1].startswith("    "):
            titre += " " + bloc[k + 1].strip()
        n = NUM.search(titre)
        st = next(j for j, l in enumerate(bloc) if l.strip() == "statut: a_verifier")
        if not n:
            bilan["sans_numero"] += 1
            ajouts[a + st] = [q("note_verification", f"numéro absent de l'intitulé, vérification à la main ({AUJ})")]
            continue
        num = n.group(1)
        if not m:
            bilan["absent_local"] += 1
            continue
        annee, ed, nom = m.groups()
        pdf = JORT / annee / ("fr" if ed == "F" else "ar") / nom
        if not pdf.is_file():
            bilan["absent_local"] += 1
            ajouts[a + st] = [q("note_verification", f"fascicule absent du corpus local ({AUJ})")]
            continue
        p = cherche(pages(pdf), num)
        if p is None:
            bilan["numero_absent"] += 1
            ajouts[a + st] = [q("note_verification", f"numéro {num} non retrouvé dans la couche texte de "
                              f"{pdf.relative_to(RACINE)} (scan ou couche corrompue, lecture à l'image) ({AUJ})")]
            continue
        bilan["verifie"] += 1
        remplacements[a + st] = "  statut: verifie"
        ajouts[a + st] = [f"  fichier_local: ${{POLICY_GUIDES_SOURCES}}/{pdf.relative_to(RACINE)}",
                          f"  page_constatee: {p}",
                          f"  verifie_le: '{AUJ}'",
                          q("note_verification", f"numéro {num} retrouvé dans la couche texte du fascicule (page PDF {p})")]
        print(f"verifie {num} p.{p} {nom}", flush=True)
    out = []
    for i, l in enumerate(lignes):
        out.append(remplacements.get(i, l))
        out.extend(ajouts.get(i, []))
    REG.write_text("\n".join(out), encoding="utf-8")
    print(bilan)


if __name__ == "__main__":
    sys.exit(main())
