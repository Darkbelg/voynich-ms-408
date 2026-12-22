"""Enumerate every pairing of five coded descriptions and five drawings."""
import csv
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
DESCRIPTIONS = BASE / 'predictions/descriptions.tsv'
CROSSWALK = BASE / 'panels/crosswalk.tsv'
SOURCES = {k: BASE / f'reader-{k}/scores.tsv' for k in ('a', 'b')}
MARKS = '21?0'


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def write(name, header, rows):
    with (HERE/name).open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


def verify(path):
    for line in path.read_text().splitlines():
        expected, file = line.split('  ', 1)
        assert sha256((path.parent/file).read_bytes()).hexdigest() == expected, file


def ratings(path, keys, codes):
    rows = read(path)
    assert len(rows) == len(keys) == 35, path
    assert set(rows[0]) == {'panel', 'drawing', 'evidence', *codes}, path
    data = {}
    for row in rows:
        key = (row['panel'], row['drawing'])
        assert key in keys and key not in data and row['evidence'].strip(), key
        # The description list and reader columns may occur in different orders.
        data[key] = {code: row[code] for code in codes}
        assert all(m in set(MARKS) for m in data[key].values()), key
    return data


def pairings(codes, allowed):
    """Keep distinct partial assignments only once, regardless of completions."""
    selected = {''.join(code if code in choices else '-' for code, choices in zip(order,allowed))
                for order in permutations(codes)}
    missing = min(s.count('-') for s in selected)
    best = sorted(s for s in selected if s.count('-') == missing)
    return len(codes)-missing, best


def main():
    verify(BASE/'protocol.sha256')
    verify(BASE/'panels/freeze.sha256')
    codes = [r['code'] for r in read(DESCRIPTIONS)]
    assert sorted(codes) == list('KLMNP')
    groups = defaultdict(list)
    for r in read(CROSSWALK):
        groups[r['sheet']].append(r)
    keys = {(sheet,r['code']) for sheet,group in groups.items() for r in group}
    data = {k: ratings(p,keys,codes) for k,p in SOURCES.items()}
    edge_rows, summary, assignments, counts, totals = [], [], [], [], []
    for sheet,g in groups.items():
        g.sort(key=lambda r:int(r['slot']))
        assert [r['slot'] for r in g] == list('12345')
        ids = [(sheet,r['code']) for r in g]
        entry = [sheet, g[0]['canister'], g[0]['panel'], g[0]['status']]
        for key,r in zip(ids,g):
            for code in codes:
                a,b = [data[reader][key][code] for reader in ('a','b')]
                edge_rows.append([*entry, r['slot'], r['drawing'], key[1], code, a,b,
                                  int(a==b=='2'),int(a in '12' and b in '12')])
        for marks in ['2','12']:
            for who in ['a','b','ab']:
                allowed = [{c for c in codes if all(data[k][key][c] in marks for k in who)}
                           for key in ids]
                size,best = pairings(codes,allowed)
                absent = ''.join(c for c in codes if all(c not in s for s in allowed))
                empty = ','.join(key[1] for key,s in zip(ids,allowed) if not s)
                summary.append([*entry,marks,who,sum(map(len,allowed)),size,len(best),
                                len(best) if size==5 else 0,absent,empty])
                for s in best:
                    assignments.append([sheet,marks,who,size,s])
    for code in ['all',*codes]:
        pairs = Counter((r[8],r[9]) for r in edge_rows if code in ('all',r[7]))
        n = sum(pairs.values())
        assert n == (175 if code=='all' else 35)
        for a,b in product(MARKS, repeat=2):
            counts.append([code,a,b,pairs[a,b]])
        for i,k in enumerate(('a','b')):
            by_score = Counter()
            for pair,count in pairs.items():
                by_score[pair[i]] += count
            totals.append([code,k, n, *[by_score[m] for m in MARKS]])
    prefix = 'sheet canister folio status '
    write('pairs.tsv',prefix+'slot drawing code description a b both_2 both_12',edge_rows)
    write('summary.tsv',prefix+'accept readers accepted_pairs maximum tied_maxima full_permutations absent_descriptions no_fit_drawings',summary)
    write('assignments.tsv','sheet accept readers maximum by_slot',assignments)
    write('agreement.tsv','description a b count',counts)
    write('ratings.tsv','description reader n score_2 score_1 unknown score_0',totals)
    with (HERE/'inputs.sha256').open('w') as f:
        for p in (DESCRIPTIONS,CROSSWALK,*SOURCES.values(),BASE/'protocol.md'):
            print(sha256(p.read_bytes()).hexdigest(), '../'+str(p.relative_to(BASE)), sep='  ',file=f)


if __name__ == '__main__':
    main()
