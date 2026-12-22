"""Screen reading-book boundary packets through edition 15 and register continuous test material."""
import sys
import csv
import hashlib
import itertools
from collections import Counter,defaultdict
from pathlib import Path
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.model import book,rows,PARTS,HERE,table,write
ROOT=HERE.parents[2]
SHA='bedd8e317e097f00df8dfe046aa95c1e11b52178ef5792814b53e7e57b46ac78'
def source():
    if hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from evidence.carry.previous import pages
    return pages('edition15')
ps=source()
rs=rows(ps)
lookup={(s,k):(r,a) for s,rr in rs.items() for r in rr for a in r.sites for k in {a.ink,*(v for m in a.ms if len(m)>6 for v in m[6])}}
old={int(t['first']):t for t in table(HERE/'newfold/rows.tsv')}
sources={int(t['scan']):t for t in table(HERE/'newfold/scans.tsv')}
def bbox(u):
    return ' '.join(str(f(a.box[j] for a in u)) for j,f in enumerate((min,min,max,max)))
def ids(v):return ' '.join(map(str,sorted(v)))
def canonical(s,i):return lookup[int(s),int(i)]
batches=['flanks','cupnumber','hidden','progression','succession']
touched=defaultdict(set)
families=defaultdict(set)
for s,rr in rs.items():
    for r in rr:
        t=old[r.sites[0].ink]
        assert [int(t['scan']),int(t['row']),t['kind'],int(t['last']),int(t['sites']),t['box']]==[s,r.n,r.kind,r.sites[-1].ink,len(r.sites),bbox(r.sites)]
        if t['packet_ids']:
            touched[r].update(map(int,t['packet_ids'].split()))
            families[r].update(t['packets'].split())
assert sum(map(len,touched.values()))==7200
manifest=list(table(HERE/'newfold/packets.tsv'))
for t in manifest:assert hashlib.sha256(Path(t['path']).read_bytes()).hexdigest()==t['sha256']
for b in batches:
    obs=list(table(HERE/b/'observations.tsv'))
    per=defaultdict(set)
    for t in obs:
        r,a=canonical(t['scan'],t['ink'])
        assert int(t['row'])==r.n and t['box']==bbox([a])
        touched[r].add(a.ink)
        families[r].add(b)
        per[t.get('area',t.get('batch'))].add((r,a.ink))
    for f in sorted((HERE/b).glob('*/locations.tsv' if b=='flanks' else '*/areas.tsv')):
        if b=='flanks':
            loc={(int(t['ink'])) for t in table(f)}
            hits=per.pop(f.parent.name)
            assert loc=={i for r,i in hits}
        else:
            hits=set()
            for a in table(f):
                u=per.pop(a['area'])
                assert all(str(ROOT/ps[r.s-1]['source'])==a['photo'] for r,i in u)
                hits.update(u)
        manifest.append(dict(path=f,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),sites=len(hits),rows=len({r for r,i in hits}),scans=ids({r.s for r,i in hits})))
    assert not per
# Keep narrative exclusions in the old census. Review additions already refer to packet rows.
blocked=PARTS|{129,130,206}
free={s for s,rr in rs.items() if not any(r in touched or old[r.sites[0].ink]['report_screen']=='1' for r in rr)}
free-=blocked
print('free',sorted(free))
def extra(s,r,seq):
    return dict(scan=s,folio=ps[s-1]['label'],kind=r.kind,row=r.n,first=seq[0].ink,last=seq[-1].ink,
        sites=len(seq),box=bbox(seq),unknown=ids(a.ink for a in seq if not a.codes),
        inks=' '.join(str(a.ink) for a in seq),local=ROOT/ps[s-1]['source'],yale=ps[s-1]['yale'])
