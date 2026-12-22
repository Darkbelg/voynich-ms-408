"""Audit raw margin-star labels before comparing the saved line scores."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
from statistics import median, mean
import sys
OUT=Path(__file__).resolve().parent
A=OUT.parents[2]
sys.path.insert(0,str(A/'reading-book'))
from evidence.model import book, rows, table, write
from evidence.progression.local import score

SCANS=set(range(183,206))-{202,203}
def audit():
    pages=[p for p in book() if p['scan'] in SCANS]
    rr=rows(pages)
    R={(s,r.n):r for s,g in rr.items() for r in g}
    canonical={}
    aliases={}
    for t in table(A/'dictionary/10-review/visual/symbols/current/locations.tsv'):
        if int(t['scan']) not in SCANS or t['status'] in ('separate','folio'):continue
        i=int(t['ink'])
        aliases[i]=t['aliases']
        for k in [i,*map(int,t['aliases'].split())]:
            assert canonical.setdefault(k,i)==i
    sites=[a.ink for r in R.values() for a in r.sites]
    assert len(set(sites))==len(sites)==len(aliases) and set(aliases)==set(sites)
    print(len(sites),'locations,',len(canonical)-len(sites),'aliases')
    # Reconstruct the line centroids from the expanded positions used for star alignment.
    geo={}
    lines={s:[r for r in g if r.kind=="line"] for s,g in rr.items()}
    for s,g in lines.items():
        for r in g:
            boxes=[m[5] for a in r.sites for m in a.ms]
            y=median((b[1]+b[3])/2 for b in boxes[1:6] or boxes[:1])
            geo[s,r.n]=(min(b[0] for b in boxes),y,max(b[2] for b in boxes))
    left={s:median(geo[s,r.n][0] for r in g) for s,g in lines.items()}
    edge={s:sorted(geo[s,r.n][2] for r in g)[(9*len(g)-1)//10] for s,g in lines.items()}
    marked={}
    distances=[]
    uncertain=set()
    for t in table(A/'blocks/tests/stars.tsv'):
        s,n,j=map(int,(t['scan'],t['row'],t['alternate']))
        assert s in SCANS
        x,y=float(t['x']),float(t['y'])
        (d,i),(d2,i2)=sorted((abs(y-b),k) for (a,k),(u,b,_) in geo.items()
                             if a==s and x-50<=u<=left[s]+300)[:2]
        assert (n,j,d2-d<=15)==(i if d<=55 else 0,i2,float(t['extra_distance'])<=15),(t,d,i,d2,i2)
        if (d,d2-d)!=(float(t['distance']),float(t['extra_distance'])):
            distances.append(dict(scan=s,row=n,alternate=j,old=t['distance'],edition14=d,
                old_extra=t['extra_distance'],edition14_extra=d2-d))
        if n:marked[s,n]=t
        if not n or d2-d<=15:uncertain.update([(s,n),(s,j)])
    write(OUT/'distances.tsv',distances)
    # Reuse the saved fractions, independently verifying eligibility and score in edition 14.
    L={(int(t['scan']),int(t['row'])):t for t in table(OUT.parent/'progression/local-lines.tsv') if int(t['scan']) in SCANS}
    checked=set()
    for p in pages:
        s=p['scan']
        ok=[r for r in rr[s] if r.kind=='line' and not (r.unsure or r.bad or r.n in p.get('detachedRows',[]))]
        rates=score(ok)
        for a,b in zip(ok,ok[1:]):
            if a.next is not b:continue
            k=s,b.n
            z=L[k]
            assert (int(z['first']),int(z['previous']),int(z['sites']),z['score'])==(b.sites[0].ink,len(a.sites),len(b.sites),str(rates.get(b.n,'')))
            checked.add(k)
    assert checked==L.keys()
    data=[]
    for t in table(A/'sentences/endings.tsv'):
        if t['sample']=='pilot':continue
        s,n=int(t['scan']),int(t['next_row'])
        k=s,n
        assert int(t['row'])==n-1 and s in SCANS
        a,b=R[s,n-1].sites[-1],R[k].sites[0]
        assert (canonical[int(t['ink'].split()[-1])],canonical[int(t['next_ink'])])==(a.ink,b.ink)
        assert (k in marked)==bool(int(t['star_next']))
        assert (k not in uncertain)==bool(int(t['clear_match']))
        assert (t['next_initial']=='G7')==(b.first==7) and (t['final']=='G9')==(a.last==9)
        unused=(edge[s]-geo[s,n-1][2])/(edge[s]-left[s])
        assert (unused>=.15)==bool(int(t['short'])) and round(unused,4)==float(t['unused'])
        star=marked.get(k,{})
        z=L.get(k,{})
        data.append(dict(scan=s,folio=t['folio'],sample=t['sample'],row=n,star=int(bool(star)),clear=int(k not in uncertain),
            short=int(t['short']),unused=t['unused'],x=star.get('x',''),y=star.get('y',''),published=z.get('kind',''),
            previous=len(R[s,n-1].sites),sites=len(R[k].sites),last=a.ink,last_aliases=aliases[a.ink],final=t['final'],
            first=b.ink,first_aliases=aliases[b.ink],initial=t['next_initial'],score=F(z['score']) if z.get('score') else None))
    write(OUT/'turns.tsv',data)
    print(len(L),'reproduced,',len(data),'aligned')
    return [t for t in data if t['clear'] and t['published']]

def compare(data):
    pairs=[]
    for a in data:
        if not a['star'] or a['score'] is None:continue
        for b in data:
            if b['star'] or b['score'] is None or a['scan']!=b['scan'] or abs(a['row']-b['row'])<2:continue
            if abs(a['sites']-b['sites'])>5:continue
            pairs.append(dict(scan=a['scan'],sample=a['sample'],star=a['row'],control=b['row'],short=a['short'],other_short=b['short'],
                loop=a['score']-b['score'],current=a['sites']-b['sites'],prior=b['previous']-a['previous'],
                G7=int(a['initial']=='G7')-int(b['initial']=='G7'),G9=int(a['final']=='G9')-int(b['final']=='G9'),
                unused=F(a['unused'])-F(b['unused']),known=int('?' not in [a['initial'],b['initial']]),
                both_non7=int(all(z['initial'] not in ('?','G7') for z in [a,b])),
                known_end=int('?' not in [a['final'],b['final']])))
    write(OUT/'pairs.tsv',pairs)
    summary=[]
    for scope in ('all','full','short','full_agree_G7','full_no_G7','full_known','full_known_end'):
        g=[p for p in pairs if scope=='all' or (scope=='short' and p['short']) or
           (scope.startswith('full') and not p['short'] and not p['other_short'])]
        if scope=='full_agree_G7':g=[p for p in g if not p['G7']]
        if scope=='full_no_G7':g=[p for p in g if p['both_non7']]
        if scope=='full_known_end':g=[p for p in g if p['known_end']]
        if scope=='full_known':g=[p for p in g if p['known']]
        for sample in ('all','fit','check'):
            for test in ('both','current','exact','exact_both'):
                h=[p for p in g if (sample=='all' or p['sample']==sample) and
                    ('both' not in test or abs(p['prior'])<=5) and ('exact' not in test or not p['current'])]
                if not h:continue
                for k in ('loop','current','prior','G7','G9','unused'):
                    bystar=defaultdict(list)
                    c=Counter()
                    for p in h:
                        v=(p[k]>0)-(p[k]<0)
                        c[v]+=1
                        bystar[p['scan'],p['star']].append(F(1+v,2))
                    scans=defaultdict(list)
                    for (s,n),vals in bystar.items():scans[s].append(mean(vals))
                    scores=[mean(v) for v in scans.values()]
                    summary.append(dict(scope=scope,sample=sample,test=test,method=k,pairs=len(h),wins=c[1],ties=c[0],losses=c[-1],
                        stars=len(bystar),scans=len(scans),per_star=round(float(mean(map(mean,bystar.values()))),5),
                        per_scan=round(float(mean(scores)),5),scan_up=sum(v>.5 for v in scores),scan_down=sum(v<.5 for v in scores)))
    write(OUT/'scores.tsv',summary)

if __name__=='__main__':
    data=audit()
    print(Counter((a['star'],a['short'],a['score'] is not None) for a in data))
    compare(data)
