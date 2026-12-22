"""Exploratory one-site masks, actual open sites and paired counterexamples."""
from test import (model, HERE, code, BOOK, SEED, banned, source, collect, Pair,
                  defaultdict, Counter, sha256)


def frame(v,j):
    return v[:j]+(None,)+v[j+1:] if j!=-1 else v[:-1]+(None,)


def key(it,j):
    return it.left,frame(it.right,j)


def mode(c,v):
    if not c: return None
    top = max(c.values())
    return int(c[v]==top)/sum(n==top for n in c.values())


def train(fold,data):
    full, right = defaultdict(list),defaultdict(list)
    for scan,items in data.items():
        if model.fold(scan) in (0,fold): continue
        seen = set()
        for it in items:
            if not all(it.right): continue
            for j in [-3,-2,-1]:
                full[key(it,j)].append((it.right[j],scan,it.cut,it.sites[j].ink))
                loc = it.sites[j].ink
                if loc not in seen:
                    right[frame(it.right,j)].append(it.right[j])
                    seen.add(loc)
    return full,right


def review(data,info):
    outputs = []
    for s,items in data.items():
        d = defaultdict(list)
        for it in items:
            if all(it.right) and it.a[1:]==it.b[1:]:
                d[key(it,-3)].append(it)
        for items in d.values():
            for it in items:
                rivals = [c for c in items if it.ids.isdisjoint(c.ids) and (it.a==it.b)!=(c.a==c.b)]
                if not rivals: continue
                strict = [c for c in rivals if frame(code(it.sites,True),-3)==frame(code(c.sites,True),-3)]
                outputs.append(dict(**it.export(s,info[s], 'contrast',rivals),
                                    different_at=it.sites[-3].ink,copy=int(it.a==it.b),
                                    also_with_tags=','.join(str(c.cut) for c in strict)))
    model.write(HERE/'contrasts.tsv',outputs)


def score(data,info):
    open_sites = []
    results = defaultdict(Counter)
    for fold in range(7):
        full,right = train(fold,data)
        for s,items in data.items():
            if model.fold(s)!=fold: continue
            for it in items:
                for j in [-3,-2,-1]:
                    if frame(it.a,j)!=frame(it.b,j): continue
                    v = it.b[j]
                    witnesses = full.get(key(it,j),[])
                    whole = Counter(x[0] for x in witnesses)
                    group = Counter(right.get(frame(it.right,j),[]))
                    scans = {x[1] for x in witnesses}
                    qualified = len(scans)>=2 and set(whole)=={it.a[j]}
                    if not v:
                        site = it.sites[j]
                        open_sites.append(dict(**it.export(s,info[s],'open',[]),
                            mask=site.ink,tentative=int(any(m[4] for m in site.ms)),
                            box_mask=' '.join(map(str,site.box)),at=j,
                            copy_from=it.sites[j-len(it.right)].ink,
                            right_n=group.total(),right_copy=group[it.a[j]],
                            full_n=whole.total(),full_copy=whole[it.a[j]],full_scans=len(scans),
                            qualified=int(qualified),witnesses=','.join(str(x[3]) for x in witnesses)))
                        continue
                    sample = 'development' if fold else 'reserve'
                    for test,ok in [('all',True),('has_right',bool(group)),('has_full',bool(whole)),
                                    ('qualified',qualified),('qualified_other_scans',qualified and s not in source)]:
                        if not ok: continue
                        for mask in [j,0]:
                            rec = results[sample,test,mask]
                            rec['n'] += 1
                            rec['copy'] += it.a[j]==v
                            rec['right'] += mode(group,v) or 0
                            rec['full'] += mode(whole,v) or 0
                            rec['right_nonmodal'] += mode(group,it.a[j])==0
                            rec['copy_on_nonmodal'] += mode(group,it.a[j])==0 and it.a[j]==v
                            rec['right_on_nonmodal'] += (mode(group,v) or 0) if mode(group,it.a[j])==0 else 0
                            rec['has_right'] += bool(group)
                            rec['has_full'] += bool(whole)
    model.write(HERE/'open.tsv',open_sites)
    model.write(HERE/'masks.tsv',[dict(sample=k[0],test=k[1],mask=k[2],**r) for k,r in sorted(results.items())])


def main():
    assert sha256(BOOK.read_bytes()).hexdigest()=='cd89615ca876232126852a7dd942ff530d397f4c81a7c4b7e1187119c3b5a210'
    pages = model.book()
    info = {p['scan']:p for p in pages}
    data = defaultdict(list)
    for s,rr in model.rows(pages).items():
        if s in model.PARTS | {129,130} or not 3<=s<=206: continue
        for row,(_,_,runs) in zip(rr,info[s]['lines']):
            for l,r in collect(row,runs,'runs'):
                if l[-4].codes==r[-4].codes or any(a.ink in banned for a in l+r): continue
                if all(code(l+r[:-3])):
                    data[s].append(Pair(row,l,r,False))
    review(data,info)
    score(data,info)


if __name__=='__main__':
    main()
