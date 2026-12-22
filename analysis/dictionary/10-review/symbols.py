"""Encoding and comparison helpers for the current book-derived dictionary."""
import csv
from collections import Counter
from indexing import HELD, VISUAL

OUT = VISUAL / 'symbols'


def key_from(records):
    key = {(g, joined): (symbol, ascii_pair) for g, joined, symbol, ascii_pair in records}
    marks, pairs = zip(*key.values())
    if (len(key) != len(records) or len(set(marks)) != len(key)
            or len(set(pairs)) != len(key)
            or any(len(m) != 1 or m.isascii() or m.isalnum() for m in marks)
            or any(len(p) != 2 or set(p) - set('!#$%&*:') for p in pairs)):
        raise ValueError('Each group and form kind must have its own unambiguous symbol and punctuation pair')
    return key


def encode(pair, joined, parts, variant):
    if not pair:
        return '?', '?'
    def token(base):
        if joined:
            base = '[' + base + '.' * parts + ']'
        return base + ('~' if variant else '')
    return tuple(map(token, pair))


def tally(rows):
    before = Counter(r['original_group'] for r in rows)
    after = Counter(r['symbols'] for r in rows)
    return dict(words=len(rows), original_groups=len(before), sequences=len(after),
                once_before=sum(v == 1 for v in before.values()), once_after=sum(v == 1 for v in after.values()))


def recount(rows):
    complete = [r for r in rows if r['register']=='leaf' and r['original_group'] != HELD]
    compared = [r for r in complete if r['status'] == 'comparable']
    plain = [r for r in compared if '[' not in r['symbols']]
    clear = [r for r in plain if all('possible' not in r[e] for e in ('before','after'))]
    old = Counter(r['original_group'] for r in complete)
    new = Counter(r['symbols'] for r in compared)
    outcomes = Counter()
    for r in rows:
        a = old[r['original_group']] if r['register']=='leaf' and r['original_group'] != HELD else 0
        b = new[r['symbols']] if r['status'] == 'comparable' else 0
        r.update(original_count=a or '', sequence_count=b or '')
        if a == 1:
            outcomes['deferred' if not b else 'still_once' if b == 1 else 'repeated'] += 1
    return dict(complete=len(complete), original_groups=len(old), originally_once=sum(v == 1 for v in old.values()),
                status=dict(Counter(r['status'] for r in rows)), originally_once_now=dict(outcomes),
                comparable=tally(compared), single_signs_only=tally(plain), single_signs_and_clear_gaps=tally(clear))


def write_table(path, rows):
    with path.open('w', newline='', encoding='utf8') as f:
        fields = list(rows[0])
        if 'status' in fields:
            fields.append(fields.pop(fields.index('status')))
        out = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


if __name__ == '__main__':
    # Older instructions invoke this entry point. Never replace the historical TSVs.
    from current_inventory import BOOK
    import subprocess
    import sys
    subprocess.run([sys.executable, BOOK/'build.py'], check=True)
