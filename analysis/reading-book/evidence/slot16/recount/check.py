"""Recompute assignments and masked predictions from reading book edition 15."""
from bisect import bisect_left
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import groupby
from pathlib import Path
import csv, json, sys

HERE = Path(__file__).resolve().parent
S = HERE.parent
E = S.parent
edition = 'bedd8e317e097f00df8dfe046aa95c1e11b52178ef5792814b53e7e57b46ac78'
strip = {15, 18, 55}
reserved = {37,38,39,40,73,74,75,76,101,102,103,104,119,120,131,145,146,147,148,
            167,168,175,176,191,192,199,200}
drop = {16,17,56,*range(121,131),132,156,164,165,171,179,181}
methods = 'apart together freq neighbours joint links oracle short'.split()

def rows(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')

def save(name, table):
    with (HERE/name).open('w') as f:
        out = csv.DictWriter(f, fieldnames=table[0], delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(table)

def load():
    raw = (E.parent / 'readings.js').read_bytes()
    if sha256(raw).hexdigest()==edition:
        return json.loads(raw.partition(b'=')[2].strip().rstrip(b';'))['pages']
    sys.path.insert(0,str(E.parent))
    from evidence.carry.previous import pages
    return pages('edition15')

def extent(bb):
    return [fn(axis) for fn,axis in zip((min,min,max,max),zip(*bb))]

def width(bb):
    l,_,r,_ = extent(bb)
    return r-l

def segments():
    targets = {int(t['first']): list(map(int,t['inks'].split())) for t in rows(E/'unused16/targets.tsv')}
    for p in load():
        s = p['scan']
        if s in drop or not 3<=s<=206:
            continue
        band = 7 if s in strip else 0 if s in reserved else 1+bisect_left([42,82,120,158,182,206],s)
        marks, ev = iter(p['divisions']), iter(p['evidence'])
        for n,kind,line in p['lines']:
            flags = [next(marks) for _ in line]
            skip = (kind!='line' or n in p.get('detachedRows',[]) or
                    n in p.get('layout',{}).get('open',[]) or 'inside' in flags)
            for _,runs in groupby(line,key=lambda r:r[1]):
                ids,bb,tags,trial = [],[],[],[None]
                parts = (m for run in runs for m in run[5])
                for ink,bundle in groupby(parts,key=lambda m:m[0]):
                    ms = list(bundle)
                    dec = [next(ev)[0] for _ in ms][-1]
                    if skip: continue
                    ids.append(ink)
                    bb.append(extent([m[5] for m in ms]))
                    tags.append('+'.join(m[2] or m[1] for m in ms) if all(m[1]!='?' and not m[4] for m in ms) else None)
                    trial.append(dec)
                if len(ids)<3 or (s in strip and ids[0] not in targets): continue
                if s in strip:
                    assert ids==targets.pop(ids[0])
                gaps = [None]+[v[0]-u[2] for u,v in zip(bb,bb[1:])]
                yield band,s,n,ids,bb,tuple(tags),trial,gaps
        assert next(marks,None) is None and next(ev,None) is None
    assert not targets

def counts(data,k,test):
    train = {s for band,s,*_ in data if band in range(1,7) and band!=test}
    assert not (train & (reserved|strip|drop))
    freq,adj,cut,allpairs,short,local = (Counter() for _ in range(6))
    widths = defaultdict(list)
    cases = []
    for band,s,n,ids,bb,z,dec,gaps in data:
        if s not in train and band!=test and (test!=0 or band!=7): continue
        def ok(i,j):
            return None not in z[i-1:j+1] and min(gaps[i:j+1])>=-25 and max(gaps[i:j+1])<=150
        borders = []
        for i in range(1,len(z)):
            classify = dec[i]=='space' if k=='book' else gaps[i]>=k
            if classify: borders.append(i)
            if s in train and ok(i,i):
                edge = z[i-1:i+1]
                allpairs[edge]+=1
                cut[edge]+=int(classify)
                if k==15:
                    for j in range(i+2,min(len(z),i+8)):
                        if not ok(i,j): break
                        local[z[i-1:j+1]]+=1
        if s in train:
            for i,j in zip(borders,borders[1:]):
                if j-i>8 or not ok(i,j): continue
                u = z[i:j]
                freq[u]+=1
                if k!=15: continue
                for m in (1,2):
                    if m<=len(u):
                        short['R',u[-m:]]+=1
                        short['L',u[:m]]+=1
                if j-i>=2:
                    widths['',j-i].append((width(bb[i:j]),u))
                if j-i>=3:
                    widths[z[i],'R',j-i-1].append((width(bb[i+1:j]),u[1:]))
                    widths[z[j-1],'L',j-i-1].append((width(bb[i:j-1]),u[:-1]))
        for i,j,h in zip(borders,borders[1:],borders[2:]):
            if not ok(i,h): continue
            if s in train:
                adj[z[i:j],z[j:h]]+=1
                continue
            for b in (j-1,j):
                if not (2<=b-i<=7 and 2<=h-b-1<=7): continue
                cases.append(dict(cut=k,scan=s,row=n,panel=band,segment=ids[0],first=ids[i],last=ids[h-1],
                    x=ids[b],left=ids[b-1],right=ids[b+1],position=z[b],answer=int(b<j),
                    widthL=width(bb[i:b]),widthR=width(bb[b+1:h]),gapL=gaps[b],gapR=gaps[b+1],
                    bookL=dec[b],bookR=dec[b+1],L=' '.join(z[i:b]),R=' '.join(z[b+1:h]),
                    prior=z[i-1],after=z[h],box=' '.join(map(str,extent(bb[i-1:h+1])))))
    for v in widths.values(): v.sort()
    return cases,freq,adj,cut,allpairs,short,local,widths

def sign(x):
    return int(x>0)-int(x<0)

def attachment(t,freq,cut,allpairs):
    l,r,x = tuple(t['L'].split()),tuple(t['R'].split()),(t['position'],)
    a,b,p,q = [freq[v] for v in (l+x,r,l,x+r)]
    p1,p2 = (l[-1],*x),(*x,r[0])
    diff = (cut[p2]+1)*(allpairs[p1]+2) - (cut[p1]+1)*(allpairs[p2]+2)
    t.update(pre=a,post=b,short=p,long=q,both=int(bool(a*b*p*q)),
             independent=sign((2*a+1)*(2*b+1)-(2*p+1)*(2*q+1)),
             pair=sign(diff),known=int(bool(a*b))+int(bool(p*q)))

def check(exp,got):
    assert set(exp)==set(got),set(exp)^set(got)
    bad = [k for k,v in exp.items() if not (str(v)==got[k] or
           (isinstance(v,(float,int)) and float(got[k])==v))]
    assert not bad,(bad,exp,got)

def recover(t,side,freq,adj,short,local,widths,total):
    right = side=='R'
    answer = tuple(t[side].split())
    visible = tuple(t['L' if right else 'R'].split())
    x = (t['position'],)
    n = len(answer)
    w = t['width'+side]
    def candidates(key):
        ranks = widths[key]
        return {v for _,v in ranks[bisect_left(ranks,(w-15,)):bisect_left(ranks,(w+16,))]}
    a = candidates(('',n))
    b = candidates((x[0],side,n))
    pool = a|b
    inter = a&b
    ends = {v for v in pool if v[0]==answer[0] and v[-1]==answer[-1]}
    opt = int(t['answer']!=int(right))
    out = dict(**t,target=side,hidden=t[side],n=n,candidates=len(pool),apart_n=len(a),together_n=len(b),
               shared=len(inter),available=int(answer in pool),fixed=1-opt,
               ends_n=len(ends),ends_both=int(min(len(ends&a),len(ends&b))>=2))
    def combine(y,z):
        return y+z if right else z+y
    v1 = combine(visible,x)
    v0 = visible[-1:] if right else visible[:1]
    near = short[side,combine(v0,x)]*2+1
    far = short[side,v0]*2+1
    values = {}
    for y in pool:
        u = combine(x,y)
        cb = freq[y] if y in a else 0
        ce = freq[u] if y in b else 0
        A = (freq[v1]*2+1)*cb
        B = (freq[visible]*2+1)*ce
        AB = adj[(v1,y) if right else (y,v1)] if cb else 0
        DE = adj[(visible,u) if right else (u,visible)] if ce else 0
        context = x+y+(t['after'],) if right else (t['prior'],)+y+x
        values[y] = (cb,ce,cb+ce,local[context],max(A,B),max(5*A+AB*total,5*B+DE*total),
                     (cb,ce)[opt],max(near*cb,far*ce))
    controls = {}
    for prefix,universe in [('',pool),('ends_',ends),('intersection_',inter),('interior_',inter&ends)]:
        if prefix in ('intersection_','interior_') and len(universe)<2: continue
        for i,name in enumerate(methods):
            best,winners = 0,[]
            for y in universe:
                value = values[y][i]
                if value>best:
                    best,winners = value,[y]
                elif value and value==best:
                    winners.append(y)
            score = 1/len(winners) if answer in winners else 0
            if prefix in ('','ends_') and name!='short':
                out[prefix+name]=score
            if not prefix and name in ('freq','joint','links','neighbours'):
                out[name+'_guess']='|'.join(' '.join(y) for y in sorted(winners))
            controls[prefix+name]=score
    return out,controls

def summarize(scored):
    old = {(int(r['first']),int(r['last'])) for r in rows(E/'unused16/masks.tsv')}
    ids=[u[3] for u in segments() if u[0]==7]
    ranges={(int(a),int(b)):set(v[v.index(int(a)):v.index(int(b))+1])
            for v in ids for a,b in old if a in v and b in v}
    assert set(ranges)==old
    oldsites=set.union(*ranges.values())
    def new_span(mask):
        a,b=mask
        v, = [v for v in ids if a in v and b in v]
        return oldsites.isdisjoint(v[v.index(a):v.index(b)+1])
    report=[]
    discrepancies=[]
    for group in ('strips','reserve','development'):
        data = [(t,d,a) for t,d,a in scored if {0:'reserve',7:'strips'}.get(t['panel'],'development')==group]
        for t,d,(a,b) in data:
            if d['joint']!=d['short']:
                discrepancies.append(dict(panel=group,scan=t['scan'],row=t['row'],x=t['x'],side=t['target'],
                                          first=a,last=b,joint=d['joint'],short=d['short']))
        unique = {}
        for t,d,a in data:
            unique.setdefault(a,(t,d,a))
        subsets = [('all',data,''),('first per mask',list(unique.values()),''),
                   ('R',[u for u in data if u[0]['target']=='R'],''),
                   ('L',[u for u in data if u[0]['target']=='L'],''),
                   ('both attested',[u for u in data if u[0]['both']],''),
                   ('identical pool',[u for u in data if u[0]['shared']>=2],'intersection_'),
                   ('known ends',[u for u in data if u[0]['ends_both']],'ends_'),
                   ('known ends identical pool',[u for u in data if 'interior_freq' in u[1]],'interior_')]
        if group=='strips':
            subsets.append(('no exact prior mask',[u for u in data if u[2] not in old],''))
            subsets.append(('no prior site masked',[u for u in data if new_span(u[2])],''))
        for label,subset,prefix in subsets:
            if not subset: continue
            vals={m:round(sum(d[prefix+m] for _,d,_ in subset),5) for m in methods}
            diffs = Counter()
            for t,d,_ in subset:
                diffs[t['scan']] += d[prefix+'joint']-d[prefix+'short']
            report.append(dict(panel=group,subset=label,n=len(subset),spans=len({a for _,_,a in subset}),
                scans=len(diffs),**vals,joint_up=sum(v>1e-8 for v in diffs.values()),joint_down=sum(v< -1e-8 for v in diffs.values())))
    save('controls.tsv',report)
    save('different.tsv',discrepancies)

def main():
    data=list(segments())
    c=iter(rows(S/'cuts.tsv'))
    m=iter(rows(S/'answers.tsv'))
    checked=Counter()
    scored=[]
    for k in [15,10,20,'book']:
        for test in range(7):
            cases,freq,adj,cut,allpairs,short,local,widths = counts(data,k,test)
            total=freq.total()
            for t in cases:
                attachment(t,freq,cut,allpairs)
                check(t,next(c))
                checked[k]+=1
                if k==15:
                    for side in ('R','L'):
                        row,other=recover(t,side,freq,adj,short,local,widths,total)
                        check(row,next(m))
                        ab=(t['first'],t['left']) if side=='L' else (t['right'],t['last'])
                        scored.append((row,other,ab))
            print(k,test,len(cases),total,flush=True)
    assert next(c,None)==next(m,None)==None
    print(checked,len(scored))
    summarize(scored)

if __name__=='__main__': main()
