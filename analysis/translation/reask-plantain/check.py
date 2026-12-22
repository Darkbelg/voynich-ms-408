"""Look up the nominated plantain within repeated preparations and bare lists."""
import collections, hashlib, itertools, sys
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import corpus as C
assert hashlib.sha256((D/'predictions.md').read_bytes()).hexdigest()==(D/'predictions.sha256').read_text().split()[0]
scans={int(r['order']):r for r in C.rows(C.ROOT/'index.csv')}
pp=C.pages()
lines={s:[l for l in ll if l and l[0].kind=='line'] for s,ll in pp.items()}
contexts={r['context']:r for r in C.rows(D.parent/'contexts.tsv')}
mint=set(map(int,contexts['180/1']['words'].split()))
targets={'H004':lines[7],'H040':lines[43],'F196':C.select(lines[180],lambda m:m.word in mint)}
star=[]
seen=set()
for r in C.rows(D.parents[1]/'sentences/intervals.tsv'):
    if r['rule']!='excess':continue
    s,a,b=map(int,(r['scan'],r['start'],r['end']))
    ll=[l for l in lines[s] if a<=l[0].line<=b]
    assert len(ll)==b-a+1 and all((s,l[0].line) not in seen for l in ll)
    star.append(ll)
    seen.update((s,l[0].line) for l in ll)
P={('G5','G296','G75'):'short', ('G64','G5','G296','G75'):'full'}
J=('G2','G87','G54')
old=('G87','G7a','G2','G87','G54')
Vold={old,old+('G87','G54')}
def key(u):
    return C.seq(u) if all(m.certain for m in u) else ()
def site(us):
    u=us[0]
    return dict(scan=u[0].scan,folio=scans[u[0].scan]['yale_label'],
                rows=' | '.join(str(u[0].line) for u in us),
                ink=' | '.join(C.addr(u) for u in us),xyxy=' | '.join(C.boxes(u) for u in us),
                groups=' | '.join(' '.join(C.seq(u)) for u in us))
def save(name,tab,keys=None):
    C.save(D/name,tab,keys)
samples=[];pairs=[];orders=[];counts=[];runs=[];lists=[]
for mode in ('index','trial'):
    pools={}
    for name,ll in targets.items():
        pools[name]=set()
        for u in C.units(ll,mode):
            if len(key(u))<2:continue
            pools[name].add(key(u))
            samples.append(dict(mode=mode,context=name,**site([u])))
    V=pools['H004'] & pools['H040']
    M=pools['F196']
    for scope,blocks in [('line',[[l] for ll in lines.values() for l in ll]),('star',star)]:
        meta=dict(mode=mode,scope=scope)
        count=collections.Counter()
        for ll in blocks:
            us=list(C.units(ll,mode))
            z=list(map(key,us))
            n=len(us)
            count['runs']+=n
            for i,a in enumerate(z):
                if a in P:
                    count[P[a]]+=1
                    runs.append(dict(**meta,form=P[a],slot=1+sum(v[0].line==us[i][0].line for v in us[:i]),**site([us[i]])))
                # Allow a conjunction between consecutive two-unit pairs.
                if i+1>=n:continue
                for direction in (0,1):
                    prefix='before' if direction==0 else 'after'
                    j=z[i+direction]
                    x=z[i+1-direction]
                    if not j or len(x)<2 or x==j:continue
                    for k in (i+2,i+3):
                        if k+1>=n:continue
                        y=z[k+1-direction]
                        if len(y)<2 or y in (x,j) or not z[k-1]:continue
                        if x in P:count[prefix+'_P_chances']+=1
                        if z[k+direction]!=j:continue
                        count[prefix+'_any_two']+=1
                        if x in P:
                            count[prefix+'_P_two']+=1
                            pairs.append(dict(**meta,position=prefix,form=P[x],length=2,gaps=k-i-2,prior_juice=int(j==J),
                                      vervain=int(y in V),old_vervain=int(y in Vold),mint='',**site(us[i:k+2])))
                        for h in (k+2,k+3):
                            if h+1>=n:continue
                            w=z[h+1-direction]
                            if len(w)<2 or w in (x,y,j) or not z[h-1] or z[h+direction]!=j:continue
                            count[prefix+'_any_three']+=1
                            if x in P:count[prefix+'_P_three']+=1
                            lists.append(dict(**meta,position=prefix,form=P.get(x,''),length=3,gaps=f'{k-i-2} {h-k-2}',prior_juice=int(j==J),
                                    vervain=int(y in V),old_vervain=int(y in Vold),mint=int(w in M),**site(us[i:h+2])))
                if len(a)<2:continue
                for k in range(i+1,min(n,i+4)):
                    b=z[k]
                    if len(b)<2 or b==a or not all(z[i:k]):continue
                    for name,p,v in [('PV',a,b),('VP',b,a)]:
                        if p not in P or v not in V|Vold:continue
                        if v in V:count[name]+=1
                        if v in Vold:count[name+'_old']+=1
                        orders.append(dict(**meta,order=name,form=P[p],gaps=k-i-1,old_vervain=int(v in Vold),both=int(v in V),**site(us[i:k+1])))
                    if a not in P and b not in P and a not in V|Vold and b not in V|Vold:continue
                    for h in range(k+1,min(n,k+4)):
                        w=z[h]
                        if len(w)<2 or w in (a,b) or not all(z[k:h]):continue
                        for name in ('PVM','VPM','PMV','VMP','MPV','MVP'):
                            d=dict(zip(name,(a,b,w)))
                            p,v,m=d['P'],d['V'],d['M']
                            if p not in P or v not in V|Vold or m not in M:continue
                            if v in V:count[name]+=1
                            if v in Vold:count[name+'_old']+=1
                            orders.append(dict(**meta,order=name,form=P[p],gaps=f'{k-i-1} {h-k-1}',old_vervain=int(v in Vold),both=int(v in V),**site(us[i:h+1])))
        fields=['runs','full','short']+[p+'_'+f for p in ['before','after'] for f in ('P_chances','any_two','P_two','any_three','P_three')]+[n+t for n in ('PV','VP','PVM','VPM','PMV','VMP','MPV','MVP') for t in ('','_old')]
        counts.append(dict(**meta,blocks=len(blocks),vervain=len(V),mint=len(M),**{f:count[f] for f in fields}))
    for r in samples:
        if r['mode']==mode:
            r['both']=int(tuple(r['groups'].split()) in V)
            r['old']=int(tuple(r['groups'].split()) in Vold)
