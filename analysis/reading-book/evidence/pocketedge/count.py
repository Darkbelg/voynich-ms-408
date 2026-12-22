"""From analysis/reading-book run python3 -m evidence.pocketedge.count [--reserve]."""
from collections import Counter, defaultdict
from pathlib import Path
import sys
from evidence.model import book, rows, RESERVE, PARTS, fold, distance, training, write

OUT = Path(__file__).resolve().parent
reserved = '--reserve' in sys.argv
prefix = 'reserve' if reserved else 'development'
pages = {p['scan']: p for p in book() if reserved or p['scan'] not in RESERVE}
rs = rows(pages.values())
exclude = PARTS | {129,130} | RESERVE
sources = defaultdict(list)
edges = defaultdict(Counter)
pairs, cases, witnesses = [], [], []
frames = defaultdict(list)
G, P = (64,), (75,)
types = ['label','whole','ordinary','entry','scan']

def location(r, a):
    return dict(scan=r.s, folio=pages[r.s]['label'], row=r.n, ink=a.ink,
                part=a.ms[0][3], box=' '.join(map(str,a.box)))

def boundary(prev, cur):
    if prev is None or cur is None:
        return 'scan'
    if prev.next != cur or prev.bad or cur.bad or prev.unsure:
        return 'open'
    return 'entry' if prev.end else 'ordinary'

def span(ss):
    if not ss or not all(a.codes and a.seg==ss[0].seg for a in ss):
        return ()
    return tuple(a.codes for a in ss)

def index_edge(r, side, kind):
    ss = r.sites
    def take(n):
        return ss[:n] if side=='start' else ss[-n:]
    a = take(1)[0]
    if (r.s in RESERVE)==reserved:
        c = edges[r.s,kind,side]
        c['rows'] += 1
        c['assigned'] += bool(a.codes)
        c['G64'] += a.codes==G
        c['G75'] += a.codes==P
        c['G64_G75'] += span(take(2))==(G,P)
        if a.codes in (G,P):
            witnesses.append(dict(**location(r,a),kind=kind,side=side,group=a.codes[0],
                                  length=len(ss),other=take(2)[-1 if side=='start' else 0].ink if len(ss)>1 else ''))
    if r.s in exclude or kind not in types:
        return
    for n in (2,3):
        seq = span(take(n))
        if len(seq)==n:
            sources[kind,side,seq].append((r.s,a.ink))
            if kind=='label' and len(ss)==n:
                sources['whole',side,seq].append((r.s,a.ink))

for scan, rr in rs.items():
    lines = [r for r in rr if r.kind=='line']
    positions = dict(zip(lines, zip([None]+lines,lines[1:]+[None])))
    for r in rr:
        before = after = r.kind
        if r.kind=='line':
            prev, nxt = positions[r]
            before, after = boundary(prev,r), boundary(r,nxt)
        if r.kind!='ring':
            index_edge(r,'start',before)
            index_edge(r,'end',after)
        if (scan in RESERVE)!=reserved:
            continue
        for i,a in enumerate(r.sites):
            if a.last!=64:
                continue
            if i+1<len(r.sites):
                b=r.sites[i+1]
                kind=r.kind if a.seg==b.seg else r.kind+'-join'
            elif r.kind=='ring':
                b=r.sites[0]
                kind='ring-seam'
            elif r.kind=='line' and r.next:
                b=r.next.sites[0]
                kind=after+'-wrap'
            else:
                continue
            if b.first!=75:
                continue
            ss=r.sites
            z=dict(**location(r.next if kind.endswith("-wrap") else r,b), left=a.ink, mode=kind, shared=int((a.codes,b.codes)!=(G,P)))
            if kind=='line' and not z['shared'] and i+2<len(ss) and span(ss[i:i+3]):
                c=ss[i+2]
                dl,dr=distance(a,b,'line'),distance(b,c,'line')
                outcome={(1,0):'before',(0,1):'after',(1,1):'both',(0,0):'neither'}.get((training(dl),training(dr)),'other')
                l=span(ss[i-1:i+1]) if i else ()
                h=span(ss[i+2:i+4])
                cases.append((dict(**z,right=c.ink,d_left=dl,d_right=dr,width=outcome,
                                   left_two=int(len(l)==2),right_two=int(len(h)==2),
                                   next_G3_G296=int(h==((3,),(296,))),prev_G2=int(l==((2,),G))),l,h))
                # Descriptive counterexamples in the same split, with variants kept.
                if l and len(h)==2 and outcome in ('before','after'):
                    frame = tuple(tuple((m[1],m[2]) for m in u.ms) for u in ss[i-1:i+4])
                    frames[frame].append(cases[-1][0])
                z['mode']='tested'
            pairs.append(z)

details, totals, sets = [], defaultdict(Counter), {}
def ids(data):
    if not data:
        return ''
    return sets.setdefault(tuple(data),len(sets)+1)

for case,l,h in cases:
    scan=case['scan']
    for k in types:
        def lookup(side,seq):
            return [(s,i) for s,i in sources[k,side,seq] if fold(s)!=fold(scan)] if seq else []
        start_with = lookup('start',(P,)+h if len(h)==2 else ())
        start_bare = lookup('start',h if len(h)==2 else ())
        end_bare = lookup('end',l)
        end_with = lookup('end',l+(P,) if l else ())
        if any([start_with,start_bare,end_bare,end_with]):
            details.append(dict(scan=scan,ink=case['ink'],kind=k,width=case['width'],
                                start_with=ids(start_with),start_bare=ids(start_bare),
                                end_bare=ids(end_bare),end_with=ids(end_with)))
        if len(h)!=2:
            continue
        filters={'all':True,'start_with':start_with,'start_bare':start_bare,
                 'only_with':start_with and not start_bare,'twoscans':len(set(s for s,i in start_with))>=2,
                 'both_before':start_with and end_bare,'both_after':start_bare and end_with}
        if k=='label':
            filters['narrow']=case['next_G3_G296']
            filters['narrow_G2']=case['next_G3_G296'] and case['prev_G2']
        for name,ok in filters.items():
            n=totals[k,name]
            if ok:
                n[case['width']]+=1
                if case['width']=='before':
                    n['success',scan]+=1

def save(name,data):
    write(OUT/f'{prefix}-{name}.tsv',data)

for group in frames.values():
    for site in group:
        site['opposite'] = ' '.join(f"{z['scan']}/{z['ink']}" for z in group if z['width']!=site['width'])
for site,l,h in cases:
    site.setdefault('opposite','')
save('pairs',pairs)
save('sites',[c for c,l,h in cases])
save('matches',details)
save('sources',[dict(id=n,sites=' '.join(f'{s}/{i}' for s,i in data)) for data,n in sets.items()])
save('witnesses',witnesses)
save('edges',[dict(scan=s,kind=k,side=d,**c) for (s,k,d),c in sorted(edges.items())])
save('tests',[dict(kind=k,rule=name,before=n['before'],after=n['after'],both=n['both'],
                   neither=n['neither'],other=n['other'],before_scans=sum(isinstance(t,tuple) for t in n))
              for (k,name),n in totals.items()])
print(prefix,Counter(z['mode'] for z in pairs),Counter(c['width'] for c,l,h in cases))
for d in ('start','end'):
    for k in types+['turned','open']:
        print(d,k,sum((c for (s,j,t),c in edges.items() if j==k and t==d),Counter()))
