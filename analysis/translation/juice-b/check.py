"""Reproduce the local evidence on f.13r, f.53v, f.103v."""
import csv
import hashlib
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
assert hashlib.sha256((HERE/'first.md').read_bytes()).hexdigest()==(HERE/'first.sha256').read_text().split()[0]
with (ROOT/'index.csv').open() as stream:
    index={int(r['order']):r for r in csv.DictReader(stream)}

def table(name, rows):
    with (HERE/name).open('w') as stream:
        writer=csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def extent(gray, rectangle):
    x0,y0,x1,y1=rectangle
    return {x:min(gray.getpixel((x,y)) for y in range(y0,y1+1)) for x in range(x0,x1+1)}

# All coordinates inclusive except right and bottom of the unretouched extracts.
windows={
    # crop, low gap between runs, middle of possible bridge on second run
    25: ((359,990,1200,1260),(690,1132,782,1159),(775,1129,812,1136)),
    106: ((830,832,1810,1170),(1290,1002,1384,1041),(1376,1004,1411,1011)),
    184: ((578,440,1240,716),(880,582,970,612),(952,593,981,599))
}
sources=[]
measurements=[]
for scan,(box,gap,bridge) in windows.items():
    record=index[scan]
    path=ROOT/record['file']
    assert hashlib.sha256(path.read_bytes()).hexdigest()==record['sha256']
    with Image.open(path) as im:
        assert im.size==(int(record['width']),int(record['height']))
        im.crop(box).save(HERE/f'{scan:03d}.png')
        gray=im.convert('L')
    sources.append(dict(record,file='../../../'+record['file'],institution='Yale University Library',
                        retrieval_date='Existing file, date absent from index',crop=' '.join(map(str,box))))
    for role,rect,thresholds in [('gap',gap,[108,125]),('bridge',bridge,[145,160])]:
        profile=extent(gray,rect)
        for t in thresholds:
            # Longest consecutive interval with no sufficiently dark pixel.
            spans=[]
            for x,v in profile.items():
                if v<t:
                    continue
                if not spans or spans[-1][-1]+1<x:
                    spans.append([x])
                else:
                    spans[-1].append(x)
            longest=max(spans,key=len,default=[])
            measurements.append(dict(scan=scan,role=role,region=' '.join(map(str,rect)),
                                     gray_below=t,first=longest[0] if longest else '',
                                     last=longest[-1] if longest else '',columns=len(longest)))
table('sources.tsv',sources)
table('measures.tsv',measurements)

def read(name):
    directory=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
    with (directory/name).open() as stream:
        yield from csv.DictReader(stream,delimiter='\t')

chosen={r+n for r in [2501100,10600600,18400700] for n in range(1,5)}
runs={r['word']:r for r in read('words.tsv') if int(r['word']) in chosen}
locations=[r for r in read('locations.tsv') if r['word'] in runs]
codes={r['code'] for r in read('key.tsv')}
held={r['ink'] for r in read('held.tsv')}
assert len(runs)==12 and len(locations)==46
assert all(r['code'] in codes and r['ink'] not in held for r in locations)
table('current.tsv',[dict(r,before_run=runs[r['word']]['before'],after_run=runs[r['word']]['after'])
                     for r in locations])
print(len(sources),'verified photographs,',len(locations),'book locations,',len(measurements),'measurements')
