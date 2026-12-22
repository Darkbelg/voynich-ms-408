"""Cut a readable view out of a local original. Used by every reader in this review.

  python3 look.py ms  SCAN  x0 y0 x1 y1  OUTDIR/NAME.jpg [--grey] [--edge 1500]
  python3 look.py pic PICTURE_ID         OUTDIR/NAME.jpg [--grey] [--edge 1500] [--whole] [--box x0 y0 x1 y1]

ms   cuts original pixels from the ordinary Yale TIFF with that scan number.
pic  shows an entry of analysis/herbal-index/plants.tsv, cropped to its recorded box unless --whole.
OUTDIR must lie inside analysis/claim-review/packets/work. Originals are opened read-only.
"""
import argparse, csv, sys
from pathlib import Path
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parents[3]
WORK = ROOT / 'analysis/claim-review/packets/work'

def scan_file(n):
    for r in csv.DictReader(open(ROOT / 'index.csv')):
        if int(r['order']) == int(n):
            return ROOT / r['file'] if (ROOT / r['file']).exists() else ROOT / 'images' / r['file']
    sys.exit(f'no scan {n}')

def picture(pid):
    for r in csv.DictReader(open(ROOT / 'analysis/herbal-index/plants.tsv'), delimiter='\t'):
        if r['id'] == pid:
            return ROOT / r['image'], r['box']
    sys.exit(f'no picture {pid}')

def fit(im, edge):
    s = edge / max(im.size)
    if s < 1 or s > 1.02:
        s = min(s, 3)
        im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    return im

if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('kind', choices=['ms', 'pic']); a.add_argument('rest', nargs='+')
    a.add_argument('--grey', action='store_true'); a.add_argument('--whole', action='store_true')
    a.add_argument('--edge', type=int, default=1500); a.add_argument('--box', nargs=4, type=int)
    o = a.parse_args()
    if o.kind == 'ms':
        n, *b, out = o.rest
        im = Image.open(scan_file(n)); b = [int(float(v)) for v in b]
        b = [max(0, b[0]), max(0, b[1]), min(im.width, b[2]), min(im.height, b[3])]
        im = im.crop(b)
    else:
        pid, out = o.rest
        p, box = picture(pid); im = Image.open(p)
        if o.box: im = im.crop(o.box)
        elif box and not o.whole: im = im.crop([int(float(v)) for v in box.split(',')])
    out = Path(out) if Path(out).is_absolute() else WORK / out
    out = out.resolve()
    if WORK.resolve() not in out.parents: sys.exit(f'write inside {WORK}')
    out.parent.mkdir(parents=True, exist_ok=True)
    im = im.convert('L' if o.grey else 'RGB'); fit(im, min(o.edge, 2000)).save(out, quality=88)
    print(out)