test,detached=[],[]
for s in sorted(free):
    rr=rs[s]
    for side in ('left','right'):
        pending=[]
        def flush():
            if len(pending)>=3:
                for r,seq in pending:test.append(dict(edge=side,**extra(s,r,seq)))
            pending.clear()
        for r in rr:
            if pending and (pending[-1][0].next is not r or pending[-1][0].end):flush()
            if r.kind!='line' or r.bad or r.unsure or r.n in ps[s-1].get('detachedRows',[]):
                flush()
                continue
            groups=[list(v) for _,v in itertools.groupby(r.sites,key=lambda a:a.seg)]
            u=groups[0] if side=='left' else groups[-1]
            if pending:
                l,_,h,_=map(int,bbox(pending[-1][1]).split())
                x,_,y,_=map(int,bbox(u).split())
                if 2*(min(h,y)-max(l,x))<min(h-l,y-x):flush()
            if len(u)<8 or not all(a.codes for a in u):flush()
            else:pending.append((r,u))
        flush()
    for r in rr:
        if r.kind in ('label','turned') and len(r.sites)>=3 and not (r.unsure or r.bad):
            detached.append(extra(s,r,r.sites))
assert len({t['first'] for t in test})==len(test)
print('selection',len(test),sum(t['sites'] for t in test))
write(OUT/'targets.tsv',test)
write(OUT/'secondary.tsv',detached)
write(OUT/'packets.tsv',manifest)
# Earlier numerical exposure of the very same targets.
from evidence.distances.forward import events
segment={int(i):int(t['first']) for t in test for i in t['inks'].split()}
assert len(segment)==472
seen=defaultdict(Counter)
for s,_,_,_,_,_,a,b in events(ps,0):
    if a in segment:
        assert segment[a]==segment[b]
        seen[segment[a]]['forward']+=1
masks=defaultdict(set)
for t in table(HERE/'hidden/prediction.tsv'):
    a,b=int(t['first']),int(t['last'])
    if a in segment:
        assert segment[a]==segment[b]
        masks[segment[a],a,b].add(t['rule'])
oldspans=[]
for (start,a,b),rules in sorted(masks.items()):
    oldspans.append(dict(segment=start,first=a,last=b,rules=ids(rules)))
    for k in ['all',*rules]:seen[start][k]+=1
write(OUT/'masks.tsv',oldspans)
for study,fn,k in [('cupnumber','spans.tsv','first'),('progression','candidates.tsv','ink'),('succession','raw.tsv','ink')]:
    hits={int(t[k]) for t in table(HERE/study/fn)}
    for a in hits&segment.keys():seen[segment[a]][study]+=1
# Record direct review locations, as distinct from the manuscript inventory.
visual=ROOT/'analysis/dictionary/10-review/visual'
rechecks=defaultdict(set)
for f in sorted((ROOT/'analysis/parallel/review').glob('*/locations.tsv')):
    for t in table(f):
        if 'file' not in t:continue  # Exclude scope register.
        i=int(t['ink'])
        if i in segment:rechecks[segment[i]].add(i)
reports=defaultdict(set)
import re
for f in (ROOT/'analysis').rglob('*.md'):
    if set(f.parts)&{'archive','sources','originals','unused16','reading-book'}:continue
    for m in re.finditer(r'(?<!\d)(?:15|18|55)\d{6}(?!\d)',f.read_text(errors='replace')):
        i=int(m[0])
        if i in segment:reports[segment[i]].add((i,f))
checks=[]
for t in test:
    s=t['scan']
    f=visual/'readings'/f'{s:03}.txt'
    seq=t['first']//1000%1000
    data=f.read_text().splitlines()
    start=next(i for i,v in enumerate(data) if v.startswith(f'@ {seq} '))
    end=next((i for i,v in enumerate(data) if i>start and v.startswith('@ ')),len(data))
    flags=[i+1 for i in range(start+1,end) if data[i].startswith(('end','possible','clear')) and data[i].split()[1]!='-']
    k=t['first']
    checks.append(dict(scan=s,row=t['row'],first=k,sites=t['sites'],segment=seq,earlier_draft=str(f)+f'#L{start+1}-L{end}',
        prior_references=ids(flags),review_inks=ids(rechecks[k]),external_mentions=ids({i for i,f in reports[k]}),
        reports=' | '.join(map(str,sorted({f for i,f in reports[k]}))),
        **{v:seen[k][v] for v in ['forward','all','wide','15','trial','old','mixed','left','right','cupnumber','progression','succession']}))
