#!/usr/bin/env python3
"""Cross-page checks for Feely's chart beyond f78r.

Pages were chosen in advance of seeing results: f1r (first text page), f57r
(herbal quire), f77v (facing page of f78r), f79r (next page, unseen by Feely),
f114r (text-only quire).

Outputs:
  cross_key_matrix.tsv        each page's best key applied to every page
  pooled_key.tsv              single best key over all six pages + hits
  page_hit_distribution.tsv   spread of hits over all 6912 fixed keys per page
  shuffled_null.tsv           hits after shuffling signs within the page
  femmin_contexts.tsv         every occurrence of the L2 sign sequence in a line

Cross-key matrix and pooled key also include f78r so the comparison is direct.
"""
import csv, os, re, itertools, collections, random

ROOT = '.'
VIS = ROOT + '/analysis/dictionary/10-review/visual/symbols/words.tsv'
LAT = ROOT + '/analysis/bouchard-overlap/originals/voynich_phase28/data/source_texts/latin.txt'
HERE = os.path.dirname(os.path.abspath(__file__))

ALLOWED = {
    '▲': ['F', 'O', 'B', 'V'], '■': ['E'], '◆': ['CC', 'CM', 'MC', 'MM'],
    '●': ['C', 'M'], '★': ['I', 'EX', 'ME'], '□': ['L', 'NE', 'TINC'],
    '✚': ['R'], '✦': ['S'], '◈': ['A', 'T', 'ST', 'RUM'],
    '◤': ['UND', 'UNDR', 'PERM', 'EM', 'ME', 'MER'],
}
STRICT = {'▲':'F','■':'E','◆':'MM','●':'C','★':'I','□':'L','✚':'R','✦':'S','◈':'T','◤':'UND'}
WORKING = {'▲':'F','■':'E','◆':'MM','●':'C','★':'I','□':'N','✚':'NTR','✦':'S','◈':'T','◤':'UNDU'}
SYMS = sorted(ALLOWED)
PAGES = [('3','f1r'),('113','f57r'),('115','f58r'),('121','f67r'),('137','f76r'),
         ('139','f77r'),('140','f77v'),('141','f78r'),('143','f79r'),('193','f108r'),
         ('195','f111r'),('200','f113v'),('201','f114r'),('203','f115r')]

def syms(s):
    out=[]; i=0
    while i < len(s):
        ch = s[i]
        if ch == '[':
            while i < len(s) and s[i] != ']':
                i += 1
            out.append('?')
        elif ch in '] .':
            pass
        elif ch in ALLOWED:
            out.append(ch)
        else:
            out.append('?')
        i += 1
    return out

def dec(ss, key):
    return ''.join(key.get(ch, '?') for ch in ss)

