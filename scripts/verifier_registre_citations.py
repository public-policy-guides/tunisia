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


BIDI = re.compile("[\u200e\u200f\u202a-\u202e\u2066-\u2069]")


def motifs_de(num: str) -> list:
    decale = "".join(chr(ord(c) - 29) for c in num)
    a, b = num.split("-")
    if len(a) == 4:            # 2024-48 : année d'abord
        annee, n = a, b
    else:                      # 89-114 : année sur deux chiffres
        annee, n = a, b
    return [re.compile(r"(?<![\d-])" + re.escape(num) + r"(?![\d])"), re.compile(re.escape(decale)),
            re.compile(r"عدد\s*" + n + r"\s*لسنة\s*" + (annee if len(annee) == 4 else r"\d{0,2}" + annee))]


def cherche(textes: list[str], num: str) -> int | None:
    motifs = motifs_de(num)
    for i, t in enumerate(textes, 1):
        t = BIDI.sub("", t)
        if any(m.search(t) for m in motifs):
            return i
    return None


def ocr(pdf: Path, p: int, langue: str) -> str:
    """OCR d'une seule page (OMP_THREAD_LIMIT=1, lancé sous ppg-long par l'appelant)."""
    import os
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "200", "-gray", "-png", str(pdf), f"{d}/p"],
                       check=True, capture_output=True)
        img = next(Path(d).glob("p*.png"))
        env = dict(os.environ, OMP_THREAD_LIMIT="1")
        return subprocess.run(["tesseract", str(img), "-", "-l", langue], capture_output=True, env=env
                              ).stdout.decode("utf-8", "replace")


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
        for j, l in enumerate(bloc):
            if l.startswith("  note_verification:"):
                remplacements[a + j] = None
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
        mode = "couche texte"
        if p is None:
            langue = "ara" if ed == "A" else "fra"
            for k in range(1, 4):
                if cherche([""] * (k - 1) + [ocr(pdf, k, langue)], num):
                    p, mode = k, "OCR (tesseract, 200 dpi)"
                    break
        if p is None:
            bilan["numero_absent"] += 1
            ajouts[a + st] = [q("note_verification", f"numéro {num} non retrouvé dans la couche texte de "
                              f"{pdf.relative_to(RACINE)} (couche texte et OCR des pages 1-3 : lecture à l'image) ({AUJ})")]
            continue
        bilan["verifie"] += 1
        remplacements[a + st] = "  statut: verifie"
        ajouts[a + st] = [f"  fichier_local: ${{POLICY_GUIDES_SOURCES}}/{pdf.relative_to(RACINE)}",
                          f"  page_constatee: {p}",
                          f"  verifie_le: '{AUJ}'",
                          q("note_verification", f"numéro {num} retrouvé dans le fascicule, {mode} (page PDF {p})")]
        print(f"verifie {num} p.{p} {nom}", flush=True)
    out = []
    for i, l in enumerate(lignes):
        r = remplacements.get(i, l)
        if r is not None:
            out.append(r)
        out.extend(ajouts.get(i, []))
    REG.write_text("\n".join(out), encoding="utf-8")
    print(bilan)


if __name__ == "__main__":
    sys.exit(main())
