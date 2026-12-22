"""Pair trials for the claims about two pictures (R, K, S) and for the vessel parallels (V153 to V184). One target, six single pictures: the claimed counterpart, the recorded rival, and
the pictures that agree best with the target on the coded sheet. When only a part is claimed the same relative part of the other drawings is shown. Seeded."""
import csv, json, random
import numpy as np
from PIL import Image
from blindid import A, Deck, load, matrix, reader_agreement
from calibrate import weights
from pairs_deck import likeness
from look import ROOT, scan_file
from trials import build
Image.MAX_IMAGE_PIXELS = None; SEED = 20261226; O = A / 'packets/pairs/ms'; O.mkdir(parents=True, exist_ok=True)
rd = lambda p: list(csv.DictReader(open(p), delimiter='\t', quoting=csv.QUOTE_NONE)); box = lambda s: [int(float(v)) for v in s.split(',')]
IDX = {r['id']: (int(r['scan']), box(r['box'])) for r in rd(ROOT / 'analysis/herbal-index/voynich.tsv')}; CAN = {f"V{int(r['canister']):02}": (int(r['scan']), [int(r[k]) for k in ('left', 'top', 'right', 'bottom')]) for r in rd(ROOT / 'analysis/vessel-comparison/canisters.tsv')}
Q = {(r['image'], r['box']): r['id'] for r in rd(A / 'design/qcrops.tsv')}; OC = rd(A / 'design/object-controls.tsv')
def ms(scan, b):
    p = O / f"{scan}-{'-'.join(map(str, b))}.jpg"
    if not p.exists():
        im = Image.open(scan_file(scan)).convert('L').crop(b); im.thumbnail((1400, 1400), Image.LANCZOS); im.save(p, quality=88)
    return p
def inter(p, q): return max(0, min(p[2], q[2]) - max(p[0], q[0])) * max(0, min(p[3], q[3]) - max(p[1], q[1]))
def area(p): return (p[2] - p[0]) * (p[3] - p[1])
def drawing(scan, b):
    c = [(inter(b, v) / area(b) * (inter(b, v) / area(v)) ** .25, k) for k, (s, v) in IDX.items() if s == scan]; return max(c)[1] if c and max(c)[0] > .3 else None
def part(k, like):
    """the same relative part of drawing k as box b is of drawing j"""
    (_, v), (s, w) = IDX[like[0]], IDX[k]; b = like[1]; f = [(b[0] - v[0]) / (v[2] - v[0]), (b[1] - v[1]) / (v[3] - v[1]), (b[2] - v[0]) / (v[2] - v[0]), (b[3] - v[1]) / (v[3] - v[1])]; f = [min(1, max(0, x)) for x in f]
    if (f[2] - f[0]) * (f[3] - f[1]) > .6: f = [0, 0, 1, 1]
    return s, [round(w[0] + f[0] * (w[2] - w[0])), round(w[1] + f[1] * (w[3] - w[1])), round(w[0] + f[2] * (w[2] - w[0])), round(w[1] + f[3] * (w[3] - w[1]))]
