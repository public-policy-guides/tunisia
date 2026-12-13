import pathlib, re, json
R=pathlib.Path.home()/"projets/public-policy-guides/tunisia/site/fr/entreprises_publiques"
rows=[]
for f in sorted(R.glob("*.qmd")):
    t=f.read_text()
    body=re.sub(r"<!--.*?-->","",t,flags=re.S)
    r=dict(chap=f.name, mots=len(body.split()),
      h2=len(re.findall(r"^## ",t,re.M)), h3=len(re.findall(r"^### ",t,re.M)),
      en_bref=bool(re.search(r"^#+ .*[Ee]n bref",t,re.M)),
      replies=len(re.findall(r"chronologie-repliable|collapse=\"?true",t)),
      figures=len(set(re.findall(r"#\|\s*label:\s*(fig-[\w-]+)",t))),
      tableaux=len(re.findall(r"^\|.*\|\s*$\n^\|[-: |]+\|",t,re.M)),
      pib=len(re.findall(r"du PIB",body)), pib_base=len(re.findall(r"base (19|20)\d\d",body)),
      constants=len(re.findall(r"constants?",body)),
      todo=len(re.findall(r"TODO",t)), recherche=len(re.findall(r"RECHERCHE",t)),
      citations=len(set(re.findall(r"@([\w:-]+)",body))),
      dinars=len(re.findall(r"\d[\d  ,.]*\s*(millions? de dinars|MD|milliards? de dinars|dinars)",body)),
      annees=len(re.findall(r"\b(19[5-9]\d|20[0-2]\d)\b",body)))
    rows.append(r)
json.dump(rows,open("forme.json","w"),ensure_ascii=False,indent=1)
k=list(rows[0])
print(" ".join(f"{x[:7]:>7}" for x in k))
for r in rows: print(" ".join(f"{str(r[x])[:7]:>7}" if x!="chap" else f"{r[x][1:8]:>7}" for x in k))
