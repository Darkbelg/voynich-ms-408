"""Builds the evidence register: register/claims.tsv, register/data.js and register/index.html, with pictures in register/img. Run after all results are in.
Order of authority for a verdict: results/final-overrides.tsv (coordinator, with reason) > challenge results already worked into it > scripts (plants, pairs, names) > judges."""
import csv, json, re, sys, collections, html
from pathlib import Path
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
A = Path(__file__).resolve().parents[1]; P = A.parents[1]; sys.path.insert(0, str(A / 'tools')); from look import scan_file
G = A / 'register'; IMG = G / 'img'; IMG.mkdir(parents=True, exist_ok=True)
rd = lambda p: list(csv.DictReader(open(A / p), delimiter='\t', quoting=csv.QUOTE_NONE)) if (A / p).exists() else []
C = {r['id']: r for r in rd('design/claims.tsv')}; IX = {int(r['order']): r for r in csv.DictReader(open(P / 'index.csv'))}; DR = {r['id']: r for r in csv.DictReader(open(P / 'analysis/herbal-index/voynich.tsv'), delimiter='\t')}
DECK = {r['id']: r for r in rd('design/deck.tsv')}; URL = {r['file']: r['url'] for r in rd('results/provenance.tsv')}; F = {r['id']: r for r in rd('results/final.tsv')}; OV = {r['id']: r for r in rd('results/overrides.tsv')}
yale = lambda s: IX[int(s)]['yale_original_url']; label = lambda s: 'f. ' + IX[int(s)]['yale_label']
def thumb(src, name, box=None, size=900):
    o = IMG / name
    if not o.exists():
        im = Image.open(src).convert('RGB')
        if box: im = im.crop([max(0, int(b)) for b in box[:2]] + [min(im.width, int(box[2])), min(im.height, int(box[3]))])
        im.thumbnail((size, size), Image.LANCZOS); im.save(o, quality=84)
    return 'img/' + name
scan_im = {}
def scanbox(s, b, name=None):
    s = int(s); b = [int(float(x)) for x in b]; w, h = int(IX[s]['width']), int(IX[s]['height']); b = [max(0, min(b[0], w - 1)), max(0, min(b[1], h - 1)), min(w, b[2]), min(h, b[3])]
    if b[2] - b[0] < 8 or b[3] - b[1] < 8: return None
    n = f'scan{s:03}-' + '-'.join(map(str, b)) + '.jpg'; return dict(img=thumb(scan_file(s), n, b), cap=(name + ' · ' if name else '') + f'{label(s)}, scan {s}, box {",".join(map(str, b))}', url=yale(s), src='../../../' + IX[s]['file'])
def drawing(d): r = DR[d]; return scanbox(r['scan'], r['box'].split(','), d)
def page(rel, cap=None, box=None):
    rel = rel.split('#')[0]; p = P / rel
    if not p.exists(): return None
    if p.suffix.lower() in ('.jpg', '.jpeg', '.png'): return dict(img=thumb(p, re.sub(r'[^\w.-]+', '_', rel.replace('analysis/', ''))[-110:].rsplit('.', 1)[0] + ('-' + '-'.join(box) if box else '') + '.jpg', box), cap=cap or rel, url=URL.get(rel, '-'), src='../../../' + rel)
    return dict(img='', cap=cap or rel, url=URL.get(rel, '-'), src='../../../' + rel)
def deckpic(k): r = DECK[k]; return dict(img='../packets/deck/' + k + '.jpg', cap=f'{k}: {r["book"]}, labelled {r["label"] or r["common"]}, {"box " + r["box"] if r["box"] else "whole page"}', url=URL.get(r['image'], '-'), src='../../../' + r['image'])
PF = {r['claim']: r for r in rd('results/plant-final.tsv')}; PV = collections.defaultdict(list); AN = collections.defaultdict(list); VQ = {}
for r in rd('results/pair-verdicts.tsv'): PV[r['claim']].append(r)
IDS = re.compile(r'[A-Z]\d{3}|P\d\d-[HF]\d{3}|P-[A-Z]+\d+')
keyn = {}
for r in rd('results/answers.tsv'):
    for i in IDS.findall(r['claims']): AN[i].append(r)
