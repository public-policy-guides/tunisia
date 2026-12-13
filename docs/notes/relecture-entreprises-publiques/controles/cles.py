import json, pathlib, re
V=pathlib.Path.home()/"projets/public-policy-guides/tunisia/site/fr/entreprises_publiques"
ids={}
for p in [V/"references.json", V.parent/"references.json"]:
    for it in json.load(open(p))["items"]: ids[it["id"]]=it
bib=(V.parent/"references.bib").read_text() if (V.parent/"references.bib").exists() else ""
ids_bib=set(re.findall(r"@\w+\{([^,]+),",bib))
bad_url=[k for k,it in ids.items() if "pist.tn" in it.get("URL","") and not re.search(r"/jort/\d{4}/\d{4}[FA]/J[oa]\d{3}\d{2,4}\.pdf$",it["URL"])]
tot=0
for f in sorted(V.glob("*.qmd")):
    body=re.sub(r"<!--.*?-->","",f.read_text(),flags=re.S)
    keys=set(re.findall(r"(?<![\w.])@([A-Za-z][\w:.-]*\w)",body))
    keys={k for k in keys if not k.startswith(("fig-","tbl-","sec-","eq-"))}
    miss=sorted(k for k in keys if k not in ids and k not in ids_bib)
    tot+=len(miss)
    print(f"{f.name:28} clés={len(keys):4} absentes={miss[:8]}")
print("absentes au total:",tot, "| URL pist.tn hors forme:", bad_url[:10], len(bad_url))
