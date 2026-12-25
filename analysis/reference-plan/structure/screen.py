"""S8. Run fit first. Coverage reads the sealed selection and never scores below threshold."""
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median
import csv, hashlib, io, json, math, random, subprocess, sys
from itertools import groupby

HERE=Path(__file__).resolve().parent
A=HERE.parents[1]
P=A/'parallel'
CURRENT=A/'dictionary/10-review/visual/symbols/current'
FIT=tuple(range(183,195))
CHECK=(*range(195,202),204,205)
def read(file):
    with open(file) as stream:
        yield from csv.DictReader(stream,delimiter='\t')
def out(name,fields,rows):
    s=io.StringIO()
    w=csv.writer(s,delimiter='\t',lineterminator='\n')
    w.writerow(fields.split())
    w.writerows(rows)
    file=HERE/name
    if file.exists():
        if file.read_text()!=s.getvalue():
            raise ValueError(f'Changed result: {name}. Preserve previous files before a new analysis.')
    else:file.write_text(s.getvalue())
def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
def form(m):
    if m['status']!='form' or m['tentative'] or m['feature']:return None
    if m['code']=='G13':
        return 'G13.'+str(m['slants'])+(m.get('returnVariant') or '')+(':'+str(m['contact']) if m.get('contact') else '')
    return m['variant'] or m['code']
def site(ink,ms,held):
    ms=list(ms)
    assert all(m['word']==ms[0]['word'] for m in ms)
    shapes=[form(m) for m in ms]
    tag=None if None in shapes or ink in held else '+'.join(shapes)
    return (ink,tag,extent([m['box'] for m in ms]),ms[0]['word'])
def extent(boxes):
    return tuple(op(b[ix] for b in boxes) for ix,op in enumerate((min,min,max,max)))
