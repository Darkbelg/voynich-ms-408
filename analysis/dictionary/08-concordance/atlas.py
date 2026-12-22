"""Reconcile the original Yale index, layout strips and unsegmented ink guides."""
from pathlib import Path
import csv
import json
from PIL import Image

HERE = Path(__file__).resolve().parent
ORI = HERE.parent/'01-orientation'
BOUND = HERE.parent/'03-boundaries'
LINES = HERE.parents[1]/'line-context'
ROOT = HERE.parents[2]
LEX = HERE.parent/'07-lexicon'

def rows(path):
    with path.open(newline='') as f:
        yield from csv.DictReader(f, delimiter='\t' if path.suffix=='.tsv' else ',')

def dump(file, obj, prefix=''):
    file.write_text(prefix+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+(';\n' if prefix else '\n'))

def box(r):
    return [int(r[k]) for k in ('x0','y0','x1','y1')]

def check(b,p):
    x,y,r,t=b
    assert 0<=x<r<=p['w'] and 0<=y<t<=p['h'], (p['n'],b)

def build():
    (HERE/'maps').mkdir(exist_ok=True)
    (HERE/'guides').mkdir(exist_ok=True)
    pages={}
    for r in rows(ROOT/'index.csv'):
        n=int(r['order'])
        frame='../06-viewer/frames/'+r['image_id']+'.png'
        assert (HERE/frame).is_file()
        p=pages[n]=dict(n=n,label=r['yale_label'],yale=r['image_id'],w=int(r['width']),h=int(r['height']),
             file='../../../'+r['file'],url=r['yale_original_url'],sha=r['sha256'],frame=frame,
             map=f'maps/{n}.jpg',regions=[],guides=0,runs=0,repeat=[])
        if not (HERE/p['map']).exists():
            with Image.open(ROOT/r['file']) as im:
                im.thumbnail((910,1160))
                im.convert('RGB').save(HERE/p['map'],quality=91)
    assert list(pages)==list(range(1,214))
    for r in rows(LINES/'coverage.tsv'):
        p=pages[int(r['scan'])]
        p.update({k:r[k] for k in ('scope','limits','neutral','directed','report')})
        for k in ('neutral','directed','report'):
            assert all((LINES/f).exists() for f in r[k].split(';')),r[k]
    for r in rows(ORI/'all/scans.csv'):
        pages[int(r['scan'])]['method']=r['method']
    zones={r['id']:r for r in rows(ORI/'all/regions.csv')}
    arcs={r['parent_id']:r['view'] for r in rows(ORI/'all/arcs.csv')}
    for r in rows(ORI/'all/repeats.csv'):
        for a,b in [('id','related'),('related','id')]:
            pages[int(zones[r[a]]['scan'])]['repeat'].append([r[a],r[b],r['evidence']])
    for r in rows(ORI/'all/physical-repeats.csv'):
        pages[int(r['scan'])]['repeat'].append([r['repeat'],None,r['check']+' · '+str(box(r))])
    data={n:{} for n in pages}
    with (BOUND/'all/relations.jsonl').open() as f:
        for record in map(json.loads,f):
            key=record['id'][2:]
            p=pages[record['scan']]
            z=zones[record['parent_ids'][0]]
            assert p['yale']==str(record['image_id'])==z['image_id']
            view='../01-orientation/'+record['view'].split('01-orientation/')[1]
            with Image.open(HERE/view) as im: w,h=im.size
            alt='../01-orientation/'+z['view']
            item=dict(id=key,b=record['box'],kind=record['kind'],turn=record['ccw'],state=record['state'],
                basis=record['basis'],other=record['alternative'],view=view,w=w,h=h,
                duplicate=record['duplicate'],lines=len(record['lines']),runs=0)
            if alt!=view and record['kind']=='ring':item['full']=alt
            if key in arcs:item['arc']='../01-orientation/'+arcs[key]
            if record['kind']=='spiral':item['turn']=None
            check(item['b'],p)
            p['regions'].append(item)
            paths=data[p['n']][key]=[]
            offset=record['u_trim']
            for row in record['lines']:
                # u is trimmed in the original interchange. Shift paths and runs together.
                path=[[x+offset,y] for x,y in row['path']]
                runs=[]
                for b in row['body']:
                    check(b['box'],p)
                    a,c=b['u']
                    assert 0<=a<c and c+offset<=w
                    runs.append([a+offset,c+offset,*b['box'],b['flags'],b['overlaps']])
                paths.append([row['id'],path,runs])
                item['runs']+=len(runs)
            p['guides']+=item['lines']
            p['runs']+=item['runs']
    assert set(zones)|{'s158-022-spiral'}==set(k for group in data.values() for k in group)
    for n,p in pages.items():
        p['regions'].sort(key=lambda z:z['id'])
        dump(HERE/f'guides/{n}.js',data[n],f'guideData[{n}]=')
    dump(HERE/'atlas.js',list(pages.values()),'const pages=')
    print(len(pages),len(zones),sum(p['guides'] for p in pages.values()),sum(p['runs'] for p in pages.values()))

if __name__=='__main__':build()
