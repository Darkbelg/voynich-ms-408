"""Reproduce the same-face control for the f75v caption search. Use Python 3.11+."""
from pathlib import Path
import sys, random, math, hashlib
from collections import Counter, defaultdict
from itertools import product, permutations
from fractions import Fraction as Fr
here=Path(__file__).resolve().parent
repo=here.parents[3]
sys.path.insert(0,str(here.parents[1]/'eighth'))
import stream as s
def save(fn,data):
    s.c.save(here/(fn+'.tsv'),data)
def identity(g):
    return g[0].ink
def slot(g):
    return (identity(g)//1000)%1000
def page(mode):
    caps,eligible=s.sets(mode)
    slots={slot(g):g for g in caps[136,'label'] if eligible(g)}
    assert list(slots)==[23,27,31,32,33,34,35,37,40,41,42]
    ws={n:[q for q in s.poolwindows(mode,n,True) if q[0][0].scan==136] for n in (1,2,3)}
    bank={identity(g):g for g, in ws[1] if s.key(g)[-1]==s.y and len(g) in (3,4,5)}
    return slots,ws,bank
def shape(groups):
    return tuple(tuple((m.ink,m.part) for m in g) for g in groups)
def alignment(n,windows,source,strict):
    """Match all preterminal positions. Exclude same physical row as the target."""
    hits=[]
    sd={identity(g):s.key(g,strict)[:-1] for g in source.values()}
    for w in windows[n]:
        k=s.keyset(w,strict)
        fits=[[i for i,t in sd.items() if z[:len(t)]==t and source[i][0].line!=w[0][0].line] for z in k]
        for cand in product(*fits):
            if len(set(cand))<n:continue
            groups=[source[i] for i in cand]
            if Counter(map(len,groups))[4]>1:continue # only one length-4 slot
            start=tuple(sd[i] for i in cand)
            a,b,*c=[z[len(t):] for t,z in zip(start,k)]
            rules=['starts']
            if a==b and len(a)==3 and a[-1]==s.y:
                rules.append('same_two')
                if a==s.extra:
                    rules.append('cup_lobes')
                    if n==3:
                        if c[0]==s.end:rules.append('third_exact')
                        if len(set(start))==3:rules.append('three_distinct')
                        if len(set(t[:2] for t in start))==3:rules.append('three_distinct_initials')
            hits.append((cand,w,rules))
    return hits
def masks(bank,slots,draws=100000):
    # For each source address, encode trials containing it in the layout or in a particular slot.
    rng=random.Random(408)
    pool={l:[i for i,g in bank.items() if len(g)==l] for l in (3,4,5)}
    positions={l:[k for k,g in slots.items() if len(g)==l] for l in pool}
    mask={(i,j):bytearray((draws+7)//8) for l in pool for i in pool[l] for j in positions[l]+[0]}
    for trial in range(draws):
        u,v=divmod(trial,8)
        bit=1<<v
        for l in pool:
            for j,i in zip(positions[l],rng.sample(pool[l],len(positions[l]))):
                mask[i,j][u]|=bit
                mask[i,0][u]|=bit
    return {k:int.from_bytes(a,'little') for k,a in mask.items()}
def layouts(slots,n):
    choices=list(permutations(slots,n))
    consecutive=[q for q in choices if all(b==a+1 for a,b in zip(q,q[1:]))]
    vertical=[q for q in consecutive if q[0]%2]
    return dict(vertical=vertical,consecutive=consecutive,free=choices)
def exact():
    # Verified below by comparing the complete set of observed replacement tuples.
    U=Fr(1)-Fr(math.comb(19,4),math.comb(29,4))
    W=Fr(6,56)
    V1=Fr(2*math.comb(26,5),math.comb(28,6))
    V2=Fr(math.comb(26,4),math.comb(28,6))
    return {(2,'cup_lobes'):(V1+V2)*(1-(1-U)*(1-W)),
            (3,'cup_lobes'):U*(V2+V1*W),
            (3,'three_distinct'):U*(V1+V2)*W}
def run():
    slots,windows,bank=page('index')
    slots2,windows2,bank2=page('trial')
    assert slots==slots2 and bank==bank2 and windows==windows2
    assert Counter(map(len,bank.values()))=={3:29,4:56,5:28}
    print('windows', {n:len(v) for n,v in windows.items()})
    capbank={identity(g):g for g in slots.values()}
    # How much choice did the author or reader have after fixing the three lengths?
    assert not set(map(s.key,slots.values())) & set(map(s.key,bank.values()))
    exact33=[w for w in windows[2] if all(len(g)==5 and s.key(g)[2:]==s.extra for g in w)]
    assert [s.nums(w) for w in exact33]==['136005013 136005018']
    room={int(r['segment']):int(r['width']) for r in s.c.rows(here.parents[1]/'eighth/room.tsv')}
    permutations_out=[]
    for perm in permutations([31,32,33,34]):
        trial=slots.copy()
        trial.update({31+j:slots[k] for j,k in enumerate(perm)})
        fit=all(int(s.c.boxes(slots[k]).split()[2])-int(s.c.boxes(slots[k]).split()[0])<=room[31+j] for j,k in enumerate(perm))
        result=dict(sources=' '.join(map(str,perm)),intact=int(perm[:2] in ((31,32),(33,34)) and perm[2:] in ((31,32),(33,34))),rows_kept=int(all((k-j)%2 for j,k in enumerate(perm))),fits=int(fit))
        for n in (2,3):
            locs={tuple(map(identity,g)) for g in ([trial[j] for j in layout] for layout in layouts(slots,n)['vertical'])}
            result[f'match_{n}']=int(any(cand in locs and 'cup_lobes' in rules for cand,w,rules in alignment(n,windows,capbank,False)))
        permutations_out.append(result)
    save('columns',permutations_out)
    rowout=[]
    for group,source in [('caption',capbank),('prose',bank)]:
        for i,g in source.items():
            rowout.append(dict(source=group,first=i,row=g[0].line,ink=s.addr(g),box=s.c.boxes(g),length=len(g),strict=s.fmt(g)))
    save('candidates',rowout)
    trials=100000
    mask=masks(bank,slots,trials)
    aout=[];tab=[];strips=[]
    roles={t:[i for i,g in bank.items() if s.key(g)==s.key(bank[r])] for t,r in [('U',136069002),('V',136068012),('W',136065014)]}
    assert [len(r) for r in roles.values()]==[10,2,6]
    print(roles)
    for n in (2,3):
        for strict in (False,True):
            for source,src in [('captions',capbank),('prose',bank)]:
                hits=alignment(n,windows,src,strict)
                if source=='prose' and not strict:
                    expected=set()
                    for pattern in (['UV','WV'] if n==2 else ['UVW','UVV']):
                        for group in product(*(roles[k] for k in pattern)):
                            if len(set(group))==n:expected.add(group)
                    assert {p for p,w,r in hits if 'cup_lobes' in r}==expected
                for cand,w,rules in hits:
                    if source=='prose' and ('cup_lobes' not in rules or strict):continue
                    aout.append(dict(source=source,strict=int(strict),n=n,first=' '.join(map(str,cand)),short=s.spell([src[i] for i in cand]),long=s.nums(w),forms=s.spell(w),boxes=s.boxes(w),row=w[0][0].line,rules=' '.join(rules)))
                for arrangement,seqs in layouts(slots,n).items():
                    bylength=defaultdict(list)
                    for pat in seqs:bylength[tuple(len(slots[k]) for k in pat)].append(pat)
                    if source=='prose':
                        strips0={tuple(map(identity,w)) for w in windows[n] if all(identity(g) in bank for g in w) and tuple(map(len,w)) in bylength}
                    for rule in ['starts','same_two','cup_lobes']+(['three_distinct','three_distinct_initials','third_exact'] if n==3 else []):
                        found=set();locations=set();bits=0
                        for cand,w,rules in hits:
                            if rule not in rules:continue
                            shapes=bylength[tuple(len(src[i]) for i in cand)]
                            if not shapes:continue
                            if source=='captions':
                                if tuple(slot(src[i]) for i in cand) not in seqs:continue
                            else:
                                for pat in ([(0,)*n] if arrangement=='free' else shapes):
                                    m=mask[cand[0],pat[0]]
                                    for i,j in zip(cand[1:],pat[1:]):m&=mask[i,j]
                                    bits|=m
                            found.add(cand);locations.add(s.nums(w))
                        fraction=exact().get((n,rule)) if source=='prose' and arrangement=='free' and not strict else None
                        tab.append(dict(source=source,tips='named' if strict else 'pooled',n=n,layout=arrangement,orders=len(seqs),rule=rule,matching_orders=len(found),targets=len(locations),draws=trials if source=='prose' else '',hits=bits.bit_count() if source=='prose' else '',exact=str(fraction) if fraction else '',fraction=float(fraction) if fraction else '',real_strips=len(strips0) if source=='prose' else '',strip_hits=len(found & strips0) if source=='prose' else ''))
                        if fraction:assert abs(float(fraction)-bits.bit_count()/trials)<.005
    save('control',tab);save('matches',aout)
    ledger=next(r for r in s.c.rows(here.parents[1]/'eighth/photos.tsv') if r['order']=='136')
    def digest(p):
        with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
    assert digest(repo/ledger['file'])==ledger['sha256']
    save('photo',[ledger])
    inputs=['analysis/reference-plan/eighth/room.tsv','analysis/reading-book/readings.js','analysis/translation/corpus.py','analysis/reference-plan/fourth/full/find.py','analysis/reference-plan/eighth/join.py','analysis/reference-plan/eighth/stream.py','analysis/reference-plan/third/pools/inventory.tsv','analysis/reference-plan/eighth/photos.tsv','analysis/dictionary/10-review/corpus/sources.csv']
    inputs+=[f'analysis/dictionary/10-review/visual/symbols/current/{f}.tsv' for f in ('locations','words','held','key')]
    save('inputs',[dict(path=p,sha256=digest(repo/p)) for p in inputs])
    from PIL import Image
    im=Image.open(repo/ledger['file'])
    for f,box in [('lower',(1500,2540,2660,3500)),('short',(1400,1930,2220,2340))]:
        im.crop(box).save(here/(f+'.png'))
if __name__=='__main__':run()
