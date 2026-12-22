"""Edition 15. Predict which last group goes with which opening."""
from pathlib import Path
import sys,hashlib,itertools,re
from collections import Counter,defaultdict
from statistics import mean
from fractions import Fraction as F
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.model import HERE,book,rows,table,write
from evidence.hier15.search import groups,related

def source():
    if hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()=='bedd8e317e097f00df8dfe046aa95c1e11b52178ef5792814b53e7e57b46ac78':return book()
    from evidence.carry.previous import pages
    return pages('edition15')

def key(g):
    return tuple(tuple(m[2] or m[1] for m in a.ms) if a.codes else () for a in g)

def box(g):
    return tuple(f(a.box[i] for a in g) for i,f in enumerate((min,min,max,max)))

def words(x):
    return ' '.join('+'.join(a) or '?' for a in x)

def breaks(r,p,mode):
    if mode.startswith('px'):
        return [i for i in range(1,len(r.sites)) if r.sites[i].box[0]-r.sites[i-1].box[2]>=int(mode[2:])]
    return [i for i,a in enumerate(r.sites[:-1],1) if p['evidence'][a.idx][0]=='space']

def edge(r,p,mode,last):
    u=r.sites[::-1] if last else r.sites
    cuts=breaks(r,p,mode)
    if last:cuts=[len(u)-x for x in cuts[::-1]]
    if not cuts:return
    i,j=0,cuts[0]
    if mode=='inner':
        if len(cuts)<2:return
        i,j=cuts[:2]
    if mode=='larger':j+=1
    if mode=='smaller' or mode==('shortend' if last else 'shortstart'):j-=1
    if i>=j or j>=len(u):return
    g=u[i:j][::-1] if last else u[i:j]
    return g

class Block:
    def __init__(self,p,records,mode,kind,r,t):
        self.p=p
        self.leaf=re.search(r'[0-9]+',p['label']).group(0)
        self.mode,self.kind=mode,kind
        self.opening,self.closing=records[r],records[t-1]
        self.r,self.t,self.s=r,t,p['scan']
        self.a=edge(self.opening,p,mode,False)
        self.b=edge(self.closing,p,mode,True)
        self.valid=bool(self.a and self.b and all(a.codes for a in self.a+self.b))
        if not self.valid:return
        self.x=key(self.a)
        self.y=key(self.b)
        self.l=len(self.x)
        self.m=len(self.y)
        self.endwidth=box(self.b)[2]-box(self.b)[0]
        self.echo=related(self.x,self.y)
        self.open=any(p['evidence'][a.idx][1]=='open' for a in self.a[:-1]+self.b[:-1])
        self.inner=[]
        for n in range(r,t):
            for g in groups(records[n],p):
                if g.valid and not set(g.s).intersection(self.a+self.b):
                    self.inner.append(key(g.s))
        self.duplicate=any(z in self.inner for z in [self.x,self.y])
        self.inner_echo=any(related(z,g) for z in (self.x,self.y) for g in self.inner)
        self.gaps=(self.opening.sites[len(self.a)].box[0]-self.a[-1].box[2],
                    self.b[0].box[0]-self.closing.sites[-len(self.b)-1].box[2]) if mode!='inner' else None
        self.rowlen=len(self.closing.sites)
        self.openlen=len(self.opening.sites)

    def desc(self):
        D=dict(scan=self.s,folio=self.p['label'],sample=self.sample,kind=self.kind,row=self.r,endrow=self.t-1,mode=self.mode,
            size=self.t-self.r,opening_size=self.openlen,closing_size=self.rowlen,
            echo=int(self.echo),duplicate=int(self.duplicate),inner_echo=int(self.inner_echo),unresolved=int(self.open))
        for k,r,g in [('a',self.opening,self.a),('b',self.closing,self.b)]:
            if k=='a':prev,next=g[-1],r.sites[r.sites.index(g[-1])+1]
            else:prev,next=r.sites[r.sites.index(g[0])-1],g[0]
            D.update({k:words(key(g)),k+'_n':len(g),k+'_ink':' '.join(str(a.ink) for a in g),
                k+'_box':' '.join(map(str,box(g))),k+'_gap':next.box[0]-prev.box[2],k+'_grade':self.p['evidence'][prev.idx][1]})
        D.update(trial=self.p['evidence'][self.b[-1].idx][0],local=str(HERE.parents[2]/self.p['source']),yale=self.p['yale'])
        return D

