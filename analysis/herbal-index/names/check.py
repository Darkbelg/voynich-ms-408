"""Run from the repository root to verify reviewed keys against local evidence."""
import csv
from collections import Counter
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from match import fold


def check():
    seen = set()
    files = {}
    counts = Counter()
    with (HERE / 'keys.tsv').open(encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream, delimiter='\t')
        assert reader.fieldnames == ['label', 'taxon', 'local', 'note']
        for n, row in enumerate(reader, 2):
            assert None not in row and all(row.values()), n
            label = fold(row['label'])
            assert label and label not in seen, (n, label)
            seen.add(label)
            taxon = row['taxon']
            assert re.fullmatch('[A-Z][a-z]+( [a-z]+(-[a-z]+)*)?', taxon), n
            counts['binomial' if ' ' in taxon else 'genus'] += 1
            path, anchor = row['local'].split('#L')
            if path not in files:
                files[path] = Path(path).read_text(encoding='utf-8').split('\n')
            lines = files[path]
            i = int(anchor) - 1
            assert 0 <= i < len(lines) and lines[i].strip(), (n, i)
            evidence = ' '.join(lines[i:i+3]) if path.endswith('.txt') else lines[i]
            if '/inputs/' in path:
                assert lines[i].split('\t')[0] in row['note'], (n, lines[i])
            # These glosses use vernacular forms or cross-references.
            if path.endswith('/minerva.txt') and anchor == '1576':
                evidence += ' '.join(lines[1273:1275])
            genus = taxon.split()[0].casefold()
            variants = {'nymphaea':'nymphea', 'cyclamen':'ciclamino', 'cichorium':'cychorium'}
            assert genus in evidence.casefold() or variants.get(genus, genus) in evidence.casefold(), (n, evidence)
    print(f'{len(seen)} keys, {counts["genus"]} genus only, {counts["binomial"]} binomial, {len(files)} local sources')


if __name__ == '__main__':
    check()
