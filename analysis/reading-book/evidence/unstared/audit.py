"""From analysis/reading-book run python3 -B -m evidence.unstared.audit."""
from collections import Counter, defaultdict
from statistics import median
from math import ceil, hypot
from evidence.carry.previous import pages as earlier
from evidence.model import rows, HERE, table, write

OUT=HERE/'unstared'
ROOT=HERE.parents[2]
A=ROOT/'analysis'
PAGES=earlier()[182:206]
RAW=rows(PAGES)
STAR=A/'blocks/tests/stars.tsv'
OLD=A/'sentences/endings.tsv'
measured={int(r['scan']) for r in table(STAR)}
assert measured==set(range(183,206))-{202,203}
legacy={(int(r['scan']),int(r['next_row'])):r for r in table(OLD)}
oldrows={(int(r['scan']),int(r['row'])):r for r in table(A/'blocks/tests/lines.tsv')}
pg={s:{r.n:r for r in rr if r.kind=='line'} for s,rr in RAW.items()}
assert all(r.next is pg[s].get(i+1) for s,pp in pg.items() for i,r in pp.items())
assert len(pg[206])==1
def box(t):
    return ' '.join(map(str,t.box))
def heights(boxes):
    return median((b[1]+b[3])/2 for b in boxes[1:6] or boxes[:1])

for p in PAGES:
    s=p['scan']
    pp=pg[s]
    for i,r in pp.items():
        r.first,r.last=r.sites[0],r.sites[-1]
        r.prev=pp.get(i-1)
        r.x=min(t.box[0] for t in r.sites)
        r.right=max(t.box[2] for t in r.sites)
        r.y=heights([m[5] for t in r.sites for m in t.ms])
        r.body=heights([t.box for t in r.sites])
        r.internal=[t.ink for t in r.sites if t.reason=='inside']
        r.why=r.last.reason if r.end else 'open' if r.unsure else 'none'
        r.decision=p['evidence'][r.last.idx][:2]
        assert (r.decision[0]=='stop')==r.end
        edge=r.x
        r.gap=0
        for t in sorted(r.sites,key=lambda a:a.box[0]):
            r.gap=max(r.gap,t.box[0]-edge)
            edge=max(edge,t.box[2])
    left=median(r.x for r in pp.values())
    right=sorted(r.right for r in pp.values())[ceil(.9*len(pp))-1]
    for i,r in pp.items():
        r.reg=r.x<=left+300
        r.space=(right-r.right)/(right-left)
        if r.prev:
            r.dy=r.body-r.prev.body
            r.delta=(r.right-r.prev.right)/(r.right-r.x)
            u=r.prev.prev
            # The flanking rows must both reach well past the previous row.
            r.usable=bool(u and all(z.gap<=150 for z in [u,r.prev,r])
                 and min(u.right-u.x,r.right-r.x)>=900
                 and max(u.x,r.prev.x,r.x)-min(u.x,r.prev.x,r.x)<=120
                 and 35<=r.dy<=110 and 35<=r.prev.body-u.body<=110)
            r.score=min(r.delta,(u.right-r.prev.right)/(u.right-u.x)) if r.usable else None

# Reproduce the two independent margin readers' paired stars.
def match():
    dots=defaultdict(list)
    for f in sorted((A/'blocks/readers').glob('m[1-4][ab].tsv')):
        for d in table(f):
            if d['sure']=='yes':
                dots[int(d['scan']),f.stem[-1]].append((int(d['x']),int(d['y'])))
    for s in sorted(measured):
        a,b=dots[s,'a'],dots[s,'b']
        pairs=sorted((hypot(x-u,y-v),i,j) for i,(x,y) in enumerate(a) for j,(u,v) in enumerate(b))
        matched=[]
        for d,i,j in pairs:
            if d<=35 and not any(i==l or j==k for l,k in matched):matched.append((i,j))
        assert len(a)==len(b)==len(matched)
        for i,j in sorted(matched,key=lambda ij:a[ij[0]][1]+b[ij[1]][1]):
            yield s,*a[i],*b[j]
def closest(s,x,y,attr='y'):
    (d,i),(alt,j)=sorted((abs(getattr(r,attr)-y),i) for i,r in pg[s].items()
                         if r.reg and r.x>=x-50)[:2]
    return (i if d<=55 else 0,d,j,alt-d)
def prior(s,i):
    a=pg[s][i].prev if i else None
    return 'off' if not i else 'first' if not a else 'inside' if a.internal else a.why
points=defaultdict(list)
at=defaultdict(list)
near=defaultdict(set)
audit=[]
for m,old in zip(match(),table(STAR),strict=True):
    s,xa,ya,xb,yb=m
    assert m==tuple(int(old[f]) for f in ('scan','x_a','y_a','x_b','y_b'))
    x,y=(xa+xb)/2,(ya+yb)/2
    assert (x,y)==(float(old['x']),float(old['y']))
    i,d,j,diff=closest(s,x,y)
    simple=closest(s,x,y,'body')[0]
    saved=tuple(float(old[f]) for f in ('row','distance','alternate','extra_distance'))
    stable=(i,d,j,diff)==saved
    points[s].append((x,y))
    at[s,i].append(len(points[s]))
    if not i or diff<=15:near[s].update([i,j])
    audit.append(dict(scan=s,order=len(points[s]),x=x,y=y,saved=int(saved[0]),live=i,distance=d,
        alternate=j,lead=diff,identical=int(stable),whole_site=simple,
        reader_a=closest(s,xa,ya)[0],reader_b=closest(s,xb,yb)[0],
        down15=closest(s,x,y+15)[0],up15=closest(s,x,y-15)[0],
        prior=prior(s,i),before_alt=prior(s,j)))
