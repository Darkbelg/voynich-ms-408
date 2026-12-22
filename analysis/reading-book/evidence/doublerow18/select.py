"""Edition 17. Extract only visible positions from the second group onwards."""
from ..model import book, rows, write, table, HERE, RESERVE, PARTS
from ..distances.find import full, gap, ROOT
from ..switch14.predict import leaf
from ..brackets17.test import star_map, box
from itertools import groupby, pairwise
from hashlib import sha256
from collections import defaultdict, Counter
import csv
O=HERE/'doublerow18'
DIGEST='8bb07cb02765526c675485e4c4d8eca7b6bcf8d829ef6a3c31a29c08e1e7a121'
HELD={leaf(s) for s in RESERVE}
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==DIGEST:return book()
    from ..carry.previous import pages
    return pages('edition17')
def collect():
    ps=edition()
    old={int(t['first']):t for t in table(HERE/'unused16/rows.tsv')}
    packet=set(i for t in old.values() for i in t['packet_ids'].split())
    for name in ('slot16','carry17'):
        packet.update(t['ink'] for t in table(HERE/name/'observations.tsv'))
    packet.update(i for t in table(HERE/'carry17/tips/observations.tsv') for i in t['inks'].split())
    scan,yes,bad=star_map()
    stars={(int(t['scan']),int(t['row'])):t for t in table(HERE/'succession/alignment.tsv')}
    out=[]
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130} or not 3<=s<=206:continue
        p=ps[s-1]
        def ok(r):
            return r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])
        for prev,r in pairwise(rr):
            if prev.next is not r or not ok(prev) or not ok(r):continue
            if (s,r.n) in bad:continue
            stop,grade,_=p['evidence'][prev.sites[-1].idx]
            role='star' if s in scan else 'other'
            marked=(s,r.n) in yes if s in scan else stop=='stop'
            star=stars.get((s,r.n),{}) if s in scan else {}
            row=old[r.sites[0].ink]
            assert int(row['row'])==r.n and int(row['scan'])==s
            for j,(_,group) in enumerate(groupby(r.sites,key=lambda a:a.seg)):
                u=list(group)
                if len(u)<4:continue
                g=[None]+[gap(a,b) for a,b in pairwise(u)]
                cuts={
                    'book':[i for i in range(1,len(u)) if p['evidence'][u[i-1].idx][0]=='space'],
                    'px':[i for i in range(1,len(u)) if g[i]>=15]}
                for mode,c in cuts.items():
                    if len(c)<3:continue
                    for shift in range(min(3,len(c)-2)):
                        a,b,d=c[shift:shift+3]
                        if not all(t.codes for t in u[a:d]) or not all(-25<=v<=150 for v in g[a:d+1]):continue
                        packet_inks=[str(t.ink) for t in u[:d] if str(t.ink) in packet]
                        out.append(dict(mode=mode,shift=shift,region=role,scan=s,leaf=leaf(s),folio=p['label'],
                          panel='reserve' if leaf(s) in HELD else 'other',row=r.n,seg=j,case='resume' if j else 'start' if marked else 'turn',
                          prior=prev.sites[-1].ink if not j else r.sites[r.sites.index(u[0])-1].ink,decision=stop,grade=grade,
                          star_x=star.get('x',''),star_y=star.get('y',''),before=len(prev.sites),sites=len(u),
                          start=u[0].ink,first=u[a].ink,middle=u[b].ink,last=u[d-1].ink,
                          box=box(u[a:d]),left_box=box(u[a:b]),right_box=box(u[b:d]),offset=c[0],length=d-a,
                          left=' '.join(map(full,u[a:b])),right=' '.join(map(full,u[b:d])),
                          gap1=g[a],gap2=g[b],gap3=g[d],gaps=' '.join(map(str,g[a:d+1])),
                          agree=int(cuts['book'][:shift+3]==cuts['px'][:shift+3]),plain=int(all(t.first not in (3,4,6,7) for t in u[a:d])),
                          prior_status=row['status'],prior_packet=' '.join(packet_inks),row_packet=int(any(str(t.ink) in packet for t in r.sites))))
    write(O/'regions.tsv',out)
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        paths=[dict(t,local=str(ROOT/t['file'])) for t in csv.DictReader(f) if int(t['order']) in {r['scan'] for r in out}]
    write(O/'sources.tsv',paths)
    print(Counter((z['region'],z['case'],z['mode']) for z in out if not z['shift']))
if __name__=='__main__':collect()
