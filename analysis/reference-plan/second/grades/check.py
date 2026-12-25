"""One fixed historical contrast, tested using book run boundaries."""
import csv, json, subprocess, hashlib
from collections import defaultdict, Counter
from pathlib import Path
from itertools import product, pairwise

HERE=Path(__file__).resolve().parent
A=HERE.parents[2]
CUR=A/'dictionary/10-review/visual/symbols/current'
def rows(f,sep='\t'):
    with f.open() as stream:
        yield from csv.DictReader(stream,delimiter=sep)
def selected(file,n):
    for r in rows(CUR/file):
        if int(r['scan'])>n:break
        if int(r['scan'])==n:yield r
def table(filename,header,items):
    with (HERE/filename).open('w',newline='') as stream:
        out=csv.writer(stream,delimiter='\t',lineterminator='\n')
        out.writerow(header.split())
        out.writerows(items)

codes={r['code'] for r in rows(CUR/'key.tsv')}
outside={int(r['ink']) for r in rows(A/'parallel/outside.csv',',')}
runs={}
marks=defaultdict(list)
windows,summary,detail=[],[],[]
def shape(w,strict=False):
    if strict:
        return tuple((m['code'],m.get('variant'),m.get('slants'),m.get('returnVariant'),m.get('contact')) for m in marks[w])
    return tuple(m['code'] for m in marks[w])
def firm(w):return all(not runs[w][e].startswith('possible') for e in ('before','after'))
def ink(w):return marks[w][0]['id']
def scan(n):
    words={int(r['word']):r for r in selected('words.tsv',n)}
    current=iter(selected('locations.tsv',n))
    held={int(r['ink']) for r in selected('held.tsv',n)}
    ids={}
    with subprocess.Popen(['node',A/'parallel/inventory.cjs',str(n)],stdout=subprocess.PIPE) as p:
        for record in p.stdout:
            m=json.loads(record)
            row=next(current)
            w=m['word']
            assert (int(row['ink']),row['code'],row['variant'],int(row['word']),row['status'])==(
                m['id'],m['code'] or '',m['variant'] or '',w,m['status'])
            assert not outside.intersection([m['id'],*m['aliases']])
            if words[w]['status']=='comparable':
                assert m['code'] in codes and not (m['feature'] or m['tentative'] or m['id'] in held)
            marks[w].append(m)
            ids[w]=True
        assert p.wait()==0 and next(current,None) is None
    runs.update(words)
    def loc(w):return (words[w]['segment'],marks[w][0]['line'])
    def opened(w):return loc(w)[1] in (1,2,3) and all(m['line']==loc(w)[1] for m in marks[w])
    def ok(w):return opened(w) and words[w]['status']=='comparable'
    singles=[w for w in ids if ok(w)]
    pairs=[(u,v) for u,v in pairwise(ids) if ok(u) and ok(v) and loc(u)==loc(v)]
    folio=words[singles[0]]['folio']
    for w in ids:
        if not opened(w):continue
        row=words[w]
        windows.append([n,folio,loc(w)[1],row['segment'],w,ink(w),marks[w][-1]['id'],row['box'],row['before'],row['after'],row['status'],
                        row['details'],row['original_ink']])
    for y in (1,2,3):
        summary.append([n,folio,y,sum(opened(w) and loc(w)[1]==y for w in ids),sum(loc(w)[1]==y for w in singles),
                        sum(loc(u)[1]==y for u,v in pairs),sum(loc(u)[1]==y and firm(u) and firm(v) for u,v in pairs)])
    return singles,pairs

a,p=scan(74)
b,q=scan(93)
common=set(map(shape,a)) & set(map(shape,b))
overlap=[(u,v,r,s) for (u,v),(r,s) in product(p,q) if shape(v)==shape(s)]
candidates=defaultdict(list)
for u,v,r,s in overlap:
    if shape(u)!=shape(r): candidates[shape(v)].append((u,v,r,s))
def certain(c):
    return shape(c[1],True)==shape(c[3],True) and all(firm(w) for w in c)
print("Shared complete runs, shared eligible second runs, candidates, firm detailed candidates",
      len(common),len({shape(c[1]) for c in overlap}),len(candidates),sum(any(map(certain,cs)) for cs in candidates.values()))
table('selection.tsv','candidate first74 second74 first93 second93 firm_details',
      ([i,ink(u),ink(v),ink(r),ink(s),int(certain((u,v,r,s)))] for i,cs in enumerate(candidates.values(),1) for u,v,r,s in cs))
table('shared.tsv','first_ink74 first_ink93',
      ([ink(u),ink(v)] for u,v in product(a,b) if shape(u)==shape(v)))
print('frozen selection sha256',hashlib.sha256((HERE/'selection.tsv').read_bytes()).hexdigest(),flush=True)
if candidates:
    c,pp=scan(168)
    d,qq=scan(6)
    for i,(tag,cs) in enumerate(candidates.items(),1):
        yes=[v for u,v in pp if shape(v)==tag and any(shape(u) not in (shape(t[0]),shape(t[2])) for t in cs)]
        no=[v for u,v in qq if shape(v)==tag]
        def hits(ws):return ' '.join(str(ink(w)) for w in ws if shape(w)==tag)
        detail.append([i,hits(yes),hits(no),hits(c),hits(d),int(bool(yes) and not no)])
    print('candidates tested, passing',len(detail),sum(v[-1] for v in detail))
else:
    print('No candidate. Comparison scans left unopened.')
table('predictions.tsv','candidate predicted168 veto6 all168 all6 passes',detail)
table('availability.tsv','scan folio row complete_runs comparable_runs adjacent_pairs firm_pairs',summary)
table('windows.tsv','scan folio row segment word first last box before after status details original_ink',windows)
# Group metadata per ink location, including the complete G13 slant counts.
table('details.tsv','scan folio row segment word ink aliases split_part code variant slants return_variant contact tentative box',
      ([scan_id,folio,y,segment,w,m['id'],' '.join(map(str,m['aliases'])),m['part'],m['code'],m.get('variant'),
        m.get('slants'),m.get('returnVariant'),m.get('contact'),int(m['tentative']),' '.join(map(str,m['box']))]
       for scan_id,folio,y,segment,w,*_ in windows for m in marks[w]))
