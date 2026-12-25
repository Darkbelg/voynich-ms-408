"""Exploratory count of contiguous cups after paired shafts on twelve rays."""
from pathlib import Path
from itertools import permutations,groupby
from collections import Counter,defaultdict
import hashlib,sys,csv,tarfile
d=Path(__file__).resolve().parent
a=d.parents[2]
sys.path.insert(0,str(a/'translation'))
import corpus as c
book=c.pages()
sources={int(r['order']):r for r in c.rows(a/'dictionary/10-review/corpus/sources.csv')}
def digest(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
ss=[]
for i in [122,123,124,125]:
 r=sources[i];path=a.parent/r['file']
 ss.append(dict(local='../../../../'+r['file'],original=r['yale_original_url'],institution=r['institution'],version=r['image_id'],retrieved=r['retrieved'],sha256=r['sha256'],checked=path.exists() and digest(path)==r['sha256']))
c.save(d/'sources.tsv',ss)
seg=defaultdict(list)
for s in (122,123,124,125):
 for line in book[s]:
    for m in line:seg[(s,m.seg)].append(m)
def cups(ms):
 if ms[1].base!='G3' or not ms[1].certain:return None
 n=0
 for m in ms[2:]:
    if not m.certain:return None
    if m.base!='G296':return n
    n+=1
 return n
def record(s,i,side,group):
 g=seg[s,i]
 return dict(scan=s,segment=i,set=side,location=group,ink=c.addr(g),box=c.boxes(g),codes=' '.join(c.seq(g)),runs=' '.join(str(w.word) for w in g if w.before),cups=cups(g))
star={32:'NE',36:'SE',40:'SW',44:'NW'}
spokes=[record(124,i,'inner' if i in star else 'other',star.get(i,'')) for i in range(31,47) if i-1 not in star]
outer=[record(124,i+1,'outer',v) for i,v in star.items()]
few=[record(123,i,'sparse',v) for i,v in [(122,'NW'),(107,'NE'),(108,'NE'),(111,'SE'),(112,'SE'),(113,'SE'),(116,'SW'),(117,'SW'),(118,'SW'),(119,'SW')]]
controls=[record(int(r['scan']),int(r['segment']),'other radial',r['slot']) for r in c.rows(a/'translation/reask-more/wheels.tsv')]
c.save(d/'rays.tsv',spokes+outer+few+controls)
eligible=[r for r in spokes if r['cups'] is not None]
fixed=[i for i,r in enumerate(eligible) if r['set']=='inner']
out=Counter()
for pp in permutations([r['cups'] for r in eligible]):
    out[tuple(pp[i] for i in fixed)]+=1
def order(key):return tuple('0123'.index(str(i)) for i in key)
def rotations(x):return [x[i:]+x[:i] for i in range(len(x))]
q=(0,1,2,3)
z=[dict(order=' '.join(map(str,k)),permutations=v,clockwise=int(k in rotations(q)),either=int(k in rotations(q)+rotations(q[::-1]))) for k,v in sorted(out.items())]
c.save(d/'orders.tsv',z)
print(len(eligible),out[q],sum(i['permutations']*i['either'] for i in z),sum(out.values()))
print('controls',[(i['location'],i['cups']) for i in controls if i['cups'] is not None])
for r in spokes+few: print(r['segment'],r['cups'],r['codes'])
print('sources', [s['checked'] for s in ss])
