from ..model import book,rows,write,table,HERE,RESERVE,PARTS,fold
from ..switch14.predict import leaf
from ..distances.find import full,gap,ROOT
from itertools import groupby,pairwise,product
from hashlib import sha256
from collections import Counter,defaultdict
import csv
D=HERE/'prefix17'
SHA='939103ddce9c26e8d4ac1c01b12daf379e07982964edc9e6bc63dc3271a236e2'
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition16')
def band(s):
    if s in RESERVE:return 0
    if leaf(s) in {leaf(x) for x in RESERVE}:return -1
    return fold(leaf(s))
def width(u):
    return max(a.box[2] for a in u)-min(a.box[0] for a in u)
def box(u):
    return ' '.join(str(f(a.box[i] for a in u)) for i,f in enumerate((min,min,max,max)))
def gather(ps):
    g=[]
    triples=[]
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130} or not 3<=s<=206 or band(s)<0:continue
        p=ps[s-1]
        for r in rr:
            if r.kind!='line' or r.bad or r.unsure or r.n in p.get('detachedRows',[]):continue
            n=0
            for _,items in groupby(r.sites,key=lambda a:a.seg):
                u=list(items)
                d=[999]+[gap(a,b) for a,b in pairwise(u)]
                w=tuple(full(a) if a.codes else None for a in u)
                for i in range(1,len(u)-2):
                    if w[i:i+2]==('G1','G87') and all(w[i-1:i+3]):
                        triples.append(dict(scan=s,row=r.n,band=band(s),ink=u[i].ink,left=w[i-1],after=w[i+2],before=d[i],inside=d[i+1],following=d[i+2],box=box(u[i-1:i+3]),trial=' '.join(p['evidence'][a.idx][0] for a in u[i-1:i+2])))
                for k in (15,10,20,'book'):
                    cuts=[i for i in range(1,len(u)) if (p['evidence'][u[i-1].idx][0]=='space' if k=='book' else d[i]>=k)]
                    for a,b in pairwise(cuts):
                        if not all(w[a-1:b+1]) or not all(-25<=v<=150 for v in d[a:b+1]):continue
                        m=2 if w[a:a+2]==('G1','G87') else int(w[a]=='G87')
                        h=a+m
                        if b-h<2 or w[h] in ('G1','G87'):continue
                        g.append(dict(k=k,scan=s,folio=p['label'],row=r.n,band=band(s),third=(2*n+a+b)*3//(2*len(r.sites)),first=u[a].ink,end=u[b-1].ink,start=u[h].ink,
                            left=w[a-1],right=w[b],head=m,rest=' '.join(w[h:b]),sites=b-h,px=width(u[h:b]),gaps=' '.join(map(str,d[a:b+1])),
                            previous=u[a-1].ink,following=u[b].ink,box=box(u[a-1:b+1])))
                n+=len(u)
    write(D/'groups.tsv',g)
    write(D/'triples.tsv',triples)
    used={z['scan'] for z in g+triples}
    with open(ROOT/'analysis/dictionary/10-review/corpus/sources.csv') as f:
        write(D/'sources.tsv',[dict(t,local=str(ROOT/t['file'])) for t in csv.DictReader(f) if int(t['order']) in used])
def main():
    gather(edition())
if __name__=='__main__':main()
