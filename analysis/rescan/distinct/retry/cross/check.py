"""Look for paired references in the pools and zodiac, under P7."""
from pathlib import Path
import csv, io, json, hashlib, subprocess
from collections import defaultdict
from itertools import combinations
from fractions import Fraction
here=Path(__file__).resolve().parent
a=here.parents[3]
d=a/'dictionary/10-review/visual/symbols/current'
inv=a/'rescan/shared/inventory.cjs'
inputs={inv,a/'parallel/inventory.cjs',a/'parallel/viewer.js'}
def read(p):
    inputs.add(p)
    with p.open(encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter=',' if p.suffix=='.csv' else '\t')
def save(n,h,rows):
    with (here/(n+'.tsv')).open('w',newline='') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(h.split())
        writer.writerows(rows)
def j(s):return ' '.join(map(str,s))
def base(k):return tuple(m[:2] for m in k)
def firm(w):return wd[w]['before'] in ('clear','start') and wd[w]['after'] in ('clear','end')
def ink(w):return j(m[1]+('.'+m[5] if m[5] else '') for m in marks[w])
def combine(ws):return tuple(m for w in ws for m in forms[w]) if ws and all(w in forms for w in ws) else ()
def eligible(w,mode):return w in forms and (mode!='firm' or firm(w))
def key(w,mode):return fine[w] if mode=='details' else forms[w]
raw=subprocess.check_output(['node',inv],text=True)
marks=defaultdict(list)
for m in csv.reader(io.StringIO(raw),delimiter='\t',quoting=csv.QUOTE_NONE):marks[m[2]].append(m)
wd={r['word']:r for r in read(d/'words.tsv') if r['word'] in marks and r['register']=='leaf' and int(r['segment'])<900}
held={r['word'] for r in read(d/'held.tsv')}
codes={r['code'] for r in read(d/'key.tsv')}
loc=defaultdict(list)
for r in read(d/'locations.tsv'):
    if r['word'] in wd: loc[r['word']].append(r)
fine={}
for w,r in wd.items():
    if r['status']!='comparable':continue
    ms=marks[w]
    assert w not in held and len(ms)==len(loc[w]) and [m[1] for m in ms]==r['ink'].split()
    for m,z in zip(ms,loc[w]):
        assert m[6]=='form' and m[7] in codes and m[12]=='0'
        assert [m[1],m[4],m[5],*m[7:12]]==[z[q] for q in 'ink panels part code slants variant return_variant contact'.split()]
    fine[w]=tuple(tuple(m[7:12]) for m in ms)
forms={w:base(k) for w,k in fine.items()}
reg={r['id']:r for r in read(a/'translation/labels/large.tsv')}
caps={r['id']:r['words'] for r in read(a/'translation/labels/register.tsv') if r['status']=='clear' and reg[r['id']]['search']=='known' and r['words'] in fine}
p7={'F058','F069','F081','F101','F224'}
assert len(caps)==87 and p7<=set(caps)
patterns=defaultdict(list)
for n,w in caps.items():patterns[forms[w]].append(n)
extended=defaultdict(list)
for k,ns in patterns.items():
    for n in ns:extended[k+(('G75',''),)].append(n)
labels={r['position']:r['runs'].split() for r in read(a/'reference-plan/third/zodiac/labels.tsv')}
figref={w:p for p,ws in labels.items() for w in ws}
bull=[r for r in read(a/'grounding/zodiac130/runs.tsv') if r['role']=='ring']
wheel=defaultdict(list)
for r in read(a.parent/'inventory/panels.csv'):
    s=int(r['scan'])
    if 127<=s<=154:wheel[s].append(r['panel'])
pools=[str(x) for x in range(135,155)]
zwheels=[n for s in range(127,135) for n in wheel[s]]
assert len(zwheels)==12
page={}
for w,r in wd.items():
    s=int(r['scan'])
    if 135<=s<=154:page[w]=str(s)
    if 127<=s<=134:
        ps=marks[w][0][4]
        if ',' in ps:continue # no unique assignment
        page[w]=wheel[s][max(int(ps)-1,0)]
        if w in figref:assert page[w]==figref[w].split('-')[0], (w,page[w],figref[w])
