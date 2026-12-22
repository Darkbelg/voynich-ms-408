"""Reproduce the marsh poppy comparison from the current visual book."""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import product,groupby
import csv, io, sys, json, hashlib
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE.parent))
from corpus import pages,plants,herbal,units,rows,seq,addr,boxes,select,ROOT,VIS
from pairs import selector
check='--check' in sys.argv
def export(name,data):
    data=list(data)
    if not data: raise ValueError(name)
    stream=io.StringIO()
    w=csv.DictWriter(stream,fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader()
    w.writerows(data)
    value=stream.getvalue().encode()
    if check: assert (BASE/name).read_bytes()==value,name
    else: (BASE/name).write_bytes(value)
    print(name,len(data))
assert hashlib.sha256((BASE/'plan.md').read_bytes()).hexdigest()==(BASE/'plan.sha256').read_text().split()[0]
pp,dr=pages(),plants()
h={k:v for k,v in herbal(pp,dr).items() if k not in ('H051','H079','H083','H087','H120')}
w,p,x,y,b,f='H003','H089','H010','H121','H072','f101r'
reference=[k for k in h if dr[k]['scan'] not in ('6','88','13','164','74')]
assert (len(h),len(reference))==(129,123)
near=selector(h)
pools={k:[i for i in near[k] if i in reference][:12] for k in (p,x,y)}
controls=[(u,v) for u,v in product(pools[x],pools[y]) if dr[u]['scan']!=dr[v]['scan'] and dr[u].get('plant',u)!=dr[v].get('plant',v)]
export('controls.tsv',({'target':k,'rank':j,'control':c,'folio':dr[c]['folio'],'scan':dr[c]['scan'],'identification':dr[c].get('name','')} for k,a in pools.items() for j,c in enumerate(a,1)))
h[f]=select(pp[178],lambda m:10<=m.seg<=15)

def segment(ll):
    return [list(u) for l in ll for _,u in groupby(l,lambda m:m.seg)]
def certain(u): return all(m.certain for m in u)
def windows(ll,n):
    for l in ll:
        for i in range(len(l)-n+1):
            yield l[i:i+n]
def adjacent(ll,mode='index'):
    for l in segment(ll):
        items=list(units([l],mode))
        yield from zip(items,items[1:])
def show(q): return ' '.join(q)
def spans(ll,mode,strict,source=False):
    d=defaultdict(list)
    if mode in ('line','segment'):
        for n in range(4,13):
            for u in windows(ll if mode=='line' else segment(ll),n):
                if certain(u): d[seq(u,strict)].append(u)
    elif mode=='pair':
        for a,c in adjacent(ll):
            if len(a+c)>=3 and certain(a+c): d[seq(a,strict)+('|',)+seq(c,strict)].append(a+c)
    elif mode=='qualifier':
        # Retain the immediate next mark to test whether it changes.
        for l in segment(ll):
            for j,m in enumerate(l):
                if j==0 and source and m is ll[0][0]: continue
                if not source and not m.before: continue
                for e in range(j+3,len(l)):
                    if not source and any(i.after for i in l[j:e-1]): break
                    if not source and not l[e-1].after: continue
                    if certain(l[j:e+1]): d[seq(l[j:e],strict)].append(l[j:e+1])
    else:
        for u in units(ll,mode):
            if len(u)>=3 and certain(u): d[seq(u,strict)].append(u)
    return d

def summarize(mode,strict):
    source=spans(h[w],mode,strict,True)
    # Restrict to source keys to keep memory low.
    d={k:{q:r for q,r in spans(ll,mode,strict).items() if q in source} for k,ll in h.items() if k!=w}
    def shared(k):
        for q in d[k]:
            if mode!='qualifier' or any(seq(a,strict)[-1]!=seq(c,strict)[-1] for a,c in product(source[q],d[k][q])):
                yield q
    def size(q): return len(q)-q.count('|')
    freq=Counter(q for k in reference for q in d[k])
    def rank(k):
        # Exclude comparator and keep all reserved comparisons outside the ranking.
        def others(q): return freq[q]-int(k in reference)
        result=sorted(shared(k),key=lambda q:(others(q),-size(q),q))
        rare=others(result[0]) if result else 130
        return result,rare,max((size(q) for q in result),default=0)
    choices,rare,longest=rank(p)
    negs=[rank(k) for k in pools[p]]
    common=dict(mode=mode,variants='recorded' if strict else 'pooled')
    for j,q in enumerate(choices,1):
        transfer=[int(q in d[k]) for k in (x,y,b,f)]
        def hits(a): return ' / '.join(addr(mm) for mm in a.get(q,[]))
        matches.append(dict(**common,rank=j,groups=show(q),length=size(q),other=freq[q],H010=transfer[0],H121=transfer[1],H072=transfer[2],f101r=transfer[3],
            other_both=sum(q in d[u] and q in d[v] for u,v in controls),control_pairs=len(controls),
            H003_ink=hits(source),H089_ink=hits(d[p]),H010_ink=hits(d[x]),H121_ink=hits(d[y]),H072_ink=hits(d[b]),f101r_ink=hits(d[f]),
            other_contexts=' '.join(k for k in reference if q in d[k])))
    both=[q for q in choices if q in d[x] and q in d[y]]
    top=choices[0] if choices else None
    tests.append(dict(**common,shared=len(choices),rarest=rare if choices else '',longest=longest,
        controls=len(negs),as_many=sum(len(r)>=len(choices) for r,_,_ in negs),as_rare=sum(rv<=rare for _,rv,_ in negs) if choices else '',
        as_long=sum(n>=longest for _,_,n in negs),both=len(both),rarest_both=min((freq[q] for q in both),default=''),
        controls_with_any_both=sum(any(q in d[u] and q in d[v] for q in choices) for u,v in controls),
        controls_with_rare_both=sum(any(q in d[u] and q in d[v] and freq[q]<=min(freq[t] for t in both) for q in choices) for u,v in controls) if both else '',
        control_pairs=len(controls),top=show(top) if top else ''))
matches=[]; tests=[]
for mode in ('index','trial','line','segment','pair','qualifier'):
    for strict in (True,False): summarize(mode,strict)
export('matches.tsv',matches)
export('tests.tsv',tests)
assert hashlib.sha256((BASE/'follow.md').read_bytes()).hexdigest()==(BASE/'follow.sha256').read_text().split()[0]
src=[m for l in h[w] for m in l if m.seg==2]
A=seq(src[:4]); B=seq(src[4:]); AB=A+B
assert AB==('G64','G57','G8','G63','G5','G3','G75')
D=('G3','G296','G87','G54')
ordered={k:[seq(r) for r in units(ll) if len(r)>=3 and certain(r)] for k,ll in h.items()}
def lcs(a,c):
    prev=[0]*(len(c)+1)
    for t in a:
        cur=[0]
        for j,u in enumerate(c):
            cur.append(prev[j]+1 if t==u else max(cur[-1],prev[j+1]))
        prev=cur
    return prev[-1]
def compare(k):
    u,v=ordered[w],ordered[k]
    return dict(other=k,control=int(k in pools[p]),length=len(v),distinct=len(set(u)&set(v)),same_order=lcs(u,v),reversed=lcs(u,v[::-1]),sorted=lcs(sorted(u),sorted(v)),
        ending_occurrences=' / '.join(show(q) for q in v if q[-3:]==D[-3:]),
        ordered_f2v_hits=' / '.join(show(q) for q in v if q in u))
export('order.tsv',(compare(k) for k in h if k!=w))
links={int(r['order']):r for r in rows(ROOT/'index.csv')}
metadata={int(r['word']):r for r in rows(VIS/'words.tsv') if r['word'].isdigit()}
sources={}
def loc(mm):
    n=mm[0].scan
    a=links[n]
    sources[n]=a
    return dict(scan=n,folio=a['yale_label'],line=mm[0].line,segments=' '.join(str(v) for v,_ in groupby(m.seg for m in mm)),
        ink=addr(mm),boxes=boxes(mm),recorded=show(seq(mm)),
        aliases=' '.join(f'{m.ink}={m.aliases}' for m in mm if m.aliases),
        tentative=' '.join(str(m.ink) for m in mm if m.tentative),
        words=' '.join(str(v) for v,_ in groupby(m.word for m in mm)),
        before=metadata[mm[0].word]['before'] if mm[0].before else 'inside',
        divisions=' '.join(metadata[m.word]['after'] if m.after else '-' for m in mm),
        trial=' '.join(m.trial for m in mm),local='../../../'+a['file'],Yale=a['yale_original_url'])
focus=[]
def add(start,n,role):
    l=next(l for l in pp[start//1000000] if any(m.ink==start for m in l))
    j=next(j for j,m in enumerate(l) if m.ink==start)
    focus.append(dict(comparison=role,**loc(l[j:j+n])))
for start,n in ((6002001,7),(88004019,3),(88006004,4),(88014008,5),(164019001,9),(13007001,3),(13015001,3),(6009005,3),
                (91005023,3),(91009043,3),(195031009,12),(205048001,10)):
    add(start,n,'two pieces')
for start in (6001009,88004029,13002002,164020032): add(start,4,'pooled')
for start in (6010013,88013005,178011070): add(start,4,'f101r')
for start in (6003009,88002027): add(start,7,'six and following')
for start in (6003023,88005020,164018018,13005009,88012011,164024039): add(start,4,'poppy ending')
export('focus.tsv',focus)
def prefix_profile(k):
    vals=[u for u in units(h[k]) if certain(u) and seq(u,False)[-3:]==('G87','G3','G75')]
    def has(prefix): return int(any(seq(u,False)==(prefix,'G87','G3','G75') for u in vals))
    return dict(key=k,reference=int(k in reference),stem=has('G1'),cups=has('G2'),both=has('G1')*has('G2'),
                any_ending=int(bool(vals)),forms=' / '.join(show(seq(u)) for u in vals),inks=' / '.join(addr(u) for u in vals))
export('prefixes.tsv',(prefix_profile(k) for k in h))

def occurrences():
    for k,ll in pp.items():
        for l in ll:
            for j,m in enumerate(l):
                for name,q in (('A',A),('B',B),('D',D),('prefix',AB[:6]),('no_slant',A[:2]+A[3:])):
                    if m.base!=q[0]: continue
                    u=l[j:j+len(q)]
                    if seq(u,False)!=q: continue
                    yield dict(candidate=name,strict=int(seq(u)==q),certain=int(certain(u)),
                        complete_index=int(u[0].before and u[-1].after and not any(t.after for t in u[:-1])),
                        complete_trial=int((not j or l[j-1].trial!='none') and (j+len(q)==len(l) or u[-1].trial!='none') and not any(t.trial!='none' for t in u[:-1])),
                        previous=show(seq(l[max(0,j-3):j])),following=show(seq(l[j+len(q):j+len(q)+5])),**loc(u))
export('pieces.tsv',occurrences())
def edits(q):
    d=defaultdict(list)
    d[q].append('same')
    for j in range(len(q)):
        d[q[:j]+q[j+1:]].append(f'drop{j+1}')
        d[q[:j]+('*',)+q[j+1:]].append(f'replace{j+1}')
    for j in range(len(q)+1):
        d[q[:j]+('*',)+q[j:]].append(f'insert{j+1}')
    return d
def flexible():
    pat={name:edits(q) for name,q in (('forward',AB),('reversed',B+A))}
    for scan,ll in pp.items():
        for l in ll:
            raw=seq(l,False)
            for n in (6,7,8):
                for j in range(len(l)-n+1):
                    q=raw[j:j+n]
                    keys=[q] if n<8 else []
                    if n>=7: keys.extend(q[:t]+('*',)+q[t+1:] for t in range(n))
                    for name,d in pat.items():
                        candidates=[(k,v) for k in keys if k in d for v in d[k]]
                        if not candidates: continue
                        u=l[j:j+n]
                        strict=seq(u)
                        kept=[v for k,v in candidates if all(a=='*' or a==c for a,c in zip(k,strict))]
                        yield dict(order=name,pooled=' '.join(v for _,v in candidates),strict=' '.join(kept),certain=int(certain(u)),
                            previous=show(seq(l[max(0,j-2):j])),following=show(seq(l[j+n:j+n+4])),**loc(u))
export('approximate.tsv',flexible())
def expanded():
    for scan,ll in pp.items():
        for l in ll:
            data=[(m,i,c,v or c,t) for m in l for c,v,i,t,*_ in (m.components or [(m.base,m.strict,m.part,m.tentative)])]
            for j in range(len(data)-6):
                a=data[j:j+7]
                q=tuple(r[2] for r in a)
                if q not in (AB,B+A): continue
                yield dict(order='forward' if q==AB else 'reversed',expanded=' '.join(f'{m.ink}.{i}' for m,i,_,_,_ in a),variant=show(r[3] for r in a),
                    certain=int(all(not r[4] for r in a)),**loc([m for m,_ in groupby([r[0] for r in a])]))
export('expanded.tsv',expanded())
def overlap(a,c):
    q=seq(a+c)
    def matches(k): return seq(a) in ordered[k] and seq(c) in ordered[k]
    def contains(ll,t):
        return [addr(u) for u in windows(segment(ll),len(t)) if certain(u) and seq(u)==t]
    botanical=[k for k in h if k!=w and k!=f and contains(h[k],q[:6])]
    star=[u for n in range(183,206) for u in contains(pp[n],q)]
    return dict(first=addr(a),second=addr(c),groups=show(q),both_f44v=int(matches(p)),other_both=sum(matches(k) for k in reference),
            prefix_other=' '.join(botanical),prefix_controls=sum(t in botanical or v in botanical for t,v in controls),pairs=len(controls),
            starred_full=' / '.join(star))
export('adjacent.tsv',(overlap(a,c) for a,c in adjacent(h[w]) if min(len(a),len(c))>=3 and len(a+c)>=7 and certain(a+c)))
def after_tail():
    for name,pageset in [('star',range(183,206)),('other',range(1,183))]:
        for label,prefix in [('tail',('G75',)),('B',B),('cup',B[:2]+('G296','G75'))]:
            a=[u for s in pageset for u in windows(segment(pp[s]),len(prefix)+2) if certain(u) and seq(u[:-2])==prefix]
            hits=[u for u in a if seq(u[-2:])==('G1','G87')]
            yield dict(region=name,end=label,eligible=len(a),observed=len(hits),hits=' / '.join(addr(u) for u in hits))
export('continuation.tsv',after_tail())
dates={r['id']:r['retrieved'] for r in rows(ROOT/'analysis/reproductive-tests/01-plants/sources.csv')}
export('sources.tsv',({'local':'../../../'+v['file'],'author':'Yale Beinecke MS 408','retrieved':dates[v['image_id']],**v} for n,v in sorted(sources.items())))
def qualifier_repetition():
    for strict in (True,False):
        z={k:spans(ll,'index',strict) for k,ll in h.items()}
        adjacent_known={k:[(seq(u,strict),seq(v,strict),addr(u+v)) for u,v in adjacent(ll)
                           if len(u)>=3 and certain(u+v) and not (k==w and u[0] is ll[0][0])] for k,ll in h.items()}
        for name in sorted(set(z[w])&set(z[p])):
            def nexts(k): return [(v,ink) for u,v,ink in adjacent_known[k] if u==name]
            for (end_w,ink_w),(end_p,ink_p) in product(nexts(w),nexts(p)):
                if end_w[0]==end_p[0]: continue
                def repeats(k): return any(v==end_p for v,_ in nexts(k))
                def first(k): return any(v[0]==end_p[0] for v,_ in nexts(k))
                yield dict(variants='recorded' if strict else 'pooled',base=show(name),H003_next=show(end_w),H089_next=show(end_p),
                    H003_ink=ink_w,H089_ink=ink_p,H010_first=int(first(x)),H121_first=int(first(y)),H010_same=int(repeats(x)),H121_same=int(repeats(y)),
                    H072_same=int(repeats(b)),f101r_same=int(repeats(f)),controls_either=sum(repeats(k) or repeats(j) for k,j in controls),pairs=len(controls),
                    other_same=' '.join(k for k in reference if repeats(k)))
export('qualifiers.tsv',qualifier_repetition())