for r in rd('results/vq.tsv'):
    if r['set'] == 'ms': VQ.setdefault(r['claim_or_kind'], []).append(r)
AGAIN = {r['qid']: r['n'] for r in rd('design/questions/again-key.tsv')}
def pics(i):
    out = []; c = C[i]; own = OV.get(i, {}).get('places', '-')
    def places(t, top):
        for x in t.split(' ; '):
            m = re.match(r'scan (\d+) box ([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)', x.strip())
            if m: out.append(scanbox(m[1], m.groups()[1:]))
            else:
                m = re.match(r'(analysis/[^\s(;#]+)(.*)', x.strip())
                if m and '/packets/' not in m[1]: b = re.search(r'box (\d+),(\d+),(\d+),(\d+)', m[2]); out.append(page(m[1], (m[1] + m[2])[:200], b.groups() if b else None))
            if len(out) >= top: break
    if i in PF:
        d = PF[i]['drawing']; out.append(drawing(d)); places(own, 6); k = [q for q, r in DECK.items() if r['name'] == PF[i]['name'] and (A / f'packets/deck/{q}.jpg').exists()]; fam = set(); L = []
        for q in sorted(k, key=lambda q: DECK[q]['fresh'] == 'cited'):
            if DECK[q]['family'] not in fam: fam.add(DECK[q]['family']); L.append(deckpic(q))
        out += L[:4]
    for r in PV.get(i, [])[:3]:
        for x in (r['a'], r['b']):
            if re.fullmatch(r'[HF]\d{3}', x): out.append(drawing(x))
            elif x.startswith('analysis/'): out.append(page(x))
    for r in VQ.get(i, [])[:3]: out.append(dict(img=f'../packets/vq/{r["n"]}.jpg', cap=f'{r["id"]}: the framed object as both readers saw it', url='', src=''))
    for r in AN.get(i, [])[:4 if not out else 2]:
        s = 'again' if r['qid'] in AGAIN else r['set']; n = AGAIN.get(r['qid'], r['n']); q = scanbox(r['scan'], r['view'].split(','), r['qid'])
        if q: q['img'] = f'../packets/questions/{s}/{n}.jpg'; q['cap'] += ' (with the marks of the question)'; out.append(q)
    f = F.get(i, {})
    if len(out) < 4: places(f.get('places') or '', 6)
    seen, res = set(), []
    for o in out:
        if o and (o['img'], o['src']) not in seen: seen.add((o['img'], o['src'])); res.append(o)
    return res[:8]
T = {'P': 'Plant name of a drawing', 'R': 'Two drawings, one plant', 'K': 'One picture model', 'V': 'Vessels and objects', 'L': 'Placement', 'S': 'Source or tradition', 'D': 'Diagrams, stars and baths', 'N': 'Historical name'}
H = 'id type tier subject claim rival prediction observations verdict confidence why counterexample change missing narrower correction kind decided_by earlier_status earlier_evidence places refs'.split()
def main():
    rows, js = [], []; from concurrent.futures import ThreadPoolExecutor
    for i, c in C.items():
        f = F.get(i)
        if not f: print('no verdict', i); continue
        rows.append([i, T[c['type']], c['tier'], c['subject'], c['claim'], c['best_rival']] + [f.get(h) or '-' for h in 'prediction observations verdict confidence why counterexample change missing narrower correction kind decided_by'.split()] + [c['prior_status'], c['evidence_used'], f.get('places') or '-', c['refs']])
    with ThreadPoolExecutor(8) as ex: PX = list(ex.map(lambda r: pics(r[0]) if r[2] in 'AB' else [], rows))
    open(G / 'claims.tsv', 'w').write('\t'.join(H) + '\n' + ''.join('\t'.join(re.sub(r'[\t\n\r]+', ' ', str(x)) for x in r) + '\n' for r in rows))
    for r, px in zip(rows, PX): js.append(dict(zip(H, r), pics=px))
    open(G / 'data.js', 'w').write('window.CLAIMS=' + json.dumps(js, ensure_ascii=False, separators=(',', ':')) + ';\n'); print(len(rows), 'claims', sum(map(len, PX)), 'pictures', collections.Counter(r[8] for r in rows))
if __name__ == '__main__': main()
