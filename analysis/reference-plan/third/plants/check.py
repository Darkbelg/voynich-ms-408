"""Compare the pictured referents in the book's working inventory. No letter or language assignment."""
from pathlib import Path
from collections import defaultdict, Counter
import csv, itertools, hashlib
P=Path(__file__).resolve().parent
A=P.parents[2]
C=A/'dictionary/10-review/visual/symbols/current'
T=A/'translation'
assert hashlib.sha256((P/'plan.md').read_bytes()).hexdigest()=='aec69be3d5fe9aa704a66443c0e39aeaef57275462faac2c9dcea076b836f5de'
pairs={'V14':[('F054',96)],'V16':[('F061',95)],'V22':[('F094',174)],'V38':[('F203',74),('F204',4)],'V39':[('F205',94),('F206',64)],'V41':[('F212',36)]}
sources=set()
def read(path):
    sources.add(path)
    with path.open(newline='') as f:
        yield from csv.DictReader(f,delimiter='\t')
def save(stem,fields,rows):
    with (P/(stem+'.tsv')).open('w',newline='') as f:
        d=csv.writer(f,delimiter='\t',lineterminator='\n')
        d.writerow(fields.split())
        d.writerows(rows)
s=Counter(int(r['scan']) for r in read(A/'herbal-index/voynich.tsv') if r['id'].startswith('H'))
large={n for n in s if s[n]==1}
assert len(large)==119
vs={r['vessel']:int(r['scan']) for r in read(P.parents[1]/'roster.tsv') if r['role'] not in {'no_block','check'}}
blocks={w:r['vessel'] for r in read(T/'paired_labels/blocks.tsv') if r['vessel'] in vs for w in r['words'].split()}
assert set(blocks.values())==set(vs) and len(vs)==33
skip={w for r in read(T/'labels/queries.tsv') for w in r['words'].split()}
skip|={r['run'] for r in read(T/'vessels/inscriptions.tsv') if r['run']}
held={r['word'] for r in read(C/'held.tsv')}
key={r['code'] for r in read(C/'key.tsv')}
words={}
local=defaultdict(list)
line=defaultdict(list)
for r in read(C/'words.tsv'):
    w=r['word']
    n=int(r['scan'])
    if w in blocks: t=blocks[w]
    elif n in large and int(r['segment'])<100 and r['register']=='leaf' and r['rotation']=='0': t=n
    else:continue
    line[t,r['segment']].append(w)
    if w not in skip and w not in held and r['status']=='comparable':
        words[w]=r
for r in read(C/'locations.tsv'):
    if r['word'] in words: local[r['word']].append(r)
assert all([r['ink'] for r in local[w]]==words[w]['ink'].split() for w in words)
assert all(r['tentative']=='0' and r['code'] in key for w in words for r in local[w])
def firm(w):
    return words[w]['before'] in ('clear','start') and words[w]['after'] in ('clear','end')
def box(x):
    a,b,c,d=zip(*(map(int,r['box'].split()) for r in x))
    return ' '.join(map(str,(min(a),min(b),max(c),max(d))))
def detail(x):
    return tuple(tuple(r[k] for k in ('code','variant','slants','return_variant','contact')) for r in x)
def span(x):
    return [' '.join(r['ink']+('.'+r['part'] if r['part'] else '')+('+'+r['aliases'].replace(' ','+') if r['aliases'] else '') for r in x), box(x), int(firm(x[0]['word']) and firm(x[-1]['word']))]
def collect(mode):
    # A missing or held position always breaks the stream. Never bridge possible columns.
    runs=defaultdict(lambda:defaultdict(list))
    for (t,row),ws in line.items():
        tail=[]
        for w in ws:
            if w not in words:
                tail=[]
                continue
            x=local[w]
            if mode=='window':
                for r in x:
                    if tail and int(r['box'].split()[0])-int(tail[-1]['box'].split()[2])>150:tail=[]
                    tail=(tail+[r])[-6:]
                    if len(tail)==6:
                        runs[t][tuple(z['code'] for z in tail)].append(tail)
            elif len(x)>=4 and (mode!='firm' or firm(w)):
                k=detail(x) if mode in ('strict','firm') else tuple(z['code'] for z in x)
                runs[t][k].append(x)
    return runs
stats=[]
examples=[]
summary=[]
counts=[]
for mode in ['strict','firm','base','window']:
    runs=collect(mode)
    for t in sorted(large)+sorted(vs):
        counts.append([mode,t,len(runs[t]),sum(map(len,runs[t].values()))])
    a=Counter(j for n in large for j in runs[n])
    b=Counter(j for v in vs for j in runs[v])
    hits={}
    for v in pairs:
        for u,targets in pairs.items():
            for f,n in targets:
                sc=0
                e=[]
                for j in sorted(runs[v].keys() & runs[n].keys()):
                    rare=a[j]<=5 and b[j]<=2
                    sc+=rare
                    for y in runs[v][j]:
                        e.append((j,int(y[0]['ink']),int(y[-1]['ink']),rare))
                        for z in runs[n][j]:
                            examples.append([mode,int(v==u),v,u,f,n,len(j),a[j],b[j],int(rare),*span(y),*span(z)])
                hits[v,n]=e
                stats.append([mode,int(v==u),v,u,f,n,len({p[0] for p in e}),sc])
    def score(v,u,rare):
        ts=[[p for p in hits[v,n] if p[3] or not rare] for f,n in pairs[u]]
        individual=sum(bool(t) for t in ts)
        if len(ts)==1:return individual,0,0
        def ok(a,b):return int(any(x[0]!=y[0] and x[2]<y[1] for x in a for y in b))
        return individual,ok(*ts),ok(*ts[::-1])
    for rare in (True,False):
        scores={(v,u):score(v,u,rare) for v in pairs for u in pairs}
        for same in (False,True):
            perm=[tuple(sum(z) for z in zip(*(scores[v,u] for v,u in zip(pairs,us)))) for us in itertools.permutations(pairs)
                  if not same or all(vs[v]==vs[u] for v,u in zip(pairs,us))]
            for i,metric in enumerate(['single','ordered','reverse']):
                y=[r[i] for r in perm]
                summary.append([mode,int(rare),int(same),metric,y[0],round(sum(y)/len(y),4),max(y),sum(q>=y[0] for q in y),len(y)])
save('counts','mode source types tokens',counts)
save('assignments','mode own vessel proposed_vessel small large_scan matches scarce',stats)
save('matches','mode own vessel proposed_vessel small large_scan length large_scans blocks scarce block_ink block_box block_edges_firm large_ink large_box large_edges_firm',examples)
save('summary','mode scarce_only within_scan metric observed mean maximum at_least_observed permutations',summary)
save('inputs','source sha256',[(str(p.relative_to(A.parent)),hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(sources)])
print('single-scan pages with opportunities',[(m,sum(bool(n) for mode,t,n,q in counts if mode==m and type(t)==int)) for m in ['strict','firm','base','window']])
