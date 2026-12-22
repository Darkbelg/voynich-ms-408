"""Compare saved editions to the visual book without rewriting the studies."""
import argparse
import csv
import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
A = BOOK.parent
V = A/'dictionary/10-review/visual'
CURRENT = V/'symbols/current'


def table(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')


def expanded():
    # Match the saved projection's columns and scope. G13 is expanded.
    with subprocess.Popen(['node', BOOK/'inventory.cjs', '--mode', 'parts'],
                          stdout=subprocess.PIPE) as stream:
        for line in stream.stdout:
            m = json.loads(line)
            if m['status'] in ('separate','folio') or not m['word']:
                continue
            yield [str(x) for x in (m['scan'], m['word'], m['id'], m['code'] or '?',
                m['variant'] or '', m['token'], int(m['tentative']), *m['box'], int(m['feature']))]
        if stream.wait():
            raise RuntimeError('Cannot read book inventory')


def audit():
    codes = {r['symbol']:r['code'] for r in table(BOOK/'groups.tsv') if r['symbol']}
    codes['?'] = '?'
    current = {r['word']:r for r in table(CURRENT/'words.tsv')}
    runs = defaultdict(list)
    by_id = defaultdict(list)
    differences = Counter()
    with gzip.open(A/'shiryaev/projection.tsv.gz', 'rt') as archive:
        for m, old in zip(expanded(), csv.reader(archive, delimiter='\t'), strict=True):
            runs[m[1]].append(m)
            by_id[m[2]].append(m)
            if old != m:
                differences[tuple(i for i,(l,r) in enumerate(zip(old,m,strict=True)) if l!=r)] += 1
    print('Archived projection, differing columns (zero based)', differences)
    whole = defaultdict(list)
    aliases = {}
    for r in table(CURRENT/'locations.tsv'):
        whole[r['ink']].append(r)
        aliases.update({i:r['ink'] for i in r['aliases'].split()})
    for f in ['g3', 'g7']:
        tags = Counter((r['scan'],r['ink'],r['code']) for r in table(V/f/'catalogue.tsv')
                       if r.get('book','1')=='1')
        actual = Counter((r['scan'],r['ink'],r['variant']) for items in whole.values() for r in items
                         if r['variant'].startswith(f.upper()))
        print(f, 'book tags',actual.total(), 'missing', (tags-actual).total(), 'extra', (actual-tags).total())
    for file in [V/'reader-guide/examples.tsv',BOOK/'review/late-guide/examples.tsv']:
        samples = list(table(file))
        mismatches = []
        for r in samples:
            matches = whole[aliases.get(r['ink'],r['ink'])]
            if not any(r['scan']==m['scan'] and r['code'].strip('[]') in (m['code'],m['variant']) for m in matches):
                mismatches.append((r['ink'],r['code'],[m['code'] for m in matches]))
        print(file.parent.name, len(samples), 'examples, differences', mismatches)
    records = [json.loads(line.rstrip(',')) for line in (V/'group-4/locations.js').read_text().splitlines() if line.startswith('{')]
    saved = {str(r['n']) for r in records if not r['held']}
    assigned = {k for k,v in whole.items() if any(r['code']=='G4' for r in v)}
    mapped = {aliases.get(k,k) for k in saved}
    print('G4 gallery / current',len(saved),len(assigned),'earlier only',sorted(mapped-assigned),
          'current only', sorted(assigned-mapped))
    changes = []
    cups = {r['ink'] for r in table(BOOK/'audit-cups.tsv')}
    for folio in ['114v','115r']:
        local = list(table(BOOK/folio/'runs.tsv'))
        for line, r in enumerate(local,2):
            w = r['run']
            assert all(current[w][k]==r[k] for k in ('before','after','box'))
            assert current[w]['original_ink']==r['ink']
            previous = [codes[c] for c in r['reading'] if c not in '[]']
            now = [m[3] for m in runs[w]]
            if previous!=now:
                edits = sorted(set(r['ink'].split()) & cups)
                changes.append(dict(folio=folio, line=r['line'], run=w, source_row=line,
                    local=' '.join(previous), book=' '.join(now),
                    cup_review=' '.join(edits), original_ink=r['ink']))
        print(folio,len(local),'runs, differing',sum(r['folio']==folio for r in changes))
    print('Of these, later cup corrections',sum(bool(r['cup_review']) for r in changes))
    gallery = json.JSONDecoder().raw_decode((A/'readings-g7/data.js').read_text().split('=',1)[1])[0]
    shown = [item for card in gallery for item in card['marks']]
    missed = [n for n,_,g,s,*box in shown if not any(
        [r[3],r[5],list(map(int,r[7:11]))]==[g,s,box] for r in by_id[str(n)])]
    print('G7 comparison positions',len(shown),'unmatched',missed)
    family = A/'sign-families'
    original = {r['word'] for r in table(family/'occurrences.tsv') if r['kind']=='whole'}
    fresh = set()
    for part in ('anchor','development','test'):
        for r in table(family/'data'/f'{part}.tsv'):
            w = r['word']
            if current[w]['features'] or current[w]['span'] or any(
                    m[6]=='1' or m[11]=='1' for m in runs[w]):
                continue
            if ' '.join(m[3] for m in runs[w]) in ('G1 G87 G3 G2 G296 G64 G75','G1 G87 G7 G2 G296 G64 G75'):
                fresh.add(w)
    print('G3/G7 whole target runs',len(original),len(fresh),'added',sorted(fresh-original),'lost',sorted(original-fresh))
    return changes


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='Replace the line comparison in this folder')
    args = parser.parse_args()
    changes = audit()
    if args.write:
        with (HERE/'line-differences.tsv').open('w') as f:
            writer = csv.DictWriter(f, fieldnames=['folio','line','run','source_row','local','book',
                                    'cup_review','original_ink'], delimiter='\t',lineterminator='\n')
            writer.writeheader()
            writer.writerows(changes)
