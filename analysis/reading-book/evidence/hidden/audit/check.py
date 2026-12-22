"""Recount masks directly from the twelfth book. Read only. Run with python3 -B."""
import csv, json, math, sys
from collections import Counter, defaultdict, namedtuple
from itertools import combinations, groupby
from pathlib import Path
from hashlib import sha256

H = Path(__file__).resolve().parents[1]
B = H.parents[1]
SHA = '441698e2ba85591d0ff50ae3df0012e409cdc2ef45b4ec4c2be9093026fec0d4'
TEST = {(87,i) for i in range(8,12)} | {(101,i) for i in range(1,11) if i!=5} | {(124,i) for i in range(19,22)}
EXCLUDE = {128,129,130,132,156,164,165,171,179,181}
HOLD = {87,88,101,102,*range(121,127)}
RESERVE = {37,38,39,40,73,74,75,76,101,102,103,104,119,120,131,132,145,146,147,148,167,168,175,176,191,192,199,200}
def fold(s,n):
    if (s,n) in TEST: return 7
    if s in HOLD: return -1
    if s in RESERVE: return 0
    return sum(s>=x for x in [3,43,83,121,159,183])
def read(file):
    with (H/file).open() as f:
        yield from csv.DictReader(f, delimiter='\t')

Site = namedtuple('Site','ink seg base tag x y old trial')
def pages():
    raw = (B/'readings.js').read_bytes()
    if sha256(raw).hexdigest()==SHA:
        return json.loads(raw.split(b'=',1)[1].rstrip(b';\n'))['pages']
    sys.path.insert(0,str(B))
    from evidence.carry.previous import pages as previous
    return previous('edition12')  # restore checks the digest
def extract():
    rows, detached, unsure = {},set(),set()
    for page in pages():
        s=page['scan']
        if not 3<=s<=206 or s in EXCLUDE: continue
        divisions = iter(page['divisions'])
        evidence = iter(page['evidence'])
        for n,kind,runs in page['lines']:
            r=[]
            for _,seg,_,_,_,marks in runs:
                for ink,members in groupby(marks,lambda m:m[0]):
                    ms=list(members)
                    for m in ms: trial=next(evidence)[0]
                    name='+'.join(m[1][1:] for m in ms) if all(m[1]!='?' and not m[4] for m in ms) else '?'
                    tag='+'.join(m[2] or m[1] for m in ms)
                    r.append(Site(ink,seg,name,tag,min(m[5][0] for m in ms),max(m[5][2] for m in ms),'',trial))
                r[-1]=r[-1]._replace(old=next(divisions))
            if kind=='line' and all(m.old!='inside' for m in r):
                rows[s,n]=r
                if n in page.get('detachedRows',[]): detached.add((s,n))
                if n in page.get('layout',{}).get('open',[]): unsure.add((s,n))
        assert not list(divisions) and not list(evidence)
    return rows,detached,unsure

def check_boundary(lines,detached,unsure):
    counts=defaultdict(Counter)
    end=[defaultdict(Counter),defaultdict(Counter)]
    def contexts(r,i):
        for j in (1,2,3):
            if j>i or j+i>len(r): break
            v=r[i-j:i+j]
            if any(m.base=='?' or m.seg!=v[0].seg for m in v): break
            yield tuple(m.base for m in v)
    def turn(r,z):
        for side,marks in (('L',r[::-1]),('R',z)):
            for i,m in enumerate(marks[:3]):
                if m.base!='?': yield side,i,m.base
    for (s,n),r in lines.items():
        if (s,n) in detached or not 1<=fold(s,n)<=6: continue
        for i,b in enumerate(r[1:],1):
            a=r[i-1]
            d=b.x-a.y
            if a.seg!=b.seg or not (-25<=d<=6 or 20<=d<=150):continue
            for key in [(),*contexts(r,i)]: counts[key][d>=20]+=1
        if (s,n+1) not in lines or (s,n) in unsure:continue
        outcome=r[-1].old in {'layout','star','reviewed','lower','upper'}
        for side,i,v in turn(r,lines[s,n+1]):
            for refit in (0,1):
                if refit and (s,n+1) in detached: continue
                end[refit][outcome,side,i][v]+=1
    sites=iter(read('sites.tsv'))
    turns=iter(read('turns.tsv'))
    intervals=0
    for s,n in sorted(TEST):
        r=lines[s,n]
        for i,a in enumerate(r,1):
            t=next(sites)
            assert int(t['ink'])==a.ink and t['base']==a.base and t['book']==a.tag
            if i==len(r):continue
            intervals+=1
            q=counts[()][1]/counts[()].total()
            preds=[]
            for key in contexts(r,i):
                c=counts[key]
                q=(c[1]+q*5)/(c.total()+5)
                preds.append(round(q,6))
            assert float(t['pair'])==preds[0] and float(t['long'])==preds[-1]
        if (s,n+1) not in lines:continue
        t=next(turns)
        assert int(t['before'])==r[-1].ink and int(t['after'])==lines[s,n+1][0].ink
        values=[]
        for refit in (0,1):
            bits=Counter()
            for side,i,v in turn(r,lines[s,n+1]):
                a,b=(end[refit][k,side,i] for k in (0,1))
                z=math.log2((b[v]+2)/(b.total()+40)*(a.total()+40)/(a[v]+2))
                bits[side]+=z
                if i==0: bits[side+'1']=z
            bits['both']=bits['L']+bits['R']
            if not refit:assert all(abs(float(t[k])-v)<.000051 for k,v in bits.items())
            values.append(bits)
        print('turn',s,n,*(round(v['both'],5) for v in values))
    assert not list(sites) and not list(turns)
    print('verified intervals',intervals)