def join(xs):return ' '.join(map(str,xs))
def key(t):return join(x or '?' for x in t)
def intervals(mode):
    scans=FIT if mode=='fit' else CHECK
    data=subprocess.check_output(['node',P/'inventory.cjs','--mode','forms',*map(str,scans)])
    words=defaultdict(list)
    for m in map(json.loads,data.splitlines()):
        words[m['word']].append(m)
    held={int(r['ink']) for r in read(CURRENT/'held.tsv') if int(r['scan']) in scans}
    layout=json.loads((P/'lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
    rows={};width={}
    for s in scans:
        left=[];right=[]
        for i,ws in layout[str(s)]['rows'].items():
            ms=[m for w in ws for m in words[w]]
            assert all(m['line'] in (None,int(i)) for m in ms)
            cells=tuple(site(k,g,held) for k,g in groupby(ms,key=lambda m:m['id']))
            assert len(cells)==len({t[0] for t in cells})
            rows[s,int(i)]=cells
            x,_,r,_=extent([m[2] for m in cells])
            left.append(x);right.append(r)
        width[s]=sorted(right)[math.ceil(.9*len(right))-1]-median(left)
    entries=[]
    for r in read(A/'sentences/intervals.tsv'):
        if r['rule']!='excess' or r['sample']!=mode:continue
        s,f,l=map(int,(r['scan'],r['start'],r['end']))
        assert s in scans
        lines=[rows[s,i] for i in range(f,l+1)]
        skip=s==199 and f<=10<=l
        if skip:assert any(m[0]==199010002 for row in lines for m in row)
        entries.append(dict(id=(s,f),scan=s,folio=r['folio'],first=f,last=l,lines=lines,
                            size=sum(map(len,lines)),width=width[s],skip=skip))
    assert len(entries)==(147 if mode=='fit' else 109)
    assert sum(e['skip'] for e in entries)==int(mode=='check')
    return entries
def locations(e,k):
    total=0
    for j,row in enumerate(e['lines']):
        for i in range(len(row)-k+1):
            t=tuple(m[1] for m in row[i:i+k])
            if None in t: continue
            b=extent([p[2] for p in row[i:i+k]])
            pos=(total+i+k/2)/e['size']
            u=dict(entry=e,rel=j+1,line=e['first']+j,start=i,centre=pos,
                   head=row[i][0],x=(b[0]+b[2])/2,box=b,row=row,k=k,tag=t)
            yield u
        total+=len(row)
def contexts(u):
    r,i,k=u['row'],u['start'],u['k']
    return r[i-12:i-4],r[i+k+4:i+k+12]
def reason(u):
    if u['start']<13 or u['start']+u['k']+12>=len(u['row']):return 'edge'
    if any(x[1] is None for side in contexts(u) for x in side):return 'unresolved'
    return 'eligible'
def sample(e,k):
    ls=list(locations(e,k))
    counts=Counter(u['tag'] for u in ls)
    for u in ls:u['reason']='repeated' if counts[u['tag']]!=1 else reason(u)
    return ls
def describe(u):
    e=u['entry']
    r,i,k=u['row'],u['start'],u['k']
    a,b=contexts(u) if reason(u)=='eligible' else ((),())
    return [e['scan'],e['folio'],e['first'],e['last'],u['line'],i+1,round(u['centre'],6),
            join(u['box']),join(z[0] for z in r[i:i+k]),join(z[0] for z in a),join(z[0] for z in b)]
HEADER='scan folio entry_start entry_end line column relative box target_ink left_ink right_ink'
def fit():
    entries=intervals('fit')
    valid=defaultdict(list);counts=Counter()
    for e in entries:
        for k in (3,4,5):
            for u in sample(e,k):
                counts[u['tag']]+=1
                if u['reason']=='eligible':valid[u['tag']].append(u)
    chosen=[]
    for t,us in valid.items():
        halves=[sum(u['centre']<.5 for u in us),sum(u['centre']>.5 for u in us)]
        nrows=len({u['rel'] for u in us})
        if min(halves)>0 and nrows>1:
            chosen.append((len(us),len(t),min(u['head'] for u in us),t,counts[t],*halves,nrows))
    chosen.sort(key=lambda t:(-t[0],t[1],t[2]))
    out('candidates.tsv','entries length earliest pattern total_hits early late row_numbers',
        [[n,k,h,key(t),nb,l,r,rows] for n,k,h,t,nb,l,r,rows in chosen])
    t=chosen[0][3]
    out('fit.tsv',HEADER,[describe(u) for u in valid[t]])
    c=[Counter(),Counter()]
    for u in valid[t]:
        for side,win in enumerate(contexts(u)):c[side].update(v[1] for v in win)
    vocab=sorted(set(c[0])|set(c[1]))+['unknown']
    out('tables.tsv','form left right',[(v,c[0][v],c[1][v]) for v in vocab])
    assert sum(c[0].values())==sum(c[1].values())==len(valid[t])*8
    print('fit',len(entries),'candidates',len(chosen),'selected',chosen[0])
    frozen=['choices.md','../protocol.md','screen.py','candidates.tsv','fit.tsv','tables.tsv',
            '../../sentences/intervals.tsv','../../parallel/inventory.cjs','../../parallel/lines/map.js',
            '../../parallel/viewer.js','../../dictionary/10-review/visual/symbols/current/held.tsv']
    frozen += [f'../../parallel/data/{s}.js' for s in FIT]
    out('frozen.tsv','path sha256',[(p,sha(HERE/p)) for p in frozen])
def distance(u,v):
    a,b=u['entry'],v['entry']
    if u['rel']!=v['rel'] or a['scan']!=b['scan']:return
    if 5*abs(a['size']-b['size'])>a['size']:return
    if abs(u['x']-v['x'])>.1*a['width']:return
    d=abs(u['centre']-v['centre'])
    if d<=.1+1e-12:return round(d,12)
def check():
    for r in read(HERE/'frozen.tsv'):assert sha(HERE/r['path'])==r['sha256']
    t=tuple(next(read(HERE/'candidates.tsv'))['pattern'].split())
    entries=intervals('check')
    hits=[]; controls=defaultdict(list); stats=[]
    for e in entries:
        es=[*e['id'],e['last'],e['size']]
        if e['skip']:
            stats.append([*es,'prior',0,0]);continue
        ls=sample(e,len(t))
        occur=[u for u in ls if u['tag']==t]
        avail=[u for u in ls if reason(u)=='eligible']
        if not occur:controls[e['scan']].extend(avail)
        else:hits.extend(occur)
        stats.append([*es,occur[0]['reason'] if occur else 'absent',len(occur),len(avail)])
    out('entries.tsv','scan first last length status hits usable_positions',stats)
    out('occurrences.tsv',HEADER+' status',[describe(u)+[u['reason']] for u in hits])
    real=[u for u in hits if u['reason']=='eligible']
    options=[]
    for u in real:
        for v in controls[u['entry']['scan']]:
            difference=distance(u,v)
            if difference is not None:options.append((difference,u['head'],v['head'],u,v))
    used=set();pairs=[];rng=random.Random(408)
    for delta,_,_,u,v in sorted(options,key=lambda z:z[:3]):
        ids={u['entry']['id'],v['entry']['id']}
        assert len(ids)==2
        if not used.isdisjoint(ids):continue
        used.update(ids)
        pair=[u,v];rng.shuffle(pair)
        pairs.append((u,v,delta,pair.index(u)))
    out('pairs.tsv','pair difference actual_slot actual_ink control_ink',[
        [i,d,'AB'[j],u['head'],v['head']] for i,(u,v,d,j) in enumerate(pairs,1)])
    out('sites.tsv','pair slot '+HEADER,[[i,slot,*describe(a)] for i,(u,v,d,j) in enumerate(pairs,1)
        for slot,a in zip('AB',([u,v] if j==0 else [v,u]))])
    leaves={u['entry']['folio'][:-1] for u,_,_,_ in pairs}
    halves=[sum(u['centre']<.5 for u,_,_,_ in pairs),sum(u['centre']>.5 for u,_,_,_ in pairs)]
    print('check',len(entries),'status',Counter(r[-3] for r in stats),'hits',len(hits),
          'eligible',len(real),'options',len(options),'pairs',len(pairs),'leaves',sorted(leaves),'halves',halves)
    enough=len(pairs)>=30 and len(leaves)>=4 and min(halves)>=5
    print('Proceed to scoring' if enough else 'STOP before scores and S9, insufficient coverage')
if __name__=='__main__':
    {'fit':fit,'check':check}[sys.argv[1]]()
