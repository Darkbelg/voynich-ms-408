"""Index the released observations. Keep one measurement per proposed extent."""
import csv, gzip, json, math, sys
from collections import Counter, defaultdict
from pathlib import Path
from PIL import Image, ImageChops, ImageFilter

HERE = Path(__file__).resolve().parent
ONE, TWO, THREE = [HERE.parent / name for name in ('01-orientation','02-components','03-boundaries')]
A, B, C = [p/'development' for p in (ONE,TWO,THREE)]
sys.path.insert(0,str(THREE))
from spans import observations, spans

GRID = 16
COLS = 'id scan image_id parent scale x0 y0 x1 y1 u0 v0 u1 v1 ccw flags block offset'.split()


def table(path):
    with path.open() as f:
        yield from csv.DictReader(f)


def rows(path):
    with path.open() as f:
        for line in f:
            yield json.loads(line)


def contrast(im):
    light = im.convert('L')
    return ImageChops.subtract(light.filter(ImageFilter.BoxBlur(12)),
                               light.filter(ImageFilter.BoxBlur(1)), offset=-5)


def sample(im, rect):
    return im.resize((GRID,GRID), Image.Resampling.BILINEAR, box=tuple(rect)).tobytes()


def raw_view(im, box, angle):
    patch = im.crop(box).convert('L')
    return patch.rotate(angle, Image.Resampling.BILINEAR, expand=True,
                        fillcolor=patch.resize((1,1),Image.Resampling.BOX).getpixel((0,0)))


def angle_at(r, u):
    if r['ccw'] is None or r['kind']=='spiral':
        return ''
    if r['kind']!='ring':
        return r['ccw']%360
    t = r['ccw']
    w = int(r['width'])
    pad = int(r['overlap'])
    q = (w-u if t==180 else u)-pad
    return round((t+360*q/(w-2*pad))%360,4)


def measurements(r, traces, im):
    off = r['u_parent']
    trim = r['u_trim']
    for tr in traces:
        assert tr[1:3]==[str(r['scan']),str(r['image_id'])]
        x,y,X,Y,u,v,U,V = map(int,tr[5:13])
        yield tr[0],'cell',[x,y,X,Y],[u-off,v,U-off,V],tr[13],[],tr[14] if tr[14]!='measured' else ''
    guides = {g['id']:g for g in r['lines']}
    for count in (1,2,3):
        for s in spans(r,count,True):
            guide = guides[s['parents'][0]]
            left,right = s['u'][0][0],s['u'][-1][1]
            if guide['closed'] and right<=left:
                right += im.width-2*trim
            mid=(left+right)/2
            if guide['closed']:
                mid %= im.width-2*trim
            path=guide['path']
            for (p,a),(q,b) in zip(path,path[1:]):
                if p<=mid<=q:
                    v=round(a+(b-a)*(mid-p)/(q-p))
                    break
            else:
                raise ValueError((guide['id'],mid,path))
            # Compare a band above and below the same centre. Keep the 03 core box separately.
            box=[trim+left,max(0,v-48),trim+right,min(im.height,v+36)]
            flags=s['flags']
            reason=''
            for flag in ['illustration','alternate-exposure-or-fit','orientation-uncertain','overlap']:
                if flag in flags:
                    reason=flag
                    break
            yield s['id'],str(count),s['box'],box,angle_at(r,mid+trim+off),flags,reason


def build(out):
    allowed={int(r['scan']) for r in table(HERE.parent/'coordination/development.csv')}
    scans={int(s['scan']):s for s in rows(B/'sources.jsonl')}
    assert set(scans)==allowed
    locs={r['id']:r for r in table(A/'regions.csv')}
    ledger={r['parent_id']:r for r in rows(B/'regions.jsonl')}
    assert locs.keys()==ledger.keys()
    traces=defaultdict(list)
    with gzip.open(B/'traces.tsv.gz','rt') as f:
        for tr in csv.reader(f,delimiter='\t'):
            if tr[0]!='id':
                traces[tr[4]].append(tr[:15])
    out.mkdir()
    stats=defaultdict(Counter)
    n=0
    with (out/'catalogue.tsv').open('x') as meta, (out/'grid.u8').open('xb') as data:
        writer=csv.writer(meta,delimiter='\t',lineterminator='\n')
        writer.writerow(COLS)

        def put(key,scale,box,rect,ccw,flags,reason,im):
            nonlocal n
            x,y,X,Y=box
            assert 0<=x<X<=src['width'] and 0<=y<Y<=src['height'], (key,box)
            u,v,U,V=rect
            if U>im.width and u<im.width and r['kind']=='ring' and r['u_parent']==0:
                # The supplied flank may be too short for a merged group at the seam.
                tile=Image.new('L',(U-u,V-v))
                tile.paste(im.crop((u,v,im.width,V)),(0,0))
                tile.paste(im.crop((2*r['u_trim'],v,U-im.width+2*r['u_trim'],V)),(im.width-u,0))
                vec=sample(tile,[0,0,*tile.size])
                flags=[*flags,'wrap']
            else:
                assert 0<=u<U<=im.width and 0<=v<V<=im.height,(key,rect,im.size)
                vec=sample(im,rect)
            if not max(vec):
                reason='flat'
            elif not reason:
                if min(U-u,V-v)<10: reason='narrow'
                elif max(vec)<10: reason='weak'
                elif ccw=='': reason='unoriented'
            stats[scan]['total']+=1
            stats[scan]['scale_'+scale]+=1
            stats[scan][reason or 'available']+=1
            writer.writerow([key,scan,src['yale_id'],parent,scale,*box,*rect,ccw,','.join(flags),reason,n])
            data.write(vec)
            n+=1

        for r in observations(C/'relations.jsonl'):
            scan=r['scan']
            src=scans[scan]
            parent=r['parent_ids'][0]
            loc=locs[parent]
            assert str(r['image_id'])==src['yale_id']==loc['image_id']==ledger[parent]['yale_id']
            assert (THREE/r['source']).resolve()==(HERE.parents[2]/src['source']).resolve()
            if r['kind']!='spiral':
                assert (THREE/r['view']).resolve()==(TWO/ledger[parent]['view']).resolve()
                cells=traces.pop(parent)
            else:
                cells=[]
            r.update(width=loc['width'],overlap=loc['overlap'])
            with Image.open(THREE/r['view']) as original:
                im=contrast(original)
            stats[scan]['views']+=1
            stats[scan]['guides']+=len(r['lines'])
            stats[scan]['outside']+=r['outside']
            for args in measurements(r,cells,im):
                put(*args,im)
        assert not traces
        # Sites are queries only. They were selected by readers or by field coverage.
        for s in rows(B/'sites.jsonl'):
            scan=s['scan']
            src=scans[scan]
            parent=s['parent_id']
            assert s['yale_id']==src['yale_id']
            with Image.open(HERE.parents[2]/src['source']) as original:
                im=contrast(raw_view(original,s['box'],s['ccw'] or 0))
            put(s['id'],'site',s['box'],[0,0,*im.size],s['ccw'] if s['ccw'] is not None else '',
                [],'site-query',im)
    with (out/'coverage.jsonl').open('x') as f:
        for scan in sorted(allowed):
            print(json.dumps(dict(scan=scan,image_id=scans[scan]['yale_id'],**stats[scan])),file=f)
    print(n,sum(stats.values(),Counter()))


if __name__=='__main__':
    build(Path(sys.argv[1]))
