"""Reproduce the crops, supplied-source ledger, projected gap measurements and lookup."""
from pathlib import Path
import csv
import hashlib
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
assert hashlib.sha256((HERE/'first.md').read_bytes()).hexdigest() == (HERE/'first.sha256').read_text().split()[0]

# Windows were chosen from the ink. The two middle windows delimit the
# angled foot with raised return and the following low enclosure.
# Coordinates for range comparisons are inclusive, crops use Pillow edges.
cases = {
    # context, body top, body bottom, upper top, hook left, divider, ring right, row samples
    10: ((1870,478,2590,805),639,663,607,2271,2312,2350,[637,641,645,649]),
    89: ((1240,425,2070,825),626,650,602,1805,1845,1886,[625,629,633,637,641,645]),
    179: ((924,592,1690,990),803,833,765,1304,1332,1364,[802,806,810,814,818]),
}

def table(name, rows):
    with (HERE/name).open('w') as stream:
        writer=csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def extent(gray, x0, x1, y0, y1, threshold):
    return [x for x in range(x0,x1+1)
            if min(gray.getpixel((x,y)) for y in range(y0,y1+1))<threshold]

with (ROOT / 'index.csv').open() as stream:
    index={int(r['order']):r for r in csv.DictReader(stream)}
ledger=[]
gaps=[]
for scan,(box,body0,body1,upper,left,divide,right,samples) in cases.items():
    record=index[scan]
    path=ROOT/record['file']
    assert hashlib.sha256(path.read_bytes()).hexdigest()==record['sha256']
    with Image.open(path) as im:
        assert im.size==(int(record['width']),int(record['height']))
        im.crop(box).save(HERE/f'{scan:03d}.png')
        gray=im.convert('L')
    ledger.append(dict(record,file='../../../'+record['file'],institution='Yale University Library',
                       retrieval_date='Existing file, date absent from index',crop=' '.join(map(str,box))))
    for t in (132,146):
        for kind,lo,hi in [('low',body0,body1),('including_upper',upper,body1)]+[
                           ('strip',y,y+3) for y in samples]:
            a=extent(gray,left,divide-1,lo,hi,t)
            b=extent(gray,divide,right-1,lo,hi,t)
            gaps.append(dict(scan=scan,band=kind,gray_below=t,y_start=lo,y_end=hi,
                             hook_right=max(a),next_left=min(b),gap=min(b)-max(a)-1))
table('sources.tsv',ledger)
table('gaps.tsv',gaps)

def read(name):
    directory=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
    with (directory/name).open() as stream:
        yield from csv.DictReader(stream,delimiter='\t')

chosen={1000401,1000601,1000602,1000603,1000801,1000802,
        8900209,8900210,8900211,8900309,17910501}
runs={r['word']:r for r in read('words.tsv') if int(r['word']) in chosen}
locations=[r for r in read('locations.tsv') if r['word'] in runs]
codes={r['code'] for r in read('key.tsv')}
held={r['ink'] for r in read('held.tsv')}
assert len(runs)==len(chosen) and len(locations)==28
assert all(r['code'] in codes and r['ink'] not in held for r in locations)
table('current.tsv',[dict(r,before_run=runs[r['word']]['before'],after_run=runs[r['word']]['after'])
                     for r in locations])
print(len(ledger),'verified photographs,',len(locations),'book locations,',len(gaps),'gap measurements')
