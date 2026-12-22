"""Sheet VQ: neutral numbers for the 75 drawings and the 52 control objects, shuffled together. Writes packets/vq/W###.jpg and -plain.jpg, design/vq-key.tsv and design/VQ.md"""
import csv, random, shutil
from pathlib import Path
from PIL import Image
from ask import A, draw, marks, scan_file
Image.MAX_IMAGE_PIXELS = None; O = A / 'packets/vq'; O.mkdir(parents=True, exist_ok=True)
rd = lambda p: list(csv.DictReader(open(A / p), delimiter='\t', quoting=csv.QUOTE_NONE))
Q = [('ms', r) for r in rd('design/questions/objects-final.tsv') if r['question'].startswith('Sheet VQ')] + [('control', r) for r in rd('design/object-controls.tsv')]; random.Random(20261227).shuffle(Q); key = []
for i, (k, r) in enumerate(Q): r['n'] = f'W{i+1:03}'
cache = {}
for k, r in sorted(Q, key=lambda x: (x[0], int(x[1].get('scan') or 0))):
    if k == 'ms':
        s = int(r['scan'])
        if s not in cache: cache.clear(); cache[s] = Image.open(scan_file(s)).convert('RGB')
        im = cache[s]; v = [int(float(x)) for x in r['view'].split(',')]; v = [max(0, v[0]), max(0, v[1]), min(im.width, v[2]), min(im.height, v[3])]; m, p = draw(im, v, list(marks(r['marks'])))
    else:
        c = Image.open(A / f"packets/objects/control/{r['id']}.jpg").convert('RGB'); g = Image.new('RGB', (c.width + 120, c.height + 120), (238, 234, 226)); g.paste(c, (60, 60)); m, p = draw(g, [0, 0, g.width, g.height], [('A', [58, 58, c.width + 62, c.height + 62])])
    m.save(O / f"{r['n']}.jpg", quality=88); p.save(O / f"{r['n']}-plain.jpg", quality=88); key.append((r['n'], k, r['qid'] if k == 'ms' else r['id'], r['claim'].split()[0] if k == 'ms' else r['kind']))
open(A / 'design/vq-key.tsv', 'w').write('n\tset\tid\tclaim_or_kind\n' + ''.join('\t'.join(x) + '\n' for x in sorted(key)))
opt = next(r for k, r in Q if k == 'ms')['options'].split(' || '); code = {r['question']: r['codes_required'] for r in rd('design/questions/functions-final.tsv') if r['claim'] == 'key'}; out = []
for o in opt[1:]:
    q = o.split(' ')[0]; out.append(f"- **{q}** {o[len(q)+1:]}\n  Codes, in the same order: `{code[q]}`")
open(A / 'design/VQ.md', 'w').write('# Sheet VQ\n\nFor every number there is a picture `packets/vq/<n>.jpg`, where frame A shows the object that is asked about, and the same view without marks, `packets/vq/<n>-plain.jpg`. The pictures are drawings, prints, paintings and photographs of all sorts of things. Answer every item for the drawing in frame A. An item often does not apply; then choose the code that says so. If frame A holds several similar bodies, answer for the one nearest the centre and use VQ25 for the others.\n\nInstead of a code you may write `h` (cut off or hidden), `x` (part not drawn), `u` (drawn but unclear), `n` (cannot tell). Put `?` after a doubtful code. For items marked "tick all that apply" join the codes with `+`. For VQ4 tiers and swelln, and for VQ5 feet, add the number, for example `tiers3`, `feet3`.\n\n' + '\n'.join(out) + '\n\nLast column `what`: in at most eight words what the object looks like to you, with no name of a book or manuscript.\n')
print(len(key), 'pictures;', [o.split(' ')[0] for o in opt[1:]])
