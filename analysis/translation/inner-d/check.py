"""Align saved f67r observations with the current inventory, without editing it."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
root = here.parents[2]
current = root/'analysis/dictionary/10-review/visual/symbols/current'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--photos', action='store_true', help='regenerate the ordinary colour details using libvips')
args = parser.parse_args()


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def read(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter=',' if path.suffix=='.csv' else '\t')


def save(name, rows):
    with (here/name).open('w', newline='') as f:
        out = csv.DictWriter(f, fieldnames=rows[0].keys(), delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


for line in (here/'first.sha256').read_text().splitlines():
    value, name = line.split()
    assert digest(here/name)==value
source = next(r for r in read(root/'analysis/dictionary/10-review/corpus/sources.csv') if r['order']=='121')
index = next(r for r in read(root/'index.csv') if r['order']=='121')
assert all(source[k]==v for k,v in index.items())
source['file']='../../../'+source['file']
assert digest(here/source['file'])==source['sha256']
save('source.tsv',[source])
crops = [('a',3960,1140,110,110,52),('a-end',4005,1208,106,111,52),('b',4095,1380,78,95,79),
         ('c',4010,1620,120,120,110),('d',3780,1850,120,100,141)]
if args.photos:
    def vips(*params):
        subprocess.run(['vips', *map(str,params)], cwd=here, check=True)
    vips('crop',source['file'],'context.png',3550,875,830,1325)
    with TemporaryDirectory(dir=here) as work:
        for name,x,y,w,h,angle in crops:
            raw = 'd.png' if name=='d' else Path(work)/'crop.png'
            vips('crop','context.png',raw,x-3550,y-875,w,h)
            vips('similarity',raw,name+'-view.png','--scale',5,'--angle',360-angle,
                 '--interpolate','nearest','--background',235)
details = [dict(file=f'{name}-view.png', x=x, y=y, width=w, height=h, counterclockwise=angle,
                scale=5, sha256=digest(here/(name+'-view.png'))) for name,x,y,w,h,angle in crops]
save('details.tsv',details)

first = {s['position']:s for s in read(here/'first.tsv')}
# None is a proposed additional body in the overlap of two extant positions.
links = {'A':[121093001,121093002,121093003,121093004,*([121093005]*4)],
         'B':list(range(121097001,121097007)), 'C':list(range(121101001,121101007)),
         'D':[121105001,121105002,121105003,121105004,121105005,None,121105006]}
ids = {i for seq in links.values() for i in seq if i}
loc = {int(r['ink']):r for r in read(current/'locations.tsv') if int(r['ink']) in ids}
assert set(loc)==ids and len(ids)==23
assert not any(int(r['ink']) in ids for r in read(current/'held.tsv'))
assert not any(int(r['ink']) in ids for r in read(root/'analysis/parallel/outside.csv'))
keys = {r['code']:r for r in read(current/'key.tsv')}
run_ids = {r['word'] for r in loc.values()}
runs = {r['word']:r for r in read(current/'words.tsv') if r['word'] in run_ids}
assert len(runs)==7
save('runs.tsv',[{k:r[k] for k in ('word','ink','before','after','rotation','box','status')} for r in runs.values()])


def inventory(mode):
    raw = subprocess.check_output(['node','analysis/parallel/inventory.cjs','--mode',mode,'121'],
                                 cwd=root, text=True)
    return [m for m in map(json.loads,raw.splitlines()) if m['id'] in ids]


whole,parts,joined = (inventory(m) for m in ['forms','parts','joined'])
assert [len(x) for x in [whole,parts,joined]]==[23,26,25]
for m in whole:
    r=loc[m['id']]
    assert r['code']==m['code'] and r['word']==str(m['word'])
    assert m['id'] in map(int,runs[r['word']]['ink'].split())
assert [m['code'] for m in parts if m['id']==121093005]==['G57','G8','G8','G9']
aligned=[]
for line,seq in links.items():
    for index,i in enumerate(seq,1):
        p = line+str(index)
        s = first[p]
        base = dict(position=p, x=s['x'], y=s['y'], photo=s['choice'], ink=i)
        if i is None:
            base['review']='extra body at x3821–3843 y1877–1926 overlapping 121105005 and 121105006'
            aligned.append(base)
            continue
        r = loc[i]
        m = next(z for z in parts if z['id']==i and z['part']==(index-4 if i==121093005 else None))
        review = ('same' if s['choice']==m['code'] else
                  'tip' if s['choice'].rstrip('abu')==m['code'] else 'different')
        assert (review=='different')==(p in ('A3','B4','C5'))
        aligned.append(dict(**base,review=review,whole=r['code'],whole_box=r['box'],
                            whole_key_count=keys[r['code']]['occurrences'],variant=r['variant'],
                            slants=r['slants'],return_variant=r['return_variant'],contact=r['contact'],
                            aliases=r['aliases'],tentative=r['tentative'],status=r['status'],
                            part=m['part'],expanded=m['code'],expanded_box=' '.join(map(str,m['box'])),
                            role=m.get('role'),run=r['word'],note=r['note'],
                            viewer=f"../../reading-book/index.html#121/{i}/0"))
assert len(aligned)==len(first)==27
save('mapping.tsv',aligned)
print('Verified the source, saved first reading, seven runs, 23 whole and 26 expanded positions.')
