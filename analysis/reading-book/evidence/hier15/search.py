"""Look for paired endings and beginnings away from each turn."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from fractions import Fraction
import re
from statistics import mean, median

from ..model import HERE, PARTS, book, rows, write

OUT = HERE / 'hier15'
SHA = 'd1cd1a2a4566e4d85c7984a03683cba72d660d5c673a70a4b73440833cce4193'

def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest() == SHA:
        return book()
    from ..carry.previous import pages
    return pages('edition14')

class Group:
    def __init__(self, r, p, a, b):
        self.row = r
        self.s = r.sites[a:b]
        self.valid = all(t.codes for t in self.s)
        self.open = any(p['evidence'][t.idx][1]=='open' for t in self.s[:-1])
        self.key = tuple(tuple((m[1],m[2]) for m in t.ms) for t in self.s)

def groups(r,p):
    cuts = [0] + [i for i,t in enumerate(r.sites[:-1],1) if p['evidence'][t.idx][0]=='space'] + [len(r.sites)]
    return [Group(r,p,a,b) for a,b in zip(cuts,cuts[1:])]

class Case:
    def __init__(self,kind,left,right):
        self.kind = kind
        self.l = left
        self.r = right
        self.g = left+right
        self.key = tuple(g.key for g in self.g)
        self.s = left[-1].row.s
        self.n = left[-1].row.n
        self.ink = left[-1].s[-1].ink
        self.line = (len(left[-1].row.sites),len(right[0].row.sites))
        self.open = any(g.open for g in self.g)
        self.echo = any(related(a,b) for a,b in combinations(self.key,2))
        self.lengths = tuple(map(len,self.key))
        self.flat = sum(self.key,())
        self.face = tuple(k[-2:] for k in self.key[:len(left)]) + tuple(k[:2] for k in self.key[len(left):])

def related(a,b):
    if len(a)>len(b):
        a,b = b,a
    if len(a)==len(b):
        return sum(x!=y for x,y in zip(a,b))<=1
    return len(a)+1==len(b) and any(a==b[:i]+b[i+1:] for i in range(len(b)))

def census(ps,side=2):
    turns, inside = [], []
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130} or not 3<=s<=206: continue
        p = ps[s-1]
        ok = {r:groups(r,p) for r in rr if r.kind=='line' and not r.bad and not r.unsure
              and r.n not in p.get('detachedRows',[])}
        for r,v in ok.items():
            for i in range(side+1,len(v)-side):
                if v[i-side-1].s[-1].seg == v[i+side].s[0].seg and all(g.valid for g in v[i-side:i+side]):
                    inside.append(Case('inside',v[i-side:i],v[i:i+side]))
            if r.next not in ok:continue
            u = ok[r.next]
            if len(v)<=side or len(u)<=side or v[-side-1].s[-1].seg!=v[-1].s[-1].seg or u[0].s[0].seg!=u[side].s[0].seg:continue
            if not all(g.valid for g in v[-side:]+u[:side]): continue
            t = r.sites[-1]
            kind = 'star' if t.reason=='star' else 'other' if r.end or p['evidence'][t.idx][0]=='stop' else 'wrap'
            turns.append(Case(kind,v[-side:],u[:side]))
    return turns,inside

def describe(t,ps):
    p = ps[t.s-1]
    d = dict(scan=t.s,folio=p['label'],row=t.n,kind=t.kind,at=t.ink,preceding=t.line[0],
             following=t.line[1],open=int(t.open),repeat=int(t.echo))
    for k,g in zip(('A','B','C','D'),t.g):
        d[k] = f'{g.s[0].ink}-{g.s[-1].ink}'
        d[k+'_box'] = ' '.join(str(f(a.box[j] for a in g.s)) for j,f in enumerate((min,min,max,max)))
        d[k+'_after'] = '/'.join(p['evidence'][g.s[-1].idx][:2])
    if t.kind=='inside':
        d['gap'] = t.r[0].s[0].box[0]-t.l[-1].s[-1].box[2]
    else:
        d['gap'] = ''
    return d

def index(cases,key):
    result = defaultdict(list)
    for t in cases:
        result[key(t)].append(t)
    return result

def match(tt,ii,ps,side,mode,totals):
    # Exclude both faces and any multi-folio views with a shared folio number.
    leaves={p['scan']:set(re.findall(r'(\d+)[rv]',p['label'])) for p in ps}
    eligible=lambda t: mode=='all' or not t.open and (mode=='closed' or not t.echo)
    turns=[t for t in tt if eligible(t)]
    inside=[i for i in ii if eligible(i)]
    by_length=index(inside,lambda i:i.lengths)
    keys={'full':lambda t:t.key}
    if side==2:
        keys.update(left=lambda t:t.key[:2],right=lambda t:t.key[2:],middle=lambda t:t.key[1:3],
                    left3=lambda t:t.key[:3],right3=lambda t:t.key[1:],facing=lambda t:t.face)
    idx={k:index(inside,key) for k,key in keys.items()}
    for t in turns:
        def apart(i):
            return leaves[t.s].isdisjoint(leaves[i.s]) and t.s!=i.s
        t.hit={k:[i for i in idx[k].get(key(t),()) if apart(i)] for k,key in keys.items()}
        t.hamming=None
        if side==2:
            options=[(sum(a!=b for a,b in zip(i.flat,t.flat)), i.ink, i)
                         for i in by_length.get(t.lengths,()) if apart(i)]
            nearest=min(options,default=None)
            t.options=len(options)
            if nearest:
                n,_,t.near=nearest
                t.hamming=Fraction(len(t.flat)-n,len(t.flat))
    for kind in ['star','wrap','other']:
        u=[t for t in turns if t.kind==kind]
        val=[t for t in u if t.hamming is not None]
        totals.append(dict(side=side,mode=mode,kind=kind,turns=len(u),inside=len(inside),
                    **{k:sum(bool(t.hit[k]) for t in u) if k in keys else ''
                       for k in ['full','left','right','middle','left3','right3','facing']},
                    both=sum(bool(t.hit['left'] and t.hit['right']) for t in u) if side==2 else '',
                    comparable=len(val) if side==2 else '',
                    mean_best=round(float(mean(t.hamming for t in val)),5) if val else ''))
    return turns

def paired(turns,mode,pairs):
    by_scan=index([t for t in turns if t.kind=='wrap'],lambda t:t.s)
    for t in turns:
        if t.kind!='star' or t.hamming is None:continue
        for w in by_scan[t.s]:
            if abs(w.n-t.n)<2 or w.hamming is None:continue
            if max(abs(x-y) for x,y in zip(t.line,w.line))>5:continue
            pairs.append(dict(mode=mode,scan=t.s,star=t.ink,wrap=w.ink,
                previous=t.line[0],following=t.line[1],wrap_previous=w.line[0],wrap_following=w.line[1],
                star_copy=t.near.ink,wrap_copy=w.near.ink,star_match=str(t.hamming),wrap_match=str(w.hamming),
                star_options=t.options,wrap_options=w.options,
                win=(t.hamming>w.hamming)-(t.hamming<w.hamming),
                shorter=(t.line[0]<w.line[0])-(t.line[0]>w.line[0])))

def prefix_matches(turns,inside,ps):
    # Reversals include copies on the same scan for inspection.
    out=[]
    ordered=index(inside,lambda i:i.key)
    for t in turns:
        if t.kind!='star' or not t.hit['full']:continue
        for direction,items in [('source',[t]),('same',t.hit['full']),('same_leaf',[i for i in ordered[t.key] if i not in t.hit['full']]),('reverse',ordered[t.key[::-1]])]:
            for i in items:
                out.append(dict(star=t.ink,direction=direction,**describe(i,ps)))
    write(OUT/'echo.tsv',out)
    widths=[]
    def gap(i):
        return i.r[0].s[0].box[0]-i.l[-1].s[-1].box[2]
    for t in turns:
        if t.kind!='star' or not t.hit['full']:continue
        for direction,key in [('same',t.key),('reverse',t.key[::-1])]:
            for mode in ('actual','facing','lengths'):
                def rival(i):
                    a,b=i.key
                    if mode=='actual':return i.key==key
                    if i.echo or a[-1]!=key[0][-1] or b[0]!=key[1][0]:return False
                    return mode=='facing' or i.lengths==tuple(map(len,key))
                vals=[gap(i) for i in inside if rival(i)]
                widths.append(dict(star=t.ink,direction=direction,mode=mode,n=len(vals),
                    median=median(vals) if vals else '',at_most_20=sum(x<=20 for x in vals)))
    write(OUT/'widths.tsv',widths)
    counts=[]
    for kind,items in [('inside',inside),('wrap',turns),('star',turns),('other',turns)]:
        u=[t for t in items if t.kind==kind]
        for n in (1,4):
            x=[t for t in u if min(t.lengths)>=n]
            counts.append(dict(kind=kind,minimum=n,total=len(x),
                added=sum(t.key[0]==t.key[1][1:] for t in x),
                removed=sum(t.key[0][1:]==t.key[1] for t in x),
                same=sum(t.key[0]==t.key[1] for t in x)))
    write(OUT/'prefix.tsv',counts)

def main():
    ps=edition()
    totals,pairs,cases,scores=[],[],[],[]
    for side in [2,1]:
        tt,ii=census(ps,side)
        for mode in ('all','closed','distinct'):
            turns=match(tt,ii,ps,side,mode,totals)
            if side!=2:
                if mode=='all':prefix_matches(turns,ii,ps)
                continue
            paired(turns,mode,pairs)
            if mode!='all':continue
            wanted=set()
            for t in turns:
                if t.kind=='star':
                    wanted.add(t)
                    for key,v in t.hit.items():
                        wanted.update(v)
                scores.append(dict(scan=t.s,row=t.n,kind=t.kind,at=t.ink,open=int(t.open),repeat=int(t.echo),
                    **{k:' '.join(str(i.ink) for i in v) for k,v in t.hit.items()},
                    best=t.near.ink if t.hamming is not None else '',
                    sites=len(t.flat),equal=int(len(t.flat)*t.hamming) if t.hamming is not None else ''))
            for t in turns:
                if t.hamming is not None and (t.kind=='star' or t.hamming>=Fraction(17,23)):
                    wanted.update((t,t.near))
            middle={t.key[1:3] for t in turns if t.kind=='star' and t.hit['middle']}
            for i in ii:
                if i.key[2:0:-1] in middle:wanted.add(i)
            for t in sorted(wanted,key=lambda t:t.ink):
                cases.append(describe(t,ps))
    write(OUT/'totals.tsv',totals)
    write(OUT/'pairs.tsv',pairs)
    write(OUT/'turns.tsv',scores)
    write(OUT/'cases.tsv',cases)
    for mode,pp in index(pairs,lambda p:p['mode']).items():
        by_star=index(pp,lambda p:p['star'])
        for k in ('win','shorter'):
            print(mode,k,len(pp),len(by_star),Counter(p[k] for p in pp),
                  float(mean(mean(Fraction(1+p[k],2) for p in g) for g in by_star.values())))

if __name__=='__main__':
    main()
