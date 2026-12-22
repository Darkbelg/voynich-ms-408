"""Drawing-level hypotheses, manuscript projection, target-panel and shuffled tests."""
from inputs import *
import math, random, itertools
from statistics import mean
from functools import lru_cache
import re
def panel(w):
    return next(('f'+r['panel'] for r in panels[w.n] if int(r['left'])<=w.x<int(r['right']) and int(r['top'])<=w.y<int(r['bottom'])),None)
faces={h:(int(v['scan']),v['folio']) for h,v in herb.items()}
pages=sorted(set(faces.values()))
large={p:[w for w in book[p[0]].values() if panel(w)==p[1]] for p in pages}
def target(i):return faces[pairs[i]['h']]
def loc(p):return p[1]
def outline(s):return ''.join(signs.get(g,'?') for g in s)
signs={m[3]:m[5] for w in runs.values() for m in w.items if m[6]!='1' and m[3]!='?'}
captions={i:[runs[int(r['id'])] for r in atlas['ink'][str(i)]['runs'] if int(r['id']) not in {17500406,18011501,18011502}] for i in pairs}
other={72:[17510501],73:[17510901,17511301],84:[17511901,17512101,17500406],93:[17513101],101:[17600901],108:[17601701],124:[17711301],129:[17711701],175:[17910201,17910202],191:[18010501],192:[18010601],222:[18110901,18111101],234:[18210201],240:[18210601]}
caveats={72:'parts',93:'parts',213:'parts',108:'possible gap',124:'placement',129:'placement',175:'placement',240:'split',204:'overlap'}
def label(i):return caveats.get(i,'single' if captions[i] else 'no separate label')

def contiguous(sub,seq):return any(tuple(seq[j:j+len(sub)])==tuple(sub) for j in range(len(seq)-len(sub)+1))
def fragments(seq,size=2):
    return {seq[j:k] for j in range(len(seq)) for k in range(j+size,len(seq)+1) if '?' not in seq[j:k]}
def longest(A,B):
    both=A&B
    return sorted(s for s in both if len(s)==max(map(len,both)))
def fmt(s):return ' '.join(s)
def ids(ws):return ' '.join(str(w.r) for w in ws)
def details(w):return dict(**w.details(),box=','.join(map(str,box(w))),signs=symbols(w),status=meta[w.r]['status'],available=int(ok(w)),firm=int(w.strict),panel=panel(w))
blocks={}
def band(numbers,first,last,a,b):
    for i in numbers:blocks[i]=[(first,last),(a,b)]
band([72,73],1,4,5,8)
band([80,84],5,8,1,4)
band([87,93],9,12,5,8)
band([94],13,18,9,12)
band([101],10,18,19,22)
band([108],19,22,10,18)
band([117,124],1,4,5,10)
band([129],5,10,1,4)
band([151,152,159,160],10,15,16,19)
band([175,191,192],1,10,0,0)
band([203,204],19,23,15,18)
band([205,206],24,28,29,33)
band([212,213],34,38,29,33)
band([222],1,7,8,17)
band([234],1,8,9,14)
band([240],9,14,1,8)
def adjacent(i,j=0):
    a,b=blocks[i][j]
    return sorted([w for w in book[pairs[i]['n']].values() if a<=w.segment<=b and (w.n,w.segment)!=(176,17)],key=lambda w:(w.segment,w.x))
def main(i):return label(i)=='single' and ok(captions[i][0])
def full(i):return len(captions[i])==1 and ok(captions[i][0])
if __name__=='__main__':
    assert len(pages)==129 and all(large.values()) and sum(main(i) for i in pairs)==12
    assert all(r in runs for i in other for r in other[i])
    for i in pairs:
        print(i,atlas['ink'][str(i)]['place'],label(i),','.join(symbols(w) for w in captions[i]),len(large[target(i)]),len(adjacent(i)),len(top[str(i)][pairs[i]['part']]['items']))

def valid(w):return w.r not in [12606601,15705907] and meta[w.r]['status']!='held run'
def keys(ws):
    return set().union(*(fragments(w.seq) for w in ws if valid(w)))
keys_by_page={p:keys(ws) for p,ws in large.items()}
pages_by_part=Counter(q for fs in keys_by_page.values() for q in fs)
byform=defaultdict(list)
for w in runs.values():
    if ok(w):byform[w.seq].append(w)
