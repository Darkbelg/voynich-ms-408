"""Look up visual parallels for the single gaps without changing the book."""
import json
import re
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT.parent))
from make_queue import BOOK, HERE, VISUAL, edition, page_rows, read, replacements, save


@lru_cache(None)
def leaves(label):
    # Exclude both sides and all panels, including both numbers on spreads.
    nums = frozenset(map(int, re.findall(r'\d+', label)))
    assert nums
    return nums


def corpus():
    book = edition()
    boxes = json.loads((BOOK/'parts.js').read_text().removeprefix('const group13=').removesuffix(';\n'))
    words = {int(w['word']): w for w in read(VISUAL/'symbols/words.tsv')
             if w['status'] == 'comparable' and not w['features'] and not w['span']
             and 'possible' not in w['before'] + w['after']}
    for p in book['pages']:
        changed = replacements(p) | set(p.get('tentative', []))
        rows = defaultdict(list)
        for row in page_rows(p['scan']):
            if row[1] in words:
                rows[row[1]].append(row)
        for run, line in rows.items():
            w = words[run]
            assert int(w['scan']) == p['scan']
            if [r[0] for r in line] != list(map(int, w['ink'].split())):
                continue
            if any(r[0] in changed or r[9] or (r[3] == '?' and str(r[0]) not in boxes) for r in line):
                continue
            seq, ids, masks = [], [], []
            for ink, _, group, _, _, l, t, r, b, _ in line:
                if str(ink) in boxes:
                    n = len(boxes[str(ink)])
                    seq.extend(['G57']+['G8']*(n-2)+['G9'])
                    ids.extend([ink]*n)
                else:
                    masks.append((len(seq), (r-l)//20))
                    seq.append(book['codes'][group])
                    ids.append(ink)
            if len(seq) > 1:
                yield (w['folio'], run, tuple(seq), ids, masks)


def query(seq, i, size=1):
    return seq[:i], seq[i+size:]


def distribution(counts, omit):
    out = Counter()
    for folio, by_code in counts.items():
        if leaves(folio).isdisjoint(omit):
            out.update(by_code)
    return out


def category(d):
    return 'absent' if not d else 'one' if len(d) == 1 else 'several'


def best(d):
    top = d.most_common(2)
    if top and (len(top) == 1 or top[0][1] > top[1][1]):
        return top[0][0]
    return None


def exposed(c):
    return tuple((m['code'] or '?').rstrip('ab') for m in c['line'] if m['run']==c['run'])


def display(dist):
    return ' '.join(f'{k}={v}' for k,v in dist.most_common())


def main():
    words = list(corpus())
    print('Reference runs',len(words))
    cases = json.loads((HERE/'candidates.js').read_text().removeprefix('const reviewData=').removesuffix(';\n'))['cases']
    targets = {query(exposed(c),exposed(c).index('?')) for c in cases}
    context = defaultdict(lambda: defaultdict(Counter))
    by_size = defaultdict(lambda: defaultdict(Counter))
    examples = defaultdict(list)
    for folio, run, seq, ids, masks in words:
        for i,width in masks:
            by_size[len(seq),i,width][folio][seq[i]] += 1
        for i in range(len(seq)):
            context[query(seq,i)][folio][seq[i]] += 1
            for n in range(1,min(4,len(seq)-i)+1):
                key = query(seq,i,n)
                if key in targets:
                    examples[key].append((folio,run,'+'.join(seq[i:i+n]),ids[i:i+n]))

    # Compare exact context with a positional rule on the same held-out items.
    table = defaultdict(Counter)
    for folio, run, seq, ids, masks in words:
        for i,width in masks:
            omit = leaves(folio)
            d = distribution(context[query(seq,i)],omit)
            baseline = distribution(by_size[len(seq),i,width],omit)
            result = table[category(d)]
            if len(d) == 1 and len(ids) == len(set(ids)) and best(baseline) is not None:
                result['without_G13_common'] += 1
                result['without_G13_match'] += best(d) == seq[i]
                result['without_G13_baseline'] += best(baseline) == seq[i]
            result['tested'] += 1
            result['in_set'] += seq[i] in d
            if best(d) is not None:
                result['answered'] += 1
                result['matched'] += best(d)==seq[i]
                result['both_answered_match'] += best(d) == seq[i] and best(baseline) is not None
                result['baseline_matched'] += best(baseline)==seq[i]
                result['baseline_tied_or_absent'] += best(baseline) is None
            if query(seq,i) in targets:
                result['target_pattern'] += 1
                result['target_matched'] += best(d)==seq[i]
    for k,row in sorted(table.items()):
        print('controls',k,dict(row))

    rows, parallels = [], []
    labels = {r['ink']:r['folio'] for r in read(HERE/'shortlist.tsv')}
    counts = Counter()
    for c in cases:
        seq = exposed(c)
        assert seq.count('?')==1
        key = query(seq,seq.index('?'))
        label = labels[c['ink']]
        omit = leaves(label)
        d = distribution(context[key],omit)
        variable = Counter()
        for folio, run, code, ids in examples[key]:
            if leaves(folio).isdisjoint(omit):
                variable[code] += 1
                parallels.append(dict(target=c['ink'],folio=folio,run=run,
                                      comparison_ink=' '.join(map(str,dict.fromkeys(ids))),groups=code))
        assert {k:v for k,v in variable.items() if '+' not in k} == d
        counts[category(d),category(variable)] += 1
        rows.append(dict(ink=c['ink'],folio=label,run=c['run'],pattern=' '.join(seq),
                         single=category(d),one_to_four=category(variable),single_counts=display(d),
                         longer_counts=display(Counter({k:v for k,v in variable.items() if '+' in k}))))
    print('gaps',counts)
    save(OUT/'patterns.tsv',rows)
    save(OUT/'parallels.tsv',parallels)
    print(len(parallels),'target–comparison pairs')


if __name__ == '__main__':
    main()

