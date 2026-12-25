"""Reproduce the two page counts and the f77v comparisons from the local sources."""
import argparse
import csv
from collections import defaultdict
from hashlib import sha256
from io import BytesIO, StringIO
from itertools import groupby
import json
from pathlib import Path
import re
import subprocess

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CURRENT = ROOT / 'analysis/dictionary/10-review/visual/symbols/current'
WRITE = argparse.ArgumentParser()
WRITE.add_argument('--write', action='store_true', help='save derived files instead of checking')
write = WRITE.parse_args().write


def read_tsv(path):
    with path.open(encoding='utf-8') as f:
        yield from csv.DictReader(f, delimiter='\t')


def save(name, data):
    target = HERE / name
    if write:
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(data)
    elif target.read_bytes() != data:
        raise ValueError(f'Check {name}')


def table(name, header, rows):
    buf = StringIO()
    t = csv.writer(buf, delimiter='\t', lineterminator='\n')
    t.writerow(header.split())
    t.writerows(rows)
    save(name, buf.getvalue().encode())


def bounds(marks):
    x, y, X, Y = zip(*(m['box'] for m in marks))
    return ' '.join(map(str, (min(x), min(y), max(X), max(Y))))


def series(word):
    # Compare broad groups only. Keep the number of free slants in whole G13.
    # An open or tentative mark prevents equality across two groups.
    return tuple((m['code'], m['slants']) if m['status']=='form' and not m['tentative']
                 else ('unresolved', m['id']) for m in word)


def editions(name):
    lines = {}
    file = HERE.parent / 'milezxbt/originals/data' / name
    for n, line in enumerate(file.read_text().splitlines(), 1):
        m = re.fullmatch(r'<f77v\.(\d+),[+@]P0>\s+(.*)', line)
        if m:
            # Remove metadata only, never choose between readings.
            text = re.sub(r'<[^>]*>', '', m[2])
            assert all(not re.search('[pf]', x) for x in re.findall(r'\[.*?\]', text))
            lines[int(m[1])-5] = n, text.count('p'), text.count('f')
    assert set(lines) == set(range(1,38))
    return lines


ledger = list(read_tsv(HERE / 'sources.tsv'))
for source in ledger:
    data = (HERE / source['local_path']).read_bytes()
    assert len(data) == int(source['bytes']) and sha256(data).hexdigest() == source['sha256'], source
images = {int(Path(r['local_path']).name[:3]): HERE / r['local_path'] for r in ledger
          if r['local_path'].endswith('.tif')}
for file in (HERE / 'originals').glob('*.jpg'):
    with Image.open(file) as im:
        im.verify()

result = subprocess.check_output(['node', 'analysis/parallel/inventory.cjs', '--mode', 'forms',
                                 '3', '140', '141'], cwd=ROOT, text=True)
all_rows = defaultdict(list)
for item in result.splitlines():
    m = json.loads(item)
    if m['line'] is not None:
        all_rows[m['scan'], m['line']].append(m)

words = {int(r['word']):r for r in read_tsv(CURRENT / 'words.tsv') if r['scan'] in ('3','140','141')}
held = {int(r['ink']) for r in read_tsv(CURRENT / 'held.tsv') if r['scan']=='140'}
zl, it = editions('ZL3b-n.txt'), editions('IT2a-n.txt')
rows, repeats = [], []
for (scan, line), marks in all_rows.items():
    if scan == 3:
        continue
    groups = [list(g) for _,g in groupby(marks, lambda x:x['word'])]
    for g in groups:
        assert [x['id'] for x in g] == list(map(int,words[g[0]['word']]['ink'].split()))
    post, ed = '', ['']*6
    if scan == 140:
        post = 1 + sum(line > stop for stop in (10,23,29))
        ed = [*zl[line], *it[line]]
        for _, grp in groupby(groups, series):
            stretch = list(grp)
            if len(stretch) < 2:
                continue
            flat = sum(stretch, [])
            gaps = [b[0]['box'][0] - a[-1]['box'][2] for a,b in zip(stretch,stretch[1:])]
            variants = [f"{m['id']}={m['variant']}" for m in flat if m['variant']]
            spaces = [words[g[0]['word']]['before'] for g in stretch]
            spaces.append(words[stretch[-1][0]['word']]['after'])
            repeats.append([line,post,len(stretch),len(stretch[0]),flat[0]['id'],flat[-1]['id'],
                            bounds(flat),' '.join(map(str,gaps)),' '.join(spaces),' '.join(variants)])
    def ids(test):
        return ' '.join(str(m['id']) for m in marks if test(m))
    rows.append([scan,line,post,marks[0]['id'],marks[-1]['id'],bounds(marks),len(groups),
                 ids(lambda m:m['code'] in ('G7','G6')),ids(lambda m:m['status']=='open'),*ed])
lower = [m for n in range(30,38) for m in all_rows[140,n]]
assert [sum(m['code']==code for m in lower) for code in ('G3','G4','G6','G7')] == [30,1,0,0]
assert [r[1] for r in rows if r[0]==140] == list(range(1,38))
assert [r[1] for r in rows if r[0]==141] == list(range(1,42))
assert {int(i) for r in rows if r[0]==140 for i in r[8].split()} == held
table('rows.tsv','scan row post_section first_ink last_ink box indexed_runs G7_or_G6 open ZL_line ZL_p ZL_f IT_line IT_p IT_f',rows)
table('repeats.tsv','row post_section copies positions_per_copy first_ink last_ink box internal_gaps_px boundaries book_variants',repeats)
for block in range(1,5):
    chunk = [r for r in rows if r[2]==block]
    print('Section',block, 'rows',len(chunk),'G7/G6',sum(len(r[7].split()) for r in chunk),
          'ZL p/f and IT p/f',*[sum(r[n] for r in chunk) for n in (10,11,13,14)])

# Windows on the original scans, no contrast adjustment or marks added.
windows = {
    'first':(140,(1955,738,2585,952)), 'nineteen':(140,(1880,1810,2510,2024)),
    'end':(140,(1070,2500,1700,2714)), 'again':(140,(1350,2772,1980,2986)),
    'opening':(3,(590,1360,1810,1610)), 'lower':(140,(730,2090,2700,3170)),
}
for name,(scan,box) in windows.items():
    with Image.open(images[scan]) as im:
        out = BytesIO()
        im.crop(box).save(out,format='PNG')
        save('details/'+name+'.png',out.getvalue())
for scan,src in images.items():
    with Image.open(src) as im:
        im.thumbnail((1200,1600), Image.Resampling.LANCZOS)
        out = BytesIO()
        im.save(out,format='JPEG',quality=93)
        save(f'details/{scan}.jpg',out.getvalue())
print('Checked', len(ledger), 'sources and',len(rows),'main rows.')
