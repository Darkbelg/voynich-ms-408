"""Re-pair the original D55 opportunities with their exact marginal frequencies."""
from collections import defaultdict, Counter
import csv
from itertools import groupby
import json
from pathlib import Path
import random
from statistics import median, mean
import subprocess

HERE=Path(__file__).resolve().parent
A=HERE.parents[2]
CUR=A/'dictionary/10-review/visual/symbols/current'
CLIP=range(4,114)

def read(path, sep='\t'):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter=sep)

def write(name, columns, rows):
    with (HERE/name).open('w',newline='') as f:
        out=csv.writer(f, delimiter='\t',lineterminator='\n')
        out.writerow(columns.split())
        out.writerows(rows)

def current(name):
    for r in read(CUR/name):
        if int(r['scan']) in CLIP:
            yield r

def catalogue():
    words={int(r['word']):r for r in current('words.tsv')}
    positions=iter(current('locations.tsv'))
    held={int(r['ink']) for r in current('held.tsv')}
    outside={int(r['ink']) for r in read(A/'parallel/outside.csv',',')}
    codes={r['code'] for r in read(CUR/'key.tsv')}
    runs=defaultdict(list)
    with subprocess.Popen(['node', A/'parallel/inventory.cjs',*map(str,CLIP)],stdout=subprocess.PIPE) as p:
        for s in p.stdout:
            m=json.loads(s)
            row=next(positions)
            w=m['word']
            assert (int(row['ink']),row['code'],row['variant'],int(row['word']),row['status'])==(
                m['id'],m['code'] or '',m['variant'] or '',w,m['status'])
            assert not outside.intersection([m['id'],*m['aliases']])
            if words[w]['status']=='comparable':
                assert m['code'] in codes and not (m['feature'] or m['tentative'] or m['id'] in held)
            runs[w].append(m)
        assert p.wait()==0 and next(positions,None) is None

    def seq(w):
        if words[w]['status']=='comparable':
            return tuple(m['code'] for m in runs[w])
    def line(w):
        ms=runs[w]
        return (ms[0]['scan'],words[w]['segment'],ms[0]['line'])
    def ready(w):
        return seq(w) and all(m['line'] is not None and m['line']==line(w)[2] for m in runs[w])
    def firm(w):
        return not any(words[w][x].startswith('possible') for x in ('before','after'))
    def mark(w):
        return runs[w][0]['id']

    joined=defaultdict(list)
    split={True:defaultdict(list),False:defaultdict(list)}
    n=0
    for (scan,_,_),ws in groupby(runs,line):
        row=list(ws)
        for i,w in enumerate(row):
            if not ready(w):continue
            n+=1
            one=seq(w)
            inner=one[-1]=='G75'
            if inner:joined[one].append((scan,firm(w),mark(w)))
            if i+1==len(row) or not ready(row[i+1]):continue
            u=row[i+1]
            two=seq(u)
            if len(two)<3 or two[-1]!='G75':continue
            base=one[:-1] if inner else one
            if len(base)<2:continue
            split[inner][base,two].append((scan,firm(w) and firm(u),mark(w),mark(u)))
    assert n==9141
    return joined,split


def verify(joined,split):
    observed=set()
    for inner, pairs in split.items():
        for (a,b), sites in pairs.items():
            for scan,firm,w,u in sites:
                for other,secure,j in joined.get(a+b,()):
                    if scan!=other:
                        observed.add((int(inner),int(firm and secure),w,u,j))
    saved={tuple(int(r[c]) for c in ('split_inner','firm','left','right','joined')) for r in read(HERE.parent.parent/'review/sites.tsv') if r['joined_inner']=='0'}
    assert saved==observed, (len(saved),len(observed))


def test(joined, pairs, inner, strict, seed, reps=1999):
    # The slots are distinct pair types with their fixed sets of first sites.
    left,right=zip(*pairs)
    occurrences=list(pairs.values())
    values=list(dict.fromkeys(right))
    ix={b:i for i,b in enumerate(values)}
    initial=[ix[b] for b in right]
    n=len(pairs)
    # Map each possible sequence pair to one integer to reject duplicates.
    codes={a:i*len(values) for i,a in enumerate(dict.fromkeys(left))}
    base=[codes[a] for a in left]
    blocks=defaultdict(list)
    for i,sites in enumerate(occurrences):
        slot=(len(right[i]),len(sites),sum(f for _,f,*_ in sites))
        if strict:slot+=(len(left[i]),)
        blocks[slot].append(i)
    admissible=[None]*n
    active=[]
    hits=[{} for _ in range(n)]
    for members in blocks.values():
        options=set(initial[i] for i in members)
        for i in members:
            if len(options)>1:
                admissible[i]=members
                active.append(i)
            for x in options:
                outcome=0
                for other,secure,_ in joined.get(left[i]+values[x],()):
                    for scan,firm,*_ in occurrences[i]:
                        if scan!=other:
                            outcome=max(outcome,2 if firm and secure else 1)
                if outcome:hits[i][x]=outcome

    def score(arr):
        matches=firm=0
        for i,x in enumerate(arr):
            v=hits[i].get(x,0)
            matches+=v>0
            firm+=v==2
        return matches,firm

    rnd=random.Random(seed)
    choose=rnd.choice
    size=len(active)
    def walk(start):
        state=start[:]
        used={key+x for key,x in zip(base,state)}
        assert len(used)==n
        for _ in range(size*6):
            i=choose(active)
            j=choose(admissible[i])
            x,y=state[i],state[j]
            if x==y:continue
            a,b=base[i],base[j]
            if a+y in used or b+x in used:continue
            used.remove(a+x)
            used.remove(b+y)
            used.add(a+y)
            used.add(b+x)
            state[i],state[j]=y,x
        return state

    target=score(initial)
    assert (n,*target)==((814,20,3) if inner else (1043,17,0))
    # Symmetric moves. Under the null the observation, conditional on hub,
    # has the same distribution as independent walks of this length from hub.
    hub=walk(initial)
    sim=[]
    seen=set()
    for _ in range(reps):
        draw=walk(hub)
        sim.append((*score(draw),sum(x!=y for x,y in zip(draw,initial))))
        seen.update(i for i,(x,y) in enumerate(zip(draw,initial)) if x!=y)
    assert Counter(draw)==Counter(initial)
    name=('curl' if inner else 'plain')+('-both' if strict else '-right')
    write(name+'.tsv','matched firm changed',sim)
    for j,key in enumerate(('all','firm')):
        vals=sorted(x[j] for x in sim)
        at_least=sum(v>=target[j] for v in vals)
        at_most=sum(v<=target[j] for v in vals)
        yield [name,key,n,target[j],reps,round(mean(vals),3),vals[int(.025*reps)],median(vals),vals[int(.975*reps)],
               at_least,(1+at_least)/(reps+1),at_most,(1+at_most)/(reps+1),median(x[2] for x in sim),len(seen),
               sum(hits[i].get(x,0)>j for i,x in enumerate(initial) if i not in seen),seed,6*size]

if __name__=='__main__':
    joined,split=catalogue()
    verify(joined,split)
    rows=[]
    for inner in (True,False):
        for strict in (False,True):
            for row in test(joined,split[inner],inner,strict,20261224+int(strict)+2*int(not inner)):
                print(*row,flush=True)
                rows.append(row)
    write('summary.tsv','control score pairs observed draws mean q025 median q975 ge_count ge_plus_one le_count le_plus_one median_changes mobile observed_never_moved seed proposals',rows)
