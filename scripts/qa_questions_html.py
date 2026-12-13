#!/usr/bin/env python3
"""Engendre la page de navigation des questions pour le comptable national.

    uv run python scripts/qa_questions_html.py [--sortie CHEMIN]

Sources : `docs/notes/qa-questions-comptable-national.md` (question, mesuré, effet, priorité, thème) et
`site/fr/_dev/qa-questions-statuts.csv` (tenu à la main : destinataire, statut, réponse connue,
source). Sortie : une page HTML autonome (filtres, recherche, questions dépliables, copie de la
liste visible), par défaut `site/fr/_dev/qa-questions.html`.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
NOTE = RACINE / "docs" / "notes" / "qa-questions-comptable-national.md"
STATUTS = RACINE / "site" / "fr" / "_dev" / "qa-questions-statuts.csv"
THEME_FORCE = {"QC31": "C. Cotisations et prestations sociales (D.61, D.62)"}


def nettoyer(t: str) -> str:
    return re.sub(r"\*\*|~~", "", t).strip()


def lire_questions() -> list[dict]:
    theme, out = "", []
    for ligne in NOTE.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^## ([A-H])\. (.+)", ligne)
        if m:
            theme = f"{m.group(1)}. {m.group(2)}"
            continue
        if ligne.startswith("| QC"):
            c = [x.strip() for x in ligne.strip().strip("|").split(" | ")]
            if len(c) >= 5:
                qid = c[0]
                out.append({"id": qid, "theme": THEME_FORCE.get(qid, theme), "question": nettoyer(c[1]),
                            "mesure": nettoyer(c[2]), "effet": nettoyer(c[3]), "prio": nettoyer(c[4])})
    return out


def issues() -> dict[str, str]:
    f = RACINE / "site" / "fr" / "_dev" / "qa-questions-issues.csv"
    return {r["id"]: r["issue"] for r in csv.DictReader(f.open(encoding="utf-8"))} if f.exists() else {}


def fusion() -> list[dict]:
    st = {r["id"]: r for r in csv.DictReader(STATUTS.open(encoding="utf-8"))}
    qs = lire_questions()
    for q in qs:
        s = st[q["id"]]
        q.update(dest=s["destinataire"], statut=s["statut"], reponse=s["reponse"], source=s["source"])
    iss = issues()
    for q in qs:
        q["issue"] = iss.get(q["id"], "")
    return qs


def lignes_mal_formees() -> list[str]:
    """Lignes « | QC… » du tableau dont le nombre de colonnes n'est pas 5 (cellule contenant « | »)."""
    mal = []
    for ligne in NOTE.read_text(encoding="utf-8").split("\n"):
        if ligne.startswith("| QC") and len([x for x in ligne.strip().strip("|").split(" | ")]) != 5:
            mal.append(ligne.split(" | ")[0].strip("| "))
    return mal


def verifier() -> list[str]:
    ids_md = {q["id"] for q in lire_questions()}
    ids_csv = {r["id"] for r in csv.DictReader(STATUTS.open(encoding="utf-8"))}
    bad = [f"qa-questions-statuts.csv : question absente du tableau {i}" for i in sorted(ids_csv - ids_md)]
    bad += [f"qa-questions-statuts.csv : pas de statut pour {i}" for i in sorted(ids_md - ids_csv)]
    bad += [f"tableau des questions : colonnes ≠ 5 pour {i}" for i in lignes_mal_formees()]
    return bad


