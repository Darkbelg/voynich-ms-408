from ..model import HERE,book,rows,table,write,RESERVE,PARTS,fold
from ..switch14.predict import leaf
from ..distances.find import full,gap,ROOT
from ..hidden.predict import box
from itertools import groupby,pairwise
from hashlib import sha256
from collections import defaultdict, Counter
from statistics import mean,median
OUT=HERE/'restart18'
SHA='8bb07cb02765526c675485e4c4d8eca7b6bcf8d829ef6a3c31a29c08e1e7a121'
BAN=PARTS|{129,130}
NEW={15,18,55}
HELD={leaf(s) for s in RESERVE}
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition17')
def panel(s):
    if leaf(s) in HELD:return 0
    return fold(leaf(s))
def text(z):return ' '.join(z)
def bounds(u):return max(a.box[2] for a in u)-min(a.box[0] for a in u)
def eligible(r,p):
    return r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])
def extract(ps,mode):
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        p=ps[s-1]
        def dec(a):return p['evidence'][a.idx][:2]
        prev=None
        for r in rr:
            if not eligible(r,p):
                prev=None
                continue
            left=prev.sites[-1] if prev and prev.next is r else None
            role=('stop' if dec(left)[0]=='stop' else 'turn') if left else 'other'
            for seg,u in groupby(r.sites,key=lambda a:a.seg):
                u=list(u)
                w=[full(a) if a.codes else None for a in u]
                d=[None]+[gap(a,b) for a,b in pairwise(u)]
                cuts=[0]+[i for i in range(1,len(u)) if (dec(u[i-1])[0]=='space' if mode=='book' else d[i]>=15)]
                for i,j,k in zip(cuts,cuts[1:],cuts[2:]):
                    if j-i>7 or k-j>7 or not all(w[i:k+1]) or not all(-25<=v<=150 for v in d[i+1:k+1]):continue
                    a=u[i-1] if i else left
                    mark,strength=dec(a) if a else ('','')
                    yield dict(mode=mode,scan=s,folio=p['label'],band=panel(s),row=r.n,seg=seg,role=role if i==0 else 'other',before=mark,strength=strength,
                      prev=a.ink if a else '',first=u[i].ink,cut=u[j-1].ink,second=u[j].ink,last=u[k-1].ink,after=u[k].ink,left=full(a) if a and a.codes else '',right=w[k],
                      A=text(w[i:j]),B=text(w[j:k]),n=j-i,m=k-j,box=box(u[i:k]),inks=text([str(a.ink) for a in u[i:k]]),
                      gaps=text(list(map(str,d[i+1:k]))),middle=d[j],end=d[k],open=int(any(dec(a)[1]=='open' for a in u[i:k])),prior=int(any(str(a.idx) in p.get('priorTrial',{}) for a in u[i:k])))
                left=u[-1]
                role='join'
            prev=r
if __name__=='__main__':
    ps=edition()
    for mode in ('book','px'):
        data=list(extract(ps,mode))
        write(OUT/(mode+'.tsv'),data)
        print(mode,len(data),Counter(t['role'] for t in data if t['left']),Counter((t['role'],t['before']) for t in data if t['role']!='other' and t['left']))
