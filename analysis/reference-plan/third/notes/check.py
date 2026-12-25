"""Specificity of the previously proposed f104r location. Use the book's working inventory."""
from collections import Counter, defaultdict
from pathlib import Path
import csv, subprocess, json

D = Path(__file__).resolve().parent
A = D.parents[2]
C = A/'dictionary/10-review/visual/symbols/current'
scans = {*range(3,181), *range(183,195), 206}

def tab(p):
    with p.open() as f:
        yield from csv.DictReader(f, delimiter=',' if p.suffix=='.csv' else '\t')
def save(file, fields, rows):
    with (D/(file+'.tsv')).open('w', newline='') as f:
        w=csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)

def ident(m):
    if m['status']!='form' or m['tentative'] or m['feature']:return None
    return (m['code'],m.get('variant'),m.get('slants'),m.get('returnVariant'),m.get('contact'))
def extent(ms):
    return ' '.join(str(fn(m['box'][ix] for m in ms)) for ix,fn in enumerate((min,min,max,max)))
def where(m):
    return str(m['id'])+(('.'+str(m['part'])) if m['part'] else '')
def codes(ms):
    return tuple(map(ident,ms))
def pattern(ms):
    return tuple(i for i in range(1,len(ms)) if ms[i-1]['word']!=ms[i]['word'])

words={int(r['word']):r for r in tab(C/'words.tsv') if int(r['scan']) in scans}
loc=(r for r in tab(C/'locations.tsv') if int(r['scan']) in scans)
held={int(r['ink']) for r in tab(C/'held.tsv') if int(r['scan']) in scans}
outside={int(r['ink']) for r in tab(A/'parallel/outside.csv') if int(r['scan']) in scans}
keys={r['code'] for r in tab(C/'key.tsv')}
runs=defaultdict(list)
with subprocess.Popen(['node', A/'parallel/inventory.cjs','--mode','forms', *map(str,sorted(scans))],stdout=subprocess.PIPE) as p:
    for s in p.stdout:
        m=json.loads(s)
        r=next(loc)
        assert (r['scan'],r['word'],r['ink'],r['status'],r['part'],r['variant'],r['code'])==tuple(str(m[k] or '') for k in ('scan','word','id','status','part','variant','code'))
        assert not outside.intersection([m['id'],*m['aliases']])
        if ident(m):
            assert m['code'] in keys and m['id'] not in held
        runs[m['word']].append(m)
    assert p.wait()==0 and next(loc,None) is None

