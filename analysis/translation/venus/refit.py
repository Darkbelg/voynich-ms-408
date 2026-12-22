"""On each assignment choose the best three distinct terms, including ties on frequency."""
from common import *
from thirds import tables
from functools import lru_cache
def main():
    h,t,bands,labels=data()
    targets=('Taurus','Gemini','Virgo','Libra')
    names='Venus Mercury Saturn'.split()
    design=[tuple(tables['xii'][signs.index(k)].split().index(p) for k in targets) for p in names]
    fixed=[tuple(w.split()) for w in ['G87 G3 G13.2','G2 G87 G3 G13.2','G87 G3 G57 G54']]
    botan=[];sites=[];scores=[];summary=[]
    for mode,s in product(['index','trial'],['2','12']):
        meta=dict(unit=mode,slants=s)
        def form(u,tips=False):
            return tuple('G3' if tips and m.base=='G3' else 'G13.2' if s=='12' and m.strict=='G13.1' else m.strict for m in u)
        seen=defaultdict(set)
        for k in [*h,'F165']:
            for u in units(t[k],mode):
                if not clean(u): continue
                q=form(u,True)
                if q not in fixed:continue
                p=names[fixed.index(q)]
                seen[p].add(k)
                sites.append(dict(**meta,name=p,context=k,**location(u)))
        for p in names:
            botan.append(dict(**meta,name=p,occurring=len(seen[p]&h.keys()),tested=string(plants_for.get(p,[])),
                  predicted=string(k for k in plants_for.get(p,[]) if k in seen[p]),contexts=string(sorted(seen[p]))))
        sets={k:{form(u) for u in units(ll,mode) if len(u)>=2 and clean(u)} for k,ll in bands.items()}
        freq=Counter(w for words in sets.values() for w in words)
        @lru_cache(None)
        def top(keys):
            c=Counter(w for k in keys for w in sets[k])
            return sorted(((v,-freq[w],w) for w,v in c.items()),reverse=True)[:3]
        def best(order,layout):
            choices=[top(tuple(sorted((k,layout[j]) for k,j in zip(order,plan)))) for plan in design]
            return max((a[0]+b[0]+c[0],a[1]+b[1]+c[1],a[2],b[2],c[2])
                       for a,b,c in product(*choices) if len({a[2],b[2],c[2]})==3)
        table={}
        for perm in permutations(signs,4):
            table[perm]=[best(perm,layout) for layout in permutations((1,2,3))]
            for rank in [0,1]:
                r=max(table[perm]) if rank else table[perm][0]
                scores.append(dict(**meta,order=string(perm),all_layouts=rank,total=r[0],places=-r[1],**dict(zip(names,map(string,r[2:])))))
        for rank,scope in product([0,1],['same','all']):
            pos={key:(max(v) if rank else v[0]) for key,v in table.items() if scope=='all' or set(key)==set(targets)}
            actual=pos[targets]
            summary.append(dict(**meta,scope=scope,all_layouts=rank,total=actual[0],places=-actual[1],trials=len(pos),
                 as_many=sum(x[0]>=actual[0] for x in pos.values()),as_high=sum(x[:2]>=actual[:2] for x in pos.values()),
                 **dict(zip(names,map(string,actual[2:])))))
    for title,r in [('refit',summary),('refit-controls',scores),('tips',botan),('tips-ink',sites)]:
        save(D/(title+'.tsv'),r)
if __name__=='__main__':main()
