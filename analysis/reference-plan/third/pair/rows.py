"""Exploratory line coincidence control for the strongest tier pair."""
import csv,math
from collections import Counter, defaultdict
from pathlib import Path
from itertools import combinations
D=Path(__file__).resolve().parent
A=D.parents[2]
def read(file):
    with file.open() as h:yield from csv.DictReader(h,delimiter='\t')
def save(file,header,rows):
    with (D/(file+'.tsv')).open('w',newline='') as h:
        w=csv.writer(h,delimiter='\t',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
metadata={}; eligible={}
for l in read(A/'sentences/intervals.tsv'):
    if l['rule']!='excess' or l['sample']=='pilot':continue
    for i in range(int(l['start']),int(l['end'])+1):
        line=l['scan'],str(i)
        metadata[line]=('first' if i==int(l['start']) else 'last' if i==int(l['end']) else 'body')
for r in read(D/'widths.tsv'):
    k=r['scan'],r['row']
    if k in metadata:eligible[k]=int(r['locations'])
assert metadata.keys()==eligible.keys()
sites=defaultdict(set); closed=Counter()
for r in read(D/'hits.tsv'):
    for m,c in [('details','same_details'),('strict','strict'),('firm','firm')]:
        if r[c]=='1':
            sites[m,r['id']].add((r['scan'],r['line']))
            closed[m,r['id'],r['after']=='end']+=1
def stratify(l,scope):
    return (l[0],metadata[l] if scope!='face' else '',eligible[l]//10 if scope=='length' else '')
def measure(x,y,scope):
    N=Counter(stratify(l,scope) for l in metadata)
    A=Counter(stratify(l,scope) for l in x)
    B=Counter(stratify(l,scope) for l in y)
    obs=len(x&y);pmf={0:1};mean=0
    for c in sorted(A.keys()&B.keys()):
        n,a,b=N[c],A[c],B[c]
        mean+=a*b/n
        nxt=Counter()
        for k in range(max(a+b-n,0),min(a,b)+1):
            p=math.comb(a,k)*math.comb(n-a,b-k)/math.comb(n,b)
            for i,v in pmf.items():nxt[i+k]+=v*p
        pmf=nxt
    assert abs(sum(pmf.values())-1)<1e-8
    return obs,round(mean,4),round(sum(v for i,v in pmf.items() if i>=obs),6)
out=[]
for mode in ['strict','firm','details']:
    x=sites[mode,'F050'];y=sites[mode,'F053']
    print(mode,len(x),len(y),closed[mode,'F050',True],closed[mode,'F053',True],sorted(x&y))
    for scope in ['face','position','length']:
        o,mu,tail=measure(x,y,scope)
        print(scope,o,mu,tail)
        out.append([mode,scope,len(metadata),len(x),len(y),closed[mode,'F050',True],closed[mode,'F053',True],o,mu,tail])
save('row-controls','mode conditioning lines F050_rows F053_rows F050_end_hits F053_end_hits together expected tail',out)
save('line-pool','scan row role locations F050_details F053_details F050_whole F053_whole',[(l[0],l[1],metadata[l],eligible[l],*(int(l in sites[m,f]) for m in ['details','strict'] for f in ['F050','F053'])) for l in metadata])
# Sum exact marginal upper-tail probabilities (union bound); no pair independence assumed.
# This accounts only for achieving the same raw tally in a chosen comparison family.
roster=list(read(D/'labels.tsv'))
codes={r['id']:r['codes'] for r in read(A/'translation/labels/register.tsv')}
out=[]
for mode,limit in [('details',5),('strict',2)]:
    score=defaultdict(list)
    for a,b in combinations(roster,2):
        f,g=a['id'],b['id']
        if not (a['scan']==b['scan'] and sites[mode,f] and sites[mode,g]):continue
        if codes[f]==codes[g]:continue
        if set(a['ink'].split()) & set(b['ink'].split()):continue
        for scope in ['position','length']:
            A=Counter(stratify(l,scope) for l in sites[mode,f]); B=Counter(stratify(l,scope) for l in sites[mode,g])
            total=Counter(stratify(l,scope) for l in metadata)
            pmf={0:1}
            for c in sorted(A.keys()&B.keys()):
                n,x,y=total[c],A[c],B[c]
                nxt=Counter()
                for k in range(max(x+y-n,0),min(x,y)+1):
                    p=math.comb(x,k)*math.comb(n-x,y-k)/math.comb(n,y)
                    for i,v in pmf.items():nxt[i+k]+=v*p
                pmf=nxt
            prob=sum(v for i,v in pmf.items() if i>=limit)
            if prob:out.append([mode,limit,scope,f,g,int(a['band']==b['band']),len(sites[mode,f]&sites[mode,g]),prob])
            score[scope,'all'].append(prob)
            if a['band']==b['band']:score[scope,'tier'].append(prob)
    for k,v in sorted(score.items()):print(mode,limit,k,len(v),sum(x>0 for x in v),sum(v))
save('family','mode threshold conditioning first second same_tier raw_lines tail',out)
endings=list(read(D/'ends.tsv'))
checks=[]
for i in [0,1,2,3,4]:
    sy={(r['scan'],r['row']) for r in endings if int(r['exact_tail_F050'])>=i}
    x=sites['details','F050']&sy
    y=sites['details','F053']&sy
    checks.append((i,len(sy),len(x),len(y),len(x&y),len(y-x)))
print(checks)
save('ending-control','match_length lines with_F050 with_F053 both F053_without_F050',checks)