def collect(ps):
    raw=list(table(HERE/'direct15/turns.tsv'))
    stable={(int(z['scan']),int(z['row'])) for z in table(HERE/'succession/stable.tsv')}
    stars={k:int(z['star']) for z in raw if (k:=(int(z['scan']),int(z['row']))) in stable}
    samples={int(z['scan']):z['sample'] for z in raw}
    allstars={(int(z['scan']),int(z['row'])) for z in raw if z['star']=='1'}
    records=rows([p for p in ps if p['scan'] in samples])
    out=[]
    for s,rr in records.items():
        p=ps[s-1]
        g={r.n:r for r in rr if r.kind=='line' and not r.bad and not r.unsure
            and r.n not in p.get('detachedRows',[]) and len({a.seg for a in r.sites})==1}
        for r,t in itertools.combinations(sorted(g),2):
            if t-r<2:continue
            if (s,r) not in stable or (s,t) not in stable or stars[s,r]!=stars[s,t]:continue
            if any((s,n) in allstars or n not in g for n in range(r+1,t)):continue
            if any(g[n].next is not g[n+1] for n in range(r,t)):continue
            if not stars[s,r] and any((s,n) not in stable for n in range(r+1,t)):continue
            for mode in ('book','px15','px20','larger','smaller','inner','shortstart','shortend'):
                b=Block(p,g,mode,'star' if stars[s,r] else 'unmarked',r,t)
                if not b.valid:continue
                b.sample=samples[s]
                b.clean=all((s,n) in stable for n in range(r,t+1))
                out.append(b)
    return out

def overlap(x,y):
    return F(2*sum((Counter(x)&Counter(y)).values()),len(x)+len(y)) if x and y else F(0)
def pairs(data):
    for a,b in itertools.combinations(data,2):
        if a.s==b.s and a.t<=b.r and a.mode==b.mode and a.kind==b.kind:
            yield a,b

def diff(a,b,fn):
    return fn(a.x,a.y)+fn(b.x,b.y)-fn(a.x,b.y)-fn(b.x,a.y)

def features(x,y):
    # As in syntax/order.py, differences between groups within a page remove marginal effects.
    d=Counter(x)
    d.subtract(y)
    return {k:v for k,v in d.items() if v}
def assoc(a,b):
    return {(i,j):p*q for i,p in features(a.x,b.x).items() for j,q in features(a.y,b.y).items()}

def strong(a,b):
    return all(not z for z in [a.open,b.open,a.duplicate,b.duplicate,related(a.x,a.y),related(a.x,b.y),related(b.x,a.y),related(b.x,b.y)])
def scores(d,kind):
    # Keep controls and stars on the same fit. Evaluate within matched-size last groups.
    train=defaultdict(Counter)
    for a,b in pairs([v for v in d if v.kind=='star' and v.sample=='fit']):
        if a.m==b.m:train[a.leaf].update(assoc(a,b))
    allcounts=Counter()
    for c in train.values():allcounts.update(c)
    for a,b in pairs([v for v in d if v.kind==kind]):
        if a.m!=b.m:continue
        pos=diff(a,b,overlap)
        pos2=diff(a,b,lambda x,y:overlap(tuple(zip(x,x[1:])),tuple(zip(y,y[1:]))))
        motif=diff(a,b,lambda x,y:int(any(t==s for t in zip(x,x[1:],x[2:]) for s in zip(y,y[1:],y[2:]))))
        z=assoc(a,b)
        yield dict(scan=a.s,sample=a.sample,kind=a.kind,mode=a.mode,start=a.r,end=a.t-1,other=b.r,other_end=b.t-1,
            first=a.a[0].ink,last=a.b[-1].ink,other_first=b.a[0].ink,other_last=b.b[-1].ink,
            length=a.m,width_difference=abs(a.endwidth-b.endwidth),size_difference=abs(a.t-a.r-b.t+b.r),
            opening_length=abs(a.l-b.l),open_line=abs(a.openlen-b.openlen),end_line=abs(a.rowlen-b.rowlen),
            clean=int(a.clean and b.clean),distinct=int(strong(a,b)),
            interior=int(not (a.inner_echo or b.inner_echo)),
            gap_min=min(a.gaps+b.gaps) if a.gaps else '',
            exact=diff(a,b,lambda x,y:x==y),
            shared=str(pos),bigram=str(pos2),triple=motif,
            first_site=diff(a,b,lambda x,y:x[0]==y[0]),last_site=diff(a,b,lambda x,y:x[-1]==y[-1]),
            paired=sum(v*(allcounts[k]-train[a.leaf][k]) for k,v in z.items()))

