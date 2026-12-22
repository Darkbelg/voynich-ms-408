"""A small added set for claims no other sheet covers: D082, D116, D154, D189/D190, S044. The bath controls get the S044 question too. Writes questions/extra-final.tsv, the packets and the reader's sheet."""
import csv, random
from PIL import Image
from ask import A, draw, marks, scan_file
Image.MAX_IMAGE_PIXELS = None; O = A / 'packets/questions/extra'; O.mkdir(parents=True, exist_ok=True); R = []
def add(qid, claim, scan, view, mk, q, opt, c, r, pic=''): R.append(dict(qid=qid, claim=claim, scan=str(scan), view=view, marks=mk, question=q, options=opt, answer_if_claim=c, answer_if_rival=r, kind='physical', source='design/use-questions-cosmos.tsv, use-questions-baths.tsv', comment='', pic=pic))
S = list(csv.DictReader(open(A.parents[1] / 'index.csv'))); size = lambda s: Image.open(scan_file(s)).size
X = [list(map(float, l.split(',')[-2:])) for l in open(A.parents[0] / 'sky/challenge/centres.csv').read().strip().split('\n')[1:]] if False else None
import sys; cl = [int(v) for v in sys.argv[1].split(',')]
b = f'{cl[0]-250},{cl[1]-250},{cl[2]+250},{cl[3]+250}'
add('E01', 'D082', 123, b, f'A:{",".join(map(str, cl))}', 'Look at the group of small drawn shapes in frame A. How do they stand to each other?', 'three in one line leading away from the others / all together in a clump or in rows / one apart and the rest in rows / cannot tell', 'all together in a clump or in rows', 'three in one line leading away from the others')
add('E02', 'D082', 123, b, f'A:{",".join(map(str, cl))}', 'List the separate small shapes in the group in frame A, numbered from the top, and say whether each is whole or partly hidden by paint.', 'numbered list, then total LOW-HIGH / cannot tell', 'range holds 7', 'range excludes 7')
w = size(158)
add('E03', 'D116', 158, f'0,0,{w[0]},{w[1]}', '', 'Large round drawings are spread over this sheet. (a) How do they stand to each other? (b) Is a child, or any inner body part such as a womb, drawn in or on one of them?', '(a) separate and joined by channels or bands / separate and not joined / all inside one shared outline with a single opening / cannot tell || (b) yes (say where) / no / cannot tell', 'all inside one shared outline with a single opening || yes', 'separate and joined by channels or bands || no')
add('E04', 'D189 D190', 136, '40,700,2680,2310', 'A:250,1000,2370,2050', 'Look at the row of figures in frame A. Do they stand in one continuous coloured area, or is there a drawn border between neighbours?', 'one continuous area / a border between every pair / some borders / cannot tell', 'D189: one continuous area; D190: a border between every pair', 'the reverse')
for i, (s, v) in enumerate(((136, '40,700,2680,2310'), (140, None), (142, '730,1110,2841,2410'), (148, None), (153, '0,0,2753,1255'))):
    z = size(s); add(f'E{5+i:02}', 'D154', s, v or f'0,0,{z[0]},{z[1]}', '', 'Follow the trunks or legs of the figures that reach a coloured area down to its upper edge. What happens there for most of them?', 'the body stops at the colour or is overlaid by it / the whole body is drawn on top of the colour / the figures stand on a line above it / no figure reaches a coloured area / cannot tell', 'the body stops at the colour or is overlaid by it', 'any other')
Q = 'Which of these are drawn in the picture? Tick all that apply and say where.'; OP = 'rock face or cave opening / domed or arched building / clothed people beside the water / tents or a hillside above / none of these / cannot tell'
for s in [x for x in range(135, 155) if x != 137]: z = size(s); add(f'E{s-125}', 'S044', s, f'0,0,{z[0]},{z[1]}', '', Q, OP, 'two or more of the first four in several scenes', 'none, or one by chance')
for k in (2, 3, 5, 7, 8, 10, 12, 13, 14): add(f'EC{k:02}', 'control', 900 + k, 'whole', '', Q, OP, 'control', 'control', f'packets/diagrams/control/BC{k:02}.jpg')
random.Random(20261228).shuffle(R); key, sheet = [], []
for i, r in enumerate(R):
    n = f'Ea{i+1:03}'
    if r['pic']: im = Image.open(A / r['pic']).convert('RGB'); v = [0, 0, *im.size]
    else: im = Image.open(scan_file(int(r['scan']))).convert('RGB'); v = [int(x) for x in r['view'].split(',')]; v = [max(0, v[0]), max(0, v[1]), min(im.width, v[2]), min(im.height, v[3])]
    m, p = draw(im, v, list(marks(r['marks']))); m.save(O / f'{n}.jpg', quality=88); p.save(O / f'{n}-plain.jpg', quality=88); key.append((n, r['qid'], r['claim'])); sheet.append((n, '-' if r['pic'] else r['scan'], '-' if r['pic'] else ','.join(map(str, v)), r['question'], r['options']))
col = ['qid', 'claim', 'scan', 'view', 'marks', 'question', 'options', 'answer_if_claim', 'answer_if_rival', 'kind', 'source', 'comment']
open(A / 'design/questions/extra-final.tsv', 'w').write('\t'.join(col) + '\n' + ''.join('\t'.join(r[c] for c in col) + '\n' for r in R)); open(A / 'design/questions/extra-key.tsv', 'w').write('n\tqid\tclaim\n' + ''.join('\t'.join(k) + '\n' for k in key)); open(A / 'packets/questions/extra.tsv', 'w').write('n\tscan\tview\tquestion\toptions\n' + ''.join('\t'.join(s) + '\n' for s in sheet)); print(len(R), 'questions')
