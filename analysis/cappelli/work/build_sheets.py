#!/usr/bin/env python3
"""Build neutral comparison sheets of the dictionary's working sign groups from the Yale TIFFs.
Seeded sample: up to 6 locations per code, each from a different scan where possible, upright rows only.
Writes sheets, a location table and (separately) the key for the mirrored control rows."""
import csv, glob, os, random, re, sys, collections
from PIL import Image, ImageDraw, ImageFont, ImageOps
Image.MAX_IMAGE_PIXELS = None
ROOT = '.'
VIS = ROOT + '/analysis/dictionary/10-review/visual'
OUT = ROOT + '/analysis/cappelli/work/voynich'
SEED = 408
CODE = {'1':'G1','Bare':'G2','3':'G3','+4':'G4','Marked':'G5','+Crossed':'G6','7':'G7','36005026':'G8',
        '30001014':'G9','169008002':'G10','+13':'G13','54':'G54','57':'G57','63':'G63','64':'G64',
        '75':'G75','87':'G87','296':'G296','799':'G799'}
ORDER = ['G1','G2','G3','G4','G5','G6','G7','G8','G9','G10','G13','G54','G57','G63','G64','G75','G87','G296','G799']
CONTROL = ['G75','G54','G63','G1','G64']   # shown left-right mirrored under codes X1..X5
rot = collections.defaultdict(lambda: None)
for r in csv.DictReader(open(VIS + '/symbols/words.tsv'), delimiter='\t'):
    rot[(int(r['scan']), r['segment'])] = r['rotation']
paths = {}
for r in csv.DictReader(open(ROOT + '/index.csv')):
    vals = list(r.values())
    for v in vals:
        if v and v.endswith('.tif'):
            m = re.search(r'(\d{3})_', os.path.basename(v))
            if m: paths[int(m.group(1))] = v if v.startswith('/') else ROOT + '/' + v
for f in glob.glob(ROOT + '/images/*.tif'):
    m = re.match(r'(\d{3})_', os.path.basename(f))
    if m: paths.setdefault(int(m.group(1)), f)
locs = collections.defaultdict(list)
for f in sorted(glob.glob(VIS + '/readings/[0-9][0-9][0-9].txt')):
    scan = int(os.path.basename(f)[:3]); seg = None
    for line in open(f, errors='replace'):
        if line.startswith('@'):
            seg = line.split()[1]; continue
        body = line.split('|')[0]
        if rot[(scan, seg)] not in ('0', '0.0'): continue
        for tok in body.split():
            m = re.match(r'^([+A-Za-z0-9]+):(\d+),(\d+),(\d+),(\d+)', tok)
            if m and m.group(1) in CODE:
                locs[CODE[m.group(1)]].append((scan, seg, *map(int, m.groups()[1:])))
rng = random.Random(SEED)
pick = {}
for c in ORDER:
    pool = locs[c][:]; rng.shuffle(pool); seen = set(); out = []
    for p in pool:
        if p[0] in seen or p[0] not in paths: continue
        seen.add(p[0]); out.append(p)
        if len(out) == 6: break
    for p in pool:
        if len(out) == 6: break
        if p not in out and p[0] in paths: out.append(p)
    pick[c] = out
cache = {}
def crop(p, mirror=False, H=210, W=250):
    scan, seg, x0, y0, x1, y1 = p
    if scan not in cache:
        if len(cache) > 6: cache.clear()
        cache[scan] = Image.open(paths[scan]).convert('RGB')
    im = cache[scan]; w, h = x1 - x0, y1 - y0
    s = min(W * 0.55 / max(w, 1), H * 0.62 / max(h, 1), 6.0)
    cw, ch = W / s, H / s; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    box = (int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))
    t = im.crop(box).resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(t); a = (x0 - box[0]) * s; b = (x1 - box[0]) * s
    d.rectangle([a, 2, b, 5], fill=(190, 80, 20))
    if mirror: t = ImageOps.mirror(t)
    return t
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
except Exception: font = ImageFont.load_default()
rows = [(c, c, False) for c in ORDER]
ctrl = [('X%d' % (i + 1), c, True) for i, c in enumerate(CONTROL)]
allrows = rows + ctrl
rng2 = random.Random(SEED + 1); rng2.shuffle(allrows)
tab = open(ROOT + '/analysis/cappelli/work/key/locations.tsv', 'w'); tab.write('label\tsheet\texample\tscan\tsegment\tx0\ty0\tx1\ty1\n')
key = open(ROOT + '/analysis/cappelli/work/key/control-key.tsv', 'w'); key.write('label\tsource_code\ttransform\n')
for lab, src, mir in ctrl: key.write(f'{lab}\t{src}\tleft-right mirror of the same sampled crops\n')
PER = 4; W, H = 250, 210
for si in range(0, len(allrows), PER):
    chunk = allrows[si:si + PER]; sheet = Image.new('RGB', (70 + 6 * (W + 6), len(chunk) * (H + 8) + 6), (246, 244, 238))
    d = ImageDraw.Draw(sheet)
    for ri, (lab, src, mir) in enumerate(chunk):
        y = 6 + ri * (H + 8); d.text((6, y + H // 2 - 12), lab, fill=(20, 50, 40), font=font)
        for ei, p in enumerate(pick[src]):
            sheet.paste(crop(p, mir), (70 + ei * (W + 6), y))
            tab.write(f'{lab}\t{si // PER + 1}\t{ei + 1}\t{p[0]}\t{p[1]}\t{p[2]}\t{p[3]}\t{p[4]}\t{p[5]}\n')
    sheet.save(OUT + '/signs-%d.png' % (si // PER + 1))
print({c: len(locs[c]) for c in ORDER}); print([r[0] for r in allrows])
