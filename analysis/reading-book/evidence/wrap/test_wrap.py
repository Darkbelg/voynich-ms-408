"""Run from the root with python3 analysis/reading-book/evidence/wrap/test_wrap.py [--reserve]."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import groupby
from math import log2
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
RESERVE = {n for a,b in [(37,40),(73,76),(101,104),(119,120),(131,132),(145,148),
                          (167,168),(175,176),(191,192),(199,200)] for n in range(a,b+1)}
BLOCKS = [(3,42),(43,82),(83,120),(121,158),(159,182),(183,206)]
NAMES = ['end','start','labels','depleted','editorial']
COLUMNS = ['scan','folio','row','kind','left_ink','left_part','left_box',
           'right_ink','right_part','right_box','train_clear','train_possible',
           'train_unmarked',*NAMES,'file','original']


def locations(runs):
    # Keep one site per physical location. Preserve all component readings.
    marks = [m for r in runs for m in r[5]]
    sites = [list(g) for _,g in groupby(marks, lambda x:x[0])]
    assert len({g[0][0] for g in sites}) == len(sites)
    return sites


def readable(site):
    return all(m[1]!='?' and not m[4] for m in site)


def cuts(pg):
    """Emit the physical cut and one site of context either side, if available."""
    divisions = iter(pg['divisions'])
    previous = None
    for n,kind,runs in pg['lines']:
        flags = [next(divisions) for _ in runs]
        if kind!='line' or 'inside' in flags:
            previous = None
            continue
        chunks = [list(g) for _,g in groupby(runs,lambda r:r[1])]
        for j,chunk in enumerate(chunks):
            sites = locations(chunk)
            if j:
                assert chunk[0][4]
                yield n,'join',(padded[-3],padded[-2],sites[0],(sites+[None])[1])
            elif previous and previous[0]+1 == n:
                row,relation,context = previous
                yield row,relation,(*context,sites[0],(sites+[None])[1])
            gaps = {r[5][0][0]:r[2].rstrip('^') for r in chunk[1:]}
            padded = [None,*sites,None]
            for i in range(1,len(sites)):
                label = gaps.get(sites[i][0][0],'unmarked')
                assert label in ('unmarked','clear','possible')
                yield n,label,tuple(padded[i-1:i+3])
        previous = None if n in pg['layout']['open'] else (
            n, 'entry' if flags[-1] else 'wrap', padded[-3:-1])
    assert next(divisions,None) is None


def collect(pg):
    result = defaultdict(Counter)
    for _,kind,runs in pg['lines']:
        if kind!='label':
            continue
        sites = locations(runs)
        if len(sites)<3 or not all(map(readable,sites)):
            continue
        for i,s in enumerate(sites):
            result['end' if i==len(sites)-1 else 'nonend'][s[-1][1]] += 1
            result['start' if i==0 else 'nonstart'][s[0][1]] += 1
    for _,relation,(_,a,b,_) in cuts(pg):
        if relation in ('join','wrap','entry') or not (readable(a) and readable(b)):
            continue
        x,y = a[-1][1], b[0][1]
        for name,key in [('left',x),('right',y),('pairs',(x,y)),(relation,(x,y))]:
            result[name][key] += 1
    return result


def scorer(count):
    totals = {k:v.total() for k,v in count.items()}

    def ratio(hi,lo,x):
        u,v = count[hi][x], count[lo][x]
        if u+v==0:
            return 0.
        p = 20*(u+v)/(totals[hi]+totals[lo])
        return log2((u+p)/(totals[hi]+20) / ((v+p)/(totals[lo]+20)))

    @lru_cache(None)
    def score(x,y):
        a,b = ratio('end','nonend',x),ratio('start','nonstart',y)
        base = count['right'][y]/totals['pairs']
        d = log2(base*(count['left'][x]+20)/(count['pairs'][x,y]+20*base)) if base else 0.
        return a,b,a+b,d,ratio('clear','unmarked',(x,y))
    return score


def site_info(mark):
    return [mark[0],mark[3],' '.join(map(str,mark[5]))]


def compare(pg,counts,score,results,swaps,refs):
    scan = pg['scan']
    shuffled = defaultdict(list)
    for n,relation,(u,a,b,v) in cuts(pg):
        if not (readable(a) and readable(b)):
            continue
        x,y = a[-1][1], b[0][1]
        values = score(x,y)
        groups = [relation]
        special = relation in ('join','wrap','entry')
        if not special:
            groups.append('interior')
        elif relation=='join' and 5<=scan<=113:
            groups.append('early_join')
        if special:
            refs.append([scan,pg['label'],n,relation,*site_info(a[-1]),*site_info(b[0]),
                         *(counts[c][x,y] for c in ('clear','possible','unmarked')),
                         *(round(s,5) for s in values),pg['source'],pg['yale']])
        for group in groups:
            key = group,scan
            stats = results[key]
            stats['N'] += 1
            for k,val in zip(NAMES,values):
                stats['sum',k] += val
                stats['pos',k] += val>0
                stats['tie',k] += val==0
        if not (u and v and readable(u) and readable(v)):
            continue
        assert len({g[0][0] for g in (u,a,b,v)})==4
        before = score(u[-1][1],a[0][1])
        after = score(b[-1][1],v[0][1])
        for group in groups:
            stats = results[group,scan]
            stats['compared'] += 1
            for k,val,l,r in zip(NAMES,values,before,after):
                stats['wins',k] += ((val>l)+(val>r)+0.5*((val==l)+(val==r)))/2
            # Keep each class separate. Within each comparison, permute starts
            # among all eligible sites, preserving the observed marginals.
            for offset,first,second in [('left',u,a),('cut',a,b),('right',b,v)]:
                shuffled[group,offset].append((first[-1][1],second[0][1],first[0][0],second[0][0]))
    for (group,offset),pairs in shuffled.items():
        starts = Counter(y for _,y,_,_ in pairs)
        touch = defaultdict(list)
        for i,(_,y,a,b) in enumerate(pairs):
            touch[a].append(i)
            touch[b].append(i)
        expectation = {x:sum(n*score(x,y)[3] for y,n in starts.items())
                       for x in sorted(set(p[0] for p in pairs))}
        for x,y,a,b in pairs:
            omit = set(touch[a]+touch[b])
            if len(omit)==len(pairs):
                continue
            other = (expectation[x]-sum(score(x,pairs[j][1])[3] for j in omit))/(len(pairs)-len(omit))
            swaps[group,offset,scan]['n'] += 1
            swaps[group,offset,scan]['gain'] += other-score(x,y)[3]


def table(path,headers,rows):
    with path.open('w') as stream:
        writer = csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow(headers)
        writer.writerows(rows)


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--reserve',action='store_true')
    reserve = args.parse_args().reserve
    tag = 'reserved' if reserve else 'development'
    data = json.loads((HERE/'../../readings.js').read_text()[17:-2])
    pages = {p['scan']:p for p in data['pages'] if p['lines'] and (reserve or p['scan'] not in RESERVE)}
    train = {s:collect(p) for s,p in pages.items() if s not in RESERVE}
    results,swaps,refs = defaultdict(Counter),defaultdict(Counter),[]
    for test in ([RESERVE] if reserve else [range(a,b+1) for a,b in BLOCKS]):
        counts = defaultdict(Counter)
        for s,record in train.items():
            if s in test:
                continue
            for k,v in record.items():
                counts[k].update(v)
        score = scorer(counts)
        print(tag,min(test),max(test),'train',counts['start'].total(),'labels,',counts['pairs'].total(),'adjacencies')
        for s in sorted(test):
            if s in pages:
                compare(pages[s],counts,score,results,swaps,refs)
    table(HERE/f'{tag}-sites.tsv',COLUMNS,refs)
    summary,order = [],[]
    for group in sorted({g for g,_ in results}):
        pagescores = [r for (g,s),r in results.items() if g==group]
        tot = Counter()
        for r in pagescores:
            tot.update(r)
        for k in NAMES:
            wins = [r['wins',k]/r['compared'] for r in pagescores if r['compared']]
            summary.append([group,k,tot['N'],round(tot['sum',k]/tot['N'],4),tot['pos',k],
                            tot['tie',k],tot['compared'],round(tot['wins',k]/tot['compared'],4),
                            len(wins),sum(w>.5 for w in wins),round(mean(wins),4)])
        for offset in ('cut','left','right'):
            scores = [v for (g,o,s),v in swaps.items() if g==group and o==offset]
            if not scores:
                continue
            gains = [v['gain']/v['n'] for v in scores]
            n = sum(v['n'] for v in scores)
            order.append([group,offset,n,round(sum(v['gain'] for v in scores)/n,4),len(scores),
                          sum(t>1e-8 for t in gains),round(mean(gains),4)])
    table(HERE/f'{tag}.tsv',['kind','score','N','mean_bits','positive','neutral','N_shift',
                            'win_share','scans','scans_above_half','mean_scan_win'],summary)
    table(HERE/f'{tag}-order.tsv',['kind','location','N','gain_bits','scans','scans_positive',
                                  'mean_scan_gain_bits'],order)


if __name__=='__main__':
    main()