layout=json.loads((A/'parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
rows={}
for scan in sorted(scans-{206}):
    for line,ws in layout.get(str(scan),{}).get('rows',{}).items():
        ms=[m for w in ws for m in runs[w]]
        if not ms:continue
        assert all(m['line'] in (None,int(line)) for m in ms)
        assert all(not m['angle'] for m in ms)
        rows[scan,int(line)]=ms
assert all(m['code'] is None for i in range(1,6) for m in runs[3390100+i])
note=runs[20690401]+runs[20690402]
q=codes(note)
assert len(q)==8 and q[1] is None and None not in q[2:]
assert note[1]['id'] in held and 'G8 and G63' in note[1]['review'][-1]
queries={'ending':q[4:],'last_six':q[2:]}
for x in ('G8','G63'):
    query=(q[0],(x,None,None,None,None),*q[2:])
    queries['opening_'+x]=query[:4]
    queries['full_'+x]=query
pair=q[2:4]
sites=[]
joint=Counter()
for (scan,line),ms in rows.items():
    c=codes(ms)
    for i in range(len(ms)):
        for name,query in queries.items():
            n=len(query)
            if c[i:i+n]!=query:continue
            chunk=ms[i:i+n]
            j=i+n
            before=not i or ms[i-1]['word']!=ms[i]['word']
            after=j==len(ms) or ms[j]['word']!=ms[j-1]['word']
            internal=pattern(chunk)
            bounded=before and after and internal==((4,) if n==8 else (2,) if n==6 else ())
            preceding=''
            if name=='ending':
                preceding=0
                t=i
                while t>=2 and c[t-2:t]==pair:
                    t-=2
                    preceding+=1
                joint[preceding]+=1
            sites.append((name,scan,line,where(chunk[0]),where(chunk[-1]),extent(chunk),int(before),int(after),' '.join(map(str,internal)),int(bounded),preceding))
save('sites','query scan line first last box left_edge right_edge run_breaks_after run_match preceding_pairs',sites)
summary=[]
for name,query in queries.items():
    found=[s for s in sites if s[0]==name]
    summary.append((name,len(query),len(found),len({s[1] for s in found}),sum(s[9] for s in found)))
save('summary','query positions occurrences scans run_match',summary)
print(len(rows),len({s for s,l in rows}),sum(len(ms) for ms in rows.values()),sum(ident(m)!=None for ms in rows.values() for m in ms))
print(summary,joint)
print([r for r in sites if r[0].startswith(('full','last'))])

foot=rows[119,33]
assert [w['word'] for w in foot]==[i for i in range(11903301,11903305) for m in runs[i]]
v=codes(foot)
assert len(v)==18 and None not in v
cuts=(0,*pattern(foot),len(foot))
tworuns={(cuts[k],cuts[k+2]) for k in range(3)}
def longest(ms):
    c=codes(ms)
    for i in range(len(c)):
        for j in range(len(v)):
            n=0
            while i+n<len(c) and j+n<len(v) and c[i+n]==v[j+n]:n+=1
            if n:yield n,j,ms[i:i+n],any(j<=a and j+n>=b for a,b in tworuns)
entries=[]
for r in tab(A/'sentences/intervals.tsv'):
    if r['rule']!='excess' or r['sample']!='fit':continue
    s,a,b=(int(r[x]) for x in ('scan','start','end'))
    rr=[rows[s,l] for l in range(a,b+1)]
    candidates=[x for ms in rr for x in longest(ms)]
    n,j,chunk,_=max(candidates,key=lambda x:x[0])
    entries.append((s,a,b,sum(map(len,rr)),n,sum(x[0]==n for x in candidates),
                    where(foot[j]),where(foot[j+n-1]),where(chunk[0]),where(chunk[-1]),
                    extent(chunk),sum(x[3] for x in candidates)))
assert len(entries)==147
save('entries','scan start end positions longest ties first_foot last_foot first_star last_star box two_run_starts',entries)
print([r for r in entries if r[0]==185 and r[1]<=28<=r[2]])
print(Counter(r[4] for r in entries),sum(bool(r[-1]) for r in entries))
print(sorted(entries,key=lambda r:-r[4])[:5])

# Post hoc checks on the second face of f104, and the alternative f76v.
gaps=[]
for label,seq in [('f116v',note+runs[20690403][:1]),
                  ('f76v',rows[138,19][:9]),('f104r',rows[185,28][14:23])]:
    assert len(seq)==9
    assert codes(seq[:8]) in queries.values() or codes(seq[:8])==q
    gaps.append([label,where(seq[0]),where(seq[7]),extent(seq[:8]),
                 *(seq[i]['box'][0]-seq[i-1]['box'][2] for i in range(1,9))])
save('gaps','folio first last box '+' '.join('after_'+str(i) for i in range(1,9)),gaps)
print('gaps',gaps)
pairsites=[]
star={l:{} for l in range(103,109)}
for scan,a,b,*rest in entries:
    l=(scan-183)//2+103
    for ln in range(a,b+1):
        star[l][scan,ln]=rows[scan,ln]
for (s,l),ms in rows.items():
    c=codes(ms)
    for a,b in sorted(tworuns):
        t=v[a:b]
        for i in range(len(ms)-len(t)+1):
            if c[i:i+len(t)]==t:
                j=i+len(t)
                chunk=ms[i:j]
                pairsites.append([where(foot[a]),where(foot[b-1]),s,l,where(chunk[0]),where(chunk[-1]),extent(chunk),int(i==0 or ms[i-1]['word']!=ms[i]['word']),int(j==len(ms) or ms[j-1]['word']!=ms[j]['word']),' '.join(map(str,pattern(chunk)))])
save('foot_pairs','first_foot last_foot scan line first last box left_edge right_edge run_breaks_after',pairsites)
print('pairs',len(pairsites),pairsites[:9])

# Compare all windows of four consecutive runs on f66r lines 1–32.
# For each one count how many of the six earlier leaves reproduce a full
# adjacent pair anywhere, and whether f104 is the only one.
four=[]
for (s,l),ms in rows.items():
    if s!=119 or l>=33: continue
    idx=(0,*pattern(ms),len(ms))
    for k in range(len(idx)-4):
        runs4=[codes(ms[idx[k+j]:idx[k+j+1]]) for j in range(4)]
        if any(None in r for r in runs4):continue
        four.append((l,where(ms[idx[k]]),where(ms[idx[k+4]-1]),runs4))
possible={r1+r2:set() for *_,r4 in four for r1,r2 in zip(r4,r4[1:])}
lengths=sorted({len(t) for t in possible})
for lf,rr in star.items():
    for ms in rr.values():
        c=codes(ms)
        for length in lengths:
            for i in range(len(ms)-length+1):
                hit=possible.get(c[i:i+length])
                if hit is not None:hit.add(lf)
controls=[]
for l,f,z,r4 in four:
    lens=list(map(len,r4))
    leaves=set().union(*(possible[x+y] for x,y in zip(r4,r4[1:])))
    controls.append([l,f,z,sum(lens),min(x+y for x,y in zip(lens,lens[1:])),len(leaves),' '.join(map(str,sorted(leaves)))])
save('controls','line first last length shortest_pair leaves matched_leaves',controls)
for name,subset in [('any',controls),('min5',[r for r in controls if r[4]==5]),('min5len18',[r for r in controls if r[4]==5 and r[3]==18])]:
    print(name,len(subset),Counter(r[-1] for r in subset if r[-2]==1),Counter(r[-2] for r in subset))

# Post hoc same-page check following footprint of the 5-position middle pair.
other=Counter()
assoc=defaultdict(list)
restr=Counter()
for (s,l),ms in rows.items():
    idx=(0,*pattern(ms),len(ms))
    for k in range(len(idx)-2):
        a,b,d=idx[k:k+3]
        t=codes(ms[a:b]),codes(ms[b:d])
        if None in t[0] or None in t[1]:continue
        if s==119 and l<=33:assoc[t].append((l,where(ms[a]),where(ms[d-1])))
        else:other[t]+=1
    for k in range(len(idx)-1):
        a,b=idx[k:k+2]
        t=codes(ms[a:b])
        if t in (v[5:7],v[7:10]):
            restr[t,s==119]+=1
same=[]
for t,locs in assoc.items():
    for l,a,b in locs:
        same.append([l,a,b,len(t[0]),len(t[1]),other[t],
                     ' '.join(x[1] for x in locs if x[0]!=l and x[0]<=32),
                     ' '.join(x[1] for x in locs if x[0]!=l)])
save('local','line first last left_length right_length elsewhere body_hits other_line_hits',same)
print('f66 singles',[(i,restr[t,True],restr[t,False]) for i,t in enumerate((v[5:7],v[7:10]))])
for name,subset in [('any',same),('body',[r for r in same if r[0]<=32]),('len23',[r for r in same if r[3:5]==[2,3]])]:
    print(name,len(subset),sum(bool(r[-1]) for r in subset),sum(bool(r[-2]) for r in subset))
print([r for r in same if r[-1]])
