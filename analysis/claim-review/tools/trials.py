"""Picture line-ups. Each trial shows one target and six lettered options in grey, and says nothing about what they are.
build(list of dicts tid, target, options=[[paths]...6], correct index or None, meta) -> packets/trials/<tid>-target.jpg, <tid>-options.jpg and the key"""
import csv, json, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
A = Path(__file__).resolve().parents[1]; O = A / 'packets/trials'; FONT = ImageFont.load_default(34)
def grey(p, size):
    im = Image.open(p).convert('L'); im.thumbnail(size, Image.LANCZOS)
    if im.width < size[0] * .6 and im.height < size[1] * .6:
        s = min(size[0] / im.width, size[1] / im.height, 2); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    return im
def sheet(t, rng):
    O.mkdir(exist_ok=True); grey(t['target'], (1100, 1400)).convert('RGB').save(O / f"{t['tid']}-target.jpg", quality=88)
    order = list(range(6)); rng.shuffle(order); W, H = 520, 700; S = Image.new('L', (3 * W, 2 * H), 255); d = ImageDraw.Draw(S)
    for pos, k in enumerate(order):
        x, y = pos % 3 * W, pos // 3 * H; ps = t['options'][k][:2]; d.rectangle((x, y, x + W - 1, y + H - 1), outline=0, width=2); d.text((x + 8, y + 4), 'ABCDEF'[pos], fill=0, font=FONT)
        for i, p in enumerate(ps):
            im = grey(p, ((W - 24) // len(ps), H - 60)); S.paste(im, (x + 12 + i * ((W - 24) // len(ps)), y + 50))
    S.convert('RGB').save(O / f"{t['tid']}-options.jpg", quality=88)
    return {'tid': t['tid'], 'kind': t['kind'], 'letters': ''.join('ABCDEF'[order.index(k)] for k in range(6)), 'claimed': 'ABCDEF'[order.index(t['claimed'])], 'truth': t['truth'], 'target': str(t['target']), 'options': json.dumps([[str(p) for p in o] for o in t['options']]), 'meta': json.dumps(t.get('meta', {}))}
def build(trials, keyfile, seed):
    rng = random.Random(seed); ks = [sheet(t, rng) for t in trials]
    with open(A / keyfile, 'w', newline='') as f:
        w = csv.DictWriter(f, ks[0].keys(), delimiter='\t'); w.writeheader(); w.writerows(ks)
    return ks
