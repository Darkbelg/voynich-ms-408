"""Prediction inputs from edition 12. No photo decisions are used to select new test rows."""
from ..model import HERE,book,rows,table,write,RESERVE,PARTS,fold,training
from ..distances.find import full,gap
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import groupby
from math import log2
OUT=HERE/'hidden'
SHA='441698e2ba85591d0ff50ae3df0012e409cdc2ef45b4ec4c2be9093026fec0d4'
BAN=PARTS|{129,130}
NEW={87,101,124}
LEAVES={87,88,101,102,*range(121,127)}
TEST={(int(t['scan']),int(t['row'])) for t in table(HERE/'newfold/passages.tsv') if int(t['scan']) in NEW and t['test']=='straight'}
PACKETS={'reed':(87,[8,9]),'sedge':(87,[10,11]),'violet':(101,[1,2]),'iris':(101,[3,4]),'clover':(101,[6,7]),'daisy':(101,[8,9,10]),'fern':(124,[19,20]),'moss':(124,[21])}
assert len(TEST)==16 and TEST=={(s,n) for s,rr in PACKETS.values() for n in rr}

def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition12')
def valid(ps):
    return [r for s,rr in rows(ps).items() if s not in BAN and 3<=s<=206 for r in rr
            if r.kind=='line' and not r.bad and r.n not in ps[s-1].get('detachedRows',[])]
def train(s,f):
    return s not in RESERVE|LEAVES|BAN and fold(s)!=f
def cohort(r):
    if (r.s,r.n) in TEST:return 7
    if r.s in LEAVES:return -1
    return fold(r.s)
def box(sites):
    return ' '.join(str(f(a.box[j] for a in sites)) for j,f in enumerate((min,min,max,max)))
def form(a):return '+'.join(str(k) for k in a.codes) or '?'
def context(u,i):
    for n in (1,2,3):
        if i<n or i+n>len(u):break
        v=u[i-n:i+n]
        if v[0].seg!=v[-1].seg or not all(a.codes for a in v):break
        yield tuple(a.codes for a in v)
def turn(r):
    if not r.next or r.unsure or r.next.bad:return
    for side,x in [('L',r.sites[::-1]),('R',r.next.sites)]:
        for i,a in enumerate(x[:3]):
            if a.codes:yield side,i,a.codes
def build(rs):
    ct=defaultdict(Counter)
    end=[Counter(),Counter()]
    for r in rs:
        if not train(r.s,7):continue
        for k in turn(r):
            end[r.end][k]+=1
            end[r.end][k[:2]]+=1
        u=r.sites
        for i in range(1,len(u)):
            if u[i-1].seg!=u[i].seg:continue
            val=training(gap(u[i-1],u[i]))
            if val!=None:
                ct[()][val]+=1
                for k in context(u,i):ct[k][val]+=1
    return ct,end

def main():
    ps=edition()
    rs=valid(ps)
    test={(r.s,r.n):r for r in rs if (r.s,r.n) in TEST}
    assert set(test)==TEST
    for name in ['flanks','cupnumber']:
        assert not NEW&{int(t['scan']) for t in table(HERE/name/'observations.tsv')}
    ct,end=build(rs)
    sites,turns=[],[]
    for name,(s,rr) in PACKETS.items():
        areas=[]
        for n in rr:
            r=test[s,n]
            u=r.sites
            p=ps[s-1]
            reg=dict(area=name+str(n),photo=str(HERE.parents[2]/p['source']),rectangle=box(u))
            areas.append(reg)
            assert u[0].seg==u[-1].seg
            for i,a in enumerate(u,1):
                d,g,_=p['evidence'][a.idx]
                b=u[i] if i<len(u) else None
                scores=[]
                prob=ct[()][1]/ct[()].total()
                if b:
                    for k in context(u,i):
                        w=ct[k]
                        prob=(w[1]+5*prob)/(w.total()+5)
                        scores.append(round(prob,6))
                sites.append(dict(area=reg['area'],scan=s,folio=p['label'],row=n,ink=a.ink,part=a.part,box=box([a]),book=full(a),
                    base=form(a),after=b.ink if b else '',distance=gap(a,b) if b else '',old=a.reason or '-',trial=d,grade=g,
                    pair=scores[0] if scores else '',long=scores[-1] if scores else '',levels=len(scores)))
            if r.next:
                bits=Counter()
                for k in turn(r):
                    rate=[(c[k]+2)/(c[k[:2]]+40) for c in end]
                    z=log2(rate[1]/rate[0])
                    bits[k[0]]+=z
                    if k[1]==0:bits[k[0]+'1']=z
                turns.append(dict(scan=s,row=n,before=u[-1].ink,after=r.next.sites[0].ink,within=int((s,n+1) in TEST),layout=int(r.end),trial=d,grade=g,
                 **{k:round(bits[k],4) for k in ['L1','R1','L','R']},both=round(bits['L']+bits['R'],4)))
        (OUT/name).mkdir(exist_ok=True)
        write(OUT/name/'areas.tsv',areas)
    write(OUT/'sites.tsv',sites)
    write(OUT/'turns.tsv',turns)
    print(len(sites),len(turns))
if __name__=='__main__':main()
