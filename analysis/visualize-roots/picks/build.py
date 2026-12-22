"""Resolve anonymous choices against the recorded sheet key and preserve original pixel locations."""
from pathlib import Path
import csv, json, os

os.chdir(Path(__file__).resolve().parent)

def read_tsv(name):
    with open(name) as f:
        return list(csv.DictReader(f, delimiter='\t'))

def make():
    atlas = json.loads(Path('../atlas.js').read_text()[12:].strip(' ;\n'))
    entries = atlas['entries']
    key = {r['small']:r for r in read_tsv('key.tsv')}
    assert set(key)==set(atlas['ink'])
    out = {}
    saved = []
    corrections = {(r['small'],r['large']):r for r in read_tsv('adjustments.tsv')}
    for file in sorted(Path('choices').glob('*.tsv')):
        batch = file.stem
        rows = read_tsv(file)
        for row in rows:
            assert len(row)==7 and all(row.values()),row
            i = row['small']
            assert key[i]['batch']==batch and row['letter'] in list('ABCDEFG'),row
            h = key[i][row['letter']]
            group = out.setdefault(i,[])
            assert int(row['rank'])==len(group)+1 and all(e['id']!=h for e in group),row
            change = corrections.pop((i,h),None)
            coords = (change or row)['box']
            box = list(map(int,coords.split(',')))
            l,t,r,b = box
            assert 0<=l<r<=100 and 0<=t<b<=100 and min(r-l,b-t)>=7,row
            assert row['strength'] in ('strong','partial','weak'),row
            group.append(dict(id=h,box=box,strength=row['strength'],part=row['part'],text=row['observation']))
            big = entries[h]
            x,y,x1,y1 = big['box']
            rect = [round(x+(x1-x)*l/100),round(y+(y1-y)*t/100),round(x+(x1-x)*r/100),round(y+(y1-y)*b/100)]
            saved.append(dict(small=i,folio=entries[i]['folio'],rank=row['rank'],large=h,plant=big['folio'],
                              strength=row['strength'],part=row['part'],observation=row['observation'],scan=big['n'],
                              region_px=','.join(map(str,rect)),tile_percent=coords,
                              link=f'index.html#{i}/{h}',sheet=f'picks/sheets/{i}.jpg',letter=row['letter']))
    assert not corrections,corrections
    assert set(out)==set(key) and all(len(v)==3 for v in out.values()),set(key)-set(out)
    with open('../top-three.tsv','w') as f:
        w=csv.DictWriter(f, fieldnames=saved[0].keys(), delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(saved)
    Path('../top-three.js').write_text('const picks='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'{len(out)} drawings, {len(saved)} ranked pairs, {len(set(r["large"] for r in saved))} large views selected')

if __name__=='__main__':
    make()
