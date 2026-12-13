import pathlib, re, collections
R=pathlib.Path.home()/"projets/public-policy-guides/tunisia/site/fr/entreprises_publiques"
idx=collections.defaultdict(set)
for f in sorted(R.glob("*.qmd")):
    if "glossaire" in f.name: continue
    body=re.sub(r"<!--.*?-->","",f.read_text(),flags=re.S)
    for s in re.split(r"(?<=[.!?])\s+",body):
        w=s.split()
        if len(w)>=15: idx[" ".join(w)].add(f.name)
# also loi references across chapters
d=[(s,fs) for s,fs in idx.items() if len(fs)>1]
print(len(d),"phrases (>=15 mots) présentes dans plusieurs chapitres")
pairs=collections.Counter()
for s,fs in d:
    for a in fs:
        for b in fs:
            if a<b: pairs[(a,b)]+=1
for p,n in pairs.most_common(15): print(n,*p)
lois=collections.defaultdict(set)
for f in sorted(R.glob("_*.qmd")):
    for m in re.findall(r"(?:loi|décret)(?: organique)? n°\s*(\d{2,4}-\d+)",f.read_text()): lois[m].add(f.name)
multi=sorted(((len(v),k) for k,v in lois.items()),reverse=True)[:15]
print("textes cités dans le plus de chapitres:",multi)