write(OUT/'stars.tsv',audit)

trans=[]
deltas=Counter()
for s,pp in pg.items():
    for i,r in pp.items():
        if s in measured:
            t=oldrows[s,i]
            for k,v in dict(x=r.x,right=r.right,y=r.y,unused=round(r.space,4),
                    first_ink=r.first.ink,last_ink=r.last.ink,star=int(bool(at[s,i]))).items():
                if v!=float(t[k]):deltas[k]+=1
        z=r.prev
        if not z:continue
        old=legacy.get((s,i))
        assert bool(old)==bool(r.reg and z.reg)
        if old:
            for k,v in dict(right=z.right,unused=round(z.space,4),next_ink=r.first.ink,short=int(z.space>=.15)).items():
                if v!=float(old[k]):deltas['endings_'+k]+=1
            if int(old['ink'].split()[-1])!=z.last.ink:deltas['endings_last_ink']+=1
            if s in measured:
                if int(old['star_next'])!=int(bool(at[s,i])):deltas['endings_star']+=1
                if int(old['clear_match'])!=int(i not in near[s]):deltas['endings_clear']+=1
        dist,order=min(((abs(r.body-y),k+1) for k,(x,y) in enumerate(points[s])),default=(None,None))
        trans.append(dict(scan=s,folio=PAGES[s-183]['label'],row=i-1,start=i,prior=z.why,
            internal=' '.join(map(str,z.internal)),grade=z.decision[1] if z.end else '',
            left_ink=z.last.ink,left_box=box(z.last),right_ink=r.first.ink,right_box=box(r.first),
            prev_end=z.right,now_end=r.right,margin=r.x,body_y=r.body,rise=r.dy,
            unused=round(z.space,4),increase=round(r.delta,4),
            both=round(r.score,4) if r.usable else '',stars=' '.join(map(str,at[s,i])),
            closest=order,dy=dist,legacy=old['star_next'] if old else '',
            clear=old['clear_match'] if old else ''))
write(OUT/'transitions.tsv',trans)
print('Legacy fields changed',deltas)
print('Rows',sum(map(len,pg.values())), 'stars',len(audit),'transitions',len(trans),'legacy',len(legacy))
print('Alignments',Counter(t['identical'] for t in audit),Counter(t['prior'] for t in audit))
print('Whole changes',sum(t['live']!=t['whole_site'] for t in audit))
print('A vs B changes',sum(t['reader_a']!=t['reader_b'] for t in audit))
for k in ('live','whole_site','reader_a','reader_b','up15','down15'):
    print(k,Counter(prior(t['scan'],t[k]) for t in audit))

# Compare at matched triples, reserving each target and its neighbours.
trials=[]
for s in sorted(measured):
    pp=pg[s]
    offsets={}
    for i,r in pp.items():
        if r.prev and r.usable and r.score>=.15:
            offsets[i]=min([r.body-y for x,y in points[s]],key=abs)
    for i,r in pp.items():
        if not r.prev:continue
        obs=[off for j,off in offsets.items() if abs(j-i)>2 and abs(off)<=110]
        shift=median(obs) if len(obs)>=3 else 0
        def hit(d):
            return int(any(closest(s,x,y+d,'body')[0]==i for x,y in points[s]))
        trials.append(dict(scan=s,start=i,eligible=int(r.usable),
           high=int(i in offsets),offset=offsets.get(i,''),n=len(obs),shift=shift,
           low=int(r.prev.end and r.prev.space<=.03),stop=int(r.prev.end),
           assigned=int(bool(at[s,i])),above=int(bool(at[s,i-1])),
           below=int(bool(at[s,i+1])),whole=hit(0),plus15=hit(15),local=hit(shift)))
write(OUT/'offsets.tsv',trials)
def rates(t):
    return [len(t)]+[sum(r[k] for r in t) for k in ('stop','above','assigned','below','whole','plus15','local')]
print('Short',rates([r for r in trials if r['high']]))
print('Other',rates([r for r in trials if r['eligible'] and not r['high']]))
print('Full stops',rates([r for r in trials if r['low']]))
for s in sorted(measured):
    print(s,rates([r for r in trials if r['scan']==s and r['high']]))

# Audit denominators and discover exceptions without fitting to signs.
assert set(legacy)=={(s,i) for s,pp in pg.items() for i,r in pp.items()
                     if r.prev and r.reg and r.prev.reg}
assert set(oldrows)=={(s,i) for s in measured for i in pg[s]}
assert not deltas.keys()-{'y'}
assert all(r['saved']==r['live'] for r in audit)
assert all((t['legacy']=='1')==(t['prior']=='reviewed') for t in trans if t['scan'] in (202,203))
assert len([t for t in trans if t['prior']=='reviewed'])==23
for v in (.10,.15,.20,.25):
    q=[(s,i) for s in sorted(measured) for i,r in pg[s].items()
       if r.prev and r.usable and r.score>=v]
    print(v,len(q),Counter(pg[s][i].prev.why for s,i in q))
    print('No star within one numbered row',[(s,i) for s,i in q if not any(at[s,k] for k in (i-1,i,i+1))])
print('All measured transitions',Counter((t['prior'],bool(t['internal'])) for t in trans if t['scan'] in measured))
print('Clear',Counter((t['legacy'],t['prior'],bool(t['internal'])) for t in trans if t['clear']=='1'))