print('caption types',len(patterns),'ambiguities',[(w,marks[w][0][4]) for w in wd if 127<=int(wd[w]['scan'])<=134 and w not in page][:8])
def cap_detail(k,w):
    return any(fine[w][:len(k)]==fine[caps[n]] for n in patterns[k])
hits=[]
for w,p in page.items():
    if w not in forms:continue
    k=forms[w]
    for e,ns in [(False,patterns.get(k,[])),(True,extended.get(k,[]))]:
        if not ns:continue
        origin=k[:-1] if e else k
        role=(figref.get(w) or ('bull ring' if w in {r['word'] for r in bull} else 'other')) if p in zwheels else 'row' if marks[w][0][3] else 'unmapped'
        hits.append((origin,w,p,e,cap_detail(origin,w),role))
save('sites','captions appended_G75 details firm panel scan role row run ink box before after aliases',(
    (j(patterns[k]),int(e),int(det),int(firm(w)),p,wd[w]['scan'],role,marks[w][0][3],w,ink(w),wd[w]['box'],wd[w]['before'],wd[w]['after'],j(r['aliases'].replace(' ','+') or '-' for r in loc[w])) for k,w,p,e,det,role in hits))
pairs=[]
counts=[]
for mode in ('whole','firm','details','longer'):
    keep=[(k,w,p) for k,w,p,e,det,role in hits if (mode=='longer' or not e) and (mode!='firm' or firm(w)) and (mode!='details' or det)]
    poolsites=defaultdict(list)
    zsites=defaultdict(list)
    for k,w,p in keep:(zsites if p in zwheels else poolsites)[k].append(w)
    common=sorted(set(poolsites)&set(zsites))
    if mode=='whole':
        # Post hoc check for unequal frequencies. Keep caps at or below the two
        # study maxima. Do not treat this selected subset as a probability.
        rare={j(patterns[k]) for k in common if len(poolsites[k])<=3 and len(zsites[k])<=2}
        save('coverage','captions length zodiac_occurrences pool_occurrences zodiac_panels pool_pages rare',
             ((j(patterns[k]),len(k),len(zsites[k]),len(poolsites[k]),j(sorted(page[w] for w in zsites[k])),
               j(sorted(page[w] for w in poolsites[k])),int(j(patterns[k]) in rare)) for k in common))
    for k,l in combinations(common,2):
        def joint(group,fn):
            return sorted({fn(u) for u in group[k] for v in group[l] if u!=v and fn(u) and fn(u)==fn(v)})
        def row(w):return page[w]+'-'+marks[w][0][3] if marks[w][0][3] else ''
        same_pool=joint(poolsites,page.get)
        same_row=joint(poolsites,row)
        zscan=joint(zsites,lambda w:wd[w]['scan'])
        zp=joint(zsites,page.get)
        pairs.append((mode,j(patterns[k]),j(patterns[l]),j(same_pool),j(same_row),j(zscan),j(zp)))
    allpairs=[r for r in pairs if r[0]==mode]
    counts.append((mode,len(poolsites),len(zsites),len(common),len(allpairs),*(sum(bool(r[3] and r[col]) for r in allpairs) for col in [3,4,5,6]),sum(bool(r[4] and r[6]) for r in allpairs)))
save('pairs','mode captions_a captions_b shared_pool shared_pool_row shared_zodiac_scan shared_wheel',pairs)
save('rare','mode captions_a captions_b shared_pool shared_pool_row shared_zodiac_scan shared_wheel',
     [r for r in pairs if r[0]=='whole' and r[1] in rare and r[2] in rare])