def main():
    rows = list(csv.DictReader(open(VIS), delimiter='\t'))
    latin = set(re.findall('[a-z]+', open(LAT, encoding='utf-8', errors='ignore').read().lower()))
    keys = [dict(zip(SYMS, combo)) for combo in itertools.product(*[ALLOWED[s] for s in SYMS])]

    data = {}
    for scan, folio in PAGES:
        page = [r for r in rows if r['scan'] == scan and int(r['segment']) < 900]
        byseg = collections.defaultdict(list)
        for r in page:
            byseg[(r['scan'], r['segment'])].append(r)
        prose = []
        for r in page:
            if len(byseg[(r['scan'], r['segment'])]) > 1:
                prose.append(r)
        covered = [r for r in prose if all(ch in ALLOWED for ch in syms(r['symbols']))]
        data[folio] = (prose, covered)

    # per-page best key, cross-applied
    bestkeys = {}
    for _, folio in PAGES:
        cov = data[folio][1]
        bestkeys[folio] = max(keys, key=lambda k: sum(dec(syms(r['symbols']), k).lower() in latin for r in cov))
    with open(os.path.join(HERE, 'cross_key_matrix.tsv'), 'w') as f:
        w = csv.writer(f, delimiter='\t')
        w.writerow(['key_from'] + [f for _, f in PAGES] + ['own_score'])
        for _, kf in PAGES:
            key = bestkeys[kf]
            row = [sum(dec(syms(r['symbols']), key).lower() in latin for r in data[f][1]) for _, f in PAGES]
            own = f'{row[[f for _, f in PAGES].index(kf)]}/{len(data[kf][1])}'
            w.writerow([kf] + row + [own])

    # pooled best key across all six pages
    allcov = [(f, r) for _, f in PAGES for r in data[f][1]]
    scored = [(sum(dec(syms(r['symbols']), k).lower() in latin for _, r in allcov), k) for k in keys]
    scored.sort(key=lambda x: -x[0])
    top = scored[0][0]
    ties = sum(1 for s, _ in scored if s == top)
    gkey = scored[0][1]
    hits = collections.Counter(dec(syms(r['symbols']), gkey) for _, r in allcov
                               if dec(syms(r['symbols']), gkey).lower() in latin)
    with open(os.path.join(HERE, 'pooled_key.tsv'), 'w') as f:
        w = csv.writer(f, delimiter='\t')
        w.writerow(['sign', 'value'])
        for s in SYMS:
            w.writerow([s, gkey[s]])
        w.writerow(['score', f'{top}/{len(allcov)} = {100*top/len(allcov):.1f}%'])
        w.writerow(['keys_tied_at_score', ties])
        w.writerow(['median_score', sorted(s for s, _ in scored)[len(scored)//2]])
        w.writerow(['matches', ' '.join(f'{k}x{v}' for k, v in hits.most_common())])

    # distribution of hits over the 6912 keys
    with open(os.path.join(HERE, 'page_hit_distribution.tsv'), 'w') as f:
        w = csv.writer(f, delimiter='\t')
        w.writerow(['folio', 'covered_tokens', 'max_hits', 'mean_hits', 'keys_at_max', 'keys_at_max_pct'])
        for _, folio in PAGES:
            cov = data[folio][1]
            dist = collections.Counter(sum(dec(syms(r['symbols']), k).lower() in latin for r in cov) for k in keys)
            mx = max(dist)
            w.writerow([folio, len(cov), mx, f'{sum(v*c for v,c in dist.items())/len(keys):.2f}',
                        dist[mx], f'{100*dist[mx]/len(keys):.1f}%'])
        dist = collections.Counter(s for s, _ in scored)
        mx = max(dist)
        w.writerow(['all six pooled', len(allcov), mx,
                    f'{sum(v*c for v,c in dist.items())/len(keys):.2f}',
                    dist[mx], f'{100*dist[mx]/len(keys):.1f}%'])

    # shuffled-sign null: keep word lengths and sign inventory, randomise order
    random.seed(7)
    with open(os.path.join(HERE, 'shuffled_null.tsv'), 'w') as f:
        w = csv.writer(f, delimiter='\t')
        w.writerow(['folio', 'covered_tokens', 'literal_hits', 'literal_null_mean', 'literal_null_p95',
                    'best_key_hits', 'best_key_null_mean', 'best_key_null_p95', 'n_shuffles'])
        for _, folio in PAGES:
            cov = data[folio][1]
            seqs = [syms(r['symbols']) for r in cov]
            lens = [len(s) for s in seqs]
            pool = [c for s in seqs for c in s]
            lit = sum(dec(s, STRICT).lower() in latin for s in seqs)
            obs = sum(dec(s, gkey).lower() in latin for s in seqs)
            N = 2000
            nl, nb = [], []
            for _ in range(N):
                random.shuffle(pool)
                ws = []; k = 0
                for L in lens:
                    ws.append(pool[k:k+L]); k += L
                nl.append(sum(dec(s, STRICT).lower() in latin for s in ws))
                nb.append(sum(dec(s, gkey).lower() in latin for s in ws))
            nl.sort(); nb.sort()
            w.writerow([folio, len(cov), lit, f'{sum(nl)/N:.1f}', nl[int(.95*N)],
                        obs, f'{sum(nb)/N:.1f}', nb[int(.95*N)], N])

    # every occurrence of the L2 sequence in a running line, decoded with Feely's label key
    byseg = collections.defaultdict(list)
    for r in rows:
        byseg[(r['scan'], r['segment'])].append(r)
    out = []
    for (scan, seg), ws in byseg.items():
        ws = sorted(ws, key=lambda r: int(r['box'].split()[0]))
        for i, r in enumerate(ws):
            if r['symbols'] == '▲■◆★✚':
                if len(ws) == 1:
                    continue
                line = []
                for j, x in enumerate(ws):
                    d = dec(syms(x['symbols']), WORKING)
                    line.append(f'[{d}]' if j == i else d)
                pos = 'initial' if i == 0 else ('final' if i == len(ws)-1 else 'medial')
                out.append(dict(folio=r['folio'], scan=scan, segment=seg,
                                position=f'{pos} ({i+1}/{len(ws)})',
                                feely_working_line=' '.join(line)))
    with open(os.path.join(HERE, 'femmin_contexts.tsv'), 'w') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter='\t')
        w.writeheader(); w.writerows(out)
    print('wrote cross_key_matrix.tsv, pooled_key.tsv, page_hit_distribution.tsv, '
          'shuffled_null.tsv, femmin_contexts.tsv')

if __name__ == '__main__':
    main()
