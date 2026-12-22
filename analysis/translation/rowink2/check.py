"""Reproduce the two unretouched extracts, gap checks and book comparison."""
import csv
import hashlib
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
current = ROOT/'analysis/dictionary/10-review/visual/symbols/current'
with (ROOT / 'index.csv').open() as stream:
    entry = next(r for r in csv.DictReader(stream) if r['order']=='176')
assert entry['image_id']=='1006247'
path = ROOT / entry['file']
assert hashlib.sha256(path.read_bytes()).hexdigest()==entry['sha256']
assert hashlib.sha256((HERE/'first.md').read_bytes()).hexdigest()==(HERE/'first.sha256').read_text().split()[0]
with Image.open(path) as im:
    assert im.size==(2802,3697)
    im.crop((720,1530,2750,1820)).save(HERE/'upper.png')
    im.crop((1490,2140,2680,2500)).save(HERE/'lower.png')
    gray = im.convert('L')
# Inclusive bands. Ignore isolated one-column marks, merge runs separated
# by only one column. The output is a projection, not a division into signs.
with (HERE/'gaps.tsv').open('w') as stream:
    writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
    writer.writerow(['band','gray_below','x_start','x_end','clear_columns_before'])
    for x0,x1,y0,y1 in ((2485,2660,1680,1710),(2120,2590,2380,2415),
                        (950,1090,1724,1754),(1790,2395,2302,2332)):
        for t in (117,140):
            spans=[]
            for x in range(x0,x1+1):
                if min(gray.getpixel((x,y)) for y in range(y0,y1+1))>=t:
                    continue
                if not spans or spans[-1][-1]+2<x:
                    spans.append([x])
                else:
                    spans[-1].append(x)
            previous=None
            for span in spans:
                if len(span)<2:
                    continue
                writer.writerow([f'{x0},{y0}-{x1},{y1}',t,span[0],span[-1],
                                 '' if previous is None else span[0]-previous-1])
                previous=span[-1]

def read(name):
    with (current/name).open() as f:
        yield from csv.DictReader(f, delimiter='\t')

runs={r['word']:r for r in read('words.tsv') if r['scan']=='176' and (
      23<=int(r['segment'])<=28 or 17603006<=int(r['word'])<=17603010
      or 17603109<=int(r['word'])<=17603112)}
locations=[r for r in read('locations.tsv') if r['word'] in runs]
codes={r['code'] for r in read('key.tsv')}
held={r['ink'] for r in read('held.tsv')}
assert len(runs)==16 and len(locations)==71
assert all(r['code'] in codes and r['ink'] not in held for r in locations)
with (HERE/'current.tsv').open('w') as stream:
    writer=csv.DictWriter(stream,fieldnames=[*locations[0],'before_run','after_run'],
                          delimiter='\t',lineterminator='\n')
    writer.writeheader()
    for r in locations:
        run=runs[r['word']]
        writer.writerow(dict(r,before_run=run['before'],after_run=run['after']))
print(entry['file'],entry['sha256'],len(locations),'locations checked')