PAGE = """<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Questions pour le comptable national</title>
<style>
:root{--fg:#1d2327;--bg:#fff;--mut:#5b6670;--line:#d7dde2;--card:#f6f8fa;--acc:#0b5cad;--ok:#1a7f4b;--warn:#b25e00;--ask:#a3202f}
@media (prefers-color-scheme:dark){:root{--fg:#e6e9ec;--bg:#14181c;--mut:#9aa5ae;--line:#2c343b;--card:#1b2127;--acc:#6db3f2;--ok:#5fcf92;--warn:#f0a64a;--ask:#f07c88}}
*{box-sizing:border-box}body{margin:0;font:16px/1.5 system-ui,sans-serif;color:var(--fg);background:var(--bg)}
main{max-width:1000px;margin:0 auto;padding:1rem}
h1{font-size:1.4rem;margin:.2rem 0}.sub{color:var(--mut);margin:0 0 1rem}
a.rep{display:inline-block;margin-top:.3rem;padding:.25rem .6rem;border:1px solid var(--acc);border-radius:6px;color:var(--acc);text-decoration:none}a.rep:hover{background:var(--acc);color:var(--bg)}
.bar{position:sticky;top:0;background:var(--bg);padding:.6rem 0;border-bottom:1px solid var(--line);z-index:3}
.row{display:flex;flex-wrap:wrap;gap:.4rem;align-items:center;margin:.3rem 0}
button.chip,select,input[type=search]{font:inherit;border:1px solid var(--line);background:var(--card);color:var(--fg);border-radius:999px;padding:.25rem .8rem;cursor:pointer}
input[type=search]{border-radius:6px;min-width:14rem;flex:1}
button.chip[aria-pressed=true]{background:var(--acc);color:#fff;border-color:var(--acc)}
.n{color:var(--mut);font-size:.85rem}
details{border:1px solid var(--line);border-radius:8px;margin:.5rem 0;background:var(--card)}
summary{cursor:pointer;padding:.6rem .8rem;display:grid;grid-template-columns:auto 1fr;gap:.2rem .7rem;list-style:none}
summary::-webkit-details-marker{display:none}
.id{font-weight:700;color:var(--acc)}.q{font-weight:600}
.badges{grid-column:2;display:flex;flex-wrap:wrap;gap:.35rem;font-size:.78rem}
.b{border:1px solid var(--line);border-radius:999px;padding:0 .5rem;color:var(--mut)}
.b.ask{color:var(--ask);border-color:var(--ask)}.b.you{color:var(--warn);border-color:var(--warn)}.b.ok{color:var(--ok);border-color:var(--ok)}
.body{padding:.2rem .9rem .8rem;border-top:1px solid var(--line)}
.body h4{margin:.7rem 0 .15rem;font-size:.8rem;text-transform:uppercase;letter-spacing:.04em;color:var(--mut)}
.body p{margin:.1rem 0}.src{font-size:.85rem;color:var(--mut)}
.hide{display:none}
</style>
<main>
<h1>Questions pour le comptable national</h1>
<p class="sub">Reconstruction des comptes, 29 novembre 2026. Chaque question dit ce qui a été mesuré, ce que la réponse change, et ce qu'on sait déjà. Liens : <a href="dev-qa-secteurs.html">par secteur</a> · <a href="dev-qa-annees.html">année par année</a> · <a href="dev-qa-raccord-bases.html">écart entre bases</a> · <a href="dev-qa-d61.html">D.61</a> · <a href="dev-qa-d62-fin.html">D.62</a></p>
<div class="bar">
 <div class="row" id="dest"></div>
 <div class="row"><select id="theme" aria-label="Thème"></select><div id="prio" class="row" style="margin:0"></div><input id="q" type="search" placeholder="Chercher (D.61, SIFIM, TVA…)"></div>
 <div class="row"><span class="n" id="count"></span><button class="chip" id="open">Tout déplier</button><button class="chip" id="copy">Copier la liste visible</button></div>
</div>
<div id="list"></div>
</main>
<script>
const Q=__DATA__;
const D=["Tous","Comptable / INS","Auteur","Réglée"];const LAB={"Comptable / INS":"À poser au comptable ou à l'INS","Auteur":"À vous","Réglée":"Réglées","Tous":"Toutes"};
const state={dest:"Comptable / INS",theme:"",prio:"",q:""};
const el=id=>document.getElementById(id);
const norm=s=>s.normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").toLowerCase();
const REPO="https://github.com/public-policy-guides/tunisia";
function chips(box,items,key,fmt){box.innerHTML="";items.forEach(v=>{const b=document.createElement("button");b.className="chip";b.textContent=fmt(v);b.setAttribute("aria-pressed",String(state[key]===v||(!state[key]&&v==="")));b.onclick=()=>{state[key]=v;render()};box.appendChild(b)})}
function render(){
 chips(el("dest"),D.map(d=>d==="Tous"?"":d),"dest",v=>LAB[v||"Tous"]+" ("+Q.filter(x=>!v||x.dest===v).length+")");
 chips(el("prio"),["","1","2","3"],"prio",v=>v?"Priorité "+v:"Toutes priorités");
 const th=[...new Set(Q.map(x=>x.theme))];const s=el("theme");if(!s.options.length){s.innerHTML='<option value="">Tous les thèmes</option>'+th.map(t=>`<option>${t.replace(/&/g,"&amp;").replace(/</g,"&lt;")}</option>`).join("");s.onchange=()=>{state.theme=s.value;render()}}
 const f=Q.filter(x=>(!state.dest||x.dest===state.dest)&&(!state.theme||x.theme===state.theme)&&(!state.prio||x.prio===state.prio)&&(!state.q||norm(JSON.stringify(x)).includes(norm(state.q))));
 f.sort((a,b)=>(a.prio-b.prio)||a.id.localeCompare(b.id,undefined,{numeric:true}));
 el("count").textContent=f.length+" question"+(f.length>1?"s":"")+" sur "+Q.length;
 el("list").innerHTML=f.map(x=>{const cl=x.dest==="Réglée"?"ok":x.dest==="Auteur"?"you":"ask";const e=t=>t.replace(/&/g,"&amp;").replace(/</g,"&lt;");
 const rep=x=>x.issue?REPO+"/issues/"+x.issue:REPO+"/issues/new?template=question-comptable.yml&title="+encodeURIComponent(x.id+" — "+x.question.slice(0,90))+"&qid="+encodeURIComponent(x.id);
 return `<details><summary><span class="id">${e(x.id)}</span><span class="q">${e(x.question)}</span><span class="badges"><span class="b ${cl}">${e(LAB[x.dest]||x.dest)}</span><span class="b">Priorité ${e(String(x.prio))}</span><span class="b">${e(x.statut)}</span><span class="b">${e(x.theme)}</span></span></summary><div class="body"><h4>Ce qu'on sait déjà</h4><p>${e(x.reponse)}</p><h4>Ce qui a été mesuré</h4><p>${e(x.mesure)}</p><h4>Ce que la réponse change</h4><p>${e(x.effet)}</p><p class="src">Source : ${e(x.source)}</p><p><a class="rep" href="${rep(x)}" target="_blank" rel="noopener">${x.issue?"Répondre sur l'issue #"+x.issue:"Répondre sur GitHub"}</a></p></div></details>`}).join("")||"<p>Aucune question ne correspond.</p>";
 window._f=f}
el("q").oninput=e=>{state.q=e.target.value;render()};
el("open").onclick=()=>{const d=[...document.querySelectorAll("details")];const o=d.some(x=>!x.open);d.forEach(x=>x.open=o);el("open").textContent=o?"Tout replier":"Tout déplier"};
el("copy").onclick=()=>{const t=window._f.map(x=>`${x.id} (priorité ${x.prio}) ${x.question}\\n  Déjà : ${x.reponse}\\n  Mesuré : ${x.mesure}\\n  Effet : ${x.effet}`).join("\\n\\n");navigator.clipboard.writeText(t).then(()=>{el("copy").textContent="Copié";setTimeout(()=>el("copy").textContent="Copier la liste visible",1500)})};
render();
</script></html>"""


