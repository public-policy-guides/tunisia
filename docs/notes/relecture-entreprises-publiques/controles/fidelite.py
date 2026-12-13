import difflib, pathlib, re
P=pathlib.Path.home()/"projets/precis-socio-fiscal-tunisie/precis/fr/entreprises_publiques"
R=pathlib.Path.home()/"projets/public-policy-guides/tunisia/site/fr/entreprises_publiques"
tot=[0,0]
for f in sorted(P.glob("*.qmd")):
    a=f.read_text().split(); b=(R/f.name).read_text().split()
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    m=sum(x.size for x in sm.get_matching_blocks())
    print(f"{f.name:28} precis={len(a):6} reperes={len(b):6} commun/precis={m/len(a):.3f} todo={len(re.findall('TODO',' '.join(b)))}")
    tot[0]+=m; tot[1]+=len(a)
print("total", tot[0]/tot[1])
