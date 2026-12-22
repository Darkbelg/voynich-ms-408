"""Form packets without supplying the reader with the catalogue identifications."""
from ..model import HERE,book,rows,write,RESERVE,PARTS
import random
from collections import defaultdict
from itertools import groupby
OUT=HERE/'pockets'
EXCLUDE=PARTS|{129,130}
class Event:
    def __init__(self,r,i):
        self.row=r
        self.i=i
        self.s=r.s
        self.left,self.site,self.right=r.sites[i-1:i+2]
        self.a=self.site.box[0]-self.left.box[2]
        self.b=self.right.box[0]-self.site.box[2]
        self.ink=self.site.ink
        self.L=tuple(x.codes for x in r.sites[max(0,i-5):i-1] if x.seg==self.site.seg)[::-1]
        self.R=tuple(x.codes for x in r.sites[i+2:i+4] if x.seg==self.site.seg)
    @property
    def focus(self):
        return self.left.codes==(64,) and (self.a>=15 or (self.right.codes==(3,) and 10<=self.a and self.a>=self.b))
    def rank(self,c):
        from itertools import takewhile
        common=sum(1 for _ in takewhile(lambda p:p[0]==p[1] and p[0],zip(self.L,c.L)))
        return common,self.R[:1]==c.R[:1],-abs(self.i-c.i),-abs(self.row.n-c.row.n),-c.ink

def events(rs):
    for s,rr in rs.items():
        if s in EXCLUDE:continue
        for r in rr:
            if r.kind!='line' or r.bad:continue
            for i,t in enumerate(r.sites):
                if t.codes!=(75,) or not i or i+1==len(r.sites):continue
                a,b=r.sites[i-1],r.sites[i+1]
                if a.codes and b.codes and a.seg==b.seg:yield Event(r,i)
def packets():
    ps=book()
    rs=rows(ps)
    all_events=list(events(rs))
    by=defaultdict(list)
    output=[]
    names={}
    for k,scans in dict(first=[10,31,57,90],plant=[91,92,102,109],root=[110,118,119,120],bath=[138,139,143,148,153],end=[162,186,197,203]).items():
        names.update({s:k for s in scans})
    taken=set()
    def add(name,s,r,i,j,kind,target,control=''):
        part=r.sites[i:j]
        assert not {t.ink for t in part}&taken
        taken.update(t.ink for t in part)
        by[name].append((s,part))
        output.append(dict(batch=name,kind=kind,scan=s,row=r.n,target=target,control=control,start=part[0].ink,end=part[-1].ink,
                           reserve=int(s in RESERVE),local=str(HERE.parents[2]/ps[s-1]['source']),yale=ps[s-1]['yale']))
    foc=[e for e in all_events if e.focus]
    assert len(foc)==23
    for e in foc:
        add(names[e.s],e.s,e.row,max(0,e.i-2),e.i+3,'test',e.ink)
    for e in foc:
        controls=[c for c in all_events if c.s==e.s and c.a<=6 and c.left.codes==(64,) and c.right.codes==e.right.codes and not
            {t.ink for t in c.row.sites[max(0,c.i-2):c.i+3]}&taken]
        if controls:
            c=max(controls,key=e.rank)
            add(names[e.s],e.s,c.row,max(0,c.i-2),c.i+3,'control',c.ink,e.ink)
    for name,ids in dict(short=[136050029,137003016,137013024],long=[201008015,201017001,201025009,203012005],ring=[189008031,189002028,190038025]).items():
        for start in ids:
            s=start//1000000
            r,i=next((r,i) for r in rs[s] for i,t in enumerate(r.sites) if t.ink==start)
            add(name,s,r,max(0,i-1),i+9,'different',start)
    for k,x in by.items():
        random.Random(408).shuffle(x)
        batch=OUT/k
        batch.mkdir(exist_ok=True)
        rr=[dict(file=ps[s-1]['source'],ink=t.ink,box=' '.join(map(str,t.box))) for s,part in x for t in part]
        print(k,len(rr))
        write(batch/'locations.tsv',rr)
    write(OUT/'selection.tsv',output)
    write(OUT/'adjacent'/'locations.tsv',[dict(file=ps[188]['source'],ink=t.ink,box=' '.join(map(str,t.box)))
        for t in next(r for r in rs[189] if r.n==8).sites[25:47]])
if __name__=='__main__':packets()
