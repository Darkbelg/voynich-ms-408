"""Exploratory comparison. Use the book's complete positions only on specified scans."""
import csv, json, subprocess
from collections import defaultdict, Counter
from itertools import groupby, combinations, permutations
from pathlib import Path

HERE=Path(__file__).resolve().parent
A=HERE.parents[1]
CUR=A/'dictionary/10-review/visual/symbols/current'
CLIP=range(4,114)
SCANS=[*CLIP,130]
def read(path, sep='\t'):
    with open(path) as f:
        yield from csv.DictReader(f, delimiter=sep)

def save(name, cols, rows):
    with (HERE/name).open('w',newline='') as f:
        out=csv.writer(f, delimiter='\t',lineterminator='\n')
        out.writerow(cols.split())
        out.writerows(rows)

def current(name):
    for r in read(CUR/name):
        if int(r['scan'])<=130:
            if int(r['scan']) in SCANS:
                yield r

words={int(r['word']):r for r in current('words.tsv')}
positions=iter(current('locations.tsv'))
held={int(r['ink']) for r in current('held.tsv')}
outside={int(r['ink']) for r in read(A/'parallel/outside.csv',',')}
codes={r['code'] for r in read(CUR/'key.tsv')}
runs=defaultdict(list)
with subprocess.Popen(['node', A/'parallel/inventory.cjs',*map(str,SCANS)],stdout=subprocess.PIPE) as p:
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

curl=('G75',)
labels={}
bands=defaultdict(list)
for r in read(A/'grounding/zodiac130/spaces.tsv'):
    tag=f"{r['panel']}-{r['band']}-{r['head']}"
    bands[r['panel'],r['band']].append(tag)
    if r['refs']:
        parts=[seq(int(w)) for w in r['refs'].split()]
        if not all(parts): continue
        val=sum(parts,())
        labels[tag]=val
print("fully comparable",len(labels))
gem=[labels[f'3-middle-{i}'] for i in range(1,6)]
assert gem[0]==gem[2] and gem[1]==gem[0]+curl
assert gem[3][:4]+gem[3][5:]==gem[4]
forward=[]
for (panel,band),ids in bands.items():
    for a,b in zip(ids,ids[1:]+(ids[:1] if band!='top' else [])):
        if all(labels.get(x,())[-1:]==curl for x in (a,b)):
            forward.append((a,b))
checks={}
for a,b in permutations(labels,2):
    u,v=labels[a],labels[b]
    if u[-1:]!=curl or v[-1:]!=curl:continue
    for i in range(2,len(u)-2):
        if u[i]=='G75' and u[:i]+u[i+1:]==v:
            checks[a,b]=i+1
save('contrasts.tsv','longer shorter position_removed',[(a,b,i) for (a,b),i in checks.items()])
look={}
for (panel,band),ids in bands.items():
    for a,b in permutations([x for x in ids if labels.get(x,())[-1:]==curl],2):
        direction='forward' if (a,b) in forward else 'reverse' if (b,a) in forward else 'other'
        for op,first in [('both',labels[a]),('single',labels[a][:-1])]:
            look[direction,a,b,op]=first+labels[b]

z=labels['3-middle-15']
ivy=tuple('G64 G57 G8 G63 G2 G87 G64 G75'.split())
targets={'plain':gem[0],'plus':gem[1],'fourth':gem[3],'fifth':gem[4],
         'zodiac':z,'plant':ivy,'zodiac-plant':z[:4]+ivy[4:],'plant-zodiac':ivy[:4]+z[4:]}
wanted=set(look.values())|set(targets.values())
maxlen=max(map(len,wanted))
found=defaultdict(list)
frames=defaultdict(set)
samples=0
def line(w):
    ms=runs[w]
    return (ms[0]['scan'],words[w]['segment'],ms[0]['line'])
def ready(w):
    return seq(w) and all(m['line'] is not None and m['line']==line(w)[2] for m in runs[w])
for loc,ws in groupby((w for w in runs if int(words[w]['scan']) in CLIP),line):
    row=list(ws)
    for i,w in enumerate(row):
        if not ready(w):continue
        samples+=1
        val=()
        for j in range(i,len(row)):
            last=row[j]
            if not ready(last): break
            val+=seq(last)
            if len(val)>maxlen:break
            if val not in wanted:continue
            if i==j and 0<i<len(row)-1 and ready(row[i-1]) and ready(row[i+1]):
                frames[val].add((seq(row[i-1]),seq(row[i+1])))
            left=words[w]['before']
            right=words[last]['after']
            ms=[m for t in row[i:j+1] for m in runs[t]]
            found[val].append([words[w]['folio'],loc[0],loc[2],ms[0]['id'],ms[-1]['id'],j-i+1,left,right,
              ' '.join(str(m['id'])+':'+m['variant'] for m in ms if m['variant']),
              ' '.join(str(t) for t in row[i:j+1])])
save('passages.tsv','query folio scan row first last runs left right variants book_runs',
     [[k,*hit] for k,v in targets.items() for hit in found[v]])
