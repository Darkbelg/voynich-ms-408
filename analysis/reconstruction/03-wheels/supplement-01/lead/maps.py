"""Locators only. Native observations remain in the tables."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from prepare import *
from geometry import rectangles
from collections import defaultdict
from PIL import Image
readers={int(c['scan']):[c['reader_a'],c['reader_b']] for c in coverage}
boxes=defaultdict(list)
take=set(map(int,sys.argv[1:])) or eligible
assert take<=eligible
for p in [work.parent/'spans.tsv',*sorted(work.glob('??/?.tsv'))]:
    for r in read(p,'\t'):
        s=int(r['scan'])
        if s not in take or repeated(r):continue
        pos=readers[s].index(r['reader'])
        flag=(1 if p.parent==work.parent else 4)<<pos
        boxes[s].append((tuple(int(r[k]) for k in ('x0','y0','x1','y1')),flag))
for s in sorted(take):
    with Image.open(work.parent/reg[s]['local']) as src:
        for p in navigation:
            if int(p['scan'])!=s:continue
            bounds=tuple(int(p[k]) for k in ('left','top','right','bottom'))
            native=src.crop(bounds).convert('RGB')
            colors=native.copy()
            for a,b,c,d,flags in rectangles(bounds,boxes[s]):
                if not flags:continue
                hue=['#73779f','#05bee0','#ff7813','#25b76e'][flags>>2]
                colors.paste(hue,(a-bounds[0],b,c-bounds[0],d))
            preview=Image.blend(native,colors,.51)
            preview.thumbnail((1250,1550))
            preview.save(work/f"lead/{s}-{p['panel']}.jpg",quality=92)
