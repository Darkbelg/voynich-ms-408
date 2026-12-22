"""Two fixed assignments from oshfdk's points collated by Bouchard. Compare cross-sections."""
from common import *
from dataclasses import replace
def amended(u):
    return [replace(m,base='G54',strict='G54') if m.ink in [121084004,121096005,121100008] else m for m in u]
def main():
    h,t,bands,labels=data()
    names=['H004','H040','H003','H120','F165','H084','H094','H046','H032','H127']
    corpus={k:t[k] for k in names+signs}
    allkeys=[];tests=[];null=[];hits=[]
    for strict,expanded in product([1,0],[0,1]):
        def form(u):return (stretch if expanded else seq)(u,strict)
        # Compare whole labels and initial substrings in running text. Never cut through
        # a compound in the whole setting. In expanded mode allow internal starts/ends.
        keys=set()
        for u in labels.values():
            assert clean(u)
            for x in [u,amended(u)]:
                w=form(x)
                keys.update(w[:i] for i in range(3,len(w)+1))
        marks=defaultdict(set)
        for k,ll in corpus.items():
            for l in ll:
                values=[(v,m) for m in l for v in form([m])]
                for i in range(len(values)):
                    for j in range(i+3,min(len(values),i+max(map(len,keys)))+1):
                        z=tuple(v for v,m in values[i:j])
                        if z not in keys: continue
                        fir=values[i][1];end=values[j-1][1]
                        u=l[l.index(fir):l.index(end)+1]
                        if not clean(u): continue
                        marks[z].add(k)
                        hits.append(dict(strict=strict,expanded=expanded,codes=string(z),context=k,offset=i,**location(u)))
        for alt in (0,1):
            mt=dict(strict=strict,expanded=expanded,alternative=alt)
            scores=Counter()
            for (s,p),u in labels.items():
                w=form(amended(u) if alt else u)
                allkeys.append(dict(**mt,codes=string(w),proposed=p,**location(u)))
                for i in range(3,len(w)+1):
                    q=w[:i];where=marks[q]
                    a=plants_for.get(p,[])
                    z=houses[p]
                    tests.append(dict(**mt,source=s,proposed=p,full=int(i==len(w)),codes=string(q),
                        plants=string(k for k in names if k in where),signs=string(k for k in signs if k in where),
                        herbs_hit=sum(k in where for k in a),herbs_required=len(a),signs_hit=sum(k in where for k in z),signs_required=len(z)))
                    for target,leaves in plants_for.items():
                        # Require the *same* inscription and same prefix in all predicted contexts.
                        for scope,ks in [('plants',leaves),('houses',houses[target]),('joint',leaves+houses[target])]:
                            if set(ks)<=where:
                                for style in (['full','prefix'] if i==len(w) else ['prefix']):
                                    scores[scope,style,p,target]=1
            for scope,style in product(['plants','houses','joint'],['full','prefix']):
                def score(q):return sum(scores[scope,style,p,t] for p,t in zip(P,q))
                actual=score(P)
                exch=score([{'Moon':'Sun','Sun':'Moon'}.get(p,p) for p in P])
                counts=Counter(map(score,permutations(P)))
                null.append(dict(**mt,scope=scope,match=style,primary=actual,swap=exch,
                    trials=sum(counts.values()),as_high=sum(n for i,n in counts.items() if i>=actual),
                    histogram=string(str(i)+'/'+str(n) for i,n in sorted(counts.items()))))
    for f,items in [('labels',allkeys),('label-tests',tests),('label-controls',null),('label-ink',hits)]:
        save(D/(f+'.tsv'),items)
if __name__=='__main__':main()
