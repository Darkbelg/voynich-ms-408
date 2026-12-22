"""Recompute paired continuation forecasts from edition 17 in integer counts."""
from pathlib import Path
from collections import Counter, defaultdict
from hashlib import sha256
from math import log2
from itertools import pairwise
from fractions import Fraction
from functools import lru_cache
import sys
OUT=Path(__file__).resolve().parent
BOOK=OUT.parents[2]
sys.path.insert(0,str(BOOK))
from evidence.model import rows,table,write,book,PARTS
from evidence.carry17.base import panel
from evidence.switch14.predict import leaf
from evidence.distances.find import full, gap
DIGEST='8bb07cb02765526c675485e4c4d8eca7b6bcf8d829ef6a3c31a29c08e1e7a121'
TASKS=['freq','flank','stop','turn','join','other']
def frozen():
    if sha256((BOOK/'readings.js').read_bytes()).hexdigest()==DIGEST:
        return book()
    from evidence.carry.previous import pages
    return pages('edition17')
def extract():
    ps=frozen()
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130} or not 3<=s<=206:continue
        p=ps[s-1]
        def ok(r):
            return r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])
        def mark(x):return p['evidence'][x.idx][0]
        for j,r in enumerate(rr):
            if not ok(r):continue
            u=r.sites
            joined=[i for i in range(1,len(u)) if u[i-1].seg!=u[i].seg]
            prev=rr[j-1] if j and rr[j-1].next==r and ok(rr[j-1]) else None
            for b,d in pairwise([0]+joined+[len(u)]):
                for mode in ('book','px'):
                    bounds=[b]+[i for i in range(b+1,d) if (mark(u[i-1])=='space' if mode=='book' else gap(u[i-1],u[i])>=15)]
                    for a,h,t in zip(bounds,bounds[1:],bounds[2:]):
                        if h-a>7 or t-h>7:continue
                        if any(not x.codes for x in u[a:t+1]):continue
                        gaps=[gap(x,y) for x,y in pairwise(u[a:t+1])]
                        if min(gaps)<-25 or max(gaps)>150:continue
                        role='other'
                        left=u[a-1] if a else prev.sites[-1] if prev else None
                        if a==b:
                            if b:role='join'
                            elif left:role='stop' if mark(left)=='stop' else 'turn'
                        content=u[a:t]
                        bbox=[min(x.box[0] for x in content),min(x.box[1] for x in content),
                              max(x.box[2] for x in content),max(x.box[3] for x in content)]
                        yield dict(mode=mode,scan=s,row=r.n,band=panel(s),role=role,first=u[a].ink,
                                   middle=u[h-1].ink,last=u[t-1].ink,prior=left.ink if left else '',
                                   mark=mark(left) if left else '',left=full(left) if left and left.codes else '',
                                   right=full(u[t]),A=' '.join(map(full,u[a:h])),B=' '.join(map(full,u[h:t])),
                                   gaps=' '.join(map(str,gaps)),box=' '.join(map(str,bbox)))
def split_words(t):
    return tuple(tuple(t[name].split()) for name in ('A','B'))
def prior_data(samples):
    counts=defaultdict(Counter)
    lengths=Counter()
    for t in samples:
        pair=split_words(t)
        lengths[tuple(map(len,pair))]+=1
        for i,w in enumerate(pair):
            side=t[['left','right'][i]]
            k=i,len(w)
            counts[k,None][w]+=1
            if side:counts[k,side][w]+=1
            counts[k,t['role']][w]+=1
    @lru_cache(None)
    def total(k,context):
        return counts[k,context].total()
    def masses(k,side,task):
        f=total(k,None); C=total(k,side)
        if task=='freq':return (1,0,0,f)
        if task=='flank':return (20,f,0,f*(C+20))
        return (400,20*f,f*(C+20),f*(C+20)*(total(k,task)+20))
    def entries(k,side,task,wts,w):
        return sum(a*counts[k,c][w] for a,c in zip(wts,(None,side,task)) if a)
    @lru_cache(None)
    def top(k,side,task):
        wts=masses(k,side,task)
        best={}
        for w in counts[k,None]:
            v=entries(k,side,task,wts,w)
            for head in (None,w[0]):
                v0,n0,m0=best.get(head,(0,0,0))
                best[head]=(max(v,v0),n0*(v0>=v)+(v>=v0),m0+v)
        assert best[None][2]==wts[3]
        return best
    def forecast(s):
        w=split_words(s); cut=len(w[0]); n=cut+len(w[1])
        sides=s['left'],s['right']
        given=dict(mode=s['mode'],scan=s['scan'],row=s['row'],first=s['first'],role=s['role'],band=s['band'],mark=s['mark'])
        candidates=range(max(1,n-7),min(7,n-1)+1)
        def cutout(alts):
            hi=max(alts.values())
            choices=[str(j) for j in alts if alts[j]==hi]
            return (' '.join(choices),float(hi>0 and alts[cut]==hi)/len(choices))
        cp=dict(given,cut=cut)
        gaps=list(map(int,s['gaps'].split()))
        cp['max_at'],cp['max_hit']=cutout({j:gaps[j-1]+26 for j in candidates})
        cp['len_at'],cp['len_hit']=cutout({j:lengths[j,n-j] for j in candidates})
        guessed={}
        for task in TASKS:
            scores={}
            for j in candidates:
                prob=Fraction(lengths[j,n-j])
                for i,group in enumerate(((w[0]+w[1])[:j],(w[0]+w[1])[j:])):
                    k=i,len(group)
                    a=masses(k,sides[i],task)
                    mass=entries(k,sides[i],task,a,group)
                    prob*=Fraction(mass,a[3])
                    if j==cut:
                        best=top(k,sides[i],task)
                        for supply in (False,True):
                            hi,ties,sub=best.get(group[0] if supply else None,(0,1,1))
                            guessed[task,i,supply]=(float(mass>0 and mass==hi)/ties,log2(mass/sub) if mass else '')
                scores[j]=prob
            cp[task+'_coverage']=int(max(scores.values())>0)
            cp[task+'_at'],cp[task+'_hit']=cutout(scores)
        preds=[]
        for supply in (False,True):
            pred=dict(given,supply=int(supply))
            for task in TASKS:
                joint=1; log=0
                for i,name in enumerate(('A','B')):
                    h,l=guessed[task,i,supply]
                    joint*=h
                    if l!='' and log!='':log+=l
                    else:log=''
                    pred[task+name]=h;pred[task+name+'log']=l
                pred[task+'AB']=joint;pred[task+'ABlog']=log
            preds.append(pred)
        return cp,preds
    return forecast
def main():
    allpairs=list(extract())
    write(OUT/'extracted.tsv',allpairs)
    print(Counter((s['mode'],s['role'],bool(s['left'])) for s in allpairs),flush=True)
    preds=[];splits=[]
    for mode in ('book','px'):
        data=[t for t in allpairs if t['mode']==mode]
        for fold in range(7):
            train=[t for t in data if t['band'] not in (0,fold)]
            tests=[t for t in data if t['band']==fold and t['role']!='other' and t['left']]
            assert not ({leaf(t['scan']) for t in train}&{leaf(t['scan']) for t in tests})
            model=prior_data(train)
            for t in tests:
                cp,pp=model(t)
                preds.extend(pp);splits.append(cp)
            print(mode,fold,len(train),len(tests),flush=True)
    write(OUT/'scores.tsv',preds)
    write(OUT/'cuts.tsv',splits)
if __name__=='__main__':main()

