"""Secondary screen of the longer passages, independent of caption eligibility."""
from compare import *
def phrases(prose):
    table={}
    for p,records in prose.items():
        tab=defaultdict(set)
        for loc,line,raw,parts in records:
            for run in parts:
                for i,w in enumerate(run):
                    if len(w)>=4:tab[w].add(loc)
                    if i:tab[run[i-1]+'.'+w].add(loc)
        table[p]=tab
    return table
tables=[phrases(parse(e)[1]) for e in ('ZL3b','IT2a')]
def agreed(p):
    t,u=(b.get(p,{}) for b in tables)
    return {s:sorted(t[s]&u[s]) for s in t if s in u and t[s]&u[s]}
pool={p:agreed(p) for p in herbal|fragments}
freq=Counter(s for p in herbal for s in pool[p])
shared=[]
pairs=set()
for r in read('index.csv'):
    f,h=r['source_folio'],r['target_folio']
    if (f,h) in pairs:continue
    pairs.add((f,h))
    for w in sorted(pool[f].keys()&pool[h].keys(),key=lambda s:('.' not in s,freq[s],-len(s),s)):
        shared.append(dict(source=f,target=h,phrase=w,herbal_pages=freq[w],source_lines=' '.join(pool[f][w]),target_lines=' '.join(pool[h][w])))
save('shared-prose.csv',shared)
print(len(pairs),len(shared),len(set((r['source'],r['target']) for r in shared)),sum('.' in r['phrase'] for r in shared))
print([r for r in shared if '.' in r['phrase']][:3])
