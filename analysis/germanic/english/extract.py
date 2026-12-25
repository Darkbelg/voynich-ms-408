"""Rebuild English comparison texts offline from pinned editions."""
import csv
import hashlib
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
ORIG = ROOT / 'originals'
DATA = ROOT / 'data'


def tokens(text):
    # Preserve the edition's word-internal hyphens, missing letters and apostrophes.
    for field in text.split():
        word = field.removesuffix('--').strip('.,:;!?“”"()[]')
        if any(c.isalnum() for c in word) or word == '&':
            yield word


def recipes(source, start, end):
    section = '\n'.join(source[start-1:end])
    for match in re.finditer(r'[^\n]+(?:\n[^\n]+)*', section):
        line = start + section.count('\n', 0, match.start())
        p = match.group()
        if p.startswith('[') or p.isupper():
            continue  # footnote blocks and headings
        if line in {1578, 1873, 3719, 3721, 3867, 4304, 4316, 4553, 4807}:
            continue  # mixed-case titles, editorial note, French recipe and Latin
        if line == 3780:
            p = p.split('\n', 1)[1]
        if line == 3796:
            p = p.split('XV. ', 1)[1]
        if line == 3808:
            p = p.split('XVI. ', 1)[1]
        yield line, re.sub(r'\[\d+\]', '', p)


def verse(source):
    for line in range(429, 3783):
        v = source[line-1]
        if line != 2693 and v.strip() and not re.match(r'^[IVXL]+\.', v):
            yield line, re.sub(r'^\d+\s+', '', v)


def build():
    with (ROOT / 'sources.tsv').open() as f:
        for record in csv.DictReader(f, delimiter='\t'):
            path = ROOT / record['file']
            if hashlib.sha256(path.read_bytes()).hexdigest() != record['sha256']:
                raise ValueError(f'Source changed: {path}')
    DATA.mkdir(exist_ok=True)
    with (ROOT / 'lines.tsv').open('w') as f, (ROOT / 'works.tsv').open('w') as t:
        print('id\tline\tsource_start', file=f)
        print('id\tlanguage\twork\tgenre\tlayer\tsource', file=t)
        for key, lang, name, genre, layer, file, fn, bounds in [
                ('enm_cury', 'Middle English', 'The Forme of Cury (c. 1390)', 'culinary',
                 'Pegge 1780 recipe bodies', 'pg8102.txt', recipes, (1313, 3810)),
                ('enm_cookery', 'Middle English', 'Ancient Cookery (1381 in edition)', 'culinary',
                 'Pegge 1780 recipe bodies', 'pg8102.txt', recipes, (3851, 4887)),
                ('ang_beowulf', 'Old English', 'Beowulf', 'verse',
                 'Harrison and Sharp fourth edition', 'pg9700.txt', verse, ())]:
            source = (ORIG / file).read_text().splitlines()
            out = []
            for n, p in fn(source, *bounds):
                row = ' '.join(tokens(p))
                if row:
                    out.append(row)
                    print(key, len(out), n, sep='\t', file=f)
            text = '\n'.join(out) + '\n'
            (DATA / (key + '.txt')).write_text(text)
            print(key, lang, name, genre, layer, 'data/' + key + '.txt', sep='\t', file=t)
            print(key, len(out), len(text.split()))


if __name__ == '__main__':
    build()
