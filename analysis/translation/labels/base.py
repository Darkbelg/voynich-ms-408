from pathlib import Path
import csv, collections, re
here=Path(__file__).resolve().parent
ana=here.parent.parent
root=ana.parent
current=ana/'dictionary/10-review/visual/symbols/current'
def rows(f):
    with open(f) as stream:
        yield from csv.DictReader(stream,delimiter='\t' if str(f).endswith('.tsv') else ',')
def save(f,data):
    with open(here/f,'w') as stream:
        out=csv.DictWriter(stream, fieldnames=data[0], delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(data)
def box(s):return tuple(map(int,s.replace(',',' ').split()))
def bounds(items):
    a,b,c,d=zip(*(box(x['box']) for x in items))
    return (min(a), min(b), max(c), max(d))
def inside(a,b):
    x,y,r,s=box(a)
    return b[0]<=(x+r)/2<=b[2] and b[1]<=(y+s)/2<=b[3]
def join(s):return ' '.join(map(str,s))
photos={r['order']:r for r in rows(root/'index.csv')}
figs={int(r['id'][1:]):r for r in rows(ana/'herbal-index/voynich.tsv') if r['id'].startswith('F')}
old={int(r['id']):dict(box=r['box'],confidence=r['confidence'],note=r['note'],ref=p.name) for p in (ana/'plant-label-index').glob('ink_?.tsv') for r in rows(p)}
assert len(figs)==238 and set(figs)==set(old)
scans=sorted({r['scan'] for r in figs.values()})
locs=collections.defaultdict(list)
wk={}
for w in rows(current/'words.tsv'):
    if w['scan'] in scans:
        wk[w['word']]=w
for l in rows(current/'locations.tsv'):
    if l['scan'] in scans:
        locs[l['word']].append(l)
def candidates(i):
    if old[i]['box']=='-':return []
    b=box(old[i]['box'])
    return [w for w in wk.values() if w['scan']==figs[i]['scan'] and inside(w['box'],b)]
if __name__=='__main__':
    found=set()
    for i,r in figs.items():
        ws=candidates(i)
        found.update(w['word'] for w in ws)
        if old[i]['box']=='-':continue
        print(i,old[i]['box'], ' '.join(w['word']+'/' +w['box'].replace(' ',',') for w in ws))
    for k,w in wk.items():
        if k not in found and (int(w['segment'])>=100 or w['before']=='start' and w['after']=='end'):
            print('other',k,w['box'],w['register'])