def calc(hdr,rows):
    for feature in ('exact','shared','bigram','triple','first_site','last_site','paired'):
        c=Counter()
        by=defaultdict(list)
        for t in rows:
            x=F(t[feature])
            v=(x>0)-(x<0)
            c[v]+=1
            by[t['scan']].append((v+1)/2)
        yield dict(**hdr,feature=feature,pairs=len(rows),scans=len(by),wins=c[1],ties=c[0],losses=c[-1],
            rate=round((c[1]+.5*c[0])/len(rows),5) if rows else '',
            scan_rate=round(mean(mean(v) for v in by.values()),5) if by else '')

def independent(data):
    used=set()
    for t in sorted(data,key=lambda a:(a['width_difference'],a['size_difference'],a['start'],a['other'])):
        slots={(t['scan'],r) for s,e in [('start','end'),('other','other_end')] for r in range(t[s],t[e]+1)}
        if slots.isdisjoint(used):
            used.update(slots)
            yield t

def panels(data):
    for kind in ['star','unmarked']:
        for sample in ['all','fit','check']:
            u=[t for t in data if t['kind']==kind and (sample=='all' or t['sample']==sample)]
            for mode in ('book','px15','px20','larger','smaller','inner','shortstart','shortend'):
                v=[t for t in u if t['mode']==mode]
                anchor={(t['start'],t['other'],t['scan']) for t in u if t['mode']=='book'}
                cases={'all':v}
                if mode=='book':
                    cases.update({
                     'same_open_length':[t for t in v if not t['opening_length']],
                     'same_lines':[t for t in v if not t['size_difference']],
                     'both_line_lengths':[t for t in v if max(t['open_line'],t['end_line'])<=5],
                     'clear':[t for t in v if t['clean']],
                     'wide':[t for t in v if t['gap_min']>=15],
                     'distinct':[t for t in v if t['distinct']],
                     'no_echo':[t for t in v if t['interior'] and t['distinct']],
                     'width20':[t for t in v if t['width_difference']<=20],
                     'width20_distinct':[t for t in v if t['width_difference']<=20 and t['distinct']],
                     'width20_same_lines':[t for t in v if t['width_difference']<=20 and not t['size_difference']],
                     'independent':list(independent(v))})
                else:
                    v2=[t for t in v if (t['start'],t['other'],t['scan']) in anchor]
                    existing={(t['start'],t['other'],t['scan']) for t in v2}
                    cases.update({'same':v2,'same_book':[t for t in u if t['mode']=='book' and (t['start'],t['other'],t['scan']) in existing]})
                for k,s in cases.items():
                    yield from calc(dict(kind=kind,sample=sample,mode=mode,subset=k),s)

def controls(data):
    # Match pairs of star spans to nonoverlapping pairs from the same scan.
    h=[t for t in data if t['mode']=='book']
    def slots(t):
        return {(t['scan'],r) for s,e in [('start','end'),('other','other_end')] for r in range(t[s],t[e]+1)}
    def duration(t):return sorted([t['end']-t['start'],t['other_end']-t['other']])
    def distance(t,u):return sum(abs(x-y) for x,y in zip(duration(t),duration(u)))
    choices=[(a,b) for a in h if a['kind']=='star' for b in h if b['kind']=='unmarked'
            and a['scan']==b['scan'] and a['length']==b['length'] and slots(a).isdisjoint(slots(b))]
    used=set()
    for a,b in sorted(choices,key=lambda p:(distance(*p),max(t['width_difference'] for t in p),p[0]['start'],p[1]['start'])):
        both=slots(a)|slots(b)
        if not both.isdisjoint(used):continue
        used.update(both)
        yield dict(scan=a['scan'],sample=a['sample'],length=a['length'],duration_distance=distance(a,b),
                  **{k+'_'+key:t[key] for k,t in [('star',a),('unmarked',b)] for key in ('start','end','other','other_end','width_difference','shared','bigram','paired')})

def main():
    data=collect(source())
    write(OUT/'blocks.tsv',[dict(b.desc(),clean=int(b.clean)) for b in data])
    print(Counter((a.mode,a.kind) for a in data))
    allpairs=[t for mode in ('book','px15','px20','larger','smaller','inner','shortstart','shortend') for kind in ['star','unmarked']
              for t in scores([a for a in data if a.mode==mode],kind)]
    write(OUT/'pairs.tsv',allpairs)
    write(OUT/'scores.tsv',list(panels(allpairs)))
    ind=[t for kind in ['star','unmarked'] for t in independent([z for z in allpairs if z['kind']==kind and z['mode']=='book'])]
    write(OUT/'independent.tsv',ind)
    write(OUT/'controls.tsv',list(controls(allpairs)))
if __name__=='__main__':main()