save('sites.tsv',runs)
save('panels.tsv',samples)
save('counts.tsv',counts)
sitecols=list(site([lines[7][0]]))
save('orders.tsv',orders,['mode','scope','order','form','gaps','old_vervain','both']+sitecols)
for name,tab in [('pairs',pairs),('triples',lists)]:
    save(name+'.tsv',tab,['mode','scope','position','form','length','gaps','prior_juice','vervain','old_vervain','mint']+sitecols)
sources=[]
for r in C.rows(D.parent/'plantain/sources.tsv'):
    if r['ref']=='Irish':
        assert hashlib.sha256((D/r['local']).read_bytes()).hexdigest()==r['sha256']
    elif r['ref'].isdigit():
        s=scans[int(r['ref'])]
        assert s['sha256']==r['sha256'] and (D/r['local']).stat().st_size==int(s['bytes'])
    else:continue
    sources.append(r)
save('sources.tsv',sources)
# Follow-up after the initial search.
import math
assert hashlib.sha256((D/'controls.md').read_bytes()).hexdigest()==(D/'controls.sha256').read_text().split()[0]
controls=[];reversed_rows=[]
for mode in ('index','trial'):
    def contents(ll):
        return {key(u) for u in C.units(ll,mode) if len(key(u))>=2}
    V=contents(targets['H004']) & contents(targets['H040'])
    M=contents(targets['F196'])
    freq=collections.Counter()
    spaces=collections.defaultdict(list)
    for ll in lines.values():
        for l in ll:
            us=list(C.units([l],mode))
            z=list(map(key,us))
            freq.update(z)
            for i,a in enumerate(z):
                if len(a)<2:continue
                for k in range(i+1,min(len(z),i+4)):
                    b=z[k]
                    if len(b)<2 or a==b or not all(z[i:k]):continue
                    for name,p,v in [('PVM',a,b),('VPM',b,a)]:
                        if v not in V:continue
                        for h in range(k+1,min(len(z),k+4)):
                            m=z[h]
                            if m in M and m not in (p,v) and all(z[k:h]):
                                spaces[p,name].append((v,m,us[i:h+1]))
    for p0,t in P.items():
        comp=sorted((q for q in freq if len(q)==len(p0) and q!=p0),
                     key=lambda q:(abs(math.log(freq[q]/freq[p0])), q))[:20]
        for j,p in enumerate([p0]+comp):
            fwd=spaces[p,'PVM']
            rev=spaces[p,'VPM']
            def versions(ls):
                return set((v,m) for v,m,us in ls)
            common=versions(fwd)&versions(rev)
            independent=set()
            for v,m in sorted(common):
                A=[us for vv,mm,us in fwd if (v,m)==(vv,mm)]
                B=[us for vv,mm,us in rev if (v,m)==(vv,mm)]
                across=any(a[0][0].scan!=b[0][0].scan for a in A for b in B)
                if across:independent.add((v,m))
                if not j:
                    for side,group in [('PVM',A),('VPM',B)]:
                        for us in group:
                            reversed_rows.append(dict(mode=mode,form=t,order=side,vervain=' '.join(v),mint=' '.join(m),across_scans=int(across),**site(us)))
            controls.append(dict(mode=mode,form=t,rank=j,proposed=' '.join(p),frequency=freq[p],PVM=len(fwd),VPM=len(rev),
                                 distinct_PVM=len(versions(fwd)),distinct_VPM=len(versions(rev)),common=len(common),across_scans=len(independent)))
save('controls.tsv',controls)
save('reversals.tsv',reversed_rows)
from PIL import Image
with Image.open(D/'../../../images/184_103v_1006255.tif') as im:
    im.crop((160,420,2010,845)).save(D/'f103v.png')
    im.crop((730,560,1620,725)).resize((1780,330)).save(D/'detail.png')
