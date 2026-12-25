"""Look for paired quotations of whole f68r field inscriptions."""
from pathlib import Path
import csv, subprocess, json, math, random, statistics
from collections import defaultdict, Counter
from itertools import combinations
here=Path(__file__).resolve().parent
A=here.parents[2]
cur=A/'dictionary/10-review/visual/symbols/current'
scans=range(3,179)
def table(file,d='\t'):
    with file.open() as f:
        yield from csv.DictReader(f,delimiter=d)
def save(file,headers,rows):
    with (here/file).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(headers.split())
        w.writerows(rows)
def current(name):
    for r in table(cur/name):
        if int(r['scan'])>max(scans):break
        if int(r['scan']) in scans:yield r
words={int(w['word']):w for w in current('words.tsv')}
positions=iter(current('locations.tsv'))
held={int(w['ink']) for w in current('held.tsv')}
outside={int(w['ink']) for w in table(A/'parallel/outside.csv',',')}
codes={r['code'] for r in table(cur/'key.tsv')}
segments=defaultdict(list)
marks=defaultdict(list)
with subprocess.Popen(['node', A/'parallel/inventory.cjs',*map(str,scans)],stdout=subprocess.PIPE) as p:
    for s in p.stdout:
        m=json.loads(s)
        loc=next(positions)
        w=m['word']
        assert (int(loc['ink']),loc['code'],loc['variant'],int(loc['word']),loc['status'])==(
            m['id'],m['code'] or '',m['variant'] or '',w,m['status'])
        assert not outside.intersection([m['id'],*m['aliases']])
        m['good']=words[w]['status']=='comparable'
        if m['good']:
            assert m['code'] in codes and not (m['feature'] or m['tentative'] or m['id'] in held)
        n=m['scan']
        seg=int(words[w]['segment'])
        if w not in marks:segments[n,seg].append(w)
        marks[w].append(m)
    assert p.wait()==0 and next(positions,None) is None
sources={}
panels={}
for r in table(A/'grounding/star-search/summary.tsv'):
    if r['kind']=='field' and '.' not in r['site']:
        i=int(r['site'][1:])
        assert list(map(int,r['runs'].split()))==segments[123,i]
        sources[i]=segments[123,i]
        panels[i]=r['panel']
assert len(sources)==53
def collect(ws): return [m for w in ws for m in marks[w]]
def box(ws):
    coords=[m['box'] for m in collect(ws)]
    return [f(col) for f,col in zip((min,min,max,max),zip(*coords))]
def midpoint(ws):
    x,y,a,b=box(ws)
    return ((x+a)/2,(y+b)/2)
def priority(i,j):return math.dist(midpoint(sources[i]),midpoint(sources[j]))
next_site={i:min((j for j in sources if i!=j and panels[i]==panels[j]),key=lambda j:priority(i,j)) for i in sources}
def key(i,j):return min(i,j),max(i,j)
def base(ws):return tuple(m['code'] for m in collect(ws))
def fine(ws):return tuple((m['code'],m.get('variant'),m['slants'],m.get('returnVariant'),m.get('contact')) for m in collect(ws))
def valid(ws):return all(m['good'] for m in collect(ws))
def ids(ws):return ' '.join(str(m['id'])+(('/'+str(m['part'])) if m['part'] else '') for m in collect(ws))
def join(a):return ' '.join(map(str,a))
def cuts(ws):return tuple(len(marks[w]) for w in ws)
def firm(ws):return all('possible' not in [words[w]['before'],words[w]['after']] for w in ws)
index=defaultdict(list)
for i,ws in sources.items():
    if valid(ws):index[base(ws)].append(i)
complete={i for sites in index.values() for i in sites}
neighbours={key(i,j) for i,j in next_site.items() if {i,j}<=complete}
pairs={key(i,j) for i,j in combinations(complete,2) if panels[i]==panels[j] and base(sources[i])!=base(sources[j])}
max_len=max(map(len,index))
print('complete',len(complete),'near',len(neighbours),'eligible',len(pairs&neighbours),'all',len(pairs))
hits=[]
freq=Counter()
records=[]
for (n,seg),ws in segments.items():
    if n==123:continue
    occ=[]
    for a,w in enumerate(ws):
        for b in range(a+1,len(ws)+1):
            t=ws[a:b]
            if not valid(t) or len(base(t))>max_len:break
            for i in index.get(base(t),[]):
                preserved=int(cuts(sources[i])==cuts(t))
                strict=int(fine(sources[i])==fine(t))
                occ.append((a,b,i,preserved,strict))
                freq[i]+=preserved
                records.append((i,n,seg,join(t),ids(t),join(box(t)),preserved,strict,int(firm(t))))
    for (a,b,i,k,l),(c,d,j,r,s) in combinations(occ,2):
        if b>c or key(i,j) not in pairs:continue
        row=(n,words[ws[0]]['folio'],seg,i,j,int(key(i,j) in neighbours),c-b,int(k and r),int(l and s),int(firm(ws[a:b]) and firm(ws[c:d])),join(ws[a:b]),join(ws[c:d]),ids(ws[a:b]),ids(ws[c:d]),join(box(ws[a:b])),join(box(ws[c:d])))
        hits.append(row)
save('pairs.tsv','scan folio segment first second nearest between divisions variants firm runsA runsB inkA inkB boxA boxB',hits)
save('matches.tsv','site scan segment runs ink box divisions variants firm',records)
save('sources.tsv','site panel runs ink box complete nearest distance_px occurrences_preserving_divisions',((i,panels[i],join(ws),ids(ws),join(box(ws)),int(i in complete),next_site[i],round(priority(i,next_site[i]),1),freq[i]) for i,ws in sources.items()))
print('hits',len(hits))
for x in hits:
    if x[5] or x[6]==0:print(x[:12])
rng=random.Random(408)
pool=[sorted(i for i in complete if panels[i]==p) for p in sorted(set(panels.values()))]
tests=[]
for preserve in (1,0):
    for adjacent in (1,0):
        for strict in (0,1):
            h=[r for r in hits if r[7]>=preserve and (not adjacent or not r[6]) and r[8]>=strict]
            seen=defaultdict(set)
            for rec in h:seen[key(*rec[3:5])].add(rec[0])
            twice={ij for ij in seen if len(seen[ij])>1}
            tests.append((preserve,adjacent,strict,h,set(seen),twice))
counts=[[] for test in tests]
for b in range(9999):
    draw={i:j for group in pool for i,j in zip(group,rng.sample(group,len(group)))}
    mapped={key(draw[i],draw[j]) for i,j in neighbours}
    for t,test in enumerate(tests):
        counts[t].append(len(test[4]&mapped))
stats=[]
for u,(preserve,adjacent,strict,h,seen,twice) in enumerate(tests):
    n=len(seen&neighbours)
    row=(preserve,adjacent,strict,len(h),len(seen),len(twice),sum(x[5] for x in h),n,len(twice&neighbours),round(statistics.mean(counts[u]),3),sum(x>=n for x in counts[u]))
    stats.append(row)
    print(row)
save('results.tsv','preserve_divisions adjacent strict occurrences source_pairs repeated_pairs near_occurrences near_pairs repeated_near_pairs mean_shuffled_pairs at_least_observed_of_9999',stats)
exec((here/'bands.py').read_text())
exec((here/'replication.py').read_text())
