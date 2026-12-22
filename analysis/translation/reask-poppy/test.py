"""Reproduce the secondary-ingredient forecast using the current book and archived editions."""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import combinations, product
from hashlib import sha256
from statistics import pstdev
import re
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from corpus import ROOT, rows, save, plants, pages, herbal, units, seq, addr, boxes

P = ROOT / 'analysis/recipe-parallels'
ENGLISH = P / 'english'
TERMS = {2:'verbene', 3:'iusquiamus', 7:'nenifar', 8:'papaver', 11:'canabis',
         12:'borage', 16:'nigella', 25:'plantago', 28:'lupine', 29:'mercurial',
         30:'sempervive', 39:'enule campane', 44:'asarabacca', 46:'liquirice',
         48:'consolida major', 49:'camedreos', 50:'pionie', 52:'absinthium'}
PRIMARY = ['H123','H047']
WATCH = PRIMARY + ['H132','H072','H003','H103','H119','H089','H010','H121']
Q = tuple(next(r['codes'] for r in rows(HERE.parent / 'nominations.tsv')
               if (r['mode'],r['strict'],r['rank']) == ('index','0','1')).split())
assert Q == ('G2','G87','G3','G75')
ALT = ('G1',)+Q[1:]
def write(stem, data):
    save(HERE / (stem + '.tsv'), data)

def historical():
    all_lists = defaultdict(list)
    evidence = []
    summary = []
    for no, r in enumerate(rows(ENGLISH/'entries.tsv'), 2):
        tags = [i for i,t in TERMS.items() if re.search(r'\b'+t+r'\b', r['ingredient'])]
        assert len(tags) <= 1
        all_lists[r['chapter_id']].append(dict(line=no, plant=tags[0] if tags else '', **r))
    assert len(all_lists) == 421
    for i, batch in enumerate(all_lists.values(),1):
        pp = [j for j,r in enumerate(batch) if r['plant']==8]
        if pp:
            for j,r in enumerate(batch):
                near = min(pp,key=lambda x:abs(j-x))
                evidence.append(dict(printed_group=i, **r, nearest_poppy_minus_this=near-j))
    write('lists', evidence)
    for k,t in TERMS.items():
        listed = {i for i,b in enumerate(all_lists.values(),1) if any(r['plant']==k for r in b)}
        with_poppy = {r['printed_group'] for r in evidence if r['plant']==k}
        adjacent = {r['printed_group'] for r in evidence
                    if r['plant']==k and abs(r['nearest_poppy_minus_this'])==1}
        summary.append(dict(plant=k,term=t,lists=len(listed),with_poppy=len(with_poppy),
                            groups=' '.join(map(str,sorted(with_poppy))),
                            adjacent=' '.join(map(str,sorted(adjacent)))))
    write('terms',summary)
    print('Explicit papaver lists',len(set(r['printed_group'] for r in evidence)))
    return {r['plant'] for r in summary if r['lists']}

def qualified(u):
    return all(m.certain for m in u)

def matches(ll,mode):
    for u in units(ll,mode):
        if mode=='line':
            windows = (u[j:j+4] for j in range(len(u)-3))
        else:
            windows = [u] if len(u)==4 else []
        for v in windows:
            if qualified(v):
                yield v

def surveys(h,d):
    samples, table = [], []
    freq = Counter()
    seen, cov = {}, {}
    for key, ll in sorted(h.items()):
        r = d[key]
        panel = dict(panel=key,folio=r['folio'],scan=r['scan'],plant=r.get('plant',''),name=r.get('name',''))
        rec = dict(panel, positions=sum(map(len,ll)), lines=' '.join(str(l[0].line) for l in ll if l))
        for mode in ('index','trial','line'):
            valid = list(matches(ll,mode))
            us = Counter(seq(u,False) for u in valid)
            rec[mode+'_opportunities'] = len(valid)
            if mode=='index':
                seen[key] = set(us)
                freq.update(us.keys())
                cov[key] = (len(valid),sum(u[0].base==Q[0] for u in valid)/max(1,len(valid)))
                rec['starting_like_nominee'] = sum(u[0].base==Q[0] for u in valid)
            rec[mode] = us[Q]
            rec[mode+'_triangle'] = us[ALT]
            for u in valid:
                if seq(u,False) in (Q,ALT):
                    samples.append(dict(panel,mode=mode,ink=addr(u),box=boxes(u),line=u[0].line,
                                        strict=' '.join(seq(u)),aliases=repr([m.aliases for m in u])))
        table.append(rec)
        if key in WATCH:
            print(key, r['folio'],[rec[m] for m in ('index','trial','line','index_triangle')])
    write('panels',table)
    write('ink',samples)
    return seen,freq,cov

