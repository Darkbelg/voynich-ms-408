"""Look up the five conditional names and compare enclosed inscriptions and captions."""
import csv, io, subprocess, hashlib
from collections import defaultdict, Counter
from pathlib import Path
from itertools import product, permutations

here=Path(__file__).resolve().parent
a=here.parents[2]
s=a/'rescan/shared'
d=a/'dictionary/10-review/visual/symbols/current'
t=a/'translation'
inputs={s/'inventory.cjs',a/'parallel/inventory.cjs',a/'parallel/viewer.js'}
def read(p):
    inputs.add(p)
    with p.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def save(file,keys,rows):
    with (here/(file+'.tsv')).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(keys.split())
        w.writerows(rows)
def j(xs):
    return ' '.join(map(str,xs))
def one(m):
    return m[1]+('.'+m[5] if m[5] else '')
def ink(mm):
    return j(one(m) for m in mm)
def box(mm):
    return j(op(int(m[i]) for m in mm) for i,op in enumerate((min,min,max,max),14))
def shape(m):
    return (m[7],m[8]) if m[6]=='form' and m[12]=='0' and m[13]!='?' else None
def forms(mm):
    return tuple(map(shape,mm))
def full(mm):
    return tuple(tuple(m[7:12]) for m in mm)
def approved(mm):
    return bool(mm) and all(forms(mm))
def runs(mm):
    return j(dict.fromkeys(m[2] for m in mm))
def words(mm):
    return [m for w in mm.split() for m in marks[w]]
def bounds(mm):
    i,b=mm[0],mm[-1]
    l=book[i[2]]['before'] if i==marks[i[2]][0] else 'inside'
    r=book[b[2]]['after'] if b==marks[b[2]][-1] else 'inside'
    return l,r
def fit(mm):
    l,r=bounds(mm)
    return 'inside' if 'inside' in (l,r) else 'whole' if mm[0][2]==mm[-1][2] else 'several'
def namehit(mm):
    return ','.join(names[k] for k in names if any(forms(mm[i:i+len(k)])==k for i in range(len(mm)-len(k)+1)))

marks=defaultdict(list)
raw=subprocess.check_output(['node',s/'inventory.cjs'],text=True)
for m in csv.reader(io.StringIO(raw),delimiter='\t',quoting=csv.QUOTE_NONE):
    marks[m[2]].append(m)
panels={(r['scan'],r['panel']):r['folio'] for r in read(s/'panels.tsv') if r['section']=='H'}
book={r['word']:r for r in read(d/'words.tsv') if r['register']=='leaf' and int(r['segment'])<900 and marks[r['word']]}
codes={r['code'] for r in read(d/'key.tsv')}
held={r['word'] for r in read(d/'held.tsv')}
loc=defaultdict(list)
for z in read(d/'locations.tsv'):
    if z['word'] in book:loc[z['word']].append(z)
for w,r in book.items():
    mm=marks[w]
    assert len(mm)==len(loc[w]),(w,len(mm),len(loc[w]))
    assert [m[1] for m in mm]==r['ink'].split() or 'set aside' in r['status'],w
    if r['status']=='comparable':
        assert w not in held and approved(mm) and all(m[7] in codes for m in mm)
    for m,z in zip(mm,loc[w]):
        assert [m[1],m[4],m[5]]==[z['ink'],z['panels'],z['part']]
        if shape(m):
            assert m[7:12]==[z[k] for k in ['code','slants','variant','return_variant','contact']]
figs={r['id']:r for r in read(t/'labels/register.tsv')}
caps={i:words(r['words']) for i,r in figs.items() if r['status']=='clear' and r['words'] and
      all(w in book and book[w]['status']=='comparable' for w in r['words'].split())}
vess={r['vessel']:r['drawings'].split() for r in read(t/'vessels/vessels.tsv')}
vwords=read(t/'vessels/inscriptions.tsv')
keys={r['drawing']:r for r in read(here/'../trace/captions.tsv') if r['anchor_run']}
names={forms(caps[i]):i for i in keys}
assert len(names)==5
prefix={r['run']:marks[r['run']][:6] for r in vwords if r['site']=='enclosed' and len(marks[r['run']])>=6 and approved(marks[r['run']][:6])}
origin={r['run']:r['vessel'] for r in vwords if r['run'] in prefix}
assert '17610101' in prefix
queries=dict(prefix,**{i:mm for i,mm in caps.items() if len(mm)>=4})
by_key=defaultdict(list)
for i,mm in queries.items():by_key[forms(mm)].append(i)
hits=defaultdict(lambda:defaultdict(list))
stream=[]
out=[]
last=None
ext=[]
for w,r in book.items():
    mm=marks[w]
    page=panels.get((r['scan'],mm[0][4]))
    for k,i in names.items():
        if len(mm)==len(k)+1 and forms(mm[:-1])==k:
            ext.append([i,r['folio'],w,ink(mm),box(mm),*bounds(mm),mm[-1][7] if shape(mm[-1]) else 'open',r['status']])
    for m in mm:
        here_seg=(m[0],m[4],r['segment'])
        if last!=here_seg or (stream and int(m[14])-int(stream[-1][16])>150):stream=[]
        last=here_seg
        if not shape(m):
            stream=[]
            continue
        stream=(stream+[m])[-max(map(len,by_key)):]
        for n in range(4,len(stream)+1):
            q=stream[-n:]
            k=forms(q)
            if k not in by_key: continue
            if page:
                for i in by_key[k]:hits[i][page].append(q)
            if k in names:
                i=names[k]
                out.append([i,keys[i]['predicted_panel'],page or r['folio'],m[0],m[4],m[3],r['segment'],runs(q),
                            ink(q),box(q),fit(q),*bounds(q),int(full(q)==full(caps[i])),
                            int(full(q)==full(marks[keys[i]['anchor_run']])),j(z['aliases'].replace(' ','+') or '-' for v in q for z in loc[v[2]] if z['ink']==v[1] and z['part']==v[5])])
