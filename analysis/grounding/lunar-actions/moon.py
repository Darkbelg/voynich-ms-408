"""Rebuild moon.tsv with Python 3 and Node from the existing photographic register."""
from pathlib import Path
from collections import Counter
import sys
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from study import corpus, read, save

source = corpus([121,122,123,124,126])
regions = [(38,42),(49,54),(7,9),(79,85)]
faces = [[w for w in source[123].values() if lo <= w.segment <= hi] for lo,hi in regions]

def spans(seq,n):
    return {seq[i:i+n] for i in range(len(seq)-n+1) if '?' not in seq[i:i+n]}

def fragments(ws):
    return {k for w in ws for n in range(1,len(w.seq)+1) for k in spans(w.seq,n)}

assert not ({w.seq for w in faces[0]} & {w.seq for w in faces[1]})
common = fragments(faces[0]) & fragments(faces[1])
longest = max(map(len,common))
key, = [k for k in common if len(k)==longest]
print('Common fragments', sorted(common))
def match(w):
    return key in spans(w.seq,longest)
def starts(w):
    return w.seq[:longest]==key
full = [w.seq for f in faces[:2] for w in f if match(w)]
print('Source', full)
rows=[]
def record(group,w,folio='',sign='',band=''):
    rows.append(dict(group=group,folio=folio,sign=sign,band=band,anywhere=int(match(w)),
                     opening=int(starts(w)),whole=int(w.seq==key),**w.details()))
for i,f in enumerate(faces):
    for w in f:
        record(('crescent1','crescent2','tufts1','tufts2')[i],w,'68r')
stars = [source[int(r['scan'])][int(r['run'])] for r in read(here.parent/'results/captions.tsv')
         if r['kind']=='sky' and r['stage']=='develop' and r['a']==r['b']=='star']
for w in stars:
    record('star',w)
print('Star openings',sum(map(starts,stars)),len(stars),[w.r for w in stars if starts(w)])
book=corpus(range(127,135))
rings=[]
for r in read(here.parent/'centres/rings.tsv'):
    w=book[int(r['scan'])].get(int(r['run']))
    if not w: continue
    rings.append((r,w))
    if match(w):record('ring',w,r['folio'],r['sign'],r['band'])
save(here/'moon.tsv',rows)
def summary(runs,condition):
    hits=[(r,w) for r,w in runs if condition(w)]
    return len(hits),len({r['folio'] for r,w in hits}),len({r['sign'] for r,w in hits}),Counter(r['sign'] for r,w in hits)
for zone,filt in [('all',lambda r,w: True),('clear',lambda r,w: w.strict and '?' not in w.seq),
                  ('outer',lambda r,w:r['band']=='1'),('second',lambda r,w:r['band']=='2'),
                  ('inner',lambda r,w:r['innermost']=='1')]:
    runs=[(r,w) for r,w in rings if filt(r,w)]
    print(zone,len(runs),'any',summary(runs,match),'start',summary(runs,starts),
          'whole',summary(runs,lambda w:w.seq==key),'full',summary(runs,lambda w:w.seq in full))
    if zone!='all':continue
    opens=Counter(w.seq[:longest] for r,w in runs if len(w.seq)>=longest and '?' not in w.seq[:longest])
    print('Opening ranks',len(opens),opens.most_common(8))
    print('At least as widespread',sum(summary(runs,lambda w:w.seq[:longest]==k)[2]>=summary(runs,starts)[2] for k in opens))
    print('Separate all four rings',Counter(r['band'] for r,w in runs if starts(w)))
def separate(w):
    # Reject cuts within any ink ID and require three different IDs for the opening.
    ids = [m[2] for m in w.items]
    return starts(w) and len(set(ids[:3]))==3 and ids[2] not in ids[3:]
print('No split',summary(rings,separate))
print('No split and clean',summary(rings,lambda w:separate(w) and w.strict and '?' not in w.seq))
print('No split and definite start',summary(rings,lambda w:separate(w) and 'possible' not in w.before))
print('Star interiors',sum(map(match,stars)),len(stars))
print('Star distributions',Counter(w.n for w in stars))
print('Across other non-zodiac pages in this sample')
for n in source:
    words=[w for w in source[n].values() if n!=123 or not any(w in f for f in faces)]
    print(n,len(words),sum(map(starts,words)),sum(map(separate,words)))
print('Other same or wider')
for k in opens:
    count=summary(rings,lambda w:w.seq[:longest]==k)
    if count[2]>=9:print(k,count[:3])
print('Same G87 G3 without G57',summary(rings,lambda w:w.seq[:2]==key[:2] and not starts(w)))
print('Composition of starts under common stem')
for label,words in [('stars',stars),('bands',[w for r,w in rings]),('crescents',faces[0]+faces[1]),('tufts',faces[2]+faces[3])]:
    print(label,len(words),sum(w.seq[:2]==key[:2] for w in words),sum(map(starts,words)))
print('All starts by scan')
for n in book:
    words=[w for r,w in rings if w.n==n]
    print(n,len(words),sum(map(starts,words)))
