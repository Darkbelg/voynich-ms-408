"""Combine independent files after both stages. This never publishes a reading."""
import argparse
from collections import Counter
from pathlib import Path

from make_queue import read, save


def codes(s):
    # Keep both originals in compare.tsv. Whitespace around a part separator
    # is typographical. The bracket test below still records reservations.
    return '+'.join(part.strip() for part in s.replace('[', '').replace(']', '').split('+'))


def compare(key, folder, prefix=''):
    ids = [r['ink'] for r in key]
    if len(set(ids)) != len(ids):
        raise ValueError('Repeated ID in the selection')
    readings = []
    for who in ('1', '2'):
        for stage, fields in [('raw', ['observation']), ('read', ['reading', 'note'])]:
            path = folder / f'{prefix}{who}-{stage}.tsv'
            records = list(read(path))
            if [r['ink'] for r in records] != ids or not all(
                    all(r.get(field, '').strip() for field in fields) for r in records):
                raise ValueError(f'Check missing, extra or out-of-order observations in {path}')
        readings.append([r['reading'] for r in records])
    for row, a, b in zip(key, *readings):
        if a == b == '?':
            outcome = 'both open'
        elif codes(a) != codes(b):
            outcome = 'different'
        elif '[' in a + b or '?' in a + b:
            outcome = 'tentative match'
        else:
            outcome = 'firm match'
        control = row['role'] == 'control'
        yield dict(row, reader1=a, reader2=b, outcome=outcome,
                   both_match_prior=int(codes(a) == codes(b) == row['previous']) if control else '-')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('batch', type=Path)
    folder = parser.parse_args().batch
    key = list(read(folder / 'private.tsv'))
    assert [r['ink'] for r in key] == [r['ink'] for r in read(folder / 'locations.tsv')]
    rows = list(compare(key, folder))
    save(folder / 'compare.tsv', rows)
    print(Counter((r['role'], r['outcome']) for r in rows))
    print(sum(r['both_match_prior'] for r in rows if r['role'] == 'control'), 'controls matched by both')
