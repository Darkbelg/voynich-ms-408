"""Look for expression restarts with a masked initial. No space label is used."""
from collections import Counter,defaultdict
from statistics import mean
from math import log2
from itertools import product
from ..model import book,rows,write,fold,HERE,PARTS,RESERVE,trans
OUT=HERE/'pivot'
OMIT=PARTS|{129,130}
POOLED={(7,):(3,),(6,):(4,),(5,):(2,)}
def collect(ps):
    for scan,rr in rows(ps).items():
        if scan in OMIT:continue
        for r in rr:
            if not trans(r):continue
            u=r.next
            k='opening' if r.end else 'ordinary'
            if len(r.sites)>=5 and len(u.sites)>=6:
                l,q=r.sites[-5:],u.sites[:6]
                if l[0].seg==l[-1].seg and q[0].seg==q[-1].seg:
                    yield u,k,0,l,q
            for i,a in enumerate(u.sites):
                if i<3 or i+5>=len(u.sites) or a.codes not in ((7,),(3,)):continue
                l,q=u.sites[max(0,i-5):i],u.sites[i:i+6]
                if l[-3].seg==q[-1].seg:yield u,k,i,l,q

def pool(c,j):
    return POOLED.get(c,c) if j else c
def feats(l,q,j):
    return [(i,pool(a.codes,j)) for i,a in enumerate(l+q[1:])]
def eligible(l,q):
    return len(l)==5 and l[0].seg==l[-1].seg and all(t.codes for t in l+q)
def train(z,omit,j):
    train=[Counter(),Counter()]
    for u,k,i,l,q in z:
        if i or fold(u.s) in (0,omit) or not eligible(l,q):continue
        c=train[int(k=='opening')]
        c.update(feats(l,q,j))
        c[None]+=1
    a,b=train
    def score(l,q):
        # two observations in each of 20 nominal classes, constant offsets cancel in each ranking
        v=[log2((b[f]+2)/(b[None]+40)/((a[f]+2)/(a[None]+40))) for f in feats(l,q,j)]
        return (round(sum(v[:5]),7),round(sum(v[5:]),7))
    return score

def measure(ps,z,f):
    scores=[train(z,f,j) for j in (0,1)]
    for u,k,i,l,q in z:
        if fold(u.s)!=f:continue
        p=ps[u.s-1]
        a=q[0]
        d=a.box[0]-l[-1].box[2] if i else None
        wid='edge' if i==0 else 'wide' if 20<=d<=150 else 'close' if -25<=d<=6 else 'mid' if 6<d<20 else 'other'
        out=dict(scan=u.s,folio=p['label'],row=u.n,condition=k,offset=i,initial=a.first or 0,ink=a.ink,previous=l[-1].ink,prev=l[-1].last or 0,gap=d,width=wid,box=' '.join(map(str,a.box)),start=l[0].ink,end=q[-1].ink)
        for label,model in zip(['','pool_'],scores):
            left,right=model(l,q) if eligible(l,q) else ('','')
            out[label+'left']=left
            out[label+'right']=right
            out[label+'joint']=round(left+right,7) if left!='' else ''
        yield out

def compare(name,observations,match,ispos):
    pairs=defaultdict(lambda:[[],[]])
    for t in observations:
        if t['left']!='':pairs[tuple(t[m] for m in match)][int(ispos(t))].append(t)
    for score in ['left','right','joint','pool_left','pool_right','pool_joint']:
        d=defaultdict(list)
        for key,(a,b) in pairs.items():
            for x,y in product(a,b):
                diff=round(y[score]-x[score],7)
                d[x['scan']].append(1 if diff>0 else 0 if diff<0 else .5)
        v=[t for w in d.values() for t in w]
        yield dict(test=name,match='+'.join(match),score=score,scans=len(d),pairs=len(v),win=v.count(1),tie=v.count(.5),loss=v.count(0),
                   pct=round(100*mean(v),2) if v else '',page_pct=round(100*mean(map(mean,d.values())),2) if d else '')
def summarize(ts):
    edges=[t for t in ts if not t['offset']]
    def first(t):return t['condition']=='opening'
    def seven(t):return t['initial']==7
    yield from compare('edge',edges,['scan'],first)
    for name,codes in [('either',(3,7)),('shafts',(3,)),('return',(7,))]:
        yield from compare(name,[t for t in edges if t['initial'] in codes],['scan','initial'],first)
    for kind in ('ordinary','opening'):
        internal=[t for t in ts if t['offset'] and t['condition']==kind]
        for m in (['scan'],['scan','row'],['scan','prev']):
            for width in ('wide','all'):
                yield from compare(kind+'_'+width,[t for t in internal if width=='all' or t['width']==width],m,seven)
def main(reserve):
    ps=book()
    z=list(collect(ps))
    tt=[t for f in ([0] if reserve else range(1,7)) for t in measure(ps,z,f)]
    label='reserve' if reserve else 'dev'
    write(OUT/(label+'-sites.tsv'),tt)
    write(OUT/(label+'-pairs.tsv'),list(summarize(tt)))
    widths=[]
    for k in ('ordinary','opening'):
        for code in (7,3):
            s=[t for t in tt if t['initial']==code and t['condition']==k and t['offset']]
            for ok in (False,True):
                c=Counter(t['width'] for t in s if not ok or t['left']!='')
                widths.append(dict(condition=k,code=code,firm=int(ok),total=sum(c.values()),**{w:c[w] for w in ['close','mid','wide','other']}))
    write(OUT/(label+'-gaps.tsv'),widths)
if __name__=='__main__':
    import sys
    main('--reserve' in sys.argv)
