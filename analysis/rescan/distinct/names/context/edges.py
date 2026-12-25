"""Exploratory test of positions across scans. Imports the exact shared inventory check."""
from collections import Counter, defaultdict
from math import comb
import json
from check import (analysis, captions, firm, key, leaf, marks, rows, segment, save, trace)

layout = json.loads((analysis/'parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
occ = {r['run']:r for r in rows(trace/'occurrences.tsv')}
assert len(occ)==2541 and len({r['anchor_run'] for r in occ.values()})==581
def position(w,words):
    if not words: return ''
    assert w in words
    if len(words)==1: return 'only'
    return 'first' if w==words[0] else 'last' if w==words[-1] else 'middle'
def positions(w):
    r = occ[w]
    scan,panel,line,seg = (r[s] for s in ('scan','panel','line','segment'))
    assert key[w]==key[r['anchor_run']] and (w in firm)==bool(int(r['firm']))
    words = [str(n) for n in layout[scan]['rows'][line] if str(n) in leaf and
             (not marks[str(n)] or marks[str(n)][0][4]==panel)] if line else []
    piece = [v for v in segment[scan,seg] if marks[v][0][4]==panel] if line else []
    return position(w,words),position(w,piece), ' '.join(words)
place = {w:positions(w) for w in occ}
save('edges','name anchor_run section scan panel line segment run firm row_slot segment_slot row_runs',(
    (captions.get(r['anchor_run'],{}).get('drawing',''), r['anchor_run'], r['section'],r['scan'],r['panel'],r['line'],r['segment'],w,int(w in firm),*place[w])
    for w,r in occ.items()))
all_out = [(r['anchor_run'],w) for w,r in occ.items() if r['section']!='H']
def comparison(index,side,scope,gaps,glyph):
    sets=defaultdict(list)
    for a,w in all_out:
        r=occ[w]
        if place[a][index] in ('','only') or place[w][index] in ('','only'):continue
        if scope=='other' and a in captions: continue
        if gaps=='firm' and (w not in firm or a not in firm): continue
        boundary = key[w][0 if side=='first' else -1] if glyph else None
        sets[r['scan'],r['panel'],len(key[w]),w in firm,boundary].append((a,w))
    observed=0
    dist=Counter({0:1})
    n_total,n_possible,n_active=0,0,0
    ah=Counter()
    counts=Counter()
    weighted=0
    for vs in sets.values():
        n=len(vs)
        m=sum(place[w][index]==side for a,w in vs)
        k=sum(place[a][index]==side for a,w in vs)
        n_total+=n
        n_possible+=k
        for a,w in vs:
            if place[a][index]==side:
                counts[a]+=1
                ah[a]+=place[w][index]==side
        observed+=sum(place[w][index]==place[a][index]==side for a,w in vs)
        if k==0 or m==0: continue
        if k<n and m<n: n_active+=k
        h={j:comb(m,j)*comb(n-m,k-j) for j in range(max(0,k-n+m),min(k,m)+1)}
        d=Counter()
        for x,y in dist.items():
            for j,v in h.items():d[x+j]+=y*v
        dist=d
    for vs in sets.values():
        p=sum(place[w][index]==side for a,w in vs)/len(vs)
        weighted+=sum(p/counts[a] for a,w in vs if place[a][index]==side)
    z=sum(dist.values())
    assert observed in dist
    return ['row' if index==0 else 'segment',side,scope,gaps,'edge_form' if glyph else 'length',n_total,len(counts),n_possible,n_active,observed,
            round(sum(x*n for x,n in dist.items())/z,4),format(sum(n for x,n in dist.items() if x>=observed)/z,".8g"),
            round(sum(ah[a]/counts[a] for a in counts),3),round(weighted,3)]
save('edge-counts','unit side scope edges control external_sites distinct_origins trials movable observed mean probability_at_least equal_weight_observed equal_weight_mean',(
    comparison(i,side,scope,gaps,glyph) for i in [0,1] for side in ('first','last') for scope in ('all','other')
    for gaps in ('any','firm') for glyph in (False,True)))

# Expanded control. Use the full non-plant side of the book, including other
# ordinary indexed runs besides those belonging to the trace.
outside={(occ[w]['scan'],occ[w]['panel']) for a,w in all_out}
where={}
for scan,panel in outside:
    for ln,words in layout.get(scan,{}).get('rows',{}).items():
        ws=[str(n) for n in words if str(n) in leaf and (not marks[str(n)] or marks[str(n)][0][4]==panel)]
        if len(ws)<2:continue
        for w in ws:
            if w not in key:continue
            assert w not in where
            where[w]=(scan,panel,position(w,ws))
for a,w in all_out:
    if place[w][0] not in ('','only'):
        assert where[w][2]==place[w][0]
def supplement(side,scope,gaps,glyph):
    pools = defaultdict(list)
    block = {}
    for w,(scan,panel,slot) in where.items():
        marker=key[w][0 if side=='first' else -1] if glyph else None
        b=(scan,panel,len(key[w]),w in firm,marker)
        block[w]=b
        pools[b].append(slot==side)
    trials=movable=observed=0
    expected=0
    for a,w in all_out:
        if w not in where or place[a][0]!=side: continue
        if scope=='other' and a in captions: continue
        if gaps=='firm' and (w not in firm or a not in firm): continue
        trials+=1
        observed+=where[w][2]==side
        pool=pools[block[w]]
        p=sum(pool)/len(pool)
        expected+=p
        movable+=0<p<1
    return [side,scope,gaps,'edge_form' if glyph else 'length',trials,movable,observed,round(expected,4)]
save('expanded','side scope edges control trials movable observed mean',(
    supplement(side,scope,gaps,glyph) for side in ('first','last') for scope in ('all','other')
    for gaps in ('any','firm') for glyph in (False,True)))
