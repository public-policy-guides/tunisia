"""Mesure le contenu d'un site rendu (ou des sources .qmd du précis) pour la non-régression.

Deux modes :

- ``rendu`` : pour chaque page HTML de ``<site>/{fr,ar}/`` — mots du contenu principal, titres,
  tableaux, figures, images, citations résolues / non résolues, renvois croisés non résolus,
  liens internes morts. Sortie JSON (une entrée par page).
- ``sources`` : pour chaque chapitre ``.qmd`` d'un arbre de volumes (précis ou repères), les mêmes
  grandeurs au niveau source (inclusions résolues, blocs de code et commentaires retirés) et le
  texte normalisé, pour comparer repères et précis.
- ``comparer`` : compare deux mesures JSON (avant/après ou précis/repères) et imprime les écarts.

Usage :
    uv run --extra site python scripts/mesurer_rendu.py rendu site/_site -o /tmp/apres.json
    uv run python scripts/mesurer_rendu.py sources ../../precis-socio-fiscal-tunisie/precis -o p.json
    uv run python scripts/mesurer_rendu.py comparer avant.json apres.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

MOT = re.compile(r"[^\W\d_][\w'’-]*", re.UNICODE)


# --------------------------------------------------------------------------- rendu HTML
def mesurer_page(html_path: Path, site: Path) -> dict:
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html_path.read_text(encoding="utf-8", errors="ignore"), "html.parser")
    main = soup.find("main", id="quarto-document-content") or soup.find("main") or soup.body
    if main is None:
        return {}
    images = len(main.find_all("img")) + len(main.find_all("svg")) + len(
        [o for o in main.find_all("object") if "svg" in (o.get("data") or "")])
    # SVG en ligne (métadonnées, infobulles) : ni prose ni titres — et absent quand le SVG est
    # externalisé ; on l'exclut pour comparer deux rendus.
    for t in main.find_all(["script", "style", "noscript", "svg"]):
        t.decompose()
    texte = main.get_text(" ", strip=True)
    titres = [h.get_text(" ", strip=True) for h in main.find_all(["h1", "h2", "h3", "h4", "h5"])]
    tableaux = len(main.find_all("table"))
    # figures numérotées : ancres `fig-…` distinctes (flottants Quarto et figures en onglets)
    figures = len({t["id"] for t in main.find_all(id=re.compile(r"^fig-"))
                   if "-caption-" not in t["id"]})
    tbl_floats = len(main.find_all("figure", class_="quarto-float-tbl"))
    cit = len(main.find_all("a", attrs={"role": "doc-biblioref"}))
    # Quarto rend une citation non résolue « ?@clé » et un renvoi non résolu « ?sec-x » / « ?@fig-x ».
    non_res = re.findall(r"\?@[\w:.-]+|\?(?:fig|tbl|sec|eq)-[\w-]+", texte)
    xref_nr = [x for x in non_res if re.match(r"\?@?(fig|tbl|sec|eq)-", x)]
    cit_nr = [x for x in non_res if x not in xref_nr]
    ids = {t.get("id") for t in soup.find_all(id=True)}
    morts = []
    for a in main.find_all("a", href=True):
        href = a["href"]
        u = urlparse(href)
        if u.scheme or href.startswith(("mailto:", "javascript:")):
            continue
        if not u.path:
            if u.fragment and u.fragment not in ids:
                morts.append(href)
            continue
        cible = (html_path.parent / unquote(u.path)).resolve()
        if cible.is_dir():
            cible = cible / "index.html"
        if not cible.exists():
            morts.append(href)
    return {
        "mots": len(MOT.findall(texte)),
        "titres": len(titres),
        "liste_titres": titres,
        "tableaux": tableaux,
        "flottants_tbl": tbl_floats,
        "figures": figures,
        "images": images,
        "citations": cit,
        "citations_non_resolues": sorted(set(cit_nr)),
        "renvois_non_resolus": sorted(set(xref_nr)),
        "liens_morts": sorted(set(morts)),
    }


def mesurer_rendu(site: Path) -> dict:
    pages = {}
    for p in sorted(site.rglob("*.html")):
        rel = p.relative_to(site).as_posix()
        if "/_fig/" in rel or "/figdata/" in rel or "site_libs" in rel or "_files/" in rel:
            continue
        pages[rel] = mesurer_page(p, site)
    return pages


# --------------------------------------------------------------------------- sources .qmd
_INCLUDE = re.compile(r"\{\{<\s*include\s+([^\s>]+)\s*>\}\}")
_CODE = re.compile(r"^```.*?^```[ \t]*$", re.DOTALL | re.MULTILINE)
_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
_YAML = re.compile(r"\A---\n.*?\n---\n", re.DOTALL)


def _deplier(qmd: Path, profondeur: int = 0) -> str:
    src = qmd.read_text(encoding="utf-8", errors="ignore")
    if profondeur > 5:
        return src

    def _inc(m):
        f = (qmd.parent / m.group(1)).resolve()
        return _deplier(f, profondeur + 1) if f.exists() else ""
    return _INCLUDE.sub(_inc, src)


def mesurer_source(qmd: Path) -> dict:
    brut = _deplier(qmd)
    code = _CODE.findall(brut)
    sans = _YAML.sub("", _COMMENT.sub("", brut))
    figs_code = sum(len(re.findall(r"#\|\s*label:\s*fig-", c)) for c in code)
    tbls_code = sum(len(re.findall(r"#\|\s*label:\s*tbl-", c)) for c in code)
    tabs_code = sum(1 for c in code if "figure_tabs" in c or "figtools." in c)
    prose = _CODE.sub("", sans)
    titres = re.findall(r"^(#{1,5})\s+(.+?)\s*(\{.*\})?\s*$", prose, re.MULTILINE)
    lignes_table = re.findall(r"^\s*\|.*\|\s*$", prose, re.MULTILINE)
    tables_md = len(re.findall(r"(?:^\s*\|.*\|\s*\n)+", prose, re.MULTILINE))
    figs_md = len(re.findall(r"!\[[^\]]*\]\([^)]+\)", prose)) + len(re.findall(r"\{#fig-", prose))
    cles = re.findall(r"(?<![\w@])-?@([A-Za-z][\w:.#$%&+?<>~/-]*\w)", prose)
    citations = [c for c in cles if not re.match(r"(fig|tbl|sec|eq|lst|thm)-", c)]
    renvois = [c for c in cles if re.match(r"(fig|tbl|sec|eq)-", c)]
    texte = re.sub(r"\{[^}]*\}", " ", prose)
    texte = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", texte)
    texte = re.sub(r"[#*_|`>\[\]]", " ", texte)
    mots = MOT.findall(texte)
    return {
        "mots": len(mots),
        "titres": len(titres),
        "liste_titres": [t[1] for t in titres],
        "tableaux": tables_md + tbls_code,
        "figures": figs_md + figs_code,
        "blocs_figtools": tabs_code,
        "citations": len(citations),
        "cles_citees": sorted(set(citations)),
        "renvois": len(renvois),
        "texte": " ".join(m.lower() for m in mots),
        "lignes_table": len(lignes_table),
    }


def mesurer_sources(racine: Path) -> dict:
    out = {}
    for lang in ("fr", "ar"):
        d = racine / lang
        if not d.is_dir():
            continue
        for q in sorted(d.rglob("*.qmd")):
            rel = q.relative_to(racine).as_posix()
            if "_freeze" in rel or "/_site/" in rel or "/_book/" in rel or "/tables/" in rel:
                continue
            out[rel] = mesurer_source(q)
    return out


# --------------------------------------------------------------------------- comparaison
def comparer(a: dict, b: dict, champs=("mots", "titres", "tableaux", "figures", "citations")):
    lignes = []
    for k in sorted(set(a) | set(b)):
        x, y = a.get(k), b.get(k)
        if x is None or y is None:
            lignes.append((k, "absente avant" if x is None else "absente après", {}))
            continue
        d = {c: (x.get(c, 0), y.get(c, 0)) for c in champs if x.get(c, 0) != y.get(c, 0)}
        for c in ("citations_non_resolues", "renvois_non_resolus", "liens_morts"):
            if c in x and len(x[c]) != len(y.get(c, [])):
                d[c] = (len(x[c]), len(y.get(c, [])))
        if d:
            lignes.append((k, "", d))
    return lignes


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sp = p.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("rendu")
    r.add_argument("site", type=Path)
    r.add_argument("-o", "--sortie", type=Path, required=True)
    s = sp.add_parser("sources")
    s.add_argument("racine", type=Path)
    s.add_argument("-o", "--sortie", type=Path, required=True)
    c = sp.add_parser("comparer")
    c.add_argument("a", type=Path)
    c.add_argument("b", type=Path)
    a = p.parse_args(argv)
    if a.cmd == "rendu":
        res = mesurer_rendu(a.site)
    elif a.cmd == "sources":
        res = mesurer_sources(a.racine)
    else:
        lignes = comparer(json.loads(a.a.read_text()), json.loads(a.b.read_text()))
        for k, etat, d in lignes:
            print(k, etat, " ".join(f"{c}:{u}->{v}" for c, (u, v) in d.items()))
        print(f"{len(lignes)} page(s) en écart", file=sys.stderr)
        return 0
    a.sortie.write_text(json.dumps(res, ensure_ascii=False, indent=1, sort_keys=True))
    print(f"{len(res)} page(s) mesurée(s) → {a.sortie}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