Case = namedtuple('Case','s n fold seg lo hi first last L R truth tags space echo pos cross')
def masks(lines,rule):
    for (s,n),row in lines.items():
        if fold(s,n)<0:continue
        for seg,g in groupby(row,lambda m:m.seg):
            u=list(g)
            cuts=[]
            offset={'left':-1,'right':1}.get(rule,0)
            for i,(a,b) in enumerate(zip(u,u[1:]),1):
                if rule=='old': include=a.old in {'possible','clear'}
                elif rule=='trial': include=a.trial=='space'
                else: include=(15 if rule=='15' else 20)<=b.x-a.y<=150
                if include: cuts.append(i+offset)
            v=[m.base for m in u]
            for j,l in enumerate(cuts):
                for h in cuts[j+1:j+(3 if rule=='mixed' else 2)]:
                    if l<3 or len(v)-h<3:continue
                    L,R=v[l-3:l],v[h:h+3]
                    if '?' in L+R:continue
                    out=v[l:h]
                    echo=out in [v[max(0,2*l-h):l],v[h:2*h-l]]
                    if h!=cuts[j+1]: out.insert(cuts[j+1]-l,'·')
                    yield Case(s,n,fold(s,n),seg,l,h,u[l].ink,u[h-1].ink,tuple(L),tuple(R),' '.join(out),
                               tuple(m.tag for m in u[l:h]),u[h].x-u[l-1].y,echo,l*3//len(v),
                               any(m.old=='wide' for m in u[l-3:h+2]))

def contexts(t,room):
    p=(t.space//40,) if room else ()
    yield ()
    if room:yield p
    for j in (1,2,3): yield p+t.L[-j:]+t.R[:j]

def fit(cases,fold,room):
    freq=defaultdict(Counter)
    for t in cases:
        if t.fold in (0,7,fold) or '?' in t.truth:continue
        for k in contexts(t,room): freq[k][t.truth]+=1
    info={k:(c.total(),sum(n for v,n in c.items() if '·' in v)) for k,c in freq.items()}
    def prob(keys,label):
        p=0
        for k in keys:
            if k in info:
                p=(freq[k][label]+p*5)/(info[k][0]+5*bool(k))
        return p
    cache={}
    def predict(t):
        chain=[]
        q=0
        guesses=[]
        for k in contexts(t,room):
            chain.append(k)
            if k in info:
                n,y=info[k]
                q=(y+5*q)/(n+5*bool(k))
                if k not in cache:
                    choices=set(freq[k])
                    if guesses:choices.add(guesses[-1][0])
                    cache[k]=min(choices,key=lambda v:(-prob(chain,v),v))
                mode=cache[k]
            guesses.append((mode,q))
        return guesses
    return freq[()],predict,prob

def check_masks(lines):
    streams={f:(iter(read(f+'prediction.tsv')),iter(read(f+'swap.tsv'))) for f in ('','new-')}
    for rule in ('wide','trial','old','15','left','right','mixed'):
        cases=list(masks(lines,rule))
        for f in range(8):
            testrows,swaps=streams['new-' if f==7 else '']
            for room in range(1+(rule=='mixed')):
                known,predict,prob=fit(cases,f,room)
                groups=defaultdict(list)
                for t in cases:
                    if t.fold!=f:continue
                    z=next(testrows)
                    pred=predict(t)
                    pairs=dict(rule=rule,fold=f,room=room,scan=t.s,row=t.n,first=t.first,last=t.last,space=t.space,echo=int(t.echo),pos=t.pos,
                        left=' '.join(t.L),right=' '.join(t.R),tags=' '.join(t.tags),truth=t.truth,available=int('?' not in t.truth),known=int(t.truth in known),
                        mode=pred[0][0],base=pred[room][0],pair=pred[room+1][0],both=pred[-1][0],joint=int('·' in t.truth))
                    assert all(str(v)==z[k] for k,v in pairs.items()), (pairs,z)
                    assert abs(float(z['cut'])-pred[-1][1])<=5.01e-8 and abs(float(z['cut_base'])-pred[room][1])<=5.01e-8
                    if rule!='mixed' and '?' not in t.truth and len(t.tags)>=3:
                        v=t.truth.split()
                        groups[t.s,len(v),v[0],v[-1]].append(t)
                for group in groups.values():
                    for a,b in combinations(group,2):
                        if a.truth==b.truth: continue
                        assert a.n!=b.n or a.seg!=b.seg or a.hi<=b.lo
                        if a.n==b.n and not (a.last<b.first or b.last<a.first):
                            print('omitted disjoint pair',rule,a.s,a.first,b.first)
                            continue
                        z=next(swaps)
                        assert int(z['a'])==a.first and int(z['b'])==b.first and z['rule']==rule
                        x=prob(contexts(a,0),a.truth)*prob(contexts(b,0),b.truth)
                        y=prob(contexts(a,0),b.truth)*prob(contexts(b,0),a.truth)
                        assert float(z['answer'])==(.5 if abs(x-y)<1e-14 else int(x>y))
                        assert int(z['known'])==int(a.truth in known and b.truth in known)
                        assert int(z['tags'])==int(a.tags[::len(a.tags)-1]==b.tags[::len(b.tags)-1])
                        assert int(z['pos'])==int(a.pos==b.pos) and int(z['echo'])==int(a.echo or b.echo)
        print('verified',rule,len(cases),'crossing interruptions incl. flanks',sum(t.cross for t in cases),flush=True)
    for seq in streams.values():
        for stream in seq:assert next(stream,None) is None

if __name__=='__main__':
    rows,detached,unsure=extract()
    check_boundary(rows,detached,unsure)
    eligible={k:r for k,r in rows.items() if k not in detached}
    check_masks(eligible)
