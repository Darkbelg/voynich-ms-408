"""Look for specific previous suggestions among panels with a zero for a sign."""
from search import *
present=defaultdict(set)
for x in read('sign-pages.tsv'):present[x['group']].add(x['panel'])
uncertain=defaultdict(dict)
for r in words:
    if r['skip']:continue
    for i in holes([r['w']]):
        uncertain[r['p']][i]=[oldread.get(i,{}).get('reader'+str(j),'') for j in (1,2)]
rows=[]
for code,covered in present.items():
    for a in read('coverage.tsv'):
        p=a['panel']
        if p in covered:continue
        support={i:sum(basecode(v)==code for v in obs) for i,obs in uncertain[p].items()}
        rows.append(dict(group=code,**a,earlier_agreement=' '.join(i for i,v in support.items() if v==2),one_reader=' '.join(i for i,v in support.items() if v==1)))
save('absences.tsv',rows)
print('possible',Counter((int(r['gaps'])>0,bool(r['earlier_agreement']),bool(r['one_reader']))for r in rows))
print([(r['group'],r['panel'],r['runs'],r['gaps'],r['earlier_agreement'])for r in rows if r['earlier_agreement']])
print([(r['group'],r['panel'],r['runs'],r['gaps'],r['one_reader'])for r in rows if r['one_reader']][:15])