def controls(d, seen, freq, cov, attested):
    exclude = {'H003','H072','H010','H089','H121','H009','H037','H040','H091','H112','H122'}
    pool = sorted(k for k in seen if k not in exclude and k not in PRIMARY
                  and 'plant' in d[k] and int(d[k]['scan']) not in {53,80,83,86,160})
    assert len(pool) == len(set(d[k]['plant'] for k in pool))
    named = [k for k in pool if d[k]['plant'] in attested]
    sd = [pstdev(cov[k][j] for k in pool) for j in range(2)]
    def dist(x,y):
        return sum(((cov[x][j]-cov[y][j])/s)**2 for j,s in enumerate(sd))**.5
    nearest = {k:sorted(pool,key=lambda p:(dist(k,p),p))[:20] for k in PRIMARY}
    write('controls', [dict(panel=k,listed=int(k in named),hit=int(Q in seen[k]),
                            **{p:dist(k,p) for p in PRIMARY},
                            **{'nearest_'+p:int(k in nearest[p]) for p in PRIMARY}) for k in pool])
    counts = []
    for mode,pairs in [('listed',combinations(named,2)), ('nearest',product(*nearest.values()))]:
        score = Counter(int(Q in seen[x])+int(Q in seen[y]) for x,y in pairs if x!=y)
        counts.append(dict(test=mode,pairs=sum(score.values()),hits_both=score[2],
                           one=score[1],neither=score[0]))
    groups = [dict(pooled=' '.join(t),panels=freq[t],**{k:int(t in seen[k]) for k in PRIMARY})
              for t in sorted(freq) if t!=Q and freq[Q]/2<=freq[t]<=2*freq[Q]]
    score = Counter(sum(r[p] for p in PRIMARY) for r in groups)
    counts.append(dict(test='other groups',pairs=len(groups),hits_both=score[2],
                       one=score[1],neither=score[0]))
    write('other-groups', groups)
    write('comparisons',counts)
    print(len(seen),freq[Q],counts)

def order(pp):
    tests = []
    full = ('G64','G5','G296','G75')
    for mode in ('index','trial'):
        lines = [list(units([line],mode)) for ll in pp.values() for line in ll
                 if line and line[0].kind=='line']
        for left in (full, full[1:]):
            for x,y in ((left,Q),(Q,left)):
                a = b = 0
                together = []
                for line in lines:
                    qq = [seq(u, False) if qualified(u) else None for u in line]
                    a += qq.count(x)
                    b += qq.count(y)
                    for i,pair in enumerate(zip(qq,qq[1:])):
                        if pair==(x,y):
                            together.append(addr(line[i]+line[i+1]))
                tests.append(dict(mode=mode,first=' '.join(x),second=' '.join(y),
                                  first_total=a,second_total=b,pairs=len(together),ink=' / '.join(together)))
    write('orders',tests)

if __name__ == '__main__':
    assert sha256((HERE/'predictions.md').read_bytes()).hexdigest() == (HERE/'predictions.sha256').read_text().split()[0]
    known = historical()
    pp, d = pages(), plants()
    h = herbal(pp,d)
    for k in ('H051','H079','H083','H087','H120'):
        del h[k]  # remove duplicate views
    assert len(h)==129
    seen, freq, cov = surveys(h,d)
    controls(d,seen,freq,cov,known)
    order(pp)
