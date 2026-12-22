"""Combine independent readings, check original scans and score the fixed comparison."""
import csv
import hashlib
import re
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb
from ..model import HERE, table, write, book, rows

DIR = HERE / 'tipcheck'
TIPS = ('G3a','G3b')
ENDINGS = ('G13','G75')


def literal(form):
    return 'G13' if re.fullmatch(r'G57(\+G8)+\+G9[a-z]?',form) else form


def merge():
    selected = list(table(DIR/'sample.tsv'))
    photos = {t['order']:t for t in csv.DictReader(open(HERE.parents[1]/'dictionary/10-review/corpus/sources.csv'))}
    pages = book()
    by_scan = rows(pages)
    for scan in sorted({t['scan'] for t in selected}):
        f = HERE.parents[2] / photos[scan]['file']
        assert hashlib.sha256(f.read_bytes()).hexdigest() == photos[scan]['sha256']
    for batch in sorted({t['batch'] for t in selected}):
        chosen = [t for t in selected if t['batch']==batch]
        pair = [list(table(DIR/batch/name)) for name in ('1.tsv','2.tsv')]
        for records in pair:
            assert [r['ink'] for r in records] == [r['ink'] for r in chosen]
        for t, a, b in zip(chosen,*pair):
            photo=photos[t['scan']]
            scan,n = int(t['scan']),int(t['row'])
            row = next(rr for rr in by_scan[scan] if rr.n==n)
            i = next(i for i,s in enumerate(row.sites) if s.ink==int(t['ink']))
            triangle,ring,shaft,last = row.sites[i-2:i+2]
            assert [x.codes for x in (triangle,ring,shaft)] == [(1,),(87,),(3,)]
            assert last.ink==int(t['following'])
            ev=pages[scan-1]['evidence']
            yield dict(batch=batch, scan=scan, row=n, ink=shaft.ink, box=t['box'], ending=last.ink,
                       end_box=' '.join(map(str,last.box)), book=t['outcome'],
                       a=a['reading'], b=b['reading'], next1=a['next'], next2=b['next'],
                       gap1=a['gap'], gap2=b['gap'], after_shaft=ev[shaft.idx][0],
                       preceded_by_pocket=int(i>=3 and row.sites[i-3].codes==(75,) and row.sites[i-3].seg==triangle.seg),
                       before_triangle=ev[row.sites[i-3].idx][0] if i>=3 else 'edge',
                       after_ending=ev[last.idx][0], strength=ev[last.idx][1],
                       site=(HERE.parent/'index.html').as_uri()+f'#{scan}/{last.ink}/{last.part}',
                       file=HERE.parents[2]/photo['file'], **{k:photo[k] for k in
                           ('yale_label','image_id','institution','yale_original_url','retrieved','sha256')})


def estimate(data,source,reader,section):
    per_scan=defaultdict(Counter)
    for t in data:
        if section!='all' and not t['batch'].startswith(section):continue
        tips={t[c] for c in reader}
        forms={literal(t['next'+str('ab'.index(c)+1)]) for c in reader} if source=='literal' else {t['book']}
        if len(tips)==len(forms)==1 and tips.issubset(TIPS) and forms.issubset(ENDINGS):
            per_scan[t['scan']][tips.pop(),forms.pop()]+=1
    dist=Counter({0:1})
    delta=weight=0
    for g in per_scan.values():
        x,y,z,w=[g[a,b] for a in TIPS for b in ENDINGS]
        m,n=x+z,y+w
        total=m+n
        delta+=Fraction(x*w-y*z,total)
        weight+=Fraction(m*n,total)
        new=Counter()
        for k in range(max(0,x+y-n),min(m,x+y)+1):
            for d,v in dist.items():
                new[d+k-x]+=v*comb(m,k)*comb(n,x+y-k)
        dist=new
    p=Fraction(sum(c for d,c in dist.items() if abs(d+delta)>=abs(delta)),sum(dist.values()))
    total=sum(per_scan.values(),Counter())
    return dict(source=source,reader={'a':'1','b':'2','ab':'both'}[reader],section=section,
                n=total.total(),free13=total['G3a','G13'],free75=total['G3a','G75'],
                difference=str(delta/weight),p=float(p))


if __name__=='__main__':
    data=list(merge())
    assert len(data)==126
    write(DIR/'readings.tsv',data)
    scores=[estimate(data,s,r,g) for s in ('book','literal') for r in ('ab','a','b') for g in ('all','early','late')]
    write(DIR/'scores.tsv',scores)
    audit={(r['source'],r['reader'],r['section']):r for r in table(DIR/'audit/summary.tsv')}
    for t in scores:
        other=audit[t['source'],t['reader'],t['section']]
        assert all(str(t[k])==other[k] for k in ('difference','free13','free75')),t
        assert abs(float(other['p'])-t['p'])<1e-8,t
    print(len(scores),'independently verified comparisons')
    for ending in ENDINGS:
        subset=[t for t in data if t['book']==ending]
        print(ending,Counter((t['after_shaft'],t['after_ending'],t['strength']) for t in subset))
        gaps=[min(int(t['gap1']),int(t['gap2'])) for t in subset if '?' not in (t['gap1'],t['gap2'])]
        print('both gaps >=20',sum(x>=20 for x in gaps),'/',len(gaps))
        for t in subset:
            if t['gap1'].isdigit() and int(t['gap1'])<20:print(t['ink'],t['gap1'],t['gap2'],t['after_ending'],t['strength'])

    def broad(t):
        return all(x.isdigit() and int(x)>=20 for x in (t['gap1'],t['gap2']))
    extra=[]
    for name,predicate in [('preceding G75',lambda t:t['preceded_by_pocket']),
                           ('wide after',broad),
                           ('both conditions',lambda t:t['preceded_by_pocket'] and broad(t)),
                           ('two dots',lambda t:t['before_triangle']==t['after_ending']=='space')]:
        sub=[t for t in data if predicate(t)]
        r=estimate(sub,'book','ab','all')
        extra.append(dict(test=name,selected=len(sub),**r))
    write(DIR/'sensitivity.tsv',extra)
    print(Counter(t['before_triangle'] for t in data))
