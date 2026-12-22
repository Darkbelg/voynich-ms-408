"""Recompute the three comparisons from registered placements and the current book."""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import product
from hashlib import sha256
import sys, json, os

D = Path(__file__).resolve().parent
T = D.parent
sys.path.insert(0,str(T))
sys.dont_write_bytecode=True
import corpus as book

def sha(path):
    return sha256(path.read_bytes()).hexdigest()

assert sha(D/'plan.md') == (D/'plan.sha256').read_text().split()[0]
inputs=[T/'corpus.py',book.VIS/'locations.tsv',T.parent/'reading-book/readings.js']
def read(p):
    inputs.append(T/p)
    return list(book.rows(T/p))
def out(name,rows):
    book.save(D/(name+'.tsv'),rows)

labels=read('labels/register.tsv')
alternates=read('labels/alternatives.tsv')
query=read('labels/queries.tsv')
vessels=read('vessels/inscriptions.tsv')
mapping=read('paired_labels/mapping.tsv')
readers=[{r['id']:r for x in group for r in read('part-'+x+'/observations.tsv')} for group in ('ace','bdf')]
assert all(len(reader)==len(labels)==238 for reader in readers)
pp=book.pages()
scans={int(r['scan']) for r in labels}
words=defaultdict(list)
for s in sorted(scans):
    for line in pp[s]:
        for m in line:
            words[m.word].append(m)

def lookup(ws):
    return [m for w in ws.split() for m in words[int(w)]]
def complete(mm):
    return bool(mm) and all(m.certain for m in mm)
def starts(mm):
    return int(mm[0].base=='G87') if mm and mm[0].certain else ''
def anywhere(mm):
    return int(any(m.base=='G87' for m in mm)) if complete(mm) else ''
def join(a):
    return ' '.join(map(str,a))
def metadata(mm):
    return dict(words=join(dict.fromkeys(m.word for m in mm)),
            ink=book.addr(mm),box=book.boxes(mm) if mm else '',complete=int(complete(mm)),
            starts=starts(mm),anywhere=anywhere(mm))
def fid(i):
    return f'F{i:03}'
def primary(i):
    return reg[fid(i)]
def marks(i):
    return lookup(primary(i)['words'])

reg={r['id']:r for r in labels}
shared=Counter(w for r in labels for w in r['words'].split())
details=[]
for d in labels:
    key=d['id']
    mm=lookup(d['words'])
    a,b=[r[key]['class'] for r in readers]
    assert set(int(x) for x in d['ink'].split())=={m.ink for m in mm},key
    d.update(first=a,second=b,agreed=a if a==b else '-',unique=int(all(shared[w]==1 for w in d['words'].split())))
    details.append(dict(id=key,scan=d['scan'],folio=d['folio'],drawing=d['box'],first=a,second=b,agreed=d['agreed'],
                        status=d['status'],unique=d['unique'],label=d['label_id'],alternatives=d['alternatives'],**metadata(mm)))
out('captions',details)
def eligible(i,placement):
    r=primary(i)
    return r['unique'] and complete(marks(i)) and (r['status']=='clear' or
          (placement=='assigned' and r['status']=='uncertain'))
def ratio(ids,fn):
    return f'{sum(fn(marks(i)) for i in ids)}/{len(ids)}' if ids else '-'

cases=[(140,143),(177,180),(191,195),(95,102)]
results=[]
for who,placement,fn in product(('agreed','first','second'),('clear','assigned'),(starts,anywhere)):
    for lo,hi in cases+[(1,241)]:
        ids=[i for i in range(lo,hi+1) if fid(i) in reg and eligible(i,placement)]
        groups={t:[i for i in ids if primary(i)[who]==t] for t in ('both','blade','root')}
        results.append(dict(row=f'{lo}-{hi}',reader=who,placement=placement,rule=fn.__name__,
               **{t:ratio(g,fn) for t,g in groups.items()},**{t+'_ids':join(g) for t,g in groups.items()}))
out('contrast',results)
def variants(i):
    d=primary(i)
    yield d
    for alt in alternates:
        if fid(i) in alt['drawings'].split() and alt['words']:
            yield alt

def detail(mm):
    return [(m.strict,m.after,m.trial) for m in mm]
pairs=[]
for i,j in product(range(126,131),range(191,196)):
    for a,b in product(variants(i),variants(j)):
        x,y=map(lookup,(a['words'],b['words']))
        ok=complete(x) and complete(y)
        swap=starts(x)==1 and starts(y)==0
        matches=swap and len(y)>=3 and book.seq(x[1:],False)==book.seq(y,False)
        pairs.append(dict(left=i,right=j,aligned=int((i,j) in [(127,192),(128,194),(129,191)]),
              primary=int(a is primary(i) and b is primary(j)),a=a['label_id'],b=b['label_id'],
              ink_a=book.addr(x),ink_b=book.addr(y),first_a=starts(x),first_b=starts(y),complete=int(ok),
              switch=int(swap) if ok else '',base=int(matches) if ok else '',
              strict=int(matches and detail(x[1:])==detail(y)) if ok else ''))
