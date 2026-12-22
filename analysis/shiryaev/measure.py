"""Audit visual-guide recurrences. Run from this directory with Python 3."""
import csv, json, random, math, hashlib, subprocess, itertools, gzip
from collections import defaultdict, Counter
from pathlib import Path
from statistics import mean
from dataclasses import dataclass

def read(path):
    with open(path) as f: return list(csv.DictReader(f, delimiter='\t'))
def save(name,rows):
    rows=list(rows)
    with open('results/'+name+'.tsv','w') as stream:
        w=csv.DictWriter(stream,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

pages={int(r['scan']): r for r in read('../cup-audit/design/folds.tsv')}
layout=json.loads(Path('../parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
index={int(w['word']): w for w in read('../dictionary/10-review/visual/symbols/words.tsv')}
symbols={r['code']:r['symbol'] for r in read('../parallel/groups.tsv')}
def show(g):return ''.join(symbols[c] for c in g) if g else '?'
def leaf(n):return int(pages[n]['component'])
def fold(n):return int(pages[n]['fold'])
def region(n):
    if n<=113:return 'early'
    if 135<=n<=154:return 'figures'
    if n>=183:return 'late'
    return 'other'
@dataclass
class Run:
    w:int
    g:tuple
    left:int
    right:int
    inks:list
    before:str
    after:str
    @property
    def x(self):return (self.left+self.right)/2
def data():
    # Keep expanded signs exactly as exported. For bitwise replay use the archived projection.
    path=Path('projection.tsv.gz')
    if not path.exists():
        buf=subprocess.check_output(['node','../grounding/display.cjs',*map(str,range(1,214))])
        path.write_bytes(gzip.compress(buf,mtime=0))
    content=gzip.decompress(path.read_bytes())
    print('Guide projection SHA256',hashlib.sha256(content).hexdigest())
    marks=defaultdict(list)
    for r in csv.reader(content.decode().splitlines(),delimiter='\t'):
        marks[int(r[1])].append(r)
    return marks
def segments(marks,policy):
    out={}
    for n in range(3,206):
        for row,words in sorted(layout[str(n)]['rows'].items(),key=lambda z:int(z[0])):
            # Keep unmapped slots as barriers. Never slide a later run across them.
            for j,(seg,group) in enumerate(itertools.groupby(words,lambda w:index.get(w,{}).get('segment'))):
                runs=[]
                for w in group:
                    if seg is None:
                        runs.append(Run(w,(),0,0,[],'missing','missing'))
                        continue
                    a=index[w]; m=marks.get(w,[])
                    assert int(a['scan'])==n and all(int(t[0])==n for t in m)
                    before,after=a['before'],a['after']
                    ok=m and not a['features'] and not a['span'] and all(t[3]!='?' and t[6]==t[11]=='0' for t in m)
                    if policy=='clear' and ('possible' in before+after or '^' in before+after):ok=False
                    if policy=='full' and ({t[2] for t in m}!=set(a['ink'].split()) or '^' in before+after):ok=False
                    codes=tuple(t[3] for t in m) if ok else ()
                    runs.append(Run(w,codes,min((int(t[7]) for t in m),default=0),max((int(t[9]) for t in m),default=0),
                                    [t[2] for t in m],before,after))
                if policy=='join':
                    merged=[]
                    for b in runs:
                        if merged and b.before.startswith('possible'):
                            a=merged[-1]
                            a.g=a.g+b.g if a.g and b.g else ()
                            a.right=max(a.right,b.right)
                            a.inks+=b.inks
                            a.after=b.after
                        else:merged.append(b)
                    runs=merged
                out[n,int(row),j]=runs
    return out

def windows(ls,k):
    for i in range(len(ls)-k+1):
        win=ls[i:i+k]
        if all(r.g for r in win):yield i,win
def singleton(rows):
    return {(n,r):ls for (n,r,s),ls in rows.items() if not s and (n,r,1) not in rows
            and ls[0].before=='start' and ls[-1].after=='end'}
def four(rows):
    for (n,row,s),ls in rows.items():
        for i,win in windows(ls,4):yield n,row,s,i,win
def count4(v):
    a,b,c,d=v
    return (1,int(c==d),int(b==d),int(a==d),int(a==c!=b),int(a==c!=b==d),int(a==b==c==d))
def bysection(rows,policy):
    results=defaultdict(Counter)
    labels=['targets','back1','back2','back3','ABA_any','ABAB','AAAA','last1','last2','last3','edit1','edit2','edit3','prefix1','prefix2','prefix3','suffix1','suffix2','suffix3']
    for n,row,s,i,win in four(rows):
        v=[x.g for x in win]
        target=v[-1]
        priors=v[2::-1]
        counts=count4(v)+tuple(int(len(target)>=5 and g!=target and g[:-1]==target[:-1]) for g in priors)
        counts+=tuple(int(edit1(g,target)) for g in priors)
        for part in (slice(2),slice(-2,None)):
            counts+=tuple(int(min(len(g),len(target))>=3 and g!=target and g[part]==target[part]) for g in priors)
        for key in ['all',region(n),str(n)]:results[key].update(dict(zip(labels,counts)))
    return [dict(policy=policy,sample=k,**c) for k,c in results.items()]
def edit1(a,b):
    if len(a)==len(b):return sum(i!=j for i,j in zip(a,b))==1
    if len(a)>len(b):a,b=b,a
    return len(b)==len(a)+1 and any(a==b[:i]+b[i+1:] for i in range(len(b)))
def patterns(rows,policy):
    one=singleton(rows);patterns=[]; examples=[]
    for k in [3,4,6]:
        for split in range(k):
            hits=zero=total=aba=0
            for (n,row,s),ls in rows.items():
                if split:
                    if s or (n,row) not in one or (n,row+1) not in one:continue
                    nxt=one[n,row+1]
                    if len(ls)<split or len(nxt)<k-split:continue
                    x=ls[-split:]+nxt[:k-split]
                    wins=[(len(ls)-split,x)] if all(r.g for r in x) else []
                else:wins=windows(ls,k)
                for i,x in wins:
                    v=[r.g for r in x];total+=1
                    alt=v[0]!=v[1] and v[2:]==v[:-2]
                    same=len(set(v))==1
                    aba+=v[0]==v[2]!=v[1]
                    hits+=alt;zero+=same
                    if alt or same:
                        examples.append(dict(policy=policy,k=k,split=split,kind='alt' if alt else 'same',scan=n,folio=pages[n]['folio'],row=row,segment=s,start=i+1,
                            runs=' '.join(str(r.w) for r in x),guides=' '.join(map(show,v)),first_ink=' '.join(r.inks[0] for r in x),
                            gap_after=' '.join(r.after for r in x)))
            patterns.append(dict(policy=policy,k=k,split=split,total=total,ABA_start=aba,alternating=hits,same=zero))
    return patterns,examples
def above(rows,policy):
    one=singleton(rows)
    for mode in ('ordinal','nearest','opening_pair'):
        cnt=Counter()
        for (n,row),ls in one.items():
            if not all((n,row-j) in one for j in (1,2,3)):continue
            sources=[one[n,row-j] for j in (1,2,3)]
            if mode=='opening_pair':
                v=[tuple(r.g for r in x[:2]) for x in [ls]+sources]
                if not all(len(x)==2 and all(x) for x in v):continue
                pairs=[v]
            else:
                pairs=[]
                for i,b in enumerate(ls):
                    if mode=='ordinal' and min(map(len,sources))<=i:continue
                    ss=[x[i] if mode=='ordinal' else min(x,key=lambda r:abs(r.x-b.x)) for x in sources]
                    if mode=='nearest' and max(abs(r.x-b.x) for r in ss)>100:continue
                    v=[b.g]+[r.g for r in ss]
                    if all(v):pairs.append(v)
            for v in pairs:
                cnt['targets']+=1
                for d in (1,2,3):cnt['above'+str(d)]+=int(v[0]==v[d])
        yield dict(policy=policy,mode=mode,**cnt)

def bootstrap(summary):
    for policy in ['book','join','clear','full']:
        sub=[r for r in summary if r['policy']==policy and r['sample'].isdigit()]
        for kind in ['back','last','edit','prefix','suffix']:
            rng=random.Random(408)
            agg=defaultdict(Counter)
            for r in sub:
                x=agg[leaf(int(r['sample']))]
                for key in ['targets',kind+'1',kind+'2',kind+'3']:x[key]+=r[key]
            m=list(agg.values())
            totals=sum(x['targets'] for x in m)
            for dist in [1,3]:
                pairs=[(x[kind+'2']-x[kind+str(dist)],x['targets']) for x in m]
                xs=[]
                for _ in range(2000):
                    difs,ns=zip(*rng.choices(pairs,k=len(pairs)))
                    if sum(ns):xs.append(100*sum(difs)/sum(ns))
                xs.sort()
                yield dict(policy=policy,metric=kind,contrast='2-'+str(dist),clusters=len(m),
                    pp=round(100*sum(x for x,n in pairs)/totals,5),low=round(xs[len(xs)//40],5),high=round(xs[-len(xs)//40-1],5))
if __name__=='__main__':
    source=data();summary=[];pat=[];ex=[];vert=[]
    for policy in ['book','join','clear','full']:
        rows=segments(source,policy)
        print(policy,len(rows),len(singleton(rows)),sum(map(len,rows.values())),sum(bool(r.g) for ls in rows.values() for r in ls))
        summary.extend(bysection(rows,policy))
        p,e=patterns(rows,policy)
        pat.extend(p);ex.extend(e);vert.extend(above(rows,policy))
    save('rates',summary);save('patterns',pat);save('matches',ex);save('above',vert)
    save('intervals',bootstrap(summary))
