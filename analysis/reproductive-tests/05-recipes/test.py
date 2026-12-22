"""Run from this directory. Standard library only, no transcription."""
import csv, random, itertools
from collections import Counter, defaultdict

with open('../../../Historical plant matches.csv',encoding='utf-8-sig') as f:
    data=list(enumerate(csv.DictReader(f),2))
with open('taxa.csv') as f:
    taxa=list(csv.DictReader(f))
with open('cases.txt') as f:
    cases=dict(line.strip().split(' ',1) for line in f)
base=list(cases)[:11]
pools=list(cases)[17:]
# Break the catalogue at the ends of spatial bands and gaps in numbering.
ends=[5,9,11,12,16,19,22,26,29,32,36,38,45,49,54,57,61,64,67,76,79,86,93,94,102,108,113,
      114,119,125,130,134,139,143,148,153,157,162,167,172,176,180,185,190,195,200,201,
      202,204,206,211,213,216,220,227,233,238,241]
frag={int(r['Position'][1:]):r for _,r in data if r['Section']=='Fragment'}
slots=sorted(frag)
rows=[[i for i in slots if a<i<=b] for a,b in zip([0]+ends,ends)]
assert sum(rows,[])==slots and len(slots)==238
assert all(max(r)-min(r)+1==len(r) for r in rows)
def table(path,records):
    with open(path,'w',newline='') as f:csv.writer(f).writerows(records)
table('rows.csv',[['row','drawing','folio','scan','x0','y0','x1','y1']]+[[k,i,frag[i]['Folio'],frag[i]['Source TIFF'],*[frag[i][j] for j in ('Crop left','Top','Right','Bottom')]] for k,row in enumerate(rows,1) for i in row])
def keys(k):return set(cases[k].split())-{'?',';'}
assert set.union(*(keys(k) for k in cases))=={r['key'] for r in taxa}
freq=Counter(t for k in base for t in keys(k))
hits=[['mode','ingredient','line','folio','position','rank','taxon']]
summary=[['mode','case','keys','hits_anywhere','fragment_keys','max_same_row','best_rows_if_two_plus','forward_pairs','reverse_pairs','ordered_triples','rare_forward','row_null_ge','order_null_ge','order_null_mean','base_sum_null_ge']]
N=10000
for mode in ['lead','both','wide']:
    found=defaultdict(set); whole=set()
    for item in taxa:
        t=item['key']
        options=item['primary'].split('|')
        if mode=='wide':options+=item['wide_extra'].split('|')
        for line,r in data:
            if mode=='lead' and r['Rank in historical reading']!='1':continue
            tax=r['Taxon']
            if tax and (tax in options or tax.split()[0]+'*' in options):
                hits.append([mode,t,line,r['Folio'],r['Position'],r['Rank in historical reading'],tax])
                whole.add(t)
                if r['Section']=='Fragment':found[t].add(int(r['Position'][1:]))
    pair=defaultdict(set);triple=defaultdict(set);rare=defaultdict(set)
    occ=defaultdict(dict)
    for k,s in cases.items():
        for t in keys(k):
            for i in found[t]:occ[k].setdefault(i,set()).add(t)
        if k in pools:continue
        for group in s.split(';'):
            l=group.split()
            for a,b in zip(l,l[1:]):
                for i,j in itertools.product(found[a],found[b]):
                    if i==j:continue
                    pair[i,j].add(k)
                    if max(freq[a],freq[b])<=1 and max(len(found[a]),len(found[b]))<=2:rare[i,j].add(k)
            for x,y,z in zip(l,l[1:],l[2:]):
                for seq in itertools.product(found[x],found[y],found[z]):
                    if len(set(seq))==3:triple[seq].add(k)
    def score(order):
        out=defaultdict(list)
        for row in order:
            for a,b in zip(row,row[1:]):
                for k in pair.get((a,b),()):out[k].append((a,b))
        return out
    def size(lst):
        # Maximum number of distinct keys matched to distinct drawings.
        seen={}
        def add(i,tried):
            for v in lst[i]-tried:
                tried.add(v)
                if v not in seen or add(seen[v],tried):
                    seen[v]=i;return True
            return False
        return sum(add(i,set()) for i in range(len(lst)))
    def groups(k,loc):
        byrow=defaultdict(list)
        for i,options in occ[k].items():byrow[loc[i]].append(options)
        return {r:size(lst) for r,lst in byrow.items()}
    orig={i:j for j,row in enumerate(rows,1) for i in row}
    mx={k:max(groups(k,orig).values(),default=0) for k in cases}
    obs=score(rows);rev=score([r[::-1] for r in rows])
    counts=Counter();ge=Counter();groupge=Counter();totalge=0
    total=sum(len(obs[k]) for k in base)
    rand=random.Random(408)
    copy=[r[:] for r in rows]
    for _ in range(N):
        for row in copy:rand.shuffle(row)
        cur=score(copy)
        totalge+=sum(len(cur[k]) for k in base)>=total
        loc=dict(zip(rand.sample(slots,len(slots)),orig.values()))
        for k in cases:
            counts[k]+=len(cur[k]);ge[k]+=len(cur[k])>=len(obs[k])
            groupge[k]+=mx[k]<2 or max(groups(k,loc).values())>=mx[k]
    for k in cases:
        foundkeys=sorted(t for t in keys(k) if found[t])
        top=sorted(j for j,v in groups(k,orig).items() if v==mx[k] and v>=2)
        triples=[seq for row in rows for seq in zip(row,row[1:],row[2:]) if k in triple.get(seq,())]
        summary.append([mode,k,len(keys(k)),' '.join(sorted(keys(k)&whole)),' '.join(foundkeys),mx[k],top,obs[k],rev[k],triples,[p for p in obs[k] if k in rare[p]],groupge[k],ge[k],counts[k]/N,totalge])
    print(mode,'total',total,'>=',totalge,'of',N)
table('hits.csv',hits);table('scores.csv',summary)
