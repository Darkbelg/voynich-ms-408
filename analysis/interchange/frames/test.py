"""Look for substitutions between two whole, unchanged neighbours on different leaves."""
import csv, json, subprocess, hashlib, random, statistics
from pathlib import Path
from collections import defaultdict, Counter
from itertools import groupby, combinations
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

OUT = Path(__file__).resolve().parent
A = OUT.parents[1]
def read(path):
    with (A / path).open() as f:
        yield from csv.DictReader(f, delimiter='\t')

def save(name, entries):
    with (OUT/name).open('w') as f:
        out = csv.DictWriter(f, fieldnames=entries[0], delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(entries)

display = subprocess.check_output(['node', A/'grounding/display.cjs', *map(str,range(1,214))])
print('visual book', hashlib.sha256(display).hexdigest())
marks = defaultdict(list)
for m in csv.reader(display.decode().splitlines(), delimiter='\t'):
    marks[int(m[1])].append(m)
words = {int(w['word']):w for w in read('dictionary/10-review/visual/symbols/words.tsv')}
leaf = {int(w['scan']):int(w['component']) for w in read('cup-audit/design/folds.tsv')}
layout = json.loads((A/'parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
ok = {r['site'] for r in read('cup-audit/results/observations.tsv') if r['case']=='support'}
ok.update(r['site'] for r in read('cup-audit/results/verdicts.tsv') if r['outcome']=='revised')
exclude = {i for r in read('cup-audit/design/sites.tsv') if r['site'] not in ok for i in r['ids'].split()}
exclude.update(i for r in read('alternation/cups/recheck/results/verdicts.tsv') if r['action']=='open' for i in r['ids'].split())

def problem(w):
    if w not in words or not marks.get(w):
        return 'absent'
    d = words[w]
    if d['features'] or d['span'] or '^' in d['before']+d['after']:
        return 'link'
    if set(d['ink'].split()) - {m[2] for m in marks[w]}:
        return 'incomplete_IDs'
    if any('1' in (m[6],m[11]) or m[5]=='?' for m in marks[w]):
        return 'unresolved'
    return ''

segments = []
info = {}
for n,page in layout.items():
    for line,ws in page['rows'].items():
        for _, seq in groupby(ws, lambda w:words.get(w,{}).get('segment')):
            seg = list(seq)
            if seg[0] not in words:
                print('unmapped', n,line,seg[:2],sum(len(marks[w]) for w in seg))
                continue
            assert seg==list(range(seg[0],seg[-1]+1))
            assert words[seg[0]]['before']=='start' and words[seg[-1]]['after']=='end'
            for w in seg:
                assert w not in info
                info[w]=(int(n),int(line))
            segments.append(seg)

reason={w:problem(w) for w in info}
text={w:''.join(m[5] for m in marks[w]) for w in info}
disputed={w for w in info if any(m[2] in exclude for m in marks[w])}
print(len(info),len(segments),Counter(reason.values()),len(disputed))

# Each item points to one or more original runs. A mask never joins neighbours.
def prepare(mode):
    groups, runs, values, contexts = [], [], [], []
    for seg in segments:
        cluster = []
        for w in seg:
            if mode=='join' and words[w]['before']=='possible':
                cluster[-1].append(w)
            else:
                cluster.append([w])
        start = len(runs)
        for k, unit in enumerate(cluster):
            runs.append(unit)
            valid = all(not reason[w] and (mode!='strict' or w not in disputed) for w in unit)
            values.append(''.join(text[w] for w in unit) if valid else '')
            contexts.append((words[unit[0]]['before'],words[unit[-1]]['after']))
        groups.append(range(start,len(runs)))
    where = []
    for group in groups:
        for i in group[1:-1]:
            if not all(values[i-1:i+2]): continue
            if mode=='clear' and 'possible' in contexts[i]: continue
            n,row = info[runs[i][0]]
            where.append((i,leaf[n]))
    return runs,values,contexts,groups,where

def counts(values, where, details=False, rights=None):
    if rights is None: rights=values
    frames = {}
    for i,lg in where:
        key = (values[i-1],rights[i+1])
        frames.setdefault(key,[]).append((lg,values[i],i))
    cross = exact = exact_distinct = varied = clean = replicated = replicated_distinct = 0
    swaps = defaultdict(list)
    records = []
    for (l,r), samples in frames.items():
        if len(samples)<2:continue
        same = different = independent = both = all_unique = False
        for (u,a,i),(v,b,j) in combinations(samples,2):
            if u==v: continue
            if a==b:
                same=True
                if a not in (l,r) and l!=r: all_unique=True
            else:
                different=True
                if a not in (l,r) and b not in (l,r) and l!=r:
                    independent=True
                    swaps[tuple(sorted((a,b)))].append((l,r,u,v,i,j))
        if not (same or different):continue
        cross+=1
        exact+=same
        exact_distinct+=all_unique
        varied+=different
        clean+=independent
        if same and different and len(samples)>=4:
            leaves = defaultdict(set)
            for u,a,i in samples:leaves[a].add(u)
            both = any(min(len(x),len(y))>=2 and len(x|y)>=4 for x,y in combinations(leaves.values(),2))
            replicated+=both
            if both and l!=r:
                others=[v for m,v in leaves.items() if m not in (l,r)]
                replicated_distinct+=any(min(len(x),len(y))>=2 and len(x|y)>=4 for x,y in combinations(others,2))
        if details:
            records.extend((l,r,u,a,i,same,different,independent,both) for u,a,i in samples)
    reused = {}
    for pair, options in swaps.items():
        for x,y in combinations(options,2):
            if x[:2]!=y[:2] and len(set(x[2:4]+y[2:4]))==4:
                reused[pair]=(x,y)
                break
    return (cross,exact,exact_distinct,varied,clean,replicated,replicated_distinct,len(reused)),records,reused

modes = ['index','strict','clear','join']
corpora = {mode:prepare(mode) for mode in modes}
keys = ('cross','same','same_distinct','vary','distinct','replicated','replicated_distinct','reused')
results=[]
for mode,(runs,values,contexts,groups,where) in corpora.items():
    nums,records,reused = counts(values,where,True)
    print(mode, len(runs), sum(map(bool,values)),len(where),dict(zip(keys,nums)),flush=True)
    for l,r,u,a,i,same,diff,clean,both in sorted(records):
        triple=runs[i-1:i+2]
        n,row = info[runs[i][0]]
        ms = [[m for w in unit for m in marks[w]] for unit in triple]
        def box(ms):
            return ' '.join(str(f(int(m[c]) for m in ms)) for c,f in [(7,min),(8,min),(9,max),(10,max)])
        results.append(dict(mode=mode,left=l,middle=a,right=r,same=int(same),vary=int(diff),
                       distinct=int(clean),replicated=int(both),reused_example=int(any(i in x[4:] for choices in reused.values() for x in choices)),
                       leaf_group=u,scan=n,folio=words[runs[i][0]]['folio'],row=row,
                       runs=' | '.join(' '.join(map(str,unit)) for unit in triple),
                       gaps=' '.join(words[w]['before'] for unit in triple for w in unit)+' '+contexts[i+1][1],
                       box_gaps=' '.join(str(int(y[0][7])-int(x[-1][9])) for x,y in zip(ms,ms[1:])),
                       boxes=' | '.join(map(box,ms)),ink=' | '.join(' '.join(m[2] for m in item) for item in ms)))
save('locations.tsv',results)
save('examples.tsv',[d for d in results if (d['mode']=='clear' and d['reused_example']) or
                                        (d['mode']=='index' and d['replicated'])])
save('excluded.tsv',[dict(run=w, scan=info[w][0], row=info[w][1], reason=reason[w] or 'cups_only',
                          disputed=int(w in disputed), original_ink=words[w]['ink'])
                     for w in info if reason[w] or w in disputed])

def simulate(params):
    mode,method,batch,rounds=params
    runs,values,contexts,groups,where=corpora[mode]
    observed=counts(values,where)[0]
    buckets=defaultdict(list)
    if method=='pairs':
        # Re-pair eligible triple records. The right edge moves only within
        # a scan and middle type, preserving both adjacent pair inventories.
        for i,lg in where:
            scan,row=info[runs[i][0]]
            buckets[scan,values[i]].append(i+1)
    else:
        for group in groups:
            for i in group[1:-1]:
                if not values[i]: continue
                scan,row=info[runs[i][0]]
                key = (group.start,) if method=='segment' else (scan,len(values[i]),contexts[i])
                buckets[key].append(i)
    buckets = [sites for sites in buckets.values() if len({values[i] for i in sites})>1]
    pool = [(sites,[values[i] for i in sites]) for sites in buckets]
    rng=random.Random(408+batch)
    shuffled=values.copy()
    scores=[]
    for _ in range(rounds):
        for sites,items in pool:
            rng.shuffle(items)
            for i,item in zip(sites,items):
                shuffled[i]=item
        if method=='pairs':
            scores.append(counts(values,where,rights=shuffled)[0])
        else:
            scores.append(counts(shuffled,where)[0])
    return (mode,method),observed,sum(map(len,buckets)),scores

if __name__=='__main__':
    batches=4
    rounds=124
    outputs=defaultdict(list)
    summary=[]
    jobs=[(m,k,b,rounds) for b in range(batches) for m in modes for k in ('segment','scan','pairs')]
    with ProcessPoolExecutor(max_workers=8,mp_context=get_context('fork')) as workers:
        for key,observed,movable,scores in workers.map(simulate,jobs):
            outputs[key].extend(scores)
            if len(outputs[key])!=batches*rounds:continue
            mode,method=key
            runs,values,contexts,groups,where=corpora[mode]
            for label,actual,sims in zip(keys,observed,zip(*outputs[key])):
                vals=sorted(sims)
                summary.append(dict(mode=mode,shuffle=method,units=len(runs),eligible=sum(map(bool,values)),
                        movable=movable,triples=len(where),metric=label,observed=actual,draws=len(vals),
                        mean=round(statistics.mean(vals),2),low=vals[int(.025*len(vals))],high=vals[int(.975*len(vals))],
                        at_least=sum(n>=actual for n in vals),at_most=sum(n<=actual for n in vals)))
            print(key,[tuple(d[k] for k in ('metric','observed','mean','at_least')) for d in summary[-len(keys):]],flush=True)
    save('summary.tsv',summary)