save('pairs.tsv','direction first second retained matches first_inks',
     [[*k,len(found[v]),' '.join(str(h[3]) for h in found[v])] for k,v in look.items()])
print(samples,'runs',len(labels),'intervals',len(forward),'pairs',checks)
for name,v in targets.items():
    whole=[hit for hit in found[v] if hit[5]==1]
    print(name,len(found[v]),len(whole),sum(not any(x.startswith('possible') for x in h[6:8]) for h in whole),len(frames[v]))
print('both neighbours shared',len(frames[gem[0]] & frames[gem[1]]))
print(Counter((k[0],k[3],bool(found[v])) for k,v in look.items()))

joined=defaultdict(list)
divided=defaultdict(list)
for loc,ws in groupby((w for w in runs if int(words[w]['scan']) in CLIP),line):
    row=list(ws)
    for i,w in enumerate(row):
        if not ready(w):continue
        one=seq(w)
        if one[-1:]==curl:joined[one].append(w)
        if i+1==len(row) or not ready(row[i+1]):continue
        two=seq(row[i+1])
        if len(two)<3 or two[-1:]!=curl:continue
        internal=one[-1:]==curl
        base=one[:-1] if internal else one
        if len(base)<2:continue
        divided[base,two,internal].append((w,row[i+1]))
def mark(w):
    return runs[w][0]['id']
def firm(w):
    return not any(words[w][x].startswith('possible') for x in ('before','after'))
def scan(w):
    return int(words[w]['scan'])
summary=[]
sites=[]
for orig in (True,False):
    pairs=[(base,two) for base,two,o in divided if o==orig]
    for final in (True,False):
        hits=secure=0
        for base,two in pairs:
            combo=base+(curl if final else ())+two
            seen=good=False
            for w,u in divided[base,two,orig]:
                for j in joined[combo]:
                    if scan(j)==scan(w):continue
                    seen=True
                    certain=firm(w) and firm(u) and firm(j)
                    good|=certain
                    sites.append([int(orig),int(final),int(certain),words[w]['folio'],mark(w),
                                  mark(u),words[j]['folio'],mark(j),len(base),len(two)])
            hits+=seen
            secure+=good
        summary.append([int(orig),int(final),len(pairs),hits,secure])
save('opportunities.tsv','split_inner joined_inner distinct_pairs matched_pairs matched_firm',summary)
save('sites.tsv','split_inner joined_inner firm split_folio left right joined_folio joined left_size_without_curl right_size',sites)
print(summary)

# Distinguish the archived survey from the currently usable set.
prev={f"{r['panel']}-{r['band']}-{r['head']}" for r in read(A/'grounding/zodiac130/spaces.tsv') if r['known']=='1' and r['refs']}
assert prev-set(labels)=={'1-outer-7'} and not set(labels)-prev
assert len(labels)==75 and len(forward)==8
assert len([r for r in sites if r[2]])==6
print('single horizontal runs, outside boundaries firm')
for k in ('plain','plus'):
    print(k,sum(h[5]==1 and all(firm(int(i)) for i in h[-1].split()) for h in found[targets[k]]))

# Original sources for the photographs inspected here. Earlier work supplies its own source tables.
import hashlib
sources=[]
for r in read(A/'dictionary/10-review/corpus/sources.csv',','):
    n=int(r['order'])
    if n not in [22,30,46,53,65,86,106,109,130]:continue
    f=A.parent/r['file']
    assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
    sources.append([n,r['yale_label'],'../../../'+r['file'],r['yale_original_url'],r['institution'],
                    r['image_id'],r['retrieved'],'2026-12-24' if n not in (109,130) else '',r['sha256']])
assert len(sources)==9
save('sources.tsv','scan folio file original institution yale_id original_retrieval restored sha256',sources)

# Post-inspection availability check, without extending to new scans.
adjacent={}
for loc,ws in groupby((w for w in runs if int(words[w]['scan']) in CLIP),line):
    row=list(ws)
    for i,w in enumerate(row):
        if not ready(w):continue
        prev_w=row[i-1] if i>0 and ready(row[i-1]) else None
        next_w=row[i+1] if i+1<len(row) and ready(row[i+1]) else None
        adjacent[mark(w)]=prev_w,next_w

results=[]
for a,b,cert,f,left,right,h,one,_,_ in sites:
    if (a,b)!=(1,0):continue
    u,v=adjacent[left][0],adjacent[right][1]
    x,y=adjacent[one]
    def match(s,t):
        return '' if s is None or t is None else int(seq(s)==seq(t))
    results.append([cert,left,right,one,*[w or '' for w in (u,v,x,y)],match(u,x),match(v,y)])
save('neighbours.tsv','firm split_first split_second joined split_previous split_next joined_previous joined_next same_previous same_next',results)
for subset in (results,[r for r in results if r[0]]):
    comparable=[r for r in subset if '' not in r[-2:]]
    print('site combinations, both sides present, both match', len(subset),len(comparable),
          sum(r[-2:]==[1,1] for r in comparable))
