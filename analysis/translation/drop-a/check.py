"""Verify the offline source and the narrow phrase searches in README.md."""

import csv
import hashlib
import html
from pathlib import Path
import re


here = Path(__file__).resolve().parent
sources = here.parent.parent / 'recipe-parallels' / 'targeted'
ledger = sources / 'sources.tsv'
with ledger.open(encoding='utf-8') as stream:
    record = next(row for row in csv.DictReader(stream, delimiter='\t')
                  if row['path'] == 'originals/G600005.html')
data = (sources / record['path']).read_bytes()
assert hashlib.sha256(data).hexdigest() == record['sha256']
document = data.decode('cp1252')
lines = document.split('\n')


def plain(line):
    return html.unescape(re.sub(r'<[^>]+>', '', line))


def find(start, end, pattern, expected):
    text = '\n'.join(plain(line) for line in lines[start - 1:end])
    hits = [start + text.count('\n', 0, m.start())
            for m in re.finditer(pattern, text, flags=re.I)]
    print(pattern, hits)
    assert hits == expected


find(972, 2663, r'\bcurtar en bainne de\b', [1588, 1927])
find(972, 2663, r'\bbainn[ei] cich? mna\b', [1588, 1927, 2325])
find(972, 2663, r'\b(?:aen|en|da) bainn[ei]\b|\baenbraen\b',
     [1084, 1084, 1132, 1275, 1588, 1927, 2161, 2325])
find(5835, 7399, r'\bdaughter\b', [6387, 6698])
find(5835, 7399, r'\bone drop\b', [5947, 5947, 5977, 6100, 6387, 6698, 7082])
find(5835, 7399, r'\bdrops?\b',
     [5947, 5947, 5977, 6100, 6387, 6698, 6929, 7082, 7382])

daisy = plain(lines[1588 - 1]).replace('{ms folio 70a1} ', '')
daisy = daisy[daisy.index('gabh sug'):].split('. Item')[0]
cowslip = plain(lines[1927 - 1])
cowslip = cowslip[cowslip.index('Gab an luibh'):].split('. Gab')[0]
for phrase in (daisy, cowslip):
    assert phrase.count('curtar en bainne de a ') == 1
    assert phrase.split().count('bainne') == 2
assert set(daisy.split()) & set(cowslip.split()) == set(
    'an en a curtar mna incinn bainne de &'.split())

pages = {}
page = None
for number, line in enumerate(lines, start=1):
    if marker := re.search(r'<a name="p(\d+)"', line):
        page = marker[1]
    pages[number] = page

with (here / 'operations.tsv').open(encoding='utf-8') as stream:
    for row in csv.DictReader(stream, delimiter='\t'):
        for language in ('irish', 'english'):
            spans = [int(n) for n in row[language + '_line'].split('-')]
            assert [pages[n] for n in spans] == row[language + '_page'].split('-')
        n = int(row['irish_line'].split('-')[0])
        assert row['dose_word'] == 'none' or row['dose_word'] in plain(lines[n - 1])

notes = (here / 'README.md').read_text(encoding='utf-8')
for target in re.findall(r'\]\(([^)]+)\)', notes):
    path, _, anchor = target.partition('#')
    if path.startswith('https://'):
        assert path == record['original_url']
    else:
        assert (here / path).is_file()
    if anchor.startswith('p'):
        assert f'<a name="{anchor}"' in document
print('Hash, page markers, dose strings and local references verified.')