def starts(a,b):
    v=[]
    for x,y in zip(a,b):
        if x=='?' or x!=y:break
        v.append(x)
    return tuple(v)
def variants(i):
    if not captions[i]:return
    for w in captions[i]:yield label(i),w.seq,[w]
    if i==240:yield 'joined',sum((w.seq for w in captions[i]),()),captions[i]
    for r in other.get(i,[]):yield 'neighbour',runs[r].seq,[runs[r]]
    if i==175:yield 'open pocket',('G87','G3','G57','G54'),captions[i]
    if i==212:
        for alt in [('G3','G87','G54','G64','G57','G63','G87','G64'),('G3','G296','G87','G54','G64','G57','G63','G9','G64')]:
            yield 'root variant',alt,captions[i]
    if i==80:yield 'cup and slant',('G87','G296','G8','G63','G87'),captions[i]
    if i==222:yield 'possible bar',('G2','G296','G87','G63'),captions[i]
    if i==234:yield 'tail',('G54',*captions[i][0].seq[1:]),captions[i]
    if i==93:
        for x in ['G799','G63']:yield 'end',('G64','G57',x),captions[i]
    if i==213:yield 'possible tail',('G87','G64','G57','G54','G75','G64','G57','?'),captions[i]
def query(i,tag,q,orig):
    p=target(i)
    ws=large[p]
    whole=[w for w in ws if ok(w) and w.seq==q]
    fragment=longest(fragments(q),keys_by_page[p])
    part=sorted([(pages_by_part[s],s) for s in fragment])
    exactpages=[k for k in pages if any(ok(w) and w.seq==q for w in large[k])]
    hits=[w for w in byform[q] if w not in orig]
    wild=[w for w in ws if ok(w) and len(w.seq)==len(q) and all(a=='?' or a==b for a,b in zip(q,w.seq))]
    longer=[w for w in ws if valid(w) and len(w.seq)>len(q) and contiguous(q,w.seq) and '?' not in q]
    return dict(id=i,test=tag,target=loc(p),runs=ids(orig),seq=fmt(q),signs=outline(q),primary=int(tag=='single' and main(i)),complete=int('?' not in q and all(ok(w) for w in orig)),other_runs=len(hits),other_scans=len({w.n for w in hits}),exact_panels=len(exactpages),whole=ids(whole),firm=ids(w for w in whole if w.strict and all(v.strict for v in orig)),within=ids(longer),wildcard=ids(wild) if q.count('?')==1 else '',fragments=' / '.join(fmt(s) for _,s in part),fragment_panels=' / '.join(str(f) for f,s in part),fragment_runs=' / '.join(ids(w for w in ws if valid(w) and contiguous(s,w.seq)) for _,s in part),anywhere_panels=pages_by_part[q],other_plants=' '.join(loc(k) for k in exactpages),on_band=ids(w for w in adjacent(i) if w.seq==q and ok(w)))
def repeat():
    for a,b in itertools.combinations(pairs,2):
        same=target(a)==target(b)
        if not same and (pairs[a]['part']!=pairs[b]['part'] or pairs[a]['n']==pairs[b]['n']):continue
        aa,bb=captions[a],captions[b]
        if (len(aa)!=1 or len(bb)!=1) and not same:continue
        prefix=starts(aa[0].seq,bb[0].seq) if aa and bb else ()
        shared=longest(keys(aa),keys(bb))
        yield dict(a=a,b=b,same=int(same),part=pairs[a]['part'],one=ids(aa),two=ids(bb),prefix=fmt(prefix),longest=' / '.join(map(fmt,shared)),start_length=len(prefix),length=len(shared[0]) if shared else 0,also_on_target=' / '.join(fmt(s) for s in shared if s in keys_by_page[target(a)]) if same else '')
if __name__=='__main__':
    tests=[query(i,*args) for i in pairs for args in variants(i)]
    save('captions.tsv',tests)
    save('repeated.tsv',list(repeat()))
    for t in tests:
        if t['test'] in ('single','parts','split','placement','possible gap') or t['whole'] or t['within'] or t['wildcard']:
            print(*(t[k] for k in ['id','test','signs','other_scans','exact_panels','whole','within','wildcard','fragments','fragment_panels','on_band']))
    for part in ['root','leaf']:
        controls=[r for r in repeat() if r['part']==part and not r['same']]
        print(part,len(controls),Counter(r['start_length'] for r in controls),Counter(r['length'] for r in controls))

