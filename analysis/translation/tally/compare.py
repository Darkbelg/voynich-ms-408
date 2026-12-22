"""Changes in one or two slants within the same entry or scan."""
import sys
from pathlib import Path
from itertools import combinations
from collections import Counter, defaultdict
from random import Random
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'outlets'))
import path
from path import code,loc,string,ok,HERE,rows,pages,units,save,addr,plants,herbal,boxes
D=HERE/'tally'
def put(n,t,cols=None): save(D/(n+'.tsv'),t,cols)
def slant(m):
    return int(m.strict[4]) if m.base=='G13' and m.certain else None
def zone(s,herb):
    if s>=183:return 'stars'
    if 135<=s<=154:return 'baths'
    if s in herb:return 'herbal'
    return 'other'
def intervals():
    res={}
    for r in rows(HERE/'formulas/stars.tsv'):
        if r['rule']=='group' and r['pooled']=='0':
            s=int(r['scan'])
            for k in range(int(r['start']),int(r['end'])+1):
                assert (s,k) not in res
                res[s,k]=str(s)+'-'+r['start']
    return res
def groups(pp,mode):
    for s,ll in pp.items():
        w=[u for l in ll if l[0].kind=='line' for u in units([l],mode)]
        if w:yield s,w,[code(u) if ok(u) else () for u in w]
def key(q):
    if len(q)==1:return 'bare'
    q=q[-2]
    return q if q in ('G63','G64','G3') else 'other'
def shuffle(rows,condition,stat):
    # Shuffle counts within each (scan, written base). One permutation per iteration.
    items=defaultdict(list);counts={}
    for a,b in rows:
        for x in (a,b):counts[x['ink']]=x
    for i,x in counts.items():items[x['scan'],x['base']].append(i)
    ix={i:j for j,i in enumerate(counts)}
    vals=[r['count'] for r in counts.values()]
    sets=[[ix[i] for i in v] for v in items.values() if len({counts[i]['count'] for i in v})>1]
    pool=[(ix[a['ink']],ix[b['ink']]) for a,b in rows if condition(a,b)]
    def score():return sum(stat(vals[i],vals[j]) for i,j in pool)
    obs=score();R=Random(139044022)
    trials=1999;above=below=total=0
    if not pool:return dict(eligible=0,hits=0,expected=0,ge=1,le=1)
    for k in range(trials):
        for v in sets:
            seq=[vals[i] for i in v]
            R.shuffle(seq)
            for i,j in zip(v,seq):vals[i]=j
        z=score()
        above+=z>=obs;below+=z<=obs;total+=z
    return dict(eligible=len(pool),hits=obs,expected=round(total/trials,3),ge=(above+1)/(trials+1),le=(below+1)/(trials+1))
def same(a,b):
    # Separate groups cannot share a neighbour which is one of the tested groups.
    return ''.join(k for k in ['L','R'] if a[k] and a[k]==b[k])
def entries(pp):
    entry=intervals()
    herb={int(r['scan']) for id,r in plants().items() if id.startswith('H')}
    known={int(r['scan']) for r in rows(HERE/'outlets/returns.tsv')}
    locations=[];counts=[];test=[];pairs=[]
    for mode in ('index','trial'):
        strata=defaultdict(list)
        for s,w,q in groups(pp,mode):
            z=zone(s,herb)
            for i,u in enumerate(w):
                if not q[i] or slant(u[-1]) not in (1,2):continue
                n=slant(u[-1])
                x=dict(mode=mode,zone=z,prior=int(s in known),entry=entry.get((s,u[0].line),''),
                       position=i,stem=key(q[i]),base=string(q[i][:-1]),count=n,
                       L=string(q[i-1]) if i else '',R=string(q[i+1]) if i+1<len(q) else '',
                       initial=int(not i or w[i-1][0].line!=u[0].line),
                       final=int(i+1==len(q) or w[i+1][0].line!=u[0].line),**loc(u))
                locations.append(x)
                strata[s,x['base']].append(x)
        by=defaultdict(list)
        for (s,k),ww in strata.items():
            first=ww[0]
            if first['prior']:continue
            if first['zone']=='other':continue
            for a,b in combinations(ww,2):
                typ=a['stem']
                t=typ if len(k.split())<=1 else typ+'+'
                by[a['zone'],t].append((a,b))
                active=a['entry']==b['entry'] and (a['entry'] or a['zone']!='stars')
                if active and (same(a,b) or t.startswith('G63')):
                    pairs.append(dict(mode=mode,zone=a['zone'],entry=a['entry'],stem=t,base=k,shared=same(a,b),
                        left=a['L'],right=a['R'],step=str(a['count'])+str(b['count']),scan=s,
                        gap=b['position']-a['position']-1,a=a['ink'],b=b['ink'],box_a=a['box'],box_b=b['box']))
        for (z,t),ww in sorted(by.items()):
            # All within-scan pairs include every occurrence in a stratum of size >=2.
            for shared in (0,1):
                def chosen(a,b):
                    if z=='stars' and not(a['entry'] and a['entry']==b['entry']):return False
                    return not shared or bool(same(a,b))
                test.append(dict(mode=mode,zone=z,stem=t,shared=shared,
                       entries=len(set(a['entry'] or a['scan'] for a,b in ww if chosen(a,b) and a['count']!=b['count'])),
                       **shuffle(ww,chosen,lambda a,b:a!=b)))
    put('positions',locations);put('pairs',pairs);put('test',test)
if __name__=='__main__': entries(pages())
