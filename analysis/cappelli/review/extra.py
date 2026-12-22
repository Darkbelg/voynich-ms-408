import re, collections, csv
txt=open('./analysis/bouchard-overlap/originals/voynich_phase28/data/source_texts/latin.txt',encoding='utf-8',errors='replace').read().lower()
w=re.findall(r'[a-z]+',txt)
nx=collections.Counter(x[3] for x in w if (x.startswith('con') or x.startswith('com')) and len(x)>3); t=sum(nx.values())
print('Latin letter after con-/com-: n',t,'top2',f'{100*sum(v for _,v in nx.most_common(2))/t:.1f}%',nx.most_common(5))
exec(open('recount.py').read().split("rows=list(")[0])
rows=list(csv.DictReader(open(VIS+'/words.tsv'),delimiter='\t'))
comp=[parse(r['ascii']) for r in rows if r['status']=='comparable']
f=collections.Counter(t[1] for t in comp if len(t)>1 and t[0]=='G75'); s=sum(f.values())
print('after opening G75: n',s,'top2',f'{100*sum(v for _,v in f.most_common(2))/s:.1f}%',f.most_common(3))
up=[parse(r['ascii']) for r in rows if r['rotation']=='0' and r['ascii'].strip()]
allc=collections.Counter(g for t in up for g in t); tot=sum(allc.values())
print('upright tokens',tot,'unresolved ?',allc['?'],'G75',allc['G75'],'share excl ?',f"{100*allc['G75']/(tot-allc['?']):.2f}%")
