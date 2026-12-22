"""Make reader packets from a question sheet. Every row gets a neutral number; claims, expected answers and sources stay behind.
python3 ask.py SET   reads design/questions/SET-final.tsv, writes packets/questions/SET/<n>.jpg (marked) and <n>-plain.jpg, packets/questions/SET.tsv (reader's sheet) and design/questions/SET-key.tsv"""
import csv, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None
A = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / 'tools')); from look import scan_file, fit
SEED = 20261223
def marks(s):
    for m in filter(None, (x.strip() for x in s.split(';'))):
        k, v = m.split(':', 1); yield k.strip(), [float(x) for x in v.split(',')]
def draw(im, view, ms):
    x0, y0, x1, y1 = view; c = im.crop(view); s = min(1560 / max(c.size), 2.5); c = c.resize((round(c.width * s), round(c.height * s)), Image.LANCZOS); p = c.copy(); d = ImageDraw.Draw(c); f = ImageFont.load_default(30)
    for k, v in ms:
        if len(v) == 4:
            b = [(v[0] - x0) * s, (v[1] - y0) * s, (v[2] - x0) * s, (v[3] - y0) * s]; L = max(14, min(b[2] - b[0], b[3] - b[1]) * .18)
            for cx, cy, sx, sy in ((b[0], b[1], 1, 1), (b[2], b[1], -1, 1), (b[0], b[3], 1, -1), (b[2], b[3], -1, -1)): d.line((cx, cy, cx + sx * L, cy), fill=(20, 90, 230), width=4); d.line((cx, cy, cx, cy + sy * L), fill=(20, 90, 230), width=4)
            t = (b[0] + 4, b[1] - 34 if b[1] > 36 else b[1] + 4)
        else:
            x, y = (v[0] - x0) * s, (v[1] - y0) * s; d.ellipse((x - 9, y - 9, x + 9, y + 9), outline=(20, 90, 230), width=4); t = (x + 12, y - 34)
        w = d.textbbox(t, k, font=f); d.rectangle((w[0] - 3, w[1] - 3, w[2] + 3, w[3] + 3), fill='white'); d.text(t, k, fill=(20, 90, 230), font=f)
    return c, p
def make(name):
    R = [r for r in csv.DictReader(open(A / f'design/questions/{name}-final.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE)]; Q = [r for r in R if not r['qid'].lower().startswith('none') and not r['question'].startswith('Sheet VQ')]; random.Random(SEED + len(name)).shuffle(Q); O = A / f'packets/questions/{name}'; O.mkdir(parents=True, exist_ok=True); P = name[0].upper() + name[-1]; cache = {}; key, sheet, err = [], [], []
    for r in sorted(Q, key=lambda r: r['scan']): r.setdefault('n', None)
    for i, r in enumerate(Q): r['n'] = f'{P}{i+1:03}'
    for r in sorted(Q, key=lambda r: int(r['scan'])):
        try:
            sc = int(r['scan'])
            if sc not in cache: cache.clear(); cache[sc] = Image.open(scan_file(sc)).convert('RGB')
            im = cache[sc]; v = [int(float(x)) for x in r['view'].split(',')]; v = [max(0, v[0]), max(0, v[1]), min(im.width, v[2]), min(im.height, v[3])]; m, p = draw(im, v, list(marks(r['marks']))); m.save(O / f"{r['n']}.jpg", quality=88); p.save(O / f"{r['n']}-plain.jpg", quality=88)
        except Exception as e: err.append((r['qid'], repr(e)[:120])); continue
        key.append((r['n'], r['qid'], r['claim'])); sheet.append((r['n'], str(sc), ','.join(map(str, v)), r['question'], r['options']))
    order = {r['n']: i for i, r in enumerate(Q)}; sheet.sort(key=lambda s: s[0])
    open(A / f'packets/questions/{name}.tsv', 'w').write('n\tscan\tview\tquestion\toptions\n' + ''.join('\t'.join(s) + '\n' for s in sheet)); open(A / f'design/questions/{name}-key.tsv', 'w').write('n\tqid\tclaim\n' + ''.join('\t'.join(k) + '\n' for k in sorted(key)))
    print(name, len(sheet), 'questions', len(R) - len(Q), 'without question', 'errors', err[:10])
if __name__ == '__main__':
    for n in sys.argv[1:]: make(n)
