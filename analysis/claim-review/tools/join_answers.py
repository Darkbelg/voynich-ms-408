"""Join both readers' answers with the questions and the expected answers. Writes results/answers.tsv (one row per question and claim), results/catches.tsv and results/vq.tsv"""
import csv, glob, collections
from pathlib import Path
A = Path(__file__).resolve().parents[1]; rd = lambda p: list(csv.DictReader(open(p), delimiter='\t', quoting=csv.QUOTE_NONE))
SETS = {'objects': 'objects/{w}-q*', 'place1': 'place/{w}-place1-*', 'place2': 'place/{w}-place2-*', 'counts': 'counts/{w}-c*', 'extra': 'counts/{w}-e*'}
rows, cat, miss = [], [], collections.Counter()
AG = {r['qid']: r['n'] for r in rd(A / 'design/questions/again-key.tsv')}; ga = {(w, r['n']): (r, Path(p).stem) for w in 'ab' for p in sorted(glob.glob(str(A / f'readers/place/{w}-again-*.tsv'))) for r in rd(p)}
for s, pat in SETS.items():
    F = {r['qid']: r for r in rd(A / f'design/questions/{s}-final.tsv')}; K = {r['n']: r['qid'] for r in rd(A / f'design/questions/{s}-key.tsv')}; ans = {}
    for w in 'ab':
        for p in sorted(glob.glob(str(A / 'readers' / (pat.format(w=w) + '.tsv')))):
            for r in rd(p): ans[w, r['n']] = (r, Path(p).stem)
    for n, q in K.items():
        f = F[q]; a, b = ans.get(('a', n)), ans.get(('b', n))
        if f['question'].startswith('ENLARGEMENT'): continue
        if q in AG and s.startswith('place'):
            x, y = ga.get(('a', AG[q])), ga.get(('b', AG[q]))
            if x and y: f = dict(f, comment=f'[SECOND READING, the first was spoiled (AMENDMENTS C1). First answers: a {a[0]["answer"]} / b {b[0]["answer"]}] ' + f['comment']); a, b = x, y
            else: miss['again'] += 1
        if not a or not b: miss[s] += 1; continue
        c = [s, q, n, f['claim'], f['scan'], f['view'], f['marks'], f['question'], f['answer_if_claim'], f['answer_if_rival'], a[0]['answer'], a[0]['sure'], a[0]['note'], b[0]['answer'], b[0]['sure'], b[0]['note'], a[1], b[1], f['kind'], f['comment']]
        (cat if f['kind'] == 'catch' or 'catch' in f['claim'] or f['claim'] == 'control' else rows).append(c)
H = 'set qid n claims scan view marks question answer_if_claim answer_if_rival a a_sure a_note b b_sure b_note a_file b_file kind comment'.split()
for name, R in (('answers', rows), ('catches', cat)): open(A / f'results/{name}.tsv', 'w').write('\t'.join(H) + '\n' + ''.join('\t'.join((x or '').replace('\t', ' ') for x in r) + '\n' for r in R))
V = {}
for w in 'ab':
    for p in sorted(glob.glob(str(A / f'readers/objects/{w}-w*.tsv'))):
        for r in rd(p): V[w, r['n']] = r
out = []; T = None
for k in rd(A / 'design/vq-key.tsv'):
    a, b = V.get(('a', k['n'])), V.get(('b', k['n']))
    if not a or not b: miss['vq'] += 1; continue
    T = [c for c in a if c.startswith('VQ')]; out.append([k['n'], k['set'], k['id'], k['claim_or_kind']] + [a[c] + ' / ' + b[c] for c in T] + [a['what'] + ' / ' + b['what']])
if T: open(A / 'results/vq.tsv', 'w').write('\t'.join(['n', 'set', 'id', 'claim_or_kind'] + T + ['what']) + '\n' + ''.join('\t'.join(r) + '\n' for r in out))
if __name__ == '__main__': print('answers', len(rows), 'catches', len(cat), 'sheet rows', len(out), 'still missing', dict(miss))
