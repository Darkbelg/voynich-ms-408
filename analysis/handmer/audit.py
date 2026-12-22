"""Independent arithmetic and feature checks on the archived release. No network."""
from pathlib import Path
import collections as co
import json
import math
import random
import re
import statistics as st

HERE = Path(__file__).resolve().parent
DATA = HERE / 'originals/repo/reports'
SITE = HERE / 'originals/repo/site/public/voynich/data'
N = 34863


def read(p):
    return json.loads(p.read_bytes())


def rows(name):
    with (DATA / 'langbank' / name).open() as fh:
        yield from map(json.loads, fh)


def zl(mode='split'):
    # Replicate scripts/langbank/features.py:vms_zl on the existing local original.
    pages = co.defaultdict(list)
    for line in (HERE / '../../handoff/sources/ZL3b-n.txt').read_text('latin1').splitlines():
        match = re.match(r'<(f\w+)\.(\w+),[@+=*]?P\w*>\s+(.*)', line.rstrip())
        if not match:
            continue
        s = re.sub(r'<![^>]*>|<[^>]*>', '.', match[3])
        s = re.sub(r'\[([^:\]]*)[^\]]*\]', r'\1', s)
        s = re.sub("[{}']", '', s)
        if mode == 'join':
            s = s.replace(',', '')
        pages[match[1]].extend(w for w in re.split(r'[.,\s]+', s) if re.fullmatch('[a-z]+', w))
    return [w for ws in pages.values() for w in ws]


def entropy(seq):
    counts = co.Counter(seq)
    n = counts.total()
    return -sum(v/n * math.log2(v/n) for v in counts.values())


def language_features(words):
    # Reimplement features.py and multilang_stats.py with the standard library.
    chunks = [words[i:i+172] for i in range(0, len(words), 172)]
    def reversible(docs):
        pairs = {p for x in docs for p in zip(x, x[1:])}
        return sum(a != b and (b, a) in pairs for a, b in pairs) / 2
    rng = random.Random(408)
    null = st.mean(reversible([rng.sample(x, len(x)) for x in chunks]) for _ in range(10))
    counts = co.Counter(words)
    freq = sorted(counts.values(), reverse=True)
    vocab = set([w for w, v in counts.most_common() if v >= 2][:1500])
    alphabet = set(''.join(vocab))
    def neighbour(w):
        for i in range(len(w)+1):
            if i < len(w) and w[:i] + w[i+1:] in vocab:
                return True
            for c in alphabet:
                if w[:i] + c + w[i:] in vocab:
                    return True
                if i < len(w) and c != w[i] and w[:i] + c + w[i+1:] in vocab:
                    return True
        return False
    n = len(words)
    joined = ' '.join(words)
    h1 = entropy(joined)
    h12 = entropy(zip(joined, joined[1:]))
    h123 = entropy(zip(joined, joined[1:], joined[2:]))
    lengths = list(map(len, words))
    slope = st.linear_regression(list(map(math.log, range(5, 1001))), list(map(math.log, freq[4:1000]))).slope
    return dict(R2=reversible(chunks)/null, types=len(counts), hapax=freq.count(1)/len(counts),
                zipf=slope, top1=freq[0]/n, top10=sum(freq[:10])/n,
                redup=sum(a == b for a,b in zip(words, words[1:]))/(n-1),
                h1=h1, h2=h12-h1, h3=h123-h12, h2_over_h1=(h12-h1)/h1,
                wlen=st.mean(lengths), wlen_sd=st.pstdev(lengths),
                density=sum(map(neighbour, vocab))/len(vocab))


