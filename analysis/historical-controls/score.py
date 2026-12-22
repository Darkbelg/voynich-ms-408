"""Run in the study directory. No dependency beyond Python 3.9+."""
import csv
from collections import Counter, defaultdict
from itertools import combinations
from hashlib import sha256
from pathlib import Path


def check():
    for manifest in ('before.sha256', 'key.sha256', 'readers.sha256', 'sources.sha256', 'continuation.sha256'):
        for row in Path(manifest).read_text().splitlines():
            digest, file = row.split('  ', 1)
            raw = Path(file).read_bytes()
            # The second section was appended after the first design freeze.
            if file == 'design.md' and manifest == 'before.sha256':
                raw = raw.split(b'\n## Coordinator key')[0]
            assert sha256(raw).hexdigest() == digest, file


def read(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def write(name, rows):
    with open(name+'.tsv','w',newline='',encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys(), delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def counts(pairs):
    """Collision rate among repeated types and among all relevant token pairs."""
    by = defaultdict(set)
    totals = Counter()
    for x, y in pairs:
        by[x].add(y)
        totals[x] += 1
    repeated = {x for x in totals if totals[x] > 1}
    bad = {x for x in repeated if len(by[x]) > 1}
    pp = [(y,v) for (x,y),(u,v) in combinations(pairs,2) if x == u]
    return (len(bad),len(repeated),sum(y!=v for y,v in pp),len(pp),
            ' '.join(x+'='+','.join(sorted(by[x])) for x in sorted(bad)) or '-')


def mid(t):
    return (int(t['left'])+int(t['right']))/2


check()
key = read('key.tsv')
assert len(key)==len({g['id'] for g in key})==33
groups, aligned, scores, summaries, linecounts = [], [], [], [], []
for reader in ('one','two'):
    # Original A1 was the date row, outside the intended sample. A2 starts
    # at the large circle on the intended A1. Both tables remain unedited.
    initial = read(f'observations/{reader}.tsv')
    obs = [dict(t,line='A1') if t['line']=='A2' else t for t in initial if t['line']!='A1']
    obs += read(f'observations/{reader}-extra.tsv')
    assert set(t['line'] for t in obs)==set('A1 A2 B1 B2 C1 C2'.split())
    for line in sorted({t['line'] for t in obs}):
        rr=[t for t in obs if t['line']==line]
        linecounts.append(dict(reader=reader,line=line,bodies=len(rr),flagged=sum(int(t['flag']) for t in rr),
                               families=len({t['family'] for t in rr})))
    for t in obs:
        assert int(t['left']) < int(t['right']) and t['flag'] in ('0','1') and t['variant']
        if t['line'][0]!='C':
            bins = [g for g in key if t['line']==g['line'] and int(g['left'])<=mid(t)<int(g['right'])]
            assert len(bins)==1,t
    for g in key:
        ts = sorted((t for t in obs if t['line']==g['line'] and int(g['left'])<=mid(t)<int(g['right'])),key=mid)
        n = len(g['base'])
        status=g['scope']
        if status in ('main','symbol'):
            anchors=list(map(int,g['centres'].split()))
            assert len(anchors)==n
            tol=(int(g['right'])-int(g['left']))/n
            if len(ts)!=n:
                status='short' if len(ts)<n else 'long'
            elif status=='main':
                status='aligned' if all(abs(mid(t)-x)<=tol for t,x in zip(ts,anchors)) else 'offset'
        label=lambda t:t['family']+t['variant']
        groups.append(dict(reader=reader,id=g['id'],line=g['line'],reading=g['print'],base=g['base'],
                           expected=n if g['scope'] in ('main','symbol') else '-',observed=len(ts),status=status,
                           expansion=g['expansion'],flag=int(any(int(t['flag']) for t in ts)),
                           bodies=' '.join(f"{label(t)}{'!' if int(t['flag']) else ''}@{mid(t):g}" for t in ts)))
        if status=='aligned':
            for j,(letter,t) in enumerate(zip(g['base'],ts),1):
                aligned.append(dict(reader=reader,id=g['id'],line=g['line'],pos=j,letter=letter,
                                    family=t['family'],variant=t['variant'],x=mid(t),flag=t['flag']))
    for plate in 'AB':
        subset=[g for g in groups if g['reader']==reader and g['line'].startswith(plate)]
        tested=[g for g in subset if g['expected']!='-']
        pos=[g for g in subset if g['expansion']=='1']
        neg=[g for g in subset if g['expansion']=='0']
        summaries.append(dict(reader=reader,plate=plate,groups=len(tested),expected=sum(g['expected'] for g in tested),
            observed=sum(g['observed'] for g in tested),short=sum(g['status']=='short' for g in tested),
            long=sum(g['status']=='long' for g in tested),same=sum(g['expected']==g['observed'] for g in tested),
            offset=sum(g['status']=='offset' for g in tested),
            aligned=sum(g['expected'] for g in tested if g['status']=='aligned'),
            marked=sum(g['flag'] for g in pos),positive=len(pos),extra=sum(g['flag'] for g in neg),negative=len(neg)))
        for norm in ('literal','fold-case-uv','strict'):
            for resolution in ('family','variant'):
                pairs = []
                for t in aligned:
                    if t['reader']==reader and t['line'].startswith(plate):
                        c=t['letter']
                        if norm=='fold-case-uv': c=c.lower().replace('v','u')
                        if norm=='strict':
                            # Post-hoc. Reject a whole word if a cut could be off by
                            # half a body, also remove uncertain diplomatic readings.
                            g = key[int(t['id'])-1]
                            same = [i['x'] for i in aligned if i['reader']==reader and i['id']==t['id']]
                            tol = (int(g['right'])-int(g['left']))/(2*len(same))
                            if t['id'] in ('07','08','10','22','28','29','33') or any(
                                    abs(x-a)>tol for x,a in zip(same,map(int,g['centres'].split()))):
                                continue
                        f=t['family'] + (t['variant'] if resolution=='variant' else '')
                        pairs.append((c,f))
                s=counts(pairs)
                m=counts([(f,c) for c,f in pairs])
                scores.append(dict(reader=reader,plate=plate,key=norm,level=resolution,positions=len(pairs),
                    letters=len(set(c for c,f in pairs)),shapes=len(set(f for c,f in pairs)),
                    split=s[0],repeated_letters=s[1],split_pairs=s[2],same_letter_pairs=s[3],
                    merged=m[0],repeated_shapes=m[1],merged_pairs=m[2],same_shape_pairs=m[3],
                    split_detail=s[4],merged_detail=m[4]))
for name,rows in [('groups',groups),('aligned',aligned),('scores',scores),('summary',summaries),('lines',linecounts)]:
    write(name,rows)
print('Integrity and bin checks passed. Wrote group, position, score, summary and line tables.')
