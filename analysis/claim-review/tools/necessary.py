"""Do features that two writers call necessary hold in labelled medieval pictures? A feature may only rule a name out if they do.
N = both writers call it necessary; allowed codes = everything either writer allows. Contradicted = both readers of a picture see a code outside that set.
Writes design/necessary.tsv. Opens no MS 408 file."""
import csv, glob, re
from collections import defaultdict
from blindid import A, V, load
CROSS = {'wild pansy': 'pansy', 'ribwort plantain': 'plantain', "lady's thumb": 'spotted persicaria', 'wood germander': 'germander', 'wormwood or mugwort': 'wormwood', "sheep's sorrel": 'sorrel', 'cowslip or primrose': 'cowslip', "viper's bugloss": 'bugloss group', 'scabious': 'scabiosa', 'coltsfoot': 'tussilago', 'tufted vetch': 'vicia', 'tassel hyacinth': 'muscari', 'gentian': 'gentiana', 'rocket': 'eruca', 'elder': 'sambucus', 'greater celandine': 'chelidonium', 'juniper': 'juniperus', 'lily of the valley': 'convallaria', 'wild thyme': 'thymus'}
def base(s): b = re.sub(r'\s*\(.*', '', s).replace('’', "'").strip().lower(); return CROSS.get(b, b)
W = {}
for w in 'ab':
    W[w] = defaultdict(dict)
    for f in sorted(glob.glob(str(A / f'design/profiles/{w}-*.tsv'))):
        for r in csv.DictReader(open(f), delimiter='\t'):
            if r['column'] in V: W[w][base(r['plant'])][r['column']] = (r['status'], set(r['codes'].replace(',', ' ').split()))
def necessary():
    out = {}
    for p in W['a']:
        for c, (s, codes) in W['a'][p].items():
            t = W['b'].get(p, {}).get(c)
            if s == 'N' and t and t[0] == 'N': out[p, c] = codes | t[1]
    return out
if __name__ == '__main__':
    N = necessary(); desc = load('readers/deck/[ab]-*.tsv'); D = {r['id']: r for r in csv.DictReader(open(A / 'design/deck.tsv'), delimiter='\t')}
    names = {base(r['name']): r['name'] for r in D.values()}; miss = sorted({p for p, _ in N} - set(names)); print('profiles', len(W['a']), len(W['b']), '| necessary features', len(N), '| profile names not in deck:', miss)
    by = defaultdict(list)
    for i, r in D.items():
        if i in desc: by[base(r['name'])].append(i)
    rows, col = [], defaultdict(lambda: [0, 0])
    for (p, c), ok in sorted(N.items()):
        fam, bad, seen = set(), [], 0
        for i in by.get(p, []):
            v = [r[c].rstrip('?') for r in desc[i]]
            if any(x in 'hx' for x in v): continue
            seen += 1; fam.add(D[i]['family']); hit = all(x not in ok for x in v); bad += [i + ':' + v[0]] if hit else []; col[c][0] += hit; col[c][1] += 1
        rows.append((p, c, ' '.join(sorted(ok)), seen, len(fam), len(bad), ' '.join(bad), 'may rule out' if not bad and len(fam) >= 3 else 'may not'))
    with open(A / 'design/necessary.tsv', 'w') as f: f.write('plant\tcolumn\tallowed\tpictures\tfamilies\tcontradicted\twhich\tuse\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in rows))
    t = [sum(v[k] for v in col.values()) for k in (0, 1)]; print(f'all: {t[0]} of {t[1]} picture-feature checks contradict a necessary feature ({t[0]/t[1]:.0%})')
    for c, (b, n) in sorted(col.items(), key=lambda x: -x[1][0] / max(1, x[1][1])): print(f'  {c:9} {b:3}/{n:3} {b/n:.0%}')
    pics = [i for p in by for i in by[p] if any(q == p for q, _ in N)]; one = sum(any(all(r[c].rstrip('?') not in N[p, c] | {'h', 'x'} for r in desc[i]) for (p, c) in N if p == base(D[i]['name'])) for i in pics); print(f'{one} of {len(pics)} labelled pictures contradict at least one necessary feature of their own plant'); print('features that may rule out:', sum(r[-1] == 'may rule out' for r in rows), 'of', len(rows))
