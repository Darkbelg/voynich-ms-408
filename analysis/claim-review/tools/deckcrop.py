"""Prepare labelled medieval pictures for blind description.
  python3 deckcrop.py view R001 R002 ...   grid views in packets/deckwork, prints what the catalogue says about each
  python3 deckcrop.py make design/masks/NN.tsv   crops, hides writing, writes packets/deck/R###.jpg and a contact sheet to check
TSV columns: id, usable (yes/no), crop (x0,y0,x1,y1 in % of the view), masks (x0,y0,x1,y1;... in % of the view, or empty), reason"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None
A = Path(__file__).resolve().parents[1]; ROOT = A.parents[1]; W = A / 'packets/deckwork'
D = {r['id']: r for r in csv.DictReader(open(A / 'design/deck.tsv'), delimiter='\t')}
def view(k):
    r = D[k]; im = Image.open(ROOT / r['image']).convert('RGB')
    if r['box']:
        x0, y0, x1, y1 = [float(v) for v in r['box'].split(',')]; mx, my = (x1 - x0) * .05, (y1 - y0) * .05
        im = im.crop((max(0, round(x0 - mx)), max(0, round(y0 - my)), min(im.width, round(x1 + mx)), min(im.height, round(y1 + my))))
    s = 1400 / max(im.size); return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS) if s < 1 or s > 1.05 else im
if sys.argv[1] == 'view':
    for k in sys.argv[2:]:
        im = view(k); d = ImageDraw.Draw(im); r = D[k]
        for j in range(1, 10):
            x, y = im.width * j // 10, im.height * j // 10; c = (230, 0, 160) if j == 5 else (0, 120, 255)
            d.line((x, 0, x, im.height), fill=c); d.line((0, y, im.width, y), fill=c)
            for q in (2, im.height - 12): d.text((x + 2, q), str(j * 10), fill='red')
            for q in (2, im.width - 16): d.text((q, y + 1), str(j * 10), fill='red')
        im.save(W / f'{k}.jpg', quality=85); print(k, '|', W / f'{k}.jpg', '| label:', r['label'], '|', r['common'], '| note:', r['note'][:160], '| recorded box' if r['box'] else '| whole picture')
elif sys.argv[1] == 'make':
    f = Path(sys.argv[2]); rows = [r for r in csv.DictReader(open(f), delimiter='\t')]; out = []
    for r in rows:
        assert r['id'] in D and r['usable'] in ('yes', 'no'), r
        p = A / f"packets/deck/{r['id']}.jpg"; p.unlink(missing_ok=True)
        if r['usable'] == 'no': continue
        im = view(r['id']); d = ImageDraw.Draw(im); w, h = im.size; px = lambda b: [round(b[0] * w / 100), round(b[1] * h / 100), round(b[2] * w / 100), round(b[3] * h / 100)]
        for m in filter(None, (r['masks'] or '').split(';')):
            b = px([float(v) for v in m.split(',')]); t = im.crop(b).resize((20, 20)); q = sorted((t.getpixel((i, j)) for i in range(20) for j in range(20)), key=sum); d.rectangle(b, fill=q[320])
        im = im.crop(px([float(v) for v in r['crop'].split(',')])); im.save(p, quality=90); out.append((r['id'], im))
    cols = 4; S = Image.new('RGB', (cols * 480, -(-len(out) // cols) * 640), 'white'); d = ImageDraw.Draw(S)
    for i, (k, im) in enumerate(out):
        t = im.copy(); t.thumbnail((470, 610)); x, y = i % cols * 480, i // cols * 640; S.paste(t, (x + 5, y + 20)); d.text((x + 5, y + 4), k, fill='red')
    s = W / f'sheet_{f.stem}.jpg'; S.save(s, quality=85); print(len(out), 'pictures made. Check sheet:', s)
