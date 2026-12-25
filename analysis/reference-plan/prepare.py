"""Prepare the roster and check boundary availability on two development passages.

No sign comparisons or predictions. Keep the scoring key away from the analyst.
This script also checks that the sources work offline.
"""
import argparse
import csv
import hashlib
import io
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = HERE.parent
ROOT = A.parent

def read(path, separator='\t'):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter=separator))

def digest(path):
    with path.open('rb') as src:
        h = hashlib.sha256()
        for block in iter(lambda: src.read(1048576), b''):
            h.update(block)
    return h.hexdigest()

def emit(name, header, rows, check):
    path = HERE / name
    out = io.StringIO()
    writer = csv.writer(out, delimiter='\t', lineterminator='\n')
    writer.writerow(header.split())
    writer.writerows(rows)
    if check:
        if path.read_text() != out.getvalue():
            raise ValueError(f'Source or selection changed. Review {name} before a new study.')
    else:
        path.write_text(out.getvalue())

def check_single_drawing_blocks(physical, check):
    """Keep original run ordinals even when the division is uncertain."""
    excluded = {w for r in read(A/'translation/labels/queries.tsv') for w in r['words'].split()}
    excluded.update(r['run'] for r in read(A/'translation/vessels/inscriptions.tsv') if r['run'])
    blocks = {}
    for n in (22, 26):
        ids = [w for row in physical[n] for w in row['words'].split() if w not in excluded]
        assert len(set(ids)) == len(ids) and len(ids) >= 8
        blocks[n] = ids
    selected = {w for ids in blocks.values() for w in ids[:4]+ids[-4:]}
    # Include all locations in a run. A high link can lack a line assignment
    # even when the other locations in the same run have one.
    by_word = defaultdict(list)
    data = subprocess.check_output(['node', A/'parallel/inventory.cjs', '175', '176'])
    for mark in map(json.loads, data.splitlines()):
        if str(mark['word']) in selected:
            by_word[str(mark['word'])].append(mark['id'])
    words = {}
    with (A/'dictionary/10-review/visual/symbols/current/words.tsv').open() as stream:
        for r in csv.DictReader(stream, delimiter='\t'):
            w = r['word']
            if w in selected:
                assert by_word[w] == list(map(int, r['ink'].split())), w
                words[w] = (r['before'], r['after'], r['status'])
    rows = []
    for n, ids in blocks.items():
        for edge, window in [('start',ids[:4]), ('end',ids[-4:][::-1])]:
            for i, w in enumerate(window, 1):
                left, right, status = words[w]
                firm = left in ('start','clear') and right in ('clear','end')
                rows.append([f'V{n}', edge, i, w, ' '.join(map(str,by_word[w])),
                             left, right, status, int(firm and status == 'comparable')])
    emit('eligibility.tsv','vessel edge ordinal run ink before after status firm',rows,check)
    eligible = Counter((edge,i) for _,edge,i,*_,firm in rows if firm)
    print('Shared firm positions at most:',sum(n == 2 for n in eligible.values()))

def roster(check):
    targets = {1, 5, 8, 15, 17, 22, 25, 26, 28}
    contrasts = {2, 4, 7, 10, 12, 20, 23, 24}
    reserve = {36:'D', 37:'A', 40:'E', 43:'B', 45:'C'}
    groups = read(A / 'recipe-parallels/formulas/formulas.tsv')
    counts_a = {int(r['canister']): r['drawings'] for r in read(A / 'recipe-parallels/reader-a/counts.tsv')}
    counts_b = defaultdict(list)
    for r in read(A / 'recipe-parallels/reader-b/tiers.tsv'):
        counts_b[int(r['vessel'])].append(r['count'])
    mapping = {int(r['vessel']): r for r in read(A / 'translation/paired_labels/mapping.tsv')}
    physical = defaultdict(list)
    for r in read(A / 'translation/paired_labels/blocks.tsv'):
        physical[int(r['vessel'][1:])].append(r)
    result = []
    for r in groups:
        n = int(r['canister'])
        m, lines = mapping[n], physical[n]
        if n in targets:
            role = 'fit'
        elif n in contrasts:
            role = 'contrast'
        elif n in reserve:
            role = 'check'
        elif n in (16,19):
            role = 'sensitivity'
        elif not lines:
            role = 'no_block'
        else:
            role = 'uncertain'
        if role in ('fit','contrast','check'):
            assert r['status']=='working' and lines
            assert counts_a[n]==r['count'] and counts_b[n]==[r['count']]
            assert (r['count'] in ('1','3','5')) == (role!='contrast')
        if lines:
            assert [int(t['line']) for t in lines]==list(range(int(m['first']),int(m['last'])+1))
            assert all(t['scan']==m['scan'] and t['panel']==m['panel'] for t in lines)
        result.append([f'V{n:02}',role,reserve.get(n,''),m['scan'],m['panel'],r['count'],
                       m['first'],m['last'],lines[0]['first'] if lines else '',
                       lines[-1]['last'] if lines else '',m['note']])
    assert len(result)==45 and len(mapping)==45
    assert {r[0] for r in result}=={f'V{i:02}' for i in range(1,46)}
    assert Counter(r[5] for r in result if r[1]=='fit')=={'1':2, '3':4, '5':3}
    assert Counter(r[5] for r in result if r[1]=='check')=={'1':2, '3':1, '5':2}
    emit('roster.tsv','vessel role packet scan panel picture_count first_line last_line first_ink last_ink layout',result,check)
    print(dict(Counter(r[1] for r in result)))
    check_single_drawing_blocks(physical, check)
    return {int(r[3]) for r in result if r[1] in ('fit','contrast','check','sensitivity')}

def sources(scans, check):
    rows = []
    for r in read(A / 'dictionary/10-review/corpus/sources.csv', ','):
        n = int(r['order'])
        if n in scans:
            file = ROOT / r['file']
            assert digest(file)==r['sha256'], file
            rows.append(['../../'+r['file'],r['yale_original_url'],r['institution'],
                         r['retrieved'],r['image_id'],r['sha256']])
    assert len(rows)==len(scans)
    ref = A / 'germanic/controls'
    m = next(r for r in read(ref / 'sources.tsv') if r['path']=='originals/menagier.txt')
    assert digest(ref / m['path'])==m['sha256']
    rows.append(['../germanic/controls/'+m['path'],m['url'],m['author'],m['retrieved'],m['version'],m['sha256']])
    emit('sources.tsv','path url institution_or_author archive_date version_or_image_id sha256',rows,check)
    print(f'{len(rows)} local originals verified')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    scans = roster(args.check)
    intervals = [r for r in read(A/'sentences/intervals.tsv') if r['rule']=='excess']
    assert Counter(r['sample'] for r in intervals)=={'fit':147,'check':109,'pilot':21}
    sources(scans | {int(r['scan']) for r in intervals},args.check)