save('windows','name assigned_panel folio scan panel line segment runs ink box extent before after caption_details plant_details aliases',out)
save('extensions','name folio run ink box before after extra status',ext)
print('inscriptions',len(prefix),origin,'clear',len(caps),'at least four',len(queries)-len(prefix))
print('all sites',len(out),Counter((r[0],r[10]) for r in out))
print('extensions',len(ext),Counter((r[0],r[-2]) for r in ext))
def disjoint(*seqs):
    return len(set(one(m) for q in seqs for m in q))==sum(map(len,seqs))
def ok(i,q,mode):
    if mode=='loose':return True
    if mode=='whole':return fit(q)=='whole'
    if mode=='detail':return full(q)==full(queries[i])
    if mode=='edges':return 'inside' not in bounds(q)
    if mode=='divisions':
        return 'inside' not in bounds(q) and [x[2]==y[2] for x,y in zip(q,q[1:])]==[x[2]==y[2] for x,y in zip(queries[i],queries[i][1:])]
    raise KeyError(mode)
def scan_pairs(v,target,mode):
    A=[i for i in vess[target] if i in queries]
    for f,vs in hits[v].items():
        for i in A:
            if len(caps[i])<6 or forms(caps[i])==forms(prefix[v]): continue
            for x,y in product(vs,hits[i].get(f,[])):
                if not disjoint(x,y) or not (ok(i,y,mode) and ok(v,x,mode)):continue
                third=[(b,z) for b in A if forms(caps[b]) not in (forms(caps[i]),forms(prefix[v])) for z in hits[b].get(f,[]) if ok(b,z,mode) and disjoint(x,y,z)]
                yield [mode,v,origin[v],target,f,i,ink(x),ink(y),fit(x),fit(y),j(b for b,z in third),' / '.join(ink(z) for b,z in third)]
tests=[]
cases=[]
controls=[]
for mode in ('whole','divisions','edges','detail','loose'):
    for v in prefix:
        for target in vess:
            pairs=list(scan_pairs(v,target,mode))
            if target==origin[v]:cases.extend(pairs)
            controls.append([mode,v,origin[v],target,int(target==origin[v]),sum(i in queries and len(caps[i])>=6 for i in vess[target]),len({r[4] for r in pairs}),len({r[4] for r in pairs if r[-2]})])
    for own in (1,0):
        pool=[z for z in controls if z[0]==mode and z[4]==own and z[5]]
        tests.append([mode,own,len(pool),sum(bool(z[-2]) for z in pool),sum(z[-2] for z in pool),sum(bool(z[-1]) for z in pool),sum(z[-1] for z in pool)])
save('pairs','mode run vessel band panel caption vessel_ink caption_ink vessel_extent caption_extent third third_ink',cases)
save('controls','mode run vessel band own six_plus panels_pair panels_triple',controls)
save('summary','mode own eligible_pairings pair_found pair_panels triple_found triple_panels',tests)
print(*tests,sep='\n')
save('panel-hits','query panel runs ink box extent before after same_details',([i,f,runs(q),ink(q),box(q),fit(q),*bounds(q),int(ok(i,q,'detail'))] for i in queries for f,qs in hits[i].items() for q in qs))
save('inputs','path sha256',[(p.resolve().relative_to(a.parent),hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(inputs)])
# Follow-up after inspection. Compare incidence of additions to other known single-run labels.
baseline=defaultdict(list)
for i,mm in caps.items():
    if len(mm)>=4 and len(mm)<=6 and len(runs(mm).split())==1:
        baseline[forms(mm)].append(i)
longer=defaultdict(set)
for w in book:
    q=marks[w]
    if len(q) in (5,6,7) and approved(q) and forms(q[:-1]) in baseline:
        longer[forms(q[:-1])].add((forms(q),w))
save('other-extensions','captions positions longer_types ending_G75 runs',(
    (j(v),len(k),len(set(x for x,w in longer[k])),int(any(x[-1][0]=='G75' for x,w in longer[k])),j(sorted(w for x,w in longer[k]))) for k,v in baseline.items()))
print('controls',len(baseline),sum(bool(longer[k]) for k in baseline),sum(any(x[-1][0]=='G75' for x,w in longer[k]) for k in baseline))
# Sensitivity to treating the same drawing's caption as spanning a stalk.
tab=[]
for k,i in names.items():
    for source in [r for r in vwords if r['run']] + [dict(run=r['words'],vessel=v+' '+f) for v,ids in vess.items() for f in ids if f in caps for r in [figs[f]]]:
        q=words(source['run'])
        if forms(q)[:len(k)]==k:
            tab.append([i,source['vessel'],source['run'],ink(q),len(q)-len(k),j((m[7] if shape(m) else 'open') for m in q[len(k):])])
save('band-starts','name vessel_and_drawing source_runs ink added extra',tab)
print(tab)
