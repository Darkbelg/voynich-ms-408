"""Repeat set 'again': placement rows whose first reading was spoiled by my building the packets too early or by the wrong asking order. Paired rows get the paired view as <n>-paired.jpg."""
import csv, json, random, re
from PIL import Image
from ask import A, draw, marks, scan_file
Image.MAX_IMAGE_PIXELS = None; O = A / 'packets/questions/again'; O.mkdir(parents=True, exist_ok=True); rd = lambda p: list(csv.DictReader(open(A / p), delimiter='\t', quoting=csv.QUOTE_NONE))
P = {r['qid']: r for s in (1, 2) for r in rd(f'design/questions/place{s}-final.tsv')}
stale = 'L1160 L1164 L1182 L1132 L1133 L1166 L1172 L1173'.split(); pair = {q: re.search(r'pair=(\S+)', r['comment']).group(1) for q, r in P.items() if 'pair=' in r['comment']}
give = 'U001 U004 U007 U013 U016 U017 U021 U033 U056 U059 U063 U079 U082 U086 U088 U094 U096 U100 U102 U109 U110 U111 U119 U120 U121 U122 U123'.split()
Q = list(dict.fromkeys(stale + list(pair) + give)); random.Random(20261229).shuffle(Q); key, sheet, num = [], [], {}
def view(r, out, plain=None):
    im = Image.open(scan_file(int(r['scan']))).convert('RGB'); v = [int(float(x)) for x in r['view'].split(',')]; v = [max(0, v[0]), max(0, v[1]), min(im.width, v[2]), min(im.height, v[3])]; m, p = draw(im, v, list(marks(r['marks']))); m.save(out, quality=88)
    if plain: p.save(plain, quality=88)
    return v
for i, q in enumerate(Q):
    n = num[q] = f'An{i+1:03}'; r = P[q]; v = view(r, O / f'{n}.jpg', O / f'{n}-plain.jpg'); sc = r['scan']; vv = ','.join(map(str, v)); qu = r['question']
    if q in pair: b = P[pair[q]]; w = view(b, O / f'{n}-paired.jpg'); qu = f'[The paired view is {n}-paired.jpg: scan {b["scan"]}, {",".join(map(str, w))}] ' + qu
    key.append((n, q, r['claim'])); sheet.append((n, sc, vv, qu, r['options']))
open(A / 'design/questions/again-key.tsv', 'w').write('n\tqid\tclaim\n' + ''.join('\t'.join(k) + '\n' for k in key)); open(A / 'packets/questions/again.tsv', 'w').write('n\tscan\tview\tquestion\toptions\n' + ''.join('\t'.join(s) + '\n' for s in sheet))
def nw(q): m = re.search(r'not_with=(\S+)', P[q]['comment']); return set(m.group(1).split(',')) if m else set()
fresh = [q for q in Q if '[fresh reader]' in P[q]['comment']]
def batches(seed):
    q = Q[:]; random.Random(seed).shuffle(q); B = [[f] for f in fresh]
    for x in q:
        if x in fresh: continue
        for b in sorted(B, key=len):
            if any(x in nw(y) or y in nw(x) for y in b) or P[x]['scan'] == '153' or (x in pair and any(P[y]['scan'] == P[x]['scan'] and y in pair for y in b)):
                if P[x]['scan'] != '153': continue
                continue
            b.append(x); break
        else: B.append([x])
    return [[num[x] for x in b] for b in B]
print(len(Q), 'rows'); print(json.dumps([batches(1), batches(2)]))
