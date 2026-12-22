"""Re-select exact triples with unchanged or changing G13 in the visual book."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import sys
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parent))
import corpus as c

SHEETS = {int(r[x]): int(r['sheet']) for r in c.rows(D.parent / 'pose-audit/sides.tsv')
          for x in ('left','right')}
TARGET = (148, 154)
MIDDLE = ('G64','G75')
STEPS = ['12','21','11','22']

def key(u):
    if not u or not all(m.certain for m in u):
        return ()
    return c.seq(u)

def shape(q):
    return q[:-1] + ('G13.*'+q[-1][5:],) if q and q[-1][:5] in ('G13.1','G13.2') else ()

def loc(u):
    return dict(scan=u[0].scan, sheet=SHEETS.get(u[0].scan,''), row=u[0].line,
                ink=c.addr(u), box=c.boxes(u),
                aliases=' '.join(f'{m.ink}={m.aliases}' for m in u if m.aliases))

def extract(pp,mode):
    sites = []
    strips = []
    pools = defaultdict(list)
    values = {}
    local = []
    orders = []
    for scan,ll in pp.items():
        w = [u for l in ll if l and l[0].kind=='line' for u in c.units([l],mode)]
        seq = list(map(key,w))
        base = list(map(shape,seq))
        end = [u[-1].ink for u in w]
        for j,b in enumerate(base):
            if not b:
                continue
            assert end[j] not in values
            pools[scan,b].append(end[j])
            values[end[j]] = seq[j][-1][4]
            if b==('G64','G13.*') and j+1<len(w) and seq[j+1] and w[j][0].line==w[j+1][0].line:
                local.append(dict(mode=mode, **loc(w[j]), count=values[end[j]],
                                  following=' '.join(seq[j+1]), next_ink=c.addr(w[j+1]),
                                  next_box=c.boxes(w[j+1]), same_start=int(seq[j+1][0]=='G64'),
                                  specific=int(seq[j+1]==MIDDLE),
                                  later=int(any(base[h]==b and w[h][0].line==w[j][0].line
                                                for h in range(j+1,len(w))))))
        for j in range(len(w)-2):
            b = base[j]
            if not b or b!=base[j+2] or not seq[j+1]:
                continue
            u = sum(w[j:j+3],[])
            a,m,z = end[j:j+3]
            step = values[a] + values[z]
            line = int(u[0].line==u[-1].line)
            middle = seq[j+1]
            sites.append(dict(mode=mode, **loc(u), same_line=line, step=step,
                              stem=' '.join(b[:-1]), return_type=b[-1][5:],
                              middle=' '.join(middle), left=a,right=z,full=' '.join(c.seq(u))))
            # Keep eligibility fixed even if the ending of the middle is shuffled.
            strips.append((b,base[j+1] or middle,scan,a,m if base[j+1] else None,z,u[0].ink))
    for region,test in [('target scans',lambda s:s in TARGET),('other bath',lambda s:s in SHEETS and s not in TARGET),
                        ('other sections',lambda s:s not in SHEETS)]:
        for stem in ('G64','other'):
            for mid in ('specific','other'):
                sub = [r for r in sites if test(r['scan']) and (r['stem']=='G64')==(stem=='G64')
                       and (r['middle']==' '.join(MIDDLE))==(mid=='specific')]
                dist = Counter(r['step'] for r in sub)
                orders.append(dict(mode=mode,region=region,stem=stem,middle=mid,
                                   **{k:dist[k] for k in STEPS}))
    return sites,strips,pools,values,local,orders

def summarise(mode,strips,pools,values,region,seed):
    bath = region=='bath'
    # Only frames possible on two scans (bath: distinct sheets) can contribute.
    items = defaultdict(list)
    for b,m,s,i,j,k,n in strips:
        if not bath or s in SHEETS:
            items[b,m].append((s,i,j,k,n))
    pairs = []
    details = []
    for (b,m),rows in items.items():
        for (s,i,j,k,n),(t,u,v,w,p) in combinations(rows,2):
            if (SHEETS[s]==SHEETS[t] if bath else s==t):
                continue
            pairs.append((i,j,k,u,v,w))
            details.append(dict(mode=mode, region=region, start=n, second=p, stem=' '.join(b[:-1]),
                                middle=' '.join(m), first_step=values[i]+values[k],
                                next_step=values[u]+values[w], same_middle=int(values.get(j)==values.get(v))))
    needed = {i for edge in pairs for i in edge if i is not None}
    live = [(pool, [values[x] for x in pool]) for pool in pools.values()
            if needed.intersection(pool) and len({values[i] for i in pool})>1]
    def score(a):
        total = Counter()
        for i,j,k,u,v,w in pairs:
            if a[i]==a[u] and a[k]==a[w] and a.get(j)==a.get(v):
                total[a[i]+a[k]] += 1
        total['either'] = total['12']+total['21']
        return total
    obs = score(values)
    result = []
    draws = 49999
    for test in ('shuffle','rotate'):
        rng = Random(seed)
        a = dict(values)
        agg = {step:Counter() for step in STEPS+['either']}
        for _ in range(draws):
            for pool,original in live:
                if test=='shuffle':
                    alt = original.copy()
                    rng.shuffle(alt)
                else:
                    d = rng.randrange(len(pool))
                    alt = original[d:]+original[:d]
                a.update(zip(pool,alt))
            stat = score(a)
            for step,hist in agg.items():
                hist[stat[step]] += 1
        for step,hist in agg.items():
            n = sum(v for k,v in hist.items() if k>=obs[step])
            result.append(dict(mode=mode,region=region,test=test,step=step,
                               positions=sum(map(len,items.values())),frames=len(items),possible_pairs=len(pairs),
                               variable_pools=len(live),observed_pairs=obs[step], seed=seed,draws=draws,
                               mean_pairs=round(sum(k*v for k,v in hist.items())/draws,5),
                               any_pairs=round(1-hist[0]/draws,5), at_least_observed=(n+1)/(draws+1)))
    return result,details

def association(mode,local):
    for region,test in [('other bath',lambda s:s in SHEETS and s not in TARGET),
                        ('other sections',lambda s:s not in SHEETS),('both',lambda s:s not in TARGET)]:
        groups = defaultdict(list)
        for r in local:
            if test(r['scan']):
                groups[r['scan']].append(r)
        for kind in ('same_start','specific','later'):
            dist = Counter({0:1})
            n = hit = ones = focal = sensitive = 0
            for scan,a in groups.items():
                N = len(a)
                M = sum(r['count']=='1' for r in a)
                K = sum(r[kind] for r in a)
                n += N
                ones += M
                focal += K
                hit += sum(r[kind] for r in a if r['count']=='1')
                sensitive += int(0<K<N and 0<M<N)
                pm = {j:comb(M,j)*comb(N-M,K-j) for j in range(max(0,K+M-N),min(M,K)+1)}
                assert sum(pm.values())==comb(N,K)
                nxt = Counter()
                for i,x in dist.items():
                    for j,y in pm.items():
                        nxt[i+j] += x*y
                dist = nxt
            yield dict(mode=mode,region=region,condition=kind,eligible=n,one=ones,
                       focal=focal,focal_one=hit,informative_scans=sensitive,
                       expected=round(sum(k*v for k,v in dist.items())/dist.total(),4),
                       p_ge=round(sum(v for k,v in dist.items() if k>=hit)/dist.total(),6))

def target_rates(mode,sites,pools,values,pp):
    row = {m.ink:m.line for s in TARGET for l in pp[s] for m in l}
    chosen = [r for r in sites if r['scan'] in TARGET and r['middle']==' '.join(MIDDLE)]
    assert [r['step'] for r in chosen]==['12','12']
    for r in chosen:
        s = r['scan']
        for scale in ('scan','row'):
            pool = [i for i in pools[s,('G64','G13.*')] if scale=='scan' or row[i]==r['row']]
            a,b = pool.index(r['left']),pool.index(r['right'])
            vals = ''.join(values[i] for i in pool)
            N = len(pool)
            yield dict(mode=mode,scan=s,scale=scale,order=vals,left=a+1,right=b+1,
                       shuffle_num=vals.count('1')*vals.count('2'),shuffle_den=N*(N-1),
                       rotate_num=sum(vals[(a+i)%N]+vals[(b+i)%N]=='12' for i in range(N)),
                       rotate_den=N,ending_ink=' '.join(map(str,pool)))

def run():
    pp = c.pages()
    outputs = defaultdict(list)
    for i,mode in enumerate(('index','trial')):
        sites,strips,pools,values,local,orders = extract(pp,mode)
        outputs['triples'] += sites
        outputs['local'] += local
        outputs['orders'] += orders
        outputs['association'] += association(mode,local)
        outputs['target'] += target_rates(mode,sites,pools,values,pp)
        for j,region in enumerate(('bath','all')):
            result,details = summarise(mode,strips,pools,values,region,148004019+2*i+j)
            outputs['null'] += result
            outputs['possible'] += details
    for name,rows in outputs.items():
        c.save(D / (name+'.tsv'),rows)

if __name__=='__main__':
    run()