out('reordered',pairs)

suppressed={int(w) for r in query for w in r['words'].split()} | {int(v['run']) for v in vessels if v['run']}
blocks=[]
indexed=[]
for v in [20,21,23,24,25,26]:
    key=f'V{v:02}'
    b,=[x for x in mapping if int(x['vessel'])==v]
    s=int(b['scan'])
    jar,=[x for x in vessels if x['site']=='enclosed' and x['vessel']==key]
    a=lookup(jar['run'])
    runs=[u for l in pp[s] if l[0].kind=='line' and int(b['first'])<=l[0].line<=int(b['last'])
          for u in book.units([l]) if u[0].word not in suppressed]
    clean=[u for u in runs if complete(u)]
    blocks.append(dict(vessel=key,scan=s,panel=b['panel'],first=b['first'],last=b['last'],
           inside=jar['run'],inside_start=starts(a),inside_complete=int(complete(a)),prose_runs=len(runs),
           complete_runs=len(clean),start_count=sum(starts(u) for u in clean),
           proportion=round(sum(starts(u) for u in clean)/len(clean),4),
           known_starts=sum(u[0].certain for u in runs),known_rings=sum(starts(u)==1 for u in runs)))
    for u in [a]+runs:
        indexed.append(dict(vessel=key,scan=s,panel=b['panel'],role='enclosed' if u is a else 'line',line=u[0].line,**metadata(u)))
out('blocks',blocks)
out('runs',indexed)
selected={w for r in details+indexed+alternates for w in r['words'].split()}
with (D/'marks.jsonl').open('w') as f:
    for w in sorted(selected,key=int):
        for m in lookup(w):
            f.write(json.dumps({k:getattr(m,k) for k in m.__slots__},separators=(',',':'))+'\n')
assert sha(D/'followup.md')==(D/'followup.sha256').read_text().split()[0]
follow=[]
for placement in ('clear','assigned'):
    ids=[int(k[1:]) for k,r in reg.items() if r['unique'] and (r['status']=='clear' or
          (placement=='assigned' and r['status']=='uncertain'))]
    ids=[i for i in ids if len(marks(i))>=2 and complete(marks(i)[:2])]
    for s in sorted(scans):
        gg={t:[i for i in ids if primary(i)['agreed']==t and int(primary(i)['scan'])==s]
            for t in ('both','blade','root')}
        for t,g in gg.items():
            hits=[i for i in g if book.seq(marks(i)[:2],False)==('G64','G57')]
            follow.append(dict(placement=placement,scan=s,sample='discovery' if s in [175,176] else 'other',
                compared=int(bool(gg['both'] and gg['root'])),part=t,n=len(g),hits=len(hits),
                hit_ids=join(hits),ids=join(g)))
out('opening',follow)

# Exploratory. Is F069 a plausible independent first unit inside F022?
windows=[]
win_ink={}
for n in [5,8]:
    q=book.seq(marks(22)[:n])
    assert n!=5 or q==book.seq(marks(69))==book.seq(marks(98)[:5])
    for s,ll in pp.items():
        for l in ll:
            for i in range(len(l)-n+1):
                if l[i].strict!=q[0]:continue
                mm=l[i:i+n]
                if not complete(mm) or book.seq(mm)!=q:continue
                for m in mm:win_ink[m.scan,m.ink,m.part]=m
                windows.append(dict(n=n,scan=s,line=mm[0].line,kind=mm[0].kind,
                    gap_after_three=mm[3].box[0]-mm[2].box[2],index_before=int(mm[0].before),index_after=int(mm[-1].after),
                    index_internal=join(k for k,m in enumerate(mm[:-1],1) if m.after),
                    trial_before='start' if not i else l[i-1].trial,trial_after=mm[-1].trial,
                    trial_internal=join(k for k,m in enumerate(mm[:-1],1) if m.trial!='none'),**metadata(mm)))
out('windows',windows)
with (D/'marks.jsonl').open('a') as f:
    for m in win_ink.values():
        if m.scan not in scans or str(m.word) not in selected:
            f.write(json.dumps({k:getattr(m,k) for k in m.__slots__},separators=(',',':'))+'\n')
assert len([r for r in results if r['row']=='140-143'])==12
assert len(pairs)==72 and sum(r['primary'] for r in pairs)==25
assert sum(r['primary'] and r['aligned'] for r in pairs)==3
assert len({r['words'] for r in indexed})==len(indexed)


scans |= {w["scan"] for w in windows}
sources=read('../dictionary/10-review/corpus/sources.csv')
photos=[]
for row in sources:
    if int(row['order']) not in scans:continue
    path=book.ROOT/row['file']
    assert sha(path)==row['sha256']
    photos.append(dict(row,file=os.path.relpath(path,D)))
assert len(photos)==len(scans)
out('photos',photos)
with (D/'inputs.sha256').open('w') as f:
    for path in inputs:f.write(sha(path)+'  '+os.path.relpath(path,D)+'\n')

