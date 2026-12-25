"""Find repeated immediate neighbours of the five stipulated name groups."""
import csv, io, random, subprocess, hashlib
from pathlib import Path
from collections import defaultdict, Counter
from itertools import combinations
here = Path(__file__).resolve().parent
analysis = here.parents[3]
trace = here.parents[1] / 'trace'
proj = analysis / 'rescan/shared/inventory.cjs'
dic = analysis / 'dictionary/10-review/visual/symbols/current'
inputs = {proj, analysis/'parallel/inventory.cjs', analysis/'parallel/lines/map.js'}

def rows(p):
    inputs.add(p)
    with p.open(encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f, delimiter='\t')

def save(name, cols, content):
    with (here/(name+'.tsv')).open('w', newline='') as f:
        wr = csv.writer(f, delimiter='\t', lineterminator='\n')
        wr.writerow(cols.split())
        wr.writerows(content)

captions = {r['anchor_run']: r for r in rows(trace/'captions.tsv') if r['anchor_run']}
assert len(captions) == 5
source = {r['run'] for r in captions.values()}
all_sites = {r['run']:r for r in rows(trace/'occurrences.tsv') if r['anchor_run'] in captions}
sites = {w:r for w,r in all_sites.items() if w not in source}
draw = {w:captions[r['anchor_run']]['drawing'] for w,r in sites.items()}
other_labels = {r['words']:r['id'] for r in rows(analysis/'translation/labels/register.tsv')
                if r['status']=='clear' and len(r['words'].split())==1}
marks = defaultdict(list)
data = subprocess.check_output(['node', proj], text=True)
for m in csv.reader(io.StringIO(data), delimiter='\t', quoting=csv.QUOTE_NONE):
    marks[m[2]].append(m)
held = {r['word'] for r in rows(dic/'held.tsv')}
codes = {r['code'] for r in rows(dic/'key.tsv')}
loc = defaultdict(list)
for r in rows(dic/'locations.tsv'):
    loc[r['word']].append(r)
leaf = {r['word']:r for r in rows(dic/'words.tsv') if r['register']=='leaf' and int(r['segment'])<900}
segment = defaultdict(list)
ready, firm, key, detail = set(),set(),{},{}
for w,ms in marks.items():
    if w not in leaf: continue
    r=leaf[w]
    segment[(r['scan'],r['segment'])].append(w)
    if r['status']!='comparable' or len(ms)<2: continue
    assert w not in held and len(ms)==len(loc[w]) and r['ink'].split()==[m[1] for m in ms]
    for m,z in zip(ms,loc[w]):
        assert m[6]=='form' and m[7] in codes and m[12]=='0'
        assert [m[1],m[4],m[5],*m[7:12]] == [z[k] for k in (
            'ink','panels','part','code','slants','variant','return_variant','contact')]
    if r['before'] in ('clear','start') and r['after'] in ('clear','end'): firm.add(w)
    key[w] = tuple(tuple(m[7:9]) for m in ms)
    detail[w] = tuple(tuple(m[7:12]) for m in ms)
    ready.add(w)
assert set(all_sites) == {w for w in ready if key[w] in {key[s] for s in source}}
assert len(ready)==35812
for w,r in all_sites.items():
    assert key[w]==key[r['anchor_run']]
    assert r['line']==marks[w][0][3]
    assert int(r['firm'])==int(w in firm)
def line(w):
    return marks[w][0][3]
def same_line(w,v):
    return line(w) and len({(m[0],m[3],m[4]) for m in marks[w]+marks[v]})==1
def ink(w):
    return ' '.join(m[1]+('.'+m[5] if m[5] else '') for m in marks[w])
def info(w):
    if not w: return ['']*5
    return [w,ink(w),leaf[w]['box'],leaf[w]['before'],leaf[w]['after']]