write(OUT/'exposure.tsv',checks)
print('Exposure',sum((seen[k] for k in seen),Counter()))
# Reconstruct statuses, preserving historical layout and report flags.
report=set()
ledger=(HERE/'review.tsv').read_bytes().splitlines(keepends=True)[:466]
assert hashlib.sha256(b''.join(ledger)).hexdigest()=='99060c2968bf5cf98020f7d195d9b52e8e575576e6a4a4f100d79675538d3014'
for t in itertools.islice(table(HERE/'review.tsv'),465):
    r,a=canonical(t['scan'],t['ink'])
    report.add(r)
def intersect(a,b):
    return a[0]<b[2] and a[1]<b[3] and a[2]>b[0] and a[3]>b[1]
record,scans=[],[]
for s,rr in rs.items():
    p=ps[s-1]
    packet=[r for r in rr if r in touched]
    nearby={rr[j] for i,r in enumerate(rr) if r in touched for j in (i-1,i+1) if 0<=j<len(rr)}
    windows=[(a.box[0]-340,a.box[1]-110,a.box[2]+340,a.box[3]+110) for r in packet for a in r.sites if a.ink in touched[r]]
    ct=Counter()
    for r in rr:
        t=old[r.sites[0].ink]
        extra=r in report or int(t['report_screen'])
        buffer=any(intersect(a.box,b) for a in r.sites for b in windows)
        assert not int(t['buffer']) or buffer
        status=('packet' if r in touched else 'report_screen' if extra else 'crop' if int(t['crop']) else 'adjacent' if r in nearby else 'same_scan' if packet else 'no_packet')
        ct[status]+=1
        record.append(dict(t,old_status=t['status'],status=status,adjacent=int(r in nearby),buffer=int(buffer),packet_ids=ids(touched.get(r,set())),packets=ids(families.get(r,set())),report_screen=int(extra)))
    scans.append(dict(sources[s],packets=ids({v for r in packet for v in families[r]}),packet_rows=ct['packet'],report_only=ct['report_screen'],crop_only=ct['crop'],adjacent_only=ct['adjacent'],same_scan=ct['same_scan'],no_packet=ct['no_packet'],eligible=int(s in free)))
    if s in free:
        assert not ct['report_screen']
        with Path(sources[s]['local']).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==sources[s]['sha256']
assert sum(len(r.sites) for rr in rs.values() for r in rr)==160997
assert len(record)==5635 and len(scans)==204 and len(manifest)==236
print('Cases',Counter(t['status'] for t in record),sum(len(u) for u in touched.values()),len({r.s for r in touched}))
write(OUT/'rows.tsv',record)
write(OUT/'scans.tsv',scans)
# Check the claimed overlap and the physical origin of the selected sites.
groups={k:{(a,b) for (_,a,b),keys in masks.items() if k in keys} for k in ('old','trial','wide')}
assert len(groups['old'])==58 and groups['old']==groups['trial']
assert len(groups['wide'])==50 and len(groups['wide']&groups['trial'])==48
assert all(t['all'] and t['forward'] and (t['prior_references'] or t['review_inks']) for t in checks)
assert sum(bool(t['prior_references']) for t in checks)==25
v=[t for t in table(visual/'symbols/current/locations.tsv') if int(t['ink']) in segment]
assert len({int(t['ink']) for t in v})==len(segment)
assert sum(t['code']=='G13' for t in v)==25
assert all(canonical(t['scan'],t['ink'])[1].ink==int(t['ink']) for t in v)
for f in [*test,*detached]:
    assert Path(f['local']).is_file()