def compare():
    cat = {e['id']: e for e in rows('catalog.jsonl')}
    full = {e['id']: e['W'] | e['C'] for e in rows('features.jsonl')
            if e.get('N') == N and e.get('C') and 'error' not in e}
    pool = {k:v for k,v in full.items() if k in cat and cat[k]['tier']=='full'
            and cat[k]['iso3'] and not cat[k]['constructed']}
    words = zl()
    assert len(words) == N, len(words)
    z = language_features(words)
    assert z.keys() == full['VMS:zl'].keys()
    for k,v in z.items():
        assert math.isclose(v, full['VMS:zl'][k], abs_tol=1e-10), (k, v, full['VMS:zl'][k])
    # rank.py full WC pool, median and scaled median absolute deviation of each column.
    med = {k:st.median(v[k] for v in pool.values()) for k in z}
    scale = {k:1.4826 * st.median(abs(v[k]-med[k]) for v in pool.values()) or 1 for k in z}
    def point(v):
        return tuple((v[k]-med[k])/scale[k] for k in z)
    points = {k:point(v) for k,v in pool.items()}
    vz = point(z)
    distance, key = min((math.dist(vz,p), k) for k,p in points.items())
    nn = {k:min(math.dist(p,q) for j,q in points.items() if k!=j) for k,p in points.items()}
    check = read(DATA/'langbank_rank_v1_1.json')['full']['WC']['vms']['VMS:zl']
    assert math.isclose(distance, check['nn_distance'], abs_tol=1e-10)
    larger = sum(v < distance for v in nn.values())
    assert math.isclose(100 * larger/len(nn), check['nn_percentile'])
    alt = zl('join')
    joined = ' '.join(alt)
    return dict(n=N, zl=z, join_doubtful=dict(n=len(alt), h2=entropy(zip(joined, joined[1:]))-entropy(joined)),
                texts=len(pool), languages=len({cat[k]['iso3'] for k in pool}),
                genre=co.Counter(cat[k]['genre'] for k in pool), source=co.Counter(cat[k]['source'] for k in pool),
                nearest=cat[key]['name'], distance=distance, smaller=larger, percentile=100*larger/len(nn),
                lowest_h2=min((v['h2'],cat[k]['name']) for k,v in pool.items()),
                higher_R2=[(k,cat[k]['name'],v['R2']) for k,v in pool.items() if v['R2']>z['R2']])


def inventory():
    inv = read(DATA/'writeup/inventory.json')['rows']
    public = read(SITE/'inventory.json')['rows']
    assert len(set(r['k'] for r in inv)) == len(inv) == len(public)
    for a,b in zip(inv, public):
        assert all(a[k] == b[k] for k in ('k','title','date','by','status'))
        assert bool(a.get('audited')) == b['aud']
    lead = [r for r in inv if r['part']!='collab']
    other = [r for r in inv if r['part']=='collab']
    hist = read(SITE/'entropy_score.json')['history']
    cp6 = read(DATA/'glm_checkpoint6.json')
    ref = cp6['big4']['tf_bpw']
    old = hist[0]['named_bpw'] - ref
    final = cp6['big4']['glm_bpw'] - ref
    assert math.isclose(hist[0]['gap_strong_bpw'], old)
    assert math.isclose(cp6['big4']['gap_bpw'], final)
    floor = min(ref, cp6['mix']['floor_bpw'])
    assert math.isclose(cp6['unaccounted_bpw'], cp6['big4']['glm_bpw'] - floor)
    return dict(n=len(inv), by=co.Counter(r['by'] for r in inv), outcome=co.Counter(r['status'] for r in inv),
                lead=len(lead), early_registered=sum(r.get('kind')=='pre-registered' for r in lead if r['part']=='to 11-27'),
                later_registered=sum(bool(r.get('registered')) for r in lead if r['part']!='to 11-27'),
                collaborator=len(other), audited=co.Counter(r['by'] for r in other if r.get('audited')),
                sources=co.Counter(r.get('source','').split('/')[0] for r in other),
                unaudited_positive=sum(r['status']=='positive' and not r.get('audited') for r in other),
                prediction=dict(words=cp6['big4']['words'], ensemble=ref, start=old, gap=final,
                                fraction_closed=1-final/old, blend=floor, registered_gap=cp6['unaccounted_bpw']))


if __name__ == '__main__':
    result = dict(inventory=inventory(), comparison=compare())
    (HERE/'audit.json').write_text(json.dumps(result, indent=2, ensure_ascii=False)+'\n')
