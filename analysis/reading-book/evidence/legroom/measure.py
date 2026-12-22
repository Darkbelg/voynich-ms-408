"""From analysis/reading-book run python3 -B -m evidence.legroom.measure (Pillow)."""
import csv
import hashlib
from collections import Counter
from PIL import Image, ImageFilter

from ..model import HERE, PARTS, RESERVE, book, rows, write

ROOT = HERE.parents[2]
OUT = HERE / 'legroom'
EXCLUDE = PARTS | {129, 130}


def anchors(a, b):
    # Only horizontal centres and vertical landmarks enter the photograph test.
    return (a[0]+a[2])//2, a[1]+15, (b[0]+b[2])//2, b[3]-15


def threshold(patch, frac):
    h = patch.histogram()
    n = patch.width * patch.height
    q = []
    r = 0
    for i, count in enumerate(h):
        r += count
        while len(q)<2 and r >= (.05,.70)[len(q)]*n:
            q.append(i)
    ink, ground = q
    return ground - frac*(ground-ink), ground-ink


def project(patch, centres, frac, shift):
    # Follow the line joining the two body anchors. Keep the two-pixel margin.
    x, y, u, v = centres
    period = u-x
    t, c = threshold(patch.crop((x-18,y-13,x+18,y+13)), frac)
    z, k = threshold(patch.crop((u-18,v-13,u+18,v+13)), frac)
    pix = patch.load()
    dark = []
    for i in range(-9,period+10):
        f = max(0, min(1,i/period))
        mid = round(y + (v-y)*f) + shift
        limit = t + (z-t)*f
        if sum(pix[x+i,j] <= limit for j in range(mid-8,mid+9)) >= 3:
            dark.append(i)
    # Allow one missing column, ignore solitary dots.
    blocks = []
    for i in dark:
        if not blocks or i-blocks[-1][-1] > 2:
            blocks.append([])
        blocks[-1].append(i)
    blocks = [b for b in blocks if len(b)>=2]
    # Choose the facing edges of the strokes nearest the expected leg and rim.
    # A shared stroke gives no measurable white interval.
    def nearest(pos):
        return min(blocks, key=lambda b: (min(abs(j-pos) for j in b), -len(b)))
    if not blocks:
        return None
    left, right = nearest(8), nearest(period-10)
    if left is right:
        return None
    a, b = left[-1], right[0]
    if abs(a-10)>14 or abs(period-b-12)>14:
        return None
    extra = sum(len(d) for d in blocks if a < d[0] < b)
    return b-a-1, a, b, min(c,k), extra


def measure(image, a, b):
    x,y,u,v = anchors(a,b)
    assert u-x>18
    l, top = x-21, min(y,v)-16
    patch = image.crop((l,top,u+21,max(y,v)+17)).getchannel('G').filter(ImageFilter.BoxBlur(1))
    centres = x-l, y-top, u-l, v-top
    def variant(frac=.40, shift=0):
        return project(patch,centres,frac,shift)
    main = variant()
    others = [variant(.30), variant(.50), variant(shift=-4), variant(shift=4)]
    if not main:
        return dict(optical='', status='unresolved', x75='', x64='', y75=y, y64=v,
                    contrast='', obstruction='', low='', high='')
    width,left,right,contrast,extra = main
    values = [z[0] for z in [main]+others if z]
    flags = []
    if width>150:
        flags.append('distant')
    if contrast<35:
        flags.append('faint')
    if extra:
        flags.append('intervening')
    if len(values)<5 or max(values)-min(values)>6:
        flags.append('unstable')
    return dict(optical=width, status=','.join(flags) or 'stable',
                x75=x+left, x64=x+right, y75=y, y64=v,
                contrast=contrast, obstruction=extra, low=min(values), high=max(values))


def select(rr, page):
    for row in rr:
        if row.kind!='line' or row.bad or row.n in page.get('detachedRows',[]):
            continue
        for a,b,role,_,_ in row.contexts():
            if role=='line' and a.last==75 and b.first==64:
                assert a.codes==(75,) and b.codes==(64,)
                yield row, a, b


def main():
    pages = {p['scan']:p for p in book() if p['scan'] not in EXCLUDE}
    records, sources = [], []
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        index = {int(t['order']):t for t in csv.DictReader(f)}
    for s,rr in rows(pages.values()).items():
        page = pages[s]
        targets = list(select(rr,page))
        if not targets:
            continue
        src = ROOT/page['source']
        assert page['source']==index[s]['file'] and page['yale']==index[s]['yale_original_url']
        with src.open('rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()==index[s]['sha256']
        sources.append(dict(index[s],local=str(src)))
        with Image.open(src) as image:
            for r,a,b in targets:
                site = dict(scan=s,folio=page['label'],row=r.n,segment=a.seg,reserve=int(s in RESERVE),
                            left=a.ink,right=b.ink,left_box=' '.join(map(str,a.box)),
                            right_box=' '.join(map(str,b.box)),box_gap=b.box[0]-a.box[2])
                records.append(dict(**site,**measure(image,a.box,b.box)))
    assert len(records)==len({(r['scan'],r['left']) for r in records})
    write(OUT/'sites.tsv', records)
    write(OUT/'sources.tsv', sources)
    print(len(records),len(sources),Counter(r['status'] for r in records))


if __name__=='__main__':
    main()
