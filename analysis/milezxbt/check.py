"""Recheck the source archive, readings of the video counters and edition totals."""
import csv
import hashlib
import math
from collections import Counter
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_sources():
    with (HERE / 'sources.tsv').open(encoding='utf-8') as stream:
        rows = list(csv.DictReader(stream, delimiter='\t'))
    for row in rows:
        path = HERE / row['local_path']
        assert path.stat().st_size == int(row['bytes']) and digest(path) == row['sha256'], path
    print(f'{len(rows)} source hashes verified')


def ease(x):
    return 1 - (1 - min(1, max(0, x))) ** 3


def display(frame, end):
    """Two independent animation timings, with one shared multiplier for all six scores."""
    seconds = (frame - 180) / 30
    profiles = round(end[0] * ease(seconds / 3.6))
    scale = .35 + .65 * ease((seconds - .15) / 3.4)
    return [profiles, *(round(x * scale) for x in end[1:-1]), round(end[-1] * scale, 1)]


def check_frames():
    path = HERE / 'predictions.txt'
    assert digest(path) == '9825b60fce9f80b9608d895e04c06ce4988e5b4e4646e2a51a0c0a490f6c934a'
    with path.open() as stream:
        next(stream)
        predictions = {int(f): list(map(float, xs)) for f, *xs in csv.reader(stream, delimiter=' ')}
    with (HERE / 'readings.tsv').open() as stream:
        rows = list(csv.reader(stream, delimiter='\t'))[1:]
    end = list(map(float, rows[-1][1:-1]))
    checked = {}
    for frame, *xs, sample in rows:
        f = int(frame)
        observed = list(map(float, xs))
        assert display(f, end) == observed, (frame, xs)
        if sample == 'check':
            checked[f] = observed
    assert checked == predictions and len(checked) == 6
    print(f'{sum(map(len, checked.values()))} displayed values match the six reserved frames')


def entropy(counts):
    total = sum(counts.values())
    return -sum((n / total) * math.log2(n / total) for n in counts.values())


def edition(name):
    """Count editorial breaks only. No expansion of alternatives or sign assignment."""
    records = []
    pages = set()
    for line in (HERE / 'originals/data' / name).read_text(encoding='latin-1').splitlines():
        match = re.match(r'^<(f\w+)\.[^>]+>\s+(.*)', line)
        if match:
            pages.add(match[1])
            records.append(match[2])
    breaks = [sum(row.count(mark) for row in records) for mark in ('<->', '<~>')]
    texts = [re.sub(r'<[^>]*>', '', row.replace('<->', '.').replace('<~>', '.'))
             for row in records]
    # Check that no alternative contains its own separator before counting punctuation.
    assert not any(re.search(r'\[[^\]]*[.,]', row) for row in texts)
    dots = sum(row.count('.') for row in texts) - sum(breaks)
    commas = sum(row.count(',') for row in texts)
    groups = [part for row in texts for part in row.split('.')]
    assert all(groups) and all(part for row in texts for part in re.split('[.,]', row))
    assert len(groups) == len(records) + dots + sum(breaks)
    print(name, 'page IDs, loci, dots, interruptions, uncertain gaps, totals',
          len(pages), len(records), dots, *breaks, commas, len(groups), len(groups) + commas)
    if name == 'IT2a-n.txt':
        assert all(re.fullmatch(r'[a-z?.]+', row) for row in texts)
        # Literal editorial characters, dots for all boundaries within a record.
        # H(next|previous) = H(previous,next) - H(previous) on exactly the same pairs.
        pairs = Counter(pair for row in texts for pair in zip(row, row[1:]))
        left = Counter(x for row in texts for x in row[:-1])
        print('Literal IT types, H(character), H(next|previous) in bits',
              len(set(groups)), round(entropy(Counter(''.join(texts))), 4),
              round(entropy(pairs) - entropy(left), 4))
    return len(groups), len(groups) + commas


if __name__ == '__main__':
    verify_sources()
    check_frames()
    assert edition('IT2a-n.txt') == (37919, 37919)
    assert edition('ZL3b-n.txt') == (36278, 39026)
