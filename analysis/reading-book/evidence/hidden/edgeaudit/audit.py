"""Recount primary spacing from the 16 paired reports. No imports from the scorer."""
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULES = ('pair', 'long', 'old', 'trial', 'width')
READERS = ('1', '2')
MODES = ('published', '15px', '15px+base')


def read(file):
    with (ROOT / file).open() as src:
        return list(csv.DictReader(src, delimiter='\t'))


def match(parts, raw):
    """Minimum-cost prefix alignment. In a tie, match, then omit book, then omit report."""
    n, m = len(parts), len(raw)
    cost = [[17 * (i+j) for j in range(m+1)] for i in range(n+1)]
    delta = {}
    for i, p in enumerate(parts, 1):
        for j, t in enumerate(raw, 1):
            delta[i,j] = abs(p[5][0] - int(t['x']))
            cost[i][j] = min(cost[i-1][j-1] + delta[i,j], cost[i-1][j]+17, cost[i][j-1]+17)
    link = {}
    i, j = n, m
    while i or j:
        if i and j and cost[i][j] == cost[i-1][j-1] + delta[i,j]:
            link[i-1] = j-1
            i, j = i-1, j-1
        elif i and cost[i][j] == cost[i-1][j]+17:
            i -= 1
        else:
            j -= 1
    return link


def base(reading):
    # Single tentative identifications count, with tip suffixes removed.
    result = re.fullmatch(r'(G[0-9]+)[a-z]?', reading.strip('[]'))
    return result[1] if result else None


def calls(parts, raw, indices, observations, k, excluded):
    link = match(parts, raw)
    extra = [dict(reader=k, **t) for j, t in enumerate(raw) if j not in link.values()]
    excluded[k]['unmatched report'] += len(extra)
    excluded[k]['unmatched part'] += len(parts)-len(link)
    results = defaultdict(list)
    for i, obs in zip(indices, observations, strict=True):
        j = link.get(i)
        entry = {} if j is None else raw[j]
        for field in ('x', 'reading', 'gap', 'px'):
            assert entry.get(field, '') == obs[field+k], (obs, entry)
        ok = j is not None and link.get(i+1) == j+1
        assert ok == bool(int(obs['use'+k])), obs
        if i+1 == len(parts):
            continue
        close_enough = ok and all(abs(parts[h][5][0]-int(raw[link[h]]['x'])) <= 15 for h in (i,i+1))
        same = close_enough and all(base(raw[link[h]]['reading']) == parts[h][1] for h in (i,i+1))
        for mode, keep in zip(MODES, (ok, close_enough, same)):
            results[mode].append(entry['gap'] if keep else 'lost')
    return results, extra


def prediction(a):
    return dict(pair=float(a['pair']) >= .5, long=float(a['long']) >= .5,
                old=a['old'] != '-', trial=a['trial']=='space', width=int(a['distance'])>=20)


def tally(row, votes, totals, compare):
    positive = {i for i,v in enumerate(votes) if v=='clear'}
    negative = {i for i,v in enumerate(votes) if v=='close'}
    ends = sorted(positive)
    groups = [(a,b) for a,b in zip(ends,ends[1:]) if set(range(a+1,b)) <= negative]
    if compare:
        for a,b in groups:
            hits = [rule for rule in ('pair','long') if [i for i in range(a,b+1) if prediction(row[i])[rule]]==[a,b]]
            if len(hits)==1:
                print('Strict,',hits[0],'alone recovers group between gaps after',row[a]['ink'],row[b]['ink'])
    for rule in RULES:
        guesses = {i for i,s in enumerate(row) if prediction(s)[rule]}
        t = totals[rule]
        t['TP'] += len(positive & guesses)
        t['FP'] += len(negative & guesses)
        t['TN'] += len(negative - guesses)
        t['FN'] += len(positive - guesses)
        t['groups'] += len(groups)
        t['exact'] += sum(guesses.intersection(range(a,b+1)) == {a,b} for a,b in groups)


def main():
    sites = read('sites.tsv')
    assert len(set(t['ink'] for t in sites)) == len(sites) == 448
    assert hashlib.sha256((ROOT/'sites.tsv').read_bytes()).hexdigest() == '7d2263fb210def429306abecb02df00278b748b1fd468a34dd383dde5a6cf0db'
    lines = defaultdict(list)
    for t in sites:
        lines[t['area']].append(t)
    assert len(lines)==16
    obs = [t for t in read('observations.tsv') if t['area'] in lines]
    for s, t in zip(sites, obs, strict=True):
        assert all(t[key]==s[key] for key in s.keys() & t.keys())
    data = json.loads((ROOT.parents[1]/'readings.js').read_text().split('=',1)[1].rstrip(';\n'))['pages']
    counts = defaultdict(lambda: defaultdict(Counter))
    excluded = defaultdict(Counter)
    statuses = defaultdict(Counter)
    extras = []
    disagreements = []
    reasons = Counter()
    for name,row in lines.items():
        pg = data[int(row[0]['scan'])-1]
        runs, = [runs for n,_,runs in pg['lines'] if n==int(row[0]['row'])]
        parts = [p for run in runs for p in run[5]]
        indices = [i for i,p in enumerate(parts) if i+1==len(parts) or parts[i+1][0]!=p[0]]
        for i, a, b in zip(indices, row, row[1:]+[None], strict=True):
            assert parts[i][0] == int(a['ink']) and parts[i][3]==int(a['part'])
            assert a['after'] == (b['ink'] if b else '')
        outcomes = {}
        for k in READERS:
            raw = [t for t in read(re.sub(r'\d+$','',name)+'/'+k+'.tsv') if t['area']==name]
            outcomes[k], extra = calls(parts,raw,indices,[t for t in obs if t['area']==name],k,excluded)
            extras.extend(extra)
        for mode in MODES:
            first, second = [outcomes[k][mode] for k in READERS]
            both = [a if a==b else 'different' for a,b in zip(first,second,strict=True)]
            if mode=='published':
                for a,b in zip(first,second):
                    values = {a,b}
                    reasons['missing' if 'lost' in values else 'uncertain' if 'doubtful' in values else 'conflict' if a!=b else 'agree'] += 1
                disagreements.extend(row[i]['ink'] for i,(a,b) in enumerate(zip(first,second)) if {a,b}=={'clear','close'})
            for k, votes in [('1',first),('2',second),('both',both)]:
                assert len(votes)==len(row)-1
                statuses[mode,k].update(votes)
                tally(row[:-1],votes,counts[mode,k], mode=='15px+base' and k=='both')
    assert extras == [t for t in read('unmatched.tsv') if t['area'] in lines]
    published = read('edges.tsv')
    assert len(published)==15
    for t in published:
        assert counts['published',t['reader']][t['method']] == {f:int(v) for f,v in t.items() if f not in ('reader','method')}
    print(reasons)
    print('All checks passed. Unmatched',dict(excluded),'clear/close conflicts',disagreements)
    for (mode,k), methods in counts.items():
        print(mode,k,statuses[mode,k])
        for method,t in methods.items():
            print(' ',method,'TP FP TN FN groups exact',*t.values())
    print('Old versus trial decisions differ on',sum(prediction(t)['old']!=prediction(t)['trial'] for t in sites if t['after']),'internal gaps')


if __name__ == '__main__':
    main()