neighbours, pools, raw = {}, defaultdict(list), []
for (scan,segment_id),words in segment.items():
    for i,w in enumerate(words):
        if w not in ready: continue
        place='only' if len(words)==1 else 'first' if not i else 'last' if i==len(words)-1 else 'middle'
        for side,j in (('left',i-1),('right',i+1)):
            v = words[j] if 0<=j<len(words) else ''
            reason = ('segment edge' if not v else 'no shared row' if not same_line(w,v)
                      else 'incomplete or short' if v not in ready else 'eligible')
            pool=()
            if reason=='eligible':
                pool=(scan,side,place,w in firm and v in firm)
                neighbours[w,side]=(v,pool)
                pools[pool].append(v)
            if w in sites:
                raw.append([draw[w],sites[w]['section'],scan,marks[w][0][4],line(w),segment_id,
                            place,*info(w),side,reason,*info(v),int(pool[-1]) if pool else '',pool])
save('sites','name section scan panel line segment slot target target_ink target_box before after side eligibility neighbour neighbour_ink neighbour_box neighbour_before neighbour_after both_firm pool_size',
     [r[:-1]+[len(pools[r[-1]]) if r[-1] else ''] for r in raw])
site_pools = defaultdict(list)
for slot,(v,pool) in neighbours.items():
    if slot[0] in sites: site_pools[pool].append(slot)
actual = {s:neighbours[s][0] for ps in site_pools.values() for s in ps}
pairs, shared, result=defaultdict(list),[],set()
for side in ('left','right'):
    for a,b in combinations([w for w in sites if (w,side) in actual],2):
        x,y=(a,side),(b,side)
        v,u=actual[x],actual[y]
        clear=all(z in firm for z in (a,b,v,u))
        own=draw[a]==draw[b]
        plants=sites[a]['section']==sites[b]['section']=='H'
        if key[v]==key[u]:
            shared.append([side,draw[a],draw[b],a,b,v,u,int(own),int(clear),int(detail[v]==detail[u])])
            if not own:
                result.add((side,key[v]))
        for scope,use in [('all',not own),('plants',plants and not own),('same_name',own)]:
            if use:
                pairs[scope,side,'any'].append((x,y))
                if clear: pairs[scope,side,'firm'].append((x,y))
save('matches','side first_name second_name first_site second_site first_neighbour second_neighbour same_name firm same_detail',shared)
label_keys=defaultdict(list)
for v,id in other_labels.items():
    if v in ready: label_keys[key[v]].append(id)
save('predictions','scan row segment side neighbour target target_ink target_box target_caption_matches seed',(
    (leaf[w]['scan'],line(w),leaf[w]['segment'],side,v,w,ink(w),leaf[w]['box'],' '.join(label_keys[key[w]]),draw.get(w,''))
    for (w,side),(v,pool) in neighbours.items() if (side,key[v]) in result))
rng=random.Random(4082512)
trials=10000
def score(sample,k,p):
    return sum(k[sample[x]]==k[sample[y]] for x,y in p)
hist=defaultdict(Counter)
choices=[(s,d,c) for s in ('all','plants','same_name') for d in ('left','right') for c in ('any','firm')]
modes = [('exact',detail),('pooled',key)]
for _ in range(trials):
    sample={}
    for pool,slots in site_pools.items():
        sample.update(zip(slots,rng.sample(pools[pool],len(slots))))
    for group in choices:
        for mode,k in modes:
            hist[group,mode][score(sample,k,pairs[group])]+=1
counts=[]
for group in choices:
    for mode,k in modes:
        h=hist[group,mode]
        observed=score(actual,k,pairs[group])
        counts.append([*group,mode,len(pairs[group]),observed,trials,round(sum(i*n for i,n in h.items())/trials,5),h[0],sum(n for i,n in h.items() if i>=observed)])
save('counts','scope side edges variants opportunities observed shuffles mean zeros at_least',counts)
save('inputs','path sha256',[(p.relative_to(analysis.parent),hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(inputs)])
print('noncaption sites',len(sites),'neighbours',len(actual),'matches',shared)
