"""Find the whole box across f103r at 1/5 scale, then check each run locally.
Local checks use mean RGB from non-overlapping 3x3 patches of original pixels.
"""
from pathlib import Path
import csv
import json
import statistics
import subprocess
import tempfile
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SITE = HERE / 'originals/repo/site/public/voynich/data'


def load(number):
    with (ROOT/'index.csv').open() as f:
        row = next(r for r in csv.DictReader(f) if int(r['order'])==number)
    return Image.open(ROOT / row['file'])


def mean3(pixels, x, y):
    return sum(sum(pixels[i,j][:3]) for i in range(x-1,x+2) for j in range(y-1,y+2))/27


def whole(source, ref):
    with tempfile.TemporaryDirectory() as d:
        def v(*args):
            return subprocess.check_output(['vips', *args],cwd=d,text=True)
        v('crop',source.filename,'box.v','4616','3134','325','84')
        for path, name in [('box.v','box'), (ref.filename,'page')]:
            v('colourspace',path,name+'-grey.v','b-w')
            v('resize',name+'-grey.v',name+'-small.v','0.2')
        v('spcor','page-small.v','box-small.v','match.v')
        x,y,c = v('max','match.v','--x','--y').split()
        return dict(width=65,height=17,scale=0.2,centre=[int(x),int(y)],
                    approx_full_centre=[5*int(x),5*int(y)],correlation=float(c))


def fit(source, reference, box):
    x,y,r,b = box
    ref = reference.load()
    scene = source.load()
    xs,ys = range(x+1,r-1,3),range(y+1,b-1,3)
    sample = [mean3(scene,u,v) for v in ys for u in xs]
    # Scan 180 pixels minus scan 183 pixels. No resizing or distortion.
    dxs, dys = range(2690,2781), range(12,56)
    bank = {v:[mean3(ref,u,v) for u in range(xs[0]-max(dxs),xs[-1]-min(dxs)+1)]
            for v in range(ys[0]-max(dys),ys[-1]-min(dys)+1)}
    def score(i,j):
        candidate = [z for v in ys for z in bank[v-j][max(dxs)-i:max(dxs)-i+3*len(xs):3]]
        return statistics.correlation(sample,candidate)
    results = [(score(i,j), i,j) for i in dxs for j in dys]
    best,x0,y0 = max(results)
    far = max(s for s,i,j in results if abs(x0-i)>=15 or abs(y0-j)>=15)
    return dict(scan180=box, scan183=[x-x0,y-y0,r-x0,b-y0], dx=x0,dy=y0,
                correlation=round(best,4), best_at_least_15_pixels_away=round(far,4))


if __name__ == '__main__':
    pages = json.loads((SITE/'pages.json').read_text())
    boxes = json.loads((SITE/'boxes.json').read_text())
    p = pages[179]
    assert p['i']==179 and 'f102r1' in p['folios']
    # The published aligned records retain the assigned locus, not the fragment ID.
    low = [(i,b) for i,b in enumerate(boxes['179']) if 2800<b[2]<5100 and b[3]>2800]
    assert low == [(38,['f101v','26',4616,3134,4941,3218])]
    matches = [(j,b) for j,b in enumerate(boxes['179']) if b[:2]==['f101v','26']]
    readings = [(i, s) for i,s in enumerate(p['ocr']['f101v']) if s[0]=='≈26']
    assert len(matches)==2 and len(readings)==4
    target = readings[-1][1][1].split('.')
    assert len(target)==2
    cross = [(i,j) for i,s in enumerate(pages[3]['ocr']['f1v'])
             for j,w in enumerate(s[1].split('.')) if w==target[-1]]
    assert cross == [(17,4)], cross
    clear = [s for s in pages[182]['ocr']['f103r'] if s[0]=='53']
    assert len(clear)==1 and target[-1] not in clear[0][1].split('.')
    assert target[0] != clear[0][1].split('.')[-2]
    result = dict(released_box_candidates=matches, f101v_ocr_entries=[i for i,_ in readings],
                  f1v_ocr_entry_and_token=cross, index_base=0,
                  caveat='Spatial inference. The public aligned boxes omit raw fragment IDs.')
    with load(180) as src, load(183) as ref:
        result['across_f103r'] = whole(src,ref)
        result['fits'] = [fit(src,ref,box) for box in
                          [(4640,3153,4796,3201),(4810,3141,4942,3198)]]
    (HERE/'edge.json').write_text(json.dumps(result,indent=2)+'\n')
