"""Reproduce the detached search from edition 19. Run from analysis/reading-book."""
import csv
from collections import Counter
from hashlib import sha256
from pathlib import Path
from evidence.model import HERE, PARTS, book, rows, write, distance
from evidence.distances.find import full, ROOT
OUT=Path(__file__).resolve().parent
DIGEST='b2c801bb05639321e98ce0b0d21edce68993b82b2ccd566ff0a96055728b08a0'
FOCUS={114,117,128,132,206}
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==DIGEST:
        return book()
    from evidence.carry.previous import pages
    return pages('edition19')

def key(x):
    return full(x) if x.codes else '?'

def join(items):
    return ' '.join(map(str,items))

def inspect(ps):
    hits=[]
    for scan,rr in rows(ps).items():
        p=ps[scan-1]
        for r in rr:
            kind='detached' if r.kind=='line' and r.n in p.get('detachedRows',[]) else r.kind
            if kind=='line' and (r.bad or r.unsure or scan in (PARTS|{129,130})-{171}):continue
            u=r.sites
            for i,a in enumerate(u):
                def site(offset):
                    j=i+offset
                    if r.kind=='ring':return u[j%len(u)]
                    if 0<=j<len(u) and (r.kind!='line' or u[j].seg==a.seg):return u[j]
                def code(offset):
                    x=site(offset)
                    return key(x) if x else '-'
                def gap(offset):
                    x,y=site(offset),site(offset+1)
                    return distance(x,y,r.kind) if x and y else ''
                head=join(code(j) for j in (-2,-1))
                pair=join(code(j) for j in (0,1))
                tail=join(code(j) for j in (3,4))
                if pair!='G2 G296':continue
                if kind=='line' and head!='G87 G7a' and tail!='G57 G54' and code(2)!='G75' and (code(2),code(3))!=('G64','G75'):continue
                win=[site(j) for j in range(-2,6) if site(j)]
                hits.append(dict(scan=scan,kind=kind,row=r.n,prefix=head,bar=a.ink,
                    third=code(2),next_two=tail,offset=i,remaining=len(u)-i-3,
                    gaps=join(gap(j) if gap(j)!='' else '-' for j in range(-2,4)),
                    after=gap(2),after_fourth=gap(3),posttrial=p['evidence'][site(2).idx][0] if site(2) else '',
                    inks=join(x.ink for x in win),boxes=' | '.join(join(x.box) for x in win)))
    return hits

def main():
    ps=edition()
    hits=inspect(ps)
    write(OUT/'examples.tsv',hits)
    stats=[]
    for kind in ['ring','turned','label','detached','line']:
        group=[h for h in hits if h['kind']==kind and h['scan']!=171]
        for tag,test in [('pair',lambda h:True), ('with G57 G54',lambda h:h['next_two']=='G57 G54'),
                         ('G87 G7a before and G75 third',lambda h:h['prefix']=='G87 G7a' and h['third']=='G75')]:
            if kind=='line' and tag=='pair':continue
            v=[h for h in group if test(h) and h['third'] not in ['?','-']]
            if not v:continue
            c=Counter(h['third'] for h in v)
            right=[h['after'] for h in v if h['third']=='G75' and h['after']!='']
            stats.append(dict(kind=kind,pattern=tag,assigned=len(v),G75=c['G75'],G64=c['G64'],G63=c['G63'],G87=c['G87'],
                              right_of_G75=len(right),wide10=sum(x>=10 for x in right),wide15=sum(x>=15 for x in right),wide20=sum(x>=20 for x in right)))
    write(OUT/'counts.tsv',stats)
    widths=[]
    for opening in ('G87 G7a','other'):
        for extra in (False,True):
            v=[h for h in hits if h['kind']=='line' and h['scan']!=171 and
               (h['prefix']=='G87 G7a')==(opening=='G87 G7a') and
               ((h['third']=='G64' and h['next_two'].startswith('G75 ')) if extra else h['third']=='G75')]
            after=[h['after_fourth' if extra else 'after'] for h in v]
            interior=[max(map(float,h['gaps'].split()[2:5 if extra else 4])) for h in v]
            for t in (10,15,20):
                widths.append(dict(before_bar=opening,insert_G64=int(extra),threshold=t,total=len(v),
                  wide_inside_from_bar=sum(d>=t for d in interior),measurable_after=sum(d!='' for d in after),
                  wide_after=sum(d!='' and d>=t for d in after)))
    write(OUT/'widths.tsv',widths)
    focus=[]
    for scan,rr in rows(ps).items():
        for r in rr:
            if scan not in FOCUS and r.sites[0].ink not in (131143001,121061001,126077001):continue
            for x in r.sites:
                focus.append(dict(scan=scan,kind=r.kind,row=r.n,ink=x.ink,assignment=key(x),box=join(x.box),trial=ps[scan-1]['evidence'][x.idx][0]))
    write(OUT/'focus.tsv',focus)
    scans={z['scan'] for z in hits+focus}
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        sources=[dict(row,local=str(ROOT/row['file'])) for row in csv.DictReader(f) if int(row['order']) in scans]
    assert len(sources)==len(scans)
    assert all(Path(row['local']).stat().st_size==int(row['bytes']) for row in sources)
    write(OUT/'sources.tsv',sources)
if __name__=='__main__':main()