save('counts','mode in_pool in_zodiac both pairs same_pool same_pool_row same_pool_and_scan same_pool_and_wheel same_row_and_wheel',counts)
print(counts)
# Outside the triggering matches, can vocabulary tell the target wheels apart?
test=[('Pisces_Gemini',['70v2','72r2'],['144']),('pale',['71v'],['144','146','149']),('red',['72r1'],['144','146','149']),('both_bulls',['71v','72r1'],['144','146','149'])]
sc=[]
ranks=[]
shared=[]
for mode in ('whole','firm','details'):
    dct=defaultdict(lambda:defaultdict(list))
    for w,p in page.items():
        if eligible(w,mode) and len(forms[w])>=4 and forms[w] not in patterns and forms[w] not in extended:
            dct[p][key(w,mode)].append(w)
    rank={}
    for z in zwheels:
        sim={}
        for p in pools:
            a1,a2=dct[z],dct[p]
            inter=set(a1)&set(a2)
            union=set(a1)|set(a2)
            sim[p]=Fraction(len(inter),len(union))
            if mode=='whole':
                for k in sorted(inter):
                    shared.append((z,p,len(k),j(a1[k]),j(a2[k]),' / '.join(ink(w) for w in a1[k]),' / '.join(ink(w) for w in a2[k])))
        for p,v in sim.items():
            first=1+sum(s>v for s in sim.values())
            last=sum(s>=v for s in sim.values())
            rank[z,p]=Fraction(first+last,2)
            sc.append((mode,z,p,len(dct[z]),len(dct[p]),len(set(dct[z])&set(dct[p])),round(float(v),6),first,last))
    for rule,zs,expected in test:
        def score(ps):return sum(rank[z,p] for p in ps for z in zs)/(len(zs)*len(ps))
        true=score(expected)
        control=[score(ps) for ps in combinations(pools,len(expected))]
        ranks.append((mode,rule,j(expected),j(float(rank[z,p]) for z in zs for p in expected),round(float(true),3),sum(x<=true for x in control),len(control)))
save('other-words','wheel pool length wheel_runs pool_runs wheel_ink pool_ink',shared)
save('scores','mode wheel pool wheel_types pool_types intersection jaccard first_rank last_rank',sc)
save('ranks','mode source predicted_scans ranks_by_wheel average_rank equal_or_better comparisons',ranks)
print(ranks[:4])
# Immediate neighbours. Physical row order for prose, ring order for both bulls.
layout=a/'parallel/lines/map.js'
inputs.add(layout)
rows=json.loads(layout.read_text().removeprefix('const lineMap=').rstrip(';\n'))
poolrows={str(w):list(map(str,ws)) for s in pools for ws in rows[s]['rows'].values() for w in ws}
def around(group,w):
    i=group.index(w)
    return [[group[i-1]] if i else [],[group[i+1]] if i+1<len(group) else []]
nb=[]
for n in ('F058','F101'):
    for k,w,p,e,det,role in hits:
        if n not in patterns[k]:continue
        if p in zwheels and w in figref:
            pos=figref[w]
            side,i=pos.rsplit('-',1)
            neigh=[labels.get(side+'-'+str(int(i)+change),[]) for change in (-1,1)]
        elif p in zwheels:
            ring=[r['word'] for r in bull if r['panel']==marks[w][0][4]]
            assert w in ring
            neigh=around(ring,w)
        else:
            assert w in poolrows
            neigh=around(poolrows[w],w)
        for side,ws in zip(('before','after'),neigh):
            nb.append((n,p,w,side,j(ws),j(ink(v) for v in ws),int(bool(combine(ws))),combine(ws)))
save('neighbours','caption panel run side neighbours adjacent_ink known equals_across_sections',(
    [*r[:-1],j(v[2]+'-'+v[3] for v in nb if (v[1] in pools)!=(r[1] in pools) and r[0]==v[0] and r[-1] and r[-1]==v[-1])] for r in nb))
save('inputs','path sha256',[(p.relative_to(a.parent),hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(inputs)])
