"""Edition 14, two adjacent spans strictly inside one segment."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import groupby
from pathlib import Path
from statistics import mean
import sys
OUT = Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.model import HERE, book, rows, write, PARTS

def leaf(s):
    # Same conservative grouping of foldouts and faces as evidence/switch14.
    for low,high in ((121,132),(155,158),(161,166),(169,172),(177,182)):
        if low<=s<=high:return low
    return s if s%2 else s-1


DIGEST='d1cd1a2a4566e4d85c7984a03683cba72d660d5c673a70a4b73440833cce4193'
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==DIGEST:
        return book()
    from evidence.carry.previous import pages
    return pages('edition14')

def seq(z):
    return ' '.join('+'.join(m[2] or m[1] for m in a.ms) if a.codes else '?' for a in z)
def box(z):
    return ' '.join(str(f(a.box[j] for a in z)) for j,f in enumerate((min,min,max,max)))

def cases(ps,cut):
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130} or not 3<=s<=206:continue
        p=ps[s-1]
        for r in rr:
            if r.kind!='line' or r.bad or r.unsure or r.n in p.get('detachedRows',[]):continue
            for _,seg in groupby(r.sites,key=lambda a:a.seg):
                u=list(seg)
                d=[None]+[b.box[0]-a.box[2] for a,b in zip(u,u[1:])]
                trial=[p['evidence'][a.idx][:2] for a in u]
                bounds=[i for i in range(1,len(u)) if (trial[i-1][0]=='space' if cut=='book' else d[i]>=cut)]
                for i,j,k,l in zip(bounds,bounds[1:],bounds[2:],bounds[3:]+[None]):
                    if max(d[i],d[j],d[k])>150 or j-i<3:continue
                    a,b=u[i:j],u[j:k]
                    if not all(t.codes for t in a+b):continue
                    if seq(a[-3:]) not in ('G296 G296 G75','G296 G64 G75'):continue
                    w=u[max(0,i-4):i]
                    v=[m.codes for m in w[:-1]]
                    clear=len(w)==4 and all(t.codes for t in w)
                    off=r.sites.index(u[i])
                    later=u[k:l] if l and d[l]<=150 else []
                    if not all(t.codes for t in later):later=[]
                    def bowl(group):
                        return int(any(9 in t.codes for t in group))
                    extra=dict(later=seq(later),later_end=later[-1].ink if later else None,
                               later_bowl=bowl(later) if later else None)
                    yield dict(cut=cut,scan=s,leaf=leaf(s),folio=p['label'],row=r.n,
                        first=a[0].ink,choice=a[-2].ink,last=a[-1].ink,head=seq(a[:-3]),end=seq(a[-2:-1]),
                        follow=b[0].ink,to=b[-1].ink,next=seq(b),box=box(a),next_box=box(b),
                        left=seq(w),balance=v.count((296,))-v.count((64,)) if clear else None,
                        cups=v.count((296,)) if clear else None,loops=v.count((64,)) if clear else None,
                        third=int(3*(off+len(a)/2)/len(r.sites)),line_size=len(r.sites),
                        gaps=' '.join(map(str,d[i:k+1])),between=d[j],
                        grades=' '.join(g for _,g in trial[i-1:k]),
                        trial_agrees=[h+1 for h in range(i-1,k) if trial[h][0]=='space']==[i,j,k],
                        next_width=max(t.box[2] for t in b)-min(t.box[0] for t in b),
                        sites=len(b),parts=sum(len(t.ms) for t in b),
                        bowl=bowl(b),**extra,
                        g13=int(any(len(t.codes)>1 and t.first==57 and t.last==9 for t in b)),
                        local=str(HERE.parents[2]/p['source']),yale=p['yale'])

def pairs(z,controls=()):
    bins=defaultdict(list)
    for t in z:
        key=tuple(t[n] for n in ('scan','head',*controls))
        if None not in key:bins[key].append(t)
    for h,v in bins.items():
        for a in v:
            if a['end']=='G296':
                for b in v:
                    if b['end']=='G64' and a['row']!=b['row']:yield a,b

def cmp(a,b):
    if a is None or b is None:return None
    return (a>b)-(a<b)

def comparisons(z):
    for a,b in pairs(z,('third','cups','loops')):
        x,y=a['next'].split(),b['next'].split()
        yield dict(cut=a['cut'],scan=a['scan'],leaf=a['leaf'],cup=a['choice'],loop=b['choice'],
            head=a['head'],third=a['third'],same_next_start=int(x[0]==y[0]),same_next=int(x==y),
            agree=int(a['trial_agrees'] and b['trial_agrees']),
            same_left=int(a['left']==b['left']),gap_difference=abs(a['between']-b['between']),
            **{k:cmp(a[k],b[k]) for k in ('bowl','g13','later_bowl')},
            **{k:cmp(b[k],a[k]) for k in ('sites','parts','next_width')},
            triangle=cmp(y[0]=='G1',x[0]=='G1'),double=cmp(x[0]=='G64',y[0]=='G64'),
            loop_end=cmp(y[-2:]==['G64','G75'],x[-2:]==['G64','G75']),
            cup_end=cmp(x[-2:]==['G296','G75'],y[-2:]==['G296','G75']))

def stats(cut,label,pp):
    for rule in ('sites','parts','next_width','bowl','g13','later_bowl','triangle','double','loop_end','cup_end'):
        q=[p for p in pp if p[rule]!=None]
        if not q:continue
        n=Counter(t[rule] for t in q)
        byleaf=defaultdict(list)
        for t in q:byleaf[t['leaf']].append(t[rule])
        vote=Counter(cmp(sum(v),0) for v in byleaf.values())
        rate=mean(mean(v) for v in byleaf.values())
        yield dict(cut=cut,test=label,rule=rule,pairs=len(q),targets=len({t[k] for t in q for k in ('cup','loop')}),
            wins=n[1],losses=n[-1],ties=n[0],leaves=len(byleaf),ahead=vote[1],behind=vote[-1],
            balanced=round(0.5+0.5*rate,4))

def distinct(q,z):
    row={t['choice']:t['row'] for t in z}
    def near(t):
        return abs(row[t['cup']]-row[t['loop']]),t['cup'],t['loop']
    chosen=set()
    for t in sorted(q,key=near):
        pair={t['cup'],t['loop']}
        if chosen.isdisjoint(pair):
            chosen.update(pair)
            yield t

def main():
    ps=edition()
    summary=[]
    matched=[]
    spans=[]
    seen=set()
    leaves=set()
    for cut in (20,15,'book'):
        z=list(cases(ps,cut))
        q=list(comparisons(z))
        matched.extend(q)
        ids={t[k] for t in q for k in ('cup','loop')}
        spans.extend(t for t in z if t['choice'] in ids)
        assert len({t['choice'] for t in z})==len(z)
        assert all(Path(t['local']).is_file() for t in z)
        subsets={
            'all':q,
            'distinct':list(distinct(q,z)),
            'middle':[t for t in q if t['third']==1],
            'same_start':[t for t in q if t['same_next_start']],
            'same_left':[t for t in q if t['same_left']],
            'trial_agrees':[t for t in q if t['agree']],
            'within_10px':[t for t in q if t['gap_difference']<=10],
            'triangle_six':[t for t in q if t['head']=='G1 G87 G3'],
            'other':[t for t in q if t['head']!='G1 G87 G3'],
            'later_available':[t for t in q if t['later_bowl']!=None],
        }
        if seen:
            subsets['other_leaves']=[t for t in q if t['leaf'] not in leaves]
            subsets['unused_targets']=[t for t in q if t['cup'] not in seen and t['loop'] not in seen]
        for label,subset in subsets.items():
            summary.extend(stats(cut,label,subset))
        seen.update(ids)
        leaves.update(t['leaf'] for t in q)
    write(OUT/'scores.tsv',summary)
    write(OUT/'pairs.tsv',matched)
    write(OUT/'spans.tsv',spans)

if __name__=='__main__':main()
