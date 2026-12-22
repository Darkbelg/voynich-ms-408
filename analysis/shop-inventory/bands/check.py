"""Measure the writing beside each vessel without assigning units or words to plants."""
from collections import Counter, defaultdict
from pathlib import Path
import csv, json, subprocess

HERE = Path(__file__).resolve().parent
A = HERE.parents[1]
CURRENT = A / 'dictionary/10-review/visual/symbols/current'
# Inclusive segments. Include fragments separated by the leaf in the main counts.
BLOCKS = [(175,1,4),(175,5,8),(175,9,12),(175,13,18),
          (176,10,16),(176,19,22),(176,29,32),(176,33,46),
          (177,1,4),(177,5,10)]

def rows(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')

def save(name, table):
    with (HERE/name).open('w', newline='') as f:
        w=csv.DictWriter(f, fieldnames=table[0], delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(table)

def load(mode):
    raw=subprocess.check_output(['node', A/'parallel/inventory.cjs', '--mode',mode,'175','176','177'])
    out=defaultdict(list)
    for m in map(json.loads,raw.splitlines()):
        out[m['id']//1000].append(m)
    return out

whole=load('forms')
parts=load('parts')
def band(m,s,a,b):
    return [p for i in range(a,b+1) for p in m[s*1000+i]]
def relevant(row):
    return row['scan'] in {'175','176','177'}
loc={(int(r['ink']),r['part']):r for r in rows(CURRENT/'locations.tsv') if relevant(r)}
words={int(r['word']) for r in rows(CURRENT/'words.tsv') if relevant(r)}
held={int(r['ink']) for r in rows(CURRENT/'held.tsv') if relevant(r)}
codes={r['code'] for r in rows(CURRENT/'key.tsv')}
vessels={r['vessel']:r for r in rows(A/'translation/vessels/vessels.tsv')}
for key in whole:
    for m in whole[key]:
        r=loc[m['id'],str(m['part'] or '')]
        assert m['word'] in words and r['word']==str(m['word'])
        assert r['code']==(m['code'] or '') and r['box']==' '.join(map(str,m['box']))
        if m['status']=='form': assert m['code'] in codes
        if m['status']=='open': assert m['id'] in held

def known(p):
    return p['status']=='form' and not p['tentative']

def summary(v,s,a,b):
    z=band(whole,s,a,b)
    runs=defaultdict(list)
    for p in z: runs[p['word']].append(p)
    fixed=Counter(tuple(p['code'] for p in run) for run in runs.values() if all(map(known,run)))
    l,t,r,d=zip(*(p['box'] for p in z))
    return dict(vessel=v,folio=vessels[v]['folio'],drawings=len(vessels[v]['drawings'].split()),
        segments=f'{s}.{a}-{b}',positions=len(z),expanded=len(band(parts,s,a,b)),
        open_positions=sum(not known(p) for p in z),indexed_runs=len(runs),
        most_frequent_complete_run=max(fixed.values()),box=f'{min(l)} {min(t)} {max(r)} {max(d)}',
        first=z[0]['id'],last=z[-1]['id'])

main=[summary('V'+str(i),*block) for i,block in enumerate(BLOCKS,19)]
save('bands.tsv',main)
save('edges.tsv',[summary('V26',176,33,b) for b in (39,45)]+[summary('V22',175,14,18)])

def windows(m,s,a,b,k):
    counts=Counter()
    wild=0
    for i in range(a,b+1):
        z=m[s*1000+i]
        for j in range(len(z)-k+1):
            w=z[j:j+k]
            if all(map(known,w)): counts[tuple(p['code'] for p in w)]+=1
            else: wild+=1
    return counts,wild

tests=[]
shared=[]
for mode,m in [('whole',whole),('expanded',parts)]:
    for k in (1,2,3):
        data=[windows(m,*block,k) for block in BLOCKS]
        for row,(counts,wild),(_,a,b) in zip(main,data,BLOCKS):
            tests.append(dict(mode=mode,width=k,vessel=row['vessel'],drawings=row['drawings'],
                strongest=max(counts.values()),uncertain_windows=wild,
                upper_with_open=max(counts.values())+wild,
                upper_with_joins=max(counts.values())+wild+(b-a)*(k-1)))
        # Count candidate fragments that meet the threshold in every multi-drawing
        # band. Unknown windows in each band can all favour the same candidate.
        for relaxed in (False,True):
            indexes=[0,1,2,4,5,6]
            ns=[9,7,6,8,6,5] if relaxed else [main[i]['drawings'] for i in indexes]
            possible=None
            for i,n in zip(indexes,ns):
                counts,wild=data[i]
                if n-1 <= wild: continue
                ok={q for q,c in counts.items() if c+wild>=n-1}
                possible=ok if possible is None else possible & ok
            shared.append(dict(mode=mode,width=k,counts='alternate' if relaxed else 'working',
                               types_reaching_N_minus_one_in_all_six=len(possible)))
save('windows.tsv',tests)
save('shared.tsv',shared)

# Allow fragments to cross every break in index order on f99r. Test short
# candidates against the two one-drawing blocks and the next page.
checks=[]
for mode,m in [('whole',whole),('expanded',parts)]:
    z=band(m,*BLOCKS[0])
    assert all(map(known,z))
    for k in (2,3):
        counts=Counter(tuple(p['code'] for p in z[j:j+k]) for j in range(len(z)-k+1))
        print(mode,k,'V19 including wraps, peak:',max(counts.values()))
    scores=[windows(m,*block,2) for block in BLOCKS]
    for q in scores[0][0]:
        if all(scores[i][0][q]+scores[i][1]>=main[i]['drawings']-1 for i in [0,1,2,4,5,6]):
            first=next(p['id'] for p,r in zip(z,z[1:]) if (p['code'],r['code'])==q)
            checks.append(dict(mode=mode,pair=' '.join(q),first=first,
                **{r['vessel']:c[q] for r,(c,w) in zip(main,scores)}))
save('short.tsv',checks)
