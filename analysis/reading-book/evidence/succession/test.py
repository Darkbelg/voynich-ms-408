"""Rank the second free cup and double loop with a rule fixed on other questions."""
from .prepare import *
from ..progression.test import spots

def bit(a):
    return int(a.codes==(64,))-int(a.codes==(296,))
def sign(x):
    return (x>0)-(x<0)
def extract(ps,widths=(15,10,20)):
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130} or not 3<=s<=206:continue
        p=ps[s-1]
        ok=[r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[]) for r in rr]
        ends=[p['evidence'][r.sites[-1].idx][0]=='stop' for r in rr]
        for q,r in enumerate(rr):
            if not ok[q]:continue
            inner=int(q>0 and q+1<len(rr) and ok[q-1] and ok[q+1] and rr[q-1].next is r and r.next is rr[q+1] and not ends[q-1] and not ends[q])
            u=r.sites
            idx={a.ink:i for i,a in enumerate(u)}
            d=[999]+[gap(a,b) if a.seg==b.seg else 999 for a,b in zip(u,u[1:])]
            for w in widths:
                prior={}
                for t in spots(r,{},w):
                    if not t['stem'] or not t['triple']:continue
                    i,j=idx[t['ink']],idx[t['first']]
                    def block(x):
                        return x>=0 and all(a.codes for a in u[x:j]) and max(d[x+1:j+1])<=150
                    def value(l):
                        return bit(u[l]) if block(l) else 0
                    a=prior.get(j-1) if d[j]<=150 else None
                    prior[i+1]=t
                    near=[value(j-l) for l in range(1,9)]
                    pair=near[1] and u[j-1].codes==(75,) and d[j-1]<w
                    triple=pair and j>=3 and u[j-3].codes==(296,) and d[j-2]<w
                    yield dict(scan=s,folio=p['label'],row=r.n,inner=inner,sample='reserve' if s in RESERVE else 'dev',width=w,
                        ink=u[i].ink,first=u[j].ink,last=u[i+1].ink,before=u[j-1].ink,following=u[i+2].ink,box=box(u[j:i+2]),
                        startgap=d[j],endgap=d[i+2],stem=t['stem'],length=i+2-j,prior=a['stem'] if a else '',priorfirst=a['first'] if a else '',
                        kind=('same' if a['stem']==t['stem'] else 'different') if a else 'triple' if triple else 'pair' if pair else 'other' if near[1] else 'none',
                        dist=u[i].box[0]-u[j-2].box[0] if near[1] else '',outcome=bit(u[i]),vote=sign(sum(near[1:4])) if block(j-4) else 0,
                        **{'back'+str(l):v for l,v in enumerate(near,1)},
                        **{'fixed'+str(l):value(i-l) if i-l<j else bit(u[i-l]) for l in range(1,9)})

def enrich(src):
    lookup=defaultdict(Counter)
    for t in src:lookup[t['scan'],t['stem']][t['row'],t['outcome']]+=1
    for t in src:
        c=lookup[t['scan'],t['stem']]
        a,b=[sum(n for (r,y),n in c.items() if r!=t['row'] and x==y) for x in [-1,1]]
        if a+b:
            yield dict(t,cups=a,loops=b,common=sign(b-a),expected=(b-a)/(a+b))
def calc(z,method):
    groups=defaultdict(list)
    for t in z:
        if t[method]:
            groups[t['scan']].append((t['outcome']*t[method]-t['expected']*t[method])/2)
    if not groups:return
    g=[t for t in z if t[method]]
    def credit(t,m):return (1+t[m]*t['outcome'])/2
    pts=sum(credit(t,method) for t in g)
    return dict(n=len(g),scans=len(groups),wins=int(pts),chance=round(sum((1+t['expected']*t[method])/2 for t in g),3),
        correct=round(pts/len(g),5),common=mean(credit(t,'common') for t in g),vote=mean(credit(t,'vote') for t in g),
        fixed6=mean(credit(t,'fixed6') for t in g),scan_gain=round(mean(map(mean,groups.values())),5),
        ahead=sum(mean(v)>1e-10 for v in groups.values()),behind=sum(mean(v)<-1e-10 for v in groups.values()))
def main():
    raw=list(extract(edition()))
    write(OUT/'raw.tsv',raw)
    allcases=[]
    summaries=[]
    for w in (15,10,20):
        for inner in (1,0):
            cases=list(enrich([t for t in raw if t['width']==w and (not inner or t['inner'])]))
            allcases.extend(dict(panel=inner,**t) for t in cases)
            for sample in ['all','reserve','dev']:
                data=[t for t in cases if sample=='all' or t['sample']==sample]
                for category,names in [('any','same different triple pair other none'),('pocket','same different triple pair'),('aftercup','same different triple'),('both','same different'),('same','same'),('different','different'),('incomplete','triple pair'),('other','other')]:
                    z=[t for t in data if t['kind'] in names.split()]
                    for m in ['back2','vote']+(['back'+str(l) for l in range(1,9) if l!=2]+['fixed'+str(l) for l in range(1,9)] if category=='any' else []):
                        info=calc(z,m)
                        if info:summaries.append(dict(width=w,inner=inner,sample=sample,group=category,method=m,**info))
                for label in ('near','mid','far','3','4','5','6','7+'):
                    z=[t for t in data if t['kind'] in ('same','different','triple','pair') and
                        label in ('near' if t['dist']<160 else 'mid' if t['dist']<220 else 'far',str(t['length']) if t['length']<7 else '7+')]
                    info=calc(z,'back2')
                    if info:summaries.append(dict(width=w,inner=inner,sample=sample,group=label,method='back2',**info))
    write(OUT/'tests.tsv',allcases)
    write(OUT/'results.tsv',summaries)
if __name__=='__main__':main()
