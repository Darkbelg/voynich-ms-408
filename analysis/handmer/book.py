"""Sensitivity of next-sign predictability and concordance of the f68v example."""
from collections import defaultdict
import csv
import json
import subprocess
from audit import entropy, HERE, rows, N

BOOK = HERE.parent/'parallel'
CURRENT = HERE.parent/'dictionary/10-review/visual/symbols/current'


def table(path, sep='\t'):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter=sep)


def collect():
    words = {int(r['word']):r for r in table(CURRENT/'words.tsv')}
    outside = {int(r['ink']) for r in table(BOOK/'outside.csv', ',')}
    held = {int(r['ink']) for r in table(CURRENT/'held.tsv')}
    locations = iter(table(CURRENT/'locations.tsv'))
    key = {r['code'] for r in table(CURRENT/'key.tsv')}
    segments, runs = defaultdict(list), defaultdict(list)
    with subprocess.Popen(['node', BOOK/'inventory.cjs'], stdout=subprocess.PIPE) as proc:
        for record in proc.stdout:
            m = json.loads(record)
            row = next(locations)
            assert (int(row['ink']),row['code'],row['status'],row['variant']) == (
                m['id'],m['code'] or '',m['status'],m['variant'] or '')
            assert m['id'] not in outside and not outside.intersection(m['aliases'])
            w = m['word']
            if m['status']=='form':
                assert m['code'] in key
            if words[w]['status']=='comparable':
                assert m['status']=='form' and not m['feature'] and not m['tentative'] and m['id'] not in held
                runs[w].append(m)
            # Retain unknown signs and other registers to block spurious matches.
            segments[m['scan'],words[w]['segment']].append(m)
        assert not proc.wait()
    assert next(locations, None) is None
    assert set(runs) == {w for w in words if words[w]['status']=='comparable'}
    return words, runs, segments


def probe(words, runs, segments):
    def key(m):
        return (m['scan'],m['id'],m['part'])
    index = {key(m):i for ms in segments.values() for i,m in enumerate(ms)}
    assert len(index) == sum(map(len,segments.values()))
    cat = {e['id']:e for e in rows('catalog.jsonl')}
    other = [e['C']['h2'] for e in rows('features.jsonl') if e.get('N')==N and e.get('C')
             and e['id'] in cat and cat[e['id']]['tier']=='full' and cat[e['id']]['iso3']
             and not cat[e['id']]['constructed']]
    target = [w for w,ms in runs.items() if all(m['line'] is not None for m in ms)]
    def encode(m, mode, variants):
        code = m['code']
        if code != 'G13':
            return [m['variant'] or code] if variants else [code]
        if mode == 'pooled':
            return [code]
        if mode == 'slants':
            return [(code,m['slants'],m.get('returnVariant') if variants else None)]
        tip = (m.get('returnVariant') or 'G9') if variants else 'G9'
        return ['G57']+['G8']*m['slants']+[tip]
    with (HERE/'sensitivity.tsv').open('w',newline='') as f:
        t = csv.writer(f, delimiter='\t', lineterminator='\n')
        t.writerow('sample runs gap_rule G13 variants steps alphabet_including_space h2 comparison_below'.split())
        for sample,ids in [('horizontal',target),('all',list(runs))]:
            for gap in ['indexed','clear_only']:
                for mode in ('pooled','slants','expanded'):
                    for variants in [False,True]:
                        stream = []
                        prev = None
                        for w in ids:
                            a = runs[w]
                            # Removing possible gaps is confined to direct neighbours.
                            adjoining = (prev and a[0]['scan']==prev['scan'] and
                                         words[w]['segment']==words[prev['word']]['segment'] and
                                         words[w]['before'].startswith('possible') and
                                         index[key(a[0])]==index[key(prev)]+1)
                            if stream and (gap=='indexed' or not adjoining):
                                stream.append(' ')
                            for mark in a:
                                stream.extend(encode(mark, mode, variants))
                            prev = a[-1]
                        h2 = entropy(zip(stream, stream[1:])) - entropy(stream)
                        t.writerow([sample,len(ids),gap,mode,int(variants),len(stream)-1,len(set(stream)),
                                    f'{h2:.6f}',sum(x<h2 for x in other)])


def witnesses(words, segments, filename, target, cut=3):
    n = len(target)
    column = 'break_after_second' if cut==2 else 'break_after_third'
    with (HERE/filename).open('w', newline='') as f:
        t = csv.writer(f, delimiter='\t', lineterminator='\n')
        t.writerow(f'scan folio segment line start end x0 y0 x1 y1 whole_runs {column} box_gap status one_run angle'.split())
        for (scan, seg), ms in segments.items():
            for i in range(len(ms)-n+1):
                sel = ms[i:i+n]
                if [m['code'] for m in sel] != target:
                    continue
                x,y,r,b = zip(*(m['box'] for m in sel))
                w0,w1 = sel[0]['word'],sel[-1]['word']
                free = ((not i or ms[i-1]['word']!=w0) and (i+n==len(ms) or ms[i+n]['word']!=w1))
                gap = '' if n<=cut else 'none' if sel[cut-1]['word']==sel[cut]['word'] else words[sel[cut]['word']]['before']
                angle = words[w0]['rotation']
                t.writerow([scan,words[w0]['folio'],seg,sel[0]['line'],sel[0]['id'],sel[-1]['id'],
                            min(x),min(y),max(r),max(b),int(free),gap,x[cut]-r[cut-1] if n>cut and angle=='0' else '',
                            ' / '.join(sorted({words[m['word']]['status'] for m in sel})),int(free and w0==w1),angle])


if __name__ == '__main__':
    words, runs, segments = collect()
    witnesses(words, segments, 'witnesses.tsv', ['G64','G57','G54','G64','G75'])
    witnesses(words, segments, 'crossings.tsv', ['G4','G296','G75'])
    witnesses(words, segments, 'extended.tsv', ['G87','G54','G4','G296','G75'], cut=2)
    probe(words, runs, segments)
