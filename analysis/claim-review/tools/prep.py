"""Make neutral views of all 372 drawings from the ordinary Yale TIFFs. Names no plant."""
import csv, sys
from multiprocessing import Pool
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
from look import ROOT, scan_file, fit
Image.MAX_IMAGE_PIXELS = None
OUT = ROOT / 'analysis/claim-review/packets'

def one(job):
    scan, rows = job
    im = Image.open(scan_file(scan)).convert('RGB'); W, H = im.size
    (OUT / 'pages').mkdir(parents=True, exist_ok=True)
    fit(im, 1600).save(OUT / f'pages/{int(scan):03d}.jpg', quality=86)
    done = []
    for r in rows:
        x0, y0, x1, y1 = (int(float(v)) for v in r['box'].split(','))
        m = 0 if r['id'][0] == 'H' else int(0.06 * max(x1 - x0, y1 - y0))
        b = (max(0, x0 - m), max(0, y0 - m), min(W, x1 + m), min(H, y1 + m))
        c = fit(im.crop(b), 1560)
        for d, v in (('drawings', c), ('grey', c.convert('L'))):
            (OUT / d).mkdir(exist_ok=True); v.save(OUT / d / f"{r['id']}.jpg", quality=88)
        if r['id'][0] == 'F':
            k = int(0.8 * max(x1 - x0, y1 - y0)); q = (max(0, x0 - k), max(0, y0 - k), min(W, x1 + k), min(H, y1 + k))
            v = im.crop(q); d = ImageDraw.Draw(v); w = max(3, (q[2] - q[0]) // 400)
            d.rectangle((x0 - q[0], y0 - q[1], x1 - q[0], y1 - q[1]), outline=(20, 90, 220), width=w)
            (OUT / 'context').mkdir(exist_ok=True); fit(v, 1560).save(OUT / f"context/{r['id']}.jpg", quality=86)
        done.append(r['id'])
    return done

if __name__ == '__main__':
    rows = list(csv.DictReader(open(ROOT / 'analysis/herbal-index/voynich.tsv'), delimiter='\t'))
    by = {}
    for r in rows: by.setdefault(r['scan'], []).append(r)
    with Pool(8) as p: n = sum(len(x) for x in p.imap_unordered(one, by.items()))
    print(n, 'drawings from', len(by), 'scans')