def liste_complete(qs: list[dict]) -> str:
    """Toutes les questions ouvertes (compta nat. et budget), à envoyer au comptable : par thème, priorité d'abord."""
    ouv = [q for q in qs if q["dest"] != "Réglée"]
    out = ["# Questions ouvertes sur les comptes de la nation et le budget",
           "",
           "Montants en millions de dinars (MD) courants. Priorité : 1 = bloque la reconstruction, "
           "2 = change un chiffre, 3 = précision.",
           "", f"{len(ouv)} questions.", ""]
    themes = []
    for q in ouv:
        if q["theme"] not in themes:
            themes.append(q["theme"])
    for t in sorted(themes):
        out += [f"## {t}", ""]
        for q in sorted((x for x in ouv if x["theme"] == t), key=lambda x: (x["prio"], int(x["id"][2:]))):
            out += [f"**{q['id']}** (priorité {q['prio']}) {re.sub(r' \(A\d+\)', '', q['question'])}", "",
                    f"- Déjà établi : {q['reponse']}", f"- Ce que la réponse change : {q['effet']}", ""]
    return "\n".join(out)


def main() -> int:
    if "--liste" in sys.argv:
        bad = verifier()
        if bad:
            print("\n".join(bad))
            return 1
        cible = RACINE / "docs" / "notes" / "qa-envoi-comptable-liste-complete.md"
        cible.write_text(liste_complete(fusion()) + "\n", encoding="utf-8")
        print(f"→ {cible}")
        return 0
    sortie = RACINE / "site" / "fr" / "_dev" / "qa-questions.html"
    if "--sortie" in sys.argv:
        sortie = Path(sys.argv[sys.argv.index("--sortie") + 1])
    bad = verifier()
    if bad:
        print("\n".join(bad))
        return 1
    qs = fusion()
    sortie.write_text(PAGE.replace("__DATA__", json.dumps(qs, ensure_ascii=False).replace("</", "<\\/")), encoding="utf-8")
    from collections import Counter
    print(f"{len(qs)} questions → {sortie} ; " + ", ".join(f"{k} {v}" for k, v in Counter(q['dest'] for q in qs).items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
