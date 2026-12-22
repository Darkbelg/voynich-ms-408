"""Estimate opening effects on a fixed candidate set."""
from .base import *
from math import log2
from functools import lru_cache

def features(word):
    u=word.split()
    return [u[0],text(u[:2]),u[-1],text(u[-2:]),word]
def read(mode):
    hs={(int(a['scan']),int(a['row'])):a for a in table(OUT/(mode+'-heads.tsv'))}
    data=list(table(OUT/(mode+'-groups.tsv')))
    for t in data:
        for k in ('row','head','length','scan','band','width'):t[k]=int(t[k])
    return hs,data
def fit(data,hs,f):
    counts=defaultdict(Counter)
    widths=defaultdict(set)
    for t in data:
        if t['band'] in (0,f):continue
        n,l,r,w=t['length'],t['left'],t['right'],t['word']
        for k in [(),(l,None),(None,r),(l,r)]:
            counts[n,k][w]+=1
        widths[n,t['width']].add(w)
        if t['head']:
            for j,h in enumerate(features(hs[t['scan'],t['head']]['word'])):
                counts[n,('op',j,h)][w]+=1
    @lru_cache(None)
    def prob(n,k):
        c=counts[n,k]
        return c,20+c.total()
    @lru_cache(None)
    def candidates(n,x):
        return sorted(set().union(*(widths[n,j] for j in range(x-15,x+16))))
    @lru_cache(120000)
    def shared(u,v):
        return 2*(Counter(u.split())&Counter(v.split())).total()/(len(u.split())+len(v.split()))
    def predict(t,heads):
        n,l,r,w=t['length'],t['left'],t['right'],t['word']
        z=candidates(n,t['width'])
        fr=counts[n,()]
        total=fr.total()
        freq=[fr[v]/total for v in z]
        def cond(k,prior):
            c,b=prob(n,k)
            return [(c.get(v,0)+20*p)/b for v,p in zip(z,prior)]
        a=cond((l,None),freq)
        b=cond((None,r),freq)
        base=cond((l,r),[(i+j)/2 for i,j in zip(a,b)])
        scores=dict(freq=freq,flank=base)
        opening=heads['own']
        scores['echo']=[q*(1+shared(opening,v)) for v,q in zip(z,base)]
        for label,h in heads.items():
            if h:
                parts=[cond(('op',j,ht),freq) for j,ht in enumerate(features(h))]
                scores[label]=[q*sum(u)/(5*p) for u,q,p in zip(zip(*parts),base,freq)]
        result=dict(pool=len(z),available=int(w in z),echoed=int(w==opening))
        for label in ('freq','flank','echo',*heads):
            if label not in scores:
                result[label]=result[label+'_log']=result[label+'_guess']=''
                continue
            arr=scores[label]
            best=max(arr,default=0)
            winners=[v for v,p in zip(z,arr) if best-p<1e-14]
            result[label]=int(w in winners)/max(1,len(winners))
            result[label+'_log']=round(log2(arr[z.index(w)]/sum(arr)),8) if w in z else ''
            result[label+'_guess']='|'.join(winners)
        return result
    return predict
def main():
    out=[]
    for mode in ('book','px'):
        hs,data=read(mode)
        starts=defaultdict(list)
        for (s,r),t in hs.items():
            if t['start']=='1':starts[s].append(r)
        for f in range(7):
            pred=fit(data,hs,f)
            for t in data:
                if not t['head'] or t['band']!=f:continue
                h,s,r=t['head'],t['scan'],t['row']
                i=starts[s].index(h)
                def word(j):
                    return hs.get((s,j),{}).get('word','')
                before=starts[s][i-1] if i else 0
                after=starts[s][i+1] if i<len(starts[s])-1 else 0
                assert not after or after>r
                heads=dict(own=word(h),prior=word(before),next=word(after),near=word(r-1) if r-1>h else '',later=word(r+1),same=word(r))
                out.append(dict(t,opening=heads['own'],prior_row=before,next_row=after,**pred(t,heads)))
            print(mode,f,len(out),flush=True)
    write(OUT/'predictions.tsv',out)
if __name__=='__main__':main()
