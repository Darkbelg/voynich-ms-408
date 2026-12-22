"""Description-selected comparison with the published, expanded reading book."""
import csv, json, random
from collections import Counter, defaultdict, namedtuple
from pathlib import Path
from statistics import median, mean

here = Path(__file__).resolve().parent
reserve = {s for a,b in [(37,40),(73,76),(101,104),(119,120),(131,132),(145,148),
                       (167,168),(175,176),(191,192),(199,200)] for s in range(a,b+1)}
omit = reserve | {128,129,130,156,164,165,171,179,181}
groups = ['G87','G9','G296','G57','G75']
T = {int(r['ink']): r for r in csv.DictReader((here/'selection.tsv').open(),delimiter='\t')}
def write(name,items):
    with (here/name).open('w') as f:
        out = csv.DictWriter(f, fieldnames=list(items[0]), delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(items)

Point = namedtuple('Point','ink scan row group left right dl dr width height outerl outerr ok variant')
data = json.loads((here/'../../readings.js').read_text().split('=',1)[1].rstrip('\n; '))
targets, others, by_scan = {}, defaultdict(list), defaultdict(list)
for p in data['pages']:
    scan = p['scan']
    for row,kind,runs in p['lines']:
        if kind!='line': continue
        seq = [(r[1],s) for r in runs for s in r[-1]]
        for i in range(1,len(seq)-1):
            seg,m = seq[i]
            a,b = seq[i-1][1],seq[i+1][1]
            x,y,r,d = m[5]
            dl,dr = x-a[5][2], b[5][0]-r
            def side(j):
                if not 0<=j<len(seq): return ''
                part,s = seq[j]
                return s[1] if part==seg and not s[4] and s[1]!='?' else ''
            ok = side(i-1) and side(i+1) and max(dl,dr)<=150
            q = Point(m[0],scan,row,m[1],a[1],b[1],dl,dr,r-x,d-y,side(i-2),side(i+2),bool(ok),m[2])
            if m[0] in T:
                assert m[1]=='?' and not m[3] and q.ink not in targets
                targets[q.ink]=q
            elif ok and m[1]!='?' and not m[3] and not m[4]:
                by_scan[scan].append(q)
                if scan not in omit: others[a[1],b[1]].append(q)
assert targets.keys()==T.keys()
def near(a,b,dist=10):
    return abs(a.dl-b.dl)<=dist and abs(a.dr-b.dr)<=dist
def matches(t):
    return [p for p in others[t.left,t.right] if p.scan!=t.scan]
def stats(points):
    c = Counter(p.group for p in points)
    first=max(c.values(),default=0)
    return dict(count=len(points),mode='/'.join(sorted(g for g in c if c[g]==first)),top=first,
                **{g:c[g] for g in groups},all_counts=' '.join('%s=%s'%i for i in c.most_common()))
records, physical, controls = [], [], []
for t in targets.values():
    split='seed' if t.scan==146 else 'reserve' if t.scan in reserve else 'other'
    m=matches(t) if t.ok else []
    close=[p for p in m if near(t,p)]
    longer=[p for p in m if t.outerl and t.outerr and t.outerl==p.outerl and t.outerr==p.outerr]
    record=dict(ink=t.ink,scan=t.scan,row=t.row,sample=split,usable=int(t.ok),left=t.left,right=t.right,
                before_px=t.dl,after_px=t.dr,width=t.width,height=t.height)
    for name,pool in [('context',m),('gap10',close),('gap5',[p for p in close if near(t,p,5)]),('long',longer),('size',[p for p in close if abs(p.width-t.width)<=5 and abs(p.height-t.height)<=5])]:
        record.update({name+'_'+k:v for k,v in stats(pool).items()})
    records.append(record)
    if not t.ok: continue
    for g in groups:
        pool=[p for p in m if p.group==g]
        best=min(pool,key=lambda p:abs(t.dl-p.dl)+abs(t.dr-p.dr),default=None)
        physical.append(dict(ink=t.ink,group=g,n=len(pool),scans=len({p.scan for p in pool}),
             before_median=median(p.dl for p in pool) if pool else '',after_median=median(p.dr for p in pool) if pool else '',
             near_n=sum(near(t,p) for p in pool),nearest_ink=best.ink if best else '', nearest_scan=best.scan if best else '',
             nearest_before=best.dl if best else '',nearest_after=best.dr if best else ''))
    for c in by_scan[t.scan]:
        if not near(t,c) or abs(c.width-t.width)>5 or abs(c.height-t.height)>5: continue
        ref=matches(c)
        loc=[p for p in ref if near(c,p)]
        controls.append(dict(target=t.ink,scan=c.scan,ink=c.ink,group=c.group,dl=c.dl,dr=c.dr,width=c.width,height=c.height,
              context_mode=stats(ref)['mode'],gap10_mode=stats(loc)['mode']))
write('sites.tsv',records)
write('spacing.tsv',physical)
write('controls.tsv',controls)
for r in records:
    print(*[r[k] for k in ('ink','sample','usable','context_count','context_mode','context_top','gap10_count','gap10_mode','gap10_top','long_count','long_mode')])
checks = [r for r in records if r['sample']!='seed' and r['usable']]
print('all standalone',Counter(p.group for m in others.values() for p in m))
for metric in ('context','gap10','gap5','long','size'):
    for limit in (1,20):
        ss=[r for r in checks if r[metric+'_count']>=limit]
        print(metric,limit,len(ss),Counter(r[metric+'_mode'] for r in ss))
print('same scan matched')
matched=[]
for r in checks:
    cs=[c for c in controls if c['target']==r['ink']]
    print(r['ink'],len(cs),Counter(c['group'] for c in cs),Counter(c['gap10_mode'] for c in cs))
    if cs: matched.append((r,cs))
def rates(pairs):
    return [mean(int(r['gap10_mode']=='G87') for r,cs in pairs),
            mean(mean(c['gap10_mode']=='G87' for c in cs) for r,cs in pairs),
            mean(mean(c['group']=='G87' for c in cs) for r,cs in pairs),
            mean(mean(c['group']==c['gap10_mode'] for c in cs) for r,cs in pairs)]
print('matched',len(matched),rates(matched))
scans=sorted({r['scan'] for r,cs in matched})
rng=random.Random(408)
diffs=[]
scan_differences={s:[int(r['gap10_mode']=='G87')-mean(c['gap10_mode']=='G87' for c in cs) for r,cs in matched if r['scan']==s] for s in scans}
for i in range(5000):
    sample=[diff for scan in rng.choices(scans,k=len(scans)) for diff in scan_differences[scan]]
    diffs.append(mean(sample))
print(len(scans),'scan bootstrap',sorted(diffs)[125],sorted(diffs)[4874])
