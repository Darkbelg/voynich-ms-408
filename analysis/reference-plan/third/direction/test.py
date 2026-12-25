"""One vote per opening and panel by first appearance of each ending."""
import sys,csv
from pathlib import Path
from collections import defaultdict, Counter
D=Path(__file__).resolve().parent
A=D.parents[2]
sys.path.insert(0,str(A/'translation'))
import corpus as c
def table(name,rows):
    with (D/(name+'.tsv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
pages=c.pages()
words={int(w['word']):w for w in c.rows(c.VIS/'words.tsv')}
panels=defaultdict(set)
for m in c.rows(c.VIS/'locations.tsv'):
    panels[int(m['ink'])].add(m['panels'])
data=[]
for scan,ll in pages.items():
    if scan in (149,177,181):continue
    for pos,u in enumerate(c.units(ll)):
        if u[0].kind!='line' or not all(m.certain for m in u):continue
        p=set().union(*(panels[m.ink] for m in u))
        if len(p)!=1 or not next(iter(p)).isdigit():continue
        panel=int(next(iter(p)))
        r=words[u[0].word]
        firm='possible' not in (r['before'],r['after'])
        data.append((scan,panel,pos,u,firm))
longs={'hook':('G87','G63'),'cross':('G87','G54'),'lobes':('G64','G75')}
short=('G75',)
rows=[]
summary=[]
for strict in (True,False):
    for firm in (False,True):
        by=defaultdict(lambda:defaultdict(list))
        for scan,panel,pos,u,clear in data:
            if firm and not clear: continue
            by[scan,panel][c.seq(u,strict)].append((pos,u))
        for label,suffix in longs.items():
            current=[]
            for (s,p),qs in by.items():
                for q,L in qs.items():
                    if len(q)<5 or q[-2:]!=suffix:continue
                    h=q[:-2]
                    S=qs.get(h+short)
                    if not S:continue
                    i,l=L[0]
                    j,t=S[0]
                    def all_ink(a):return ' '.join(str(v[0].ink) for _,v in a)
                    current.append(dict(ending=label,variants=int(strict),firm=int(firm),scan=s,panel=p,opening=' '.join(h),target=int(c.seq(l,False)[:-2]==('G87','G3','G296','G296')),long_count=len(L),short_count=len(S),long_first=int(i<j),rows_apart=abs(l[0].line-t[0].line),long_line=l[0].line,short_line=t[0].line,long_ink=c.addr(l),short_ink=c.addr(t),long_box=c.boxes(l),short_box=c.boxes(t),all_long=all_ink(L),all_short=all_ink(S)))
            rows.extend(current)
            for name,rr in [
                ('all',current),
                ('once',[r for r in current if r['long_count']==r['short_count']==1]),
                ('near',[r for r in current if r['rows_apart']<=3]),
                ('near_once',[r for r in current if r['rows_apart']<=3 and r['long_count']==r['short_count']==1]),
                ('two_cups',[r for r in current if r['target']]),
                ('other',[r for r in current if not r['target']])]:
                N=len(rr);n=sum(r['long_first'] for r in rr)
                adj=sum(r['long_count']/(r['long_count']+r['short_count']) for r in rr)
                summary.append(dict(ending=label,variants=int(strict),firm=int(firm),sample=name,pairs=N,panels=len({(r['scan'],r['panel']) for r in rr}),heads=len({r['opening'] for r in rr}),long_first=n,short_first=N-n,expected_long=round(adj,2) if name!='near' else ''))
table('pairs',rows)
table('summary',summary)
