"""Scales and fourteen features from the prior audit. No fitted weights."""
from test import ROOT, MODES, sources,real_words,manuscript,checked_book,save
import sys, statistics as st, math, collections as co, random
sys.path.insert(0,str(ROOT.parent/'handmer/nearest'))
import compare
N=5000
columns=list(compare.F['VMS:zl',N])
def scale(k):
    vals=[compare.F[j,N][k] for j in compare.POOL]
    m=st.median(vals)
    return 1.4826*st.median(abs(v-m) for v in vals) or 1
scales=[scale(k) for k in columns]
assert len(columns)==14

# From ../handmer/audit.py with the end of the regression limited to observed ranks.
entropy=compare.audit.entropy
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
    slope = st.linear_regression(list(map(math.log, range(5, min(1000,len(freq))+1))), list(map(math.log, freq[4:1000]))).slope
    return dict(R2=reversible(chunks)/null, types=len(counts), hapax=freq.count(1)/len(counts),
                zipf=slope, top1=freq[0]/n, top10=sum(freq[:10])/n,
                redup=sum(a == b for a,b in zip(words, words[1:]))/(n-1),
                h1=h1, h2=h12-h1, h3=h123-h12, h2_over_h1=(h12-h1)/h1,
                wlen=st.mean(lengths), wlen_sd=st.pstdev(lengths),
                density=sum(map(neighbour, vocab))/len(vocab))


def point(ws):
    assert len(ws)==N
    labels={}
    words=[''.join(chr(0xe000+labels.setdefault(c,len(labels))) for c in w) for w in ws]
    f=language_features(words)
    return tuple(f[k]/s for k,s in zip(columns,scales)),f

def main():
    ctrl={}
    attrs=[]
    for r in sources():
        ws=list(real_words(r))
        if len(set(ws[:N]))<1000: print('short vocab',r['id'],len(set(ws[:N])),flush=True)
        p,f=point(ws[:N])
        ctrl[r['id']]=r,p
        attrs.append(dict(id=r['id'],**f))
    chosen={}
    for k,(r,p) in ctrl.items(): chosen.setdefault(r['work'],k)
    cal=[]
    for w,k in chosen.items():
        r,p=ctrl[k]
        d,kk=min((math.dist(p,ctrl[j][1]),j) for j in chosen.values() if j!=k)
        lang=lambda i:ctrl[i][0]['language'].split(',')[0]
        cal.append(dict(id=k,language=lang(k),nearest=kk,other=lang(kk),same=int(lang(k)==lang(kk)),distance=round(d,4)))
    save('calibration',cal)
    print('Works',len(chosen),'versions',len(ctrl),'correct',sum(r['same'] for r in cal),flush=True)
    checked=checked_book()
    ranks=[]
    for mode in MODES:
        items=manuscript(checked,mode)
        assert len(items)>=2*N
        for end,sample in [('first',items[:N]),('last',items[-N:])]:
            q,f=point([x[0] for x in sample])
            attrs.append(dict(id=mode+'_'+end,**f))
            order=sorted((math.dist(q,p),k) for k,(r,p) in ctrl.items())
            default=[k for d,k in order if k in chosen.values()]
            for i,(d,k) in enumerate(order,1):
                r=ctrl[k][0]
                ranks.append(dict(mode=mode,end=end,start=sample[0][3][0].ink,stop=sample[-1][3][-1].ink,
                     rank=i,baseline=default.index(k)+1 if k in default else '',id=k,language=r['language'],distance=round(d,4)))
            print(mode,end,order[:2],default[:2],flush=True)
    save('rank',ranks)
    save('features',attrs)
if __name__=='__main__': main()
