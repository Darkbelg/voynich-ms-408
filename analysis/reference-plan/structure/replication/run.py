from collections import Counter, defaultdict
from pathlib import Path
from statistics import median
from fractions import Fraction
from itertools import groupby
import sys, csv, json, math, hashlib, datetime
D=Path(__file__).parent
sample=sys.argv[1]
def write(name,obj):
    (D/name).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
def rows(name):
    with open(name) as f:
        yield from csv.DictReader(f,delimiter='\t')
def shape(p):
    if p['status']!='form' or p['feature'] or p['tentative']:return None
    v=p['variant'] or p['code']
    if p['code']=='G13':v+='.'+str(p['slants'])
    for k in ('returnVariant','contact'):
        if p.get(k):v+='.'+p[k]
    return v
def bbox(locs):
    return [f(q['box'][i] for p in locs for q in p['parts']) for i,f in enumerate((min,min,max,max))]
if sample=='check':
    target=tuple(json.loads((D/'freeze.json').read_text())['target'])
    print('frozen',target)
scans=list(range(183,195)) if sample=='fit' else [*range(195,202),204,205]
M=json.loads(Path('analysis/parallel/lines/map.js').read_text().removeprefix('const lineMap=').strip(';\n'))
W=defaultdict(list)
marks=list(map(json.loads,open(D/(sample+'.jsonl'))))
for k,L in groupby(marks,key=lambda p:p['id']):
    ps=list(L)
    if ps[0]['status'] in {'folio','separate'}:continue
    values=[shape(p) for p in ps]
    W[ps[0]['word']].append(dict(id=k,parts=ps,value='+'.join(values) if all(values) else None))
R={};widths={}
for s in scans:
    names=M[str(s)]['rows']
    face=[]
    for i,words in names.items():
        locs=R[s,int(i)]=[p for w in words for p in W[w]]
        assert locs
        for p in locs:
            assert all(q['line'] in (None,int(i)) for q in p['parts'])
        face.append(bbox(locs))
    widths[s]=sorted(r[2] for r in face)[math.ceil(.9*len(face))-1]-median(r[0] for r in face)
mapped={p['id'] for row in R.values() for p in row}
print('unmapped ids from body',[p['id'] for word in W.values() for p in word if p['id'] not in mapped and p['id']//1000%1000<900])
entries=[]
for r in rows('analysis/sentences/intervals.tsv'):
    if r['rule']!='excess' or r['sample']!=sample: continue
    scan,a,b=map(int,[r['scan'],r['start'],r['end']])
    L=[R[scan,i] for i in range(a,b+1)]
    if any(p['id']==199010002 for row in L for p in row):
        print('removed',scan,a,b);continue
    entries.append((scan,a,b,r['folio'],L))
assert len(entries)==(147 if sample=='fit' else 108)
print('entries',len(entries),'rows',sum(len(t[-1]) for t in entries),'locations',sum(len(r) for t in entries for r in t[-1]))
def instances(entry,k):
    s,a,b,folio,lines=entry
    n=sum(map(len,lines));offset=0
    for j,line in enumerate(lines):
        v=[p['value'] for p in line]
        for x in range(len(v)-k+1):
            z=x+k
            seq=tuple(v[x:z])
            if None in seq:continue
            if x<13 or z+13>len(v): status='edge'
            elif None in v[x-12:x-4]+v[z+4:z+12]:status='window'
            else:status='ok'
            yield seq,(s,a,b,folio,j,x,k,n,offset,line,status)
        offset+=len(line)
def pos(case):
    s,a,b,f,j,x,k,n,offset,line,status=case
    return Fraction(2*(offset+x)+k,2*n)
def summary(case):
    s,a,b,f,j,x,k,n,offset,line,status=case
    z=x+k
    return dict(scan=s,start=a,end=b,folio=f,row=j+a,ordinal=j+1,first=line[x]['id'],last=line[z-1]['id'],span=bbox(line[x:z]),length=n,position=float(pos(case)),status=status,blocked_in_skip=[p['id'] for p in line[max(0,x-4):x]+line[z:z+4] if not p['value']])
def inks(case):return case[-2][case[5]]['id']
def windows(case):
    s,a,b,f,j,x,k,n,offset,line,status=case
    z=x+k
    return [[q['value'] for q in line[x-12:x-4]],[q['value'] for q in line[z+4:z+12]]]
def select():
    results=defaultdict(list)
    for entry in entries:
        per=defaultdict(list)
        for k in [3,4,5]:
            for seq,c in instances(entry,k):per[seq].append(c)
        for seq,occ in per.items():
            if len(occ)==1 and occ[0][-1]=='ok':results[seq].append(occ[0])
    choices=[(-len(cs),len(seq),min(map(inks,cs)),seq) for seq,cs in results.items() if min(map(pos,cs))<.5<max(map(pos,cs)) and len({c[4] for c in cs})>1]
    choices.sort()
    print('choices',len(choices),'candidate selection',choices[:8])
    target=choices[0][-1]
    cs=results[target]
    tables=[Counter(),Counter()]
    for c in cs:
        for index,w in enumerate(windows(c)):tables[index].update(w)
    vocab=sorted(set(tables[0])|set(tables[1])|{'unknown'})
    freq=[{v:1+t[v] for v in vocab} for t in tables]
    assert sum(freq[0].values())==sum(freq[1].values())==8*len(cs)+len(vocab)
    print('sides',Counter((pos(c)>.5)-(pos(c)<.5) for c in cs),'ordinals',Counter(c[4]+1 for c in cs),'partial masks',sum(bool(summary(c)['blocked_in_skip']) for c in cs))
    write('freeze.json',dict(utc=str(datetime.datetime.now(datetime.timezone.utc)),target=target,top=choices[:10],sites=list(map(summary,cs)),addone=freq,denom=sum(freq[0].values())))
    return target
if sample=='fit':target=select()
def evaluate():
    group=Counter();reals=[];controls=[];all_occ=[];k=len(target)
    for e in entries:
        sites=list(instances(e,k));occ=[c for seq,c in sites if seq==target]
        status='missing' if not occ else 'multiple' if len(occ)>1 else occ[0][-1]
        group[status]+=1
        all_occ.append([e[:4],status,list(map(summary,occ))])
        if status=='ok':reals.append(occ[0])
        if not occ:controls.extend(c for seq,c in sites if c[-1]=='ok')
    print('all occurrences',sum(len(t[2]) for t in all_occ),'entries',group)
    write(sample+'-entries.json',all_occ)
    if sample=='fit':return
    def horizontal(site):
        l,t,r,b=summary(site)['span']
        return (l+r)/2
    pairs=[];witnesses=[]
    for r in reals:
        for c in controls:
            if r[0]!=c[0] or r[4]!=c[4] or abs(r[7]-c[7])*5>r[7] or abs(pos(r)-pos(c))*10>1 or abs(horizontal(r)-horizontal(c))*10>widths[r[0]]:continue
            pairs.append((abs(pos(r)-pos(c)),inks(r),inks(c),r,c))
    used=set()
    for _,_,_,r,c in sorted(pairs):
        if r[:2] in used or c[:2] in used:continue
        used.update((r[:2],c[:2]));witnesses.append([summary(r),summary(c)])
    print('real',len(reals),'controls',len(controls),'options',len(pairs),'pairs',len(witnesses),'sides',Counter((r['position']>.5)-(r['position']<.5) for r,c in witnesses),'leaves',set(r['folio'][:-1] for r,c in witnesses))
    print('real sites',list(map(summary,reals)))
    print('pairs',witnesses)
    write('pairs.json',witnesses)
    assert len(witnesses)<30
evaluate()
