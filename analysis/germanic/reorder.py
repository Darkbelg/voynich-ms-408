"""Follow-up after seeing the highest coverage in coverage.tsv."""
from zodiac_test import panels, codes
from test import ROOT,book,save
from collections import Counter, defaultdict
from random import Random
from itertools import chain
rng=Random(408)
words,runs,segments=book.collect()
ids={}
for scan,folio,sign,*_,bounds in panels:
    for i,(a,b) in enumerate(bounds,1):
        ids[sign,folio,i]=[w for w,r in words.items() if int(r['scan'])==scan and a<=int(r['segment'])<=b]
letters={w:tuple(codes(m,'index')[0] for m in mm) for w,mm in runs.items()}
bands={key:[letters.get(w,(None,)) for w in ww] for key,ww in ids.items()}
def windows(seq,n):
    t=seq+seq[:n-1]
    for i in range(len(seq)):
        v=t[i:i+n]
        if None not in v: yield v
def maxima(shuffle):
    cnt,cc,trip=defaultdict(set),defaultdict(set),defaultdict(set)
    for (sign,folio,i),band in bands.items():
        tail=[v for v in band if v!=(None,)]
        if shuffle: rng.shuffle(tail)
        it=iter(tail)
        seq=tuple(next(it) if v!=(None,) else None for v in band)
        for key in windows(seq,2): cnt[key].add(sign)
        for key in windows(seq,3): trip[key].add(sign)
        for key in windows(tuple(chain.from_iterable(v or (None,) for v in seq)),6): cc[key].add(sign)
    return dict(pairs=max(map(len,cnt.values())),triples=max(map(len,trip.values())),six=max(map(len,cc.values())))
result=[dict(draw=i,**maxima(i)) for i in range(1001)]
save('reordered',result)
for k in ('pairs','triples','six'):
    print(k,result[0][k],Counter(r[k] for r in result[1:]),flush=True)
target=('G296','G75','G87','G3','G296','G296')
rows=[]
def check(key,ww,circular):
    s=[(c,w) for w in ww for c in letters.get(w,(None,))]
    L=len(s)
    if circular: s=s+s[:5]
    for j in range(len(s)-5):
        seq=s[j:j+6]
        if tuple(c for c,w in seq)!=target: continue
        a,b=seq[0][1],seq[-1][1]
        rows.append(dict(kind='wheel' if circular else 'line',scan=words[a]['scan'],folio=key[1] if circular else words[a]['folio'],
                         start=a,end=b,cut=' '.join(str(i) for i in range(1,6) if seq[i-1][1]!=seq[i][1]),
                         left=int((j==0 and not circular) or s[(j-1)%L][1]!=a),
                         right=int((j+6==L and not circular) or s[(j+6)%L][1]!=b),
                         box_start=words[a]['box'],box_end=words[b]['box']))
for k,ww in ids.items(): check(k,ww,True)
for key,mm in segments.items():
    if all(m['line'] is not None for m in mm):
        check(key,list(dict.fromkeys(m['word'] for m in mm)),False)
save('six',rows)
print(Counter((r['kind'],r['cut'],r['left'],r['right']) for r in rows))
