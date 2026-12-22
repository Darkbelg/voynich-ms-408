"""Blind to marks when forming row profiles and choosing interior windows."""
from ..model import book,HERE,RESERVE,rows,table,write
from ..distances.find import gap,full,ROOT
from ..switch14.predict import leaf
from collections import Counter,defaultdict
from hashlib import sha256
from statistics import mean,median
from math import log2
from itertools import chain
import csv
OUT=HERE/'brackets17'
DIGEST='939103ddce9c26e8d4ac1c01b12daf379e07982964edc9e6bc63dc3271a236e2'
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==DIGEST:return book()
    from ..carry.previous import pages
    return pages('edition16')
def star_map():
    stars=set()
    bad=set()
    scans=set()
    for t in table(HERE/'succession/alignment.tsv'):
        s=int(t['scan'])
        scans.add(s)
        vals={int(t[k]) for k in ('row','first','three')}
        if len(vals)==1 and 0 not in vals and float(t['extra_distance'])>15:
            stars.add((s,int(t['row'])))
        else:
            bad.update((s,n) for n in vals)
            if float(t['extra_distance'])<=15:bad.add((s,int(t['alternate'])))
            for k in ('first','three'):
                if float(t[k+'_extra'])<=15:bad.add((s,int(t[k+'_other'])))
    return scans,stars,bad
def box(u):
    return ' '.join(str(f(a.box[i] for a in u)) for i,f in enumerate((min,min,max,max)))
def collect():
    ps=edition()
    scans,stars,bad=star_map()
    valid={(s,r.n):r.sites for s,q in rows(ps).items() if s in scans for r in q if
        not r.bad and not r.unsure and r.kind=='line' and len(set(a.seg for a in r.sites))==1 and
        (s,r.n) not in bad and len(r.sites)>=11}
    samples=[(s,int((s,n) in stars),u[3:11]) for (s,n),u in valid.items() if all(a.codes for a in u[:11]) and s not in RESERVE]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        paths={int(t['order']):dict(t,local=str(ROOT/t['file'])) for t in csv.DictReader(f) if int(t['order']) in scans}
    write(OUT/'sources.tsv',list(paths.values()))
    out=[]
    for s in sorted(scans):
        fit=[(j,g) for h,j,g in samples if leaf(h)!=leaf(s)]
        counts=[Counter(full(a) for j,g in fit if j==v for a in g) for v in (0,1)]
        m=len(set(counts[0])|set(counts[1]))
        def score(g,mask):
            return sum(log2((counts[1][full(a)]+1)/(counts[0][full(a)]+1)*(counts[0].total()+m)/(counts[1].total()+m))
                for a in g if not (mask and a.codes in ((3,),(4,),(6,),(7,))))
        for (h,n),u in valid.items():
            if h!=s:continue
            for i in [0,*range(11,len(u)-10)]:
                prev=u[:i] if i else valid.get((s,n-1),[])
                if not prev:continue
                l=prev[-11:]
                r=u[i:i+11]
                if not all(a.codes for a in l+r):continue
                d=gap(l[-1],r[0]) if i else 0
                if i and not -150<=d<=150:continue
                marks=[ps[s-1]['evidence'][a.idx] for a in (l+r)[:-1]]
                z=dict(scan=s,folio=paths[s]['yale_label'],panel='reserve' if s in RESERVE else 'fitted',kind='gap' if i else 'turn',row=n,
                    star=int((s,n) in stars),prior_star=int((s,n-1) in stars),i=i,length=len(u),ink=l[-1].ink,start=r[0].ink,
                    left=full(l[-1]),right=full(r[0]),initial=r[0].first,px=d,open=int(any(g=='open' for _,g,_ in marks)),
                    decision=marks[10][0],grade=marks[10][1],first=l[0].ink,last=r[-1].ink,
                    prior=box(l),next=box(r),forms=' '.join(map(full,l+r)))
                for mask in (False,True):
                    p='masked_' if mask else ''
                    a,b=score(l[:-3],mask),score(r[3:],mask)
                    z.update({p+'earlier':round(a,6),p+'later':round(b,6),p+'rise':round(b-a,6)})
                out.append(z)
    write(OUT/'windows.tsv',out)
    return out
if __name__=='__main__':collect()