def main():
    dd, md = load('readers/deck/[ab]-*.tsv'), load('readers/ms/[ab]-*.tsv'); D = Deck(dd); w = weights(D, None, reader_agreement(dd)); mi = sorted(md); X = np.vstack([matrix(md, mi), D.X]); L = likeness(X, w); n = len(mi); at = {k: i for i, k in enumerate(mi)}; rng = random.Random(SEED); img = {r['id']: r['image'] for r in rd(A / 'design/deck.tsv')}
    rows = [r for r in rd(A / 'design/questions/pairs-final.tsv') if not r['pid'].startswith('none') and r['a_kind']]; claimed = {}; one = {}
    def side(r, k):
        if not r[k + '_kind']: return None
        if r[k + '_kind'] == 'ms': s, b = int(r[k + '_scan_or_path']), box(r[k + '_box']); return ('ms', s, b, drawing(s, b))
        q = Q[r[k + '_scan_or_path'], r[k + '_box']]; return ('pic', q, r[k + '_scan_or_path'], None)
    path = lambda s: ms(s[1], s[2]) if s[0] == 'ms' else A / f'packets/pairs/{s[1]}.jpg'
    for r in rows:
        for k in 'ab':
            s = side(r, k); claimed.setdefault(r['claim'], set()).add(s[3])
    scene = {'K019-01': 'bath', 'K027-01': 'BC', 'K027-02': 'BC', 'K029-01': 'BC', 'K038-01': 'DC', 'S070-01': 'DC', 'K039-01': 'V', 'K044-01': 'OC', 'K044-02': 'OC'}; lj = [side(r, 'b') for r in rows if r['claim'] == 'S039' and r['pid'] != 'S039-06']
    out = []
    for r in rows:
        a, b, v = side(r, 'a'), side(r, 'b'), side(r, 'rival'); key = (str(path(a)), str(path(b)))
        if key in one: one[key]['meta']['pids'].append(r['pid']); continue
        opt = [path(b)] + ([path(v)] if v else []); sc = scene.get(r['pid']); fo = []
        if sc == 'bath': fo = [ms(s, [0, 0] + list(Image.open(scan_file(s)).size)) for s in rng.sample([135, 136, 140, 145, 148, 150, 151, 152, 153], 5)]
        elif sc in ('BC', 'DC'): fo = [A / f'packets/diagrams/control/{sc}{i:02}.jpg' for i in rng.sample(range(1, 15), 7)]; same = {str(x['source_path'] if 'source_path' in x else x.get('source path', '')).split('/')[-1]: x['id'] for x in rd(A / f"design/{'bath' if sc == 'BC' else 'diagram'}-controls.tsv")}; own = {same.get(s[2].split('/')[-1]) for s in (b, v) if s and s[0] == 'pic'}; fo = [p for p in fo if p.stem not in own]
        elif sc == 'V': fo = [ms(*CAN[k]) for k in rng.sample([f'V{i:02}' for i in range(19, 42) if i not in (22, 36)], 5)]
        elif sc == 'OC': fo = [A / f"packets/objects/control/{x['id']}.jpg" for x in rng.sample([x for x in OC if x['kind'].startswith(('covered', 'church', 'albarello'))], 6) if 'chantilly' not in x['source_path']]
        elif r['claim'] == 'S039' and r['pid'] != 'S039-06': fo = [path(x) for x in lj if x != b] + [A / f'packets/deck/{rng.choice(D.ids)}.jpg']
        else:
            anchor = a[3] or b[3]
            if anchor is None: i = None
            else: i = at[anchor]
            if b[0] == 'ms':
                bad = claimed[r['claim']] | {v[3] if v else None, a[3], b[3]}; cls = (b[3] or 'H')[0]
                for j in np.argsort(-L[i]):
                    if j < n and mi[j] not in bad and mi[j][0] == cls and mi[j] != anchor and len(fo) < 5: fo.append(ms(*part(mi[j], (b[3], b[2]))) if b[3] else ms(*IDX[mi[j]]))
            else:
                hist = {s[2] for s in (b, v) if s and s[0] == 'pic'}
                if i is None: fo = [A / f'packets/deck/{k}.jpg' for k in rng.sample(D.ids, 5)]
                else:
                    for j in np.argsort(-L[i]):
                        if j >= n and img[D.ids[j - n]] not in hist and len(fo) < 5: fo.append(A / f'packets/deck/{D.ids[j - n]}.jpg')
        opt = list(dict.fromkeys(opt + fo))[:6]; assert len(opt) == 6, (r['pid'], len(opt)); one[key] = {'tid': '', 'kind': r['question_type'], 'target': path(a), 'options': [[p] for p in opt], 'claimed': 0, 'truth': '?', 'meta': {'pids': [r['pid']], 'rival': bool(v), 'a': a[3] or a[2], 'b': b[3] or b[2]}}; out.append(one[key])
    ext = {'V153': ('V38', 'islamic/originals/damascus.jpg'), 'V154': ('V05', 'islamic/originals/qatar2.jpg'), 'V156': ('V02', 'goldsmiths/originals/sf14-40-662abs1.jpg'), 'V162': ('V13', 'liturgical/details/turku-000.png'), 'V164': ('V16', 'liturgical/originals/munich.jpg'), 'V184': ('V19', 'wood/views/mak-front.jpg')}
    for c, (v, p) in ext.items():
        q = 'analysis/canister-parallels/' + p; fo = [A / f"packets/objects/control/{x['id']}.jpg" for x in rng.sample([x for x in OC if x['container'] == 'yes' and x['kind'].startswith(('covered', 'church', 'albarello', 'turned')) and x['source_path'].split('/')[-1][:9] not in (p.split('/')[-1][:9], 'mak184980')], 5)]
        out.append({'tid': '', 'kind': 'vessel', 'target': ms(*CAN[v]), 'options': [[A / f"packets/pairs/{Q[q, '']}.jpg"]] + [[x] for x in fo], 'claimed': 0, 'truth': '?', 'meta': {'pids': [c], 'rival': False, 'a': v, 'b': q}})
    rng.shuffle(out)
    for i, t in enumerate(out): t['tid'] = f'X{i+1:03}'
    k = build(out, 'design/pairs-ms.tsv', SEED); print(len(k), 'trials from', len(rows), 'rows and 6 vessel parallels')
if __name__ == '__main__': main()
