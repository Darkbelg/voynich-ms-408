"""Look for paired masked stretches, each crossing a group boundary."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import pairwise
from math import comb
from statistics import median
from ..model import book, rows, HERE, table, write
from ..twosides19.base import STAR, SCANS, box, leaf
from ..distances.find import full, gap
OUT=HERE/'chain20'

def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()=='b2c801bb05639321e98ce0b0d21edce68993b82b2ccd566ff0a96055728b08a0':
        return book()
    from ..carry.previous import pages
    return pages('edition19')

def align():
    marks=set()
    blocked=set()
    for r in table(HERE/'twosides19/alignment.tsv'):
        s=int(r['scan'])
        if r['retained']=='1':
            marks.add((s,int(r['target'])))
        if not r['target']:
            for k in ('a_first','a_three','a_parts','b_first','b_three','b_parts'):
                for n in r[k].split()[::2]:
                    blocked.add((s,int(n)))
    assert not marks & blocked and len(marks)==192
    return marks,blocked

def extract(ps,rr,mode):
    marks,blocked=align()
    cuts=[]
    for s in sorted(SCANS):
        p=ps[s-1]
        def ok(r):
            return r is not None and r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])
        def space(a,b):
            return p['evidence'][a.idx][0]=='space' if mode=='book' else gap(a,b)>=15
        def add(kind,r,q,l,h):
            def side(u,leftward):
                v=u[:9]
                out=[]
                for x in v:
                    if not x.codes or x.seg!=v[0].seg:break
                    if out:
                        d=gap(x,out[-1]) if leftward else gap(out[-1],x)
                        if not -25<=d<=150:break
                    out.append(x)
                bounds=tuple(space(a,b) for a,b in pairwise(out)) if not leftward else tuple(space(b,a) for a,b in pairwise(out))
                return out, tuple(map(full,out)),bounds
            # Retain row turns even if only one side supplies a frame.
            a,b=side(l,True),side(h,False)
            if max(len(a[0]),len(b[0]))<4:return
            cuts.append(dict(kind=kind,scan=s,row=r.n,nxt=q.n,cut=l[0].ink,start=h[0].ink,
                        blank=round((edge-max(x.box[2] for x in r.sites))/(edge-left),4) if r is not q else '',
                        px=gap(l[0],h[0]) if r is q else '',stop=int(r.end) if r is not q else '',a=a,b=b))
        lines=[r for r in rr[s] if r.kind=='line']
        if not lines:continue
        left=median(min(a.box[0] for a in r.sites) for r in lines)
        edge=sorted(max(a.box[2] for a in r.sites) for r in lines)[(9*len(lines)-1)//10]
        for r in lines:
            if not ok(r):continue
            u=r.sites
            for i in range(5,len(u)-4):
                if u[i-1].seg==u[i].seg and -25<=gap(u[i-1],u[i])<=150 and space(u[i-1],u[i]):
                    add('inside',r,r,u[:i][::-1],u[i:])
            q=r.next
            if not ok(q) or (s,q.n) in blocked:continue
            kind=('star' if (s,q.n) in marks else 'turn') if s in STAR else ('stop' if r.end else 'wrap')
            add(kind,r,q,u[::-1],q.sites)
    return cuts

def key(c,side,n,hide=1):
    u,w,d=c[side]
    if len(w)>=n+1 and any(d[1:n]):
        return w[hide:n+1],d[:n]

def lookup(cuts,n,hide=1):
    pool=defaultdict(list)
    for c in cuts:
        if c['kind']!='inside':
            for j in ('a','b'):
                t=key(c,j,n,hide)
                if t:pool[j,t,c['kind']].append(c)
    def hits(c,j,kind):
        return [v for v in pool.get((j,key(c,j,n,hide),kind),()) if leaf(v['scan'])!=leaf(c['scan'])]
    return hits

def describe(c,n):
    a,b=c['a'][0][:n+1][::-1],c['b'][0][:n+1]
    return dict(**{k:v for k,v in c.items() if k not in ('a','b')},
                left=' '.join(str(x.ink) for x in a),right=' '.join(str(x.ink) for x in b),
                leftBox=box(a) if a else '',rightBox=box(b) if b else '')

def compare(mode,cuts,n,hide,summary,examples,refs):
    hits=lookup(cuts,n,hide)
    # Reassign observed star counts without replacement on each source scan.
    # Preserve whether each side can supply a frame. A site may match both sides.
    def stratum(v):
        return v['scan'],bool(key(v,'a',n,hide)),bool(key(v,'b',n,hide))
    total=Counter(stratum(v) for v in cuts if v['kind'] in ('star','turn'))
    stars=Counter(stratum(v) for v in cuts if v['kind']=='star')
    def misses(keys):
        p=1
        for g,k in Counter(stratum(v) for v in keys.values()).items():
            p*=comb(total[g]-k,stars[g])/comb(total[g],stars[g])
        return p
    groups=defaultdict(Counter)
    for c in cuts:
        if not all(key(c,j,n,hide) for j in 'ab'):continue
        group=c['kind']
        count=groups[group]
        count['eligible']+=1
        L,R=[{v['cut']:v for k in ('star','turn') for v in hits(c,j,k)} for j in 'ab']
        if not (L or R):continue
        S={k:L[k] for k in L.keys() & R.keys()}
        A,B,J=([v for v in side.values() if v['kind']=='star'] for side in (L,R,S))
        count['closing']+=bool(A)
        count['opening']+=bool(B)
        count['both']+=bool(A and B)
        count['joint']+=bool(J)
        count['expectedBoth']+=1-misses(L)-misses(R)+misses(L|R)
        count['expectedJoint']+=1-misses(S)
        if A and B and hide==1:
            examples.append(dict(mode=mode,n=n,**describe(c,n),
                          starClosing=' '.join(str(v['cut']) for v in A),starOpening=' '.join(str(v['start']) for v in B),
                          joint=' '.join(str(v['cut']) for v in J),
                          otherTurnClosing=len(L)-len(A),otherTurnOpening=len(R)-len(B),
                          otherWrapClosing=len(hits(c,'a','wrap')),otherWrapOpening=len(hits(c,'b','wrap')),
                          sameFacingClosing=sum(v['a'][1][0]==c['a'][1][0] for v in A),
                          sameFacingOpening=sum(v['b'][1][0]==c['b'][1][0] for v in B)))
            for v in A+B:
                refs[v['cut']]=describe(v,6)
    for g,t in sorted(groups.items()):
        summary.append(dict(mode=mode,n=n,hide=hide,kind=g,**{k:round(t[k],5)+0 for k in
            ('eligible','closing','opening','both','expectedBoth','joint','expectedJoint')}))

def follow(ps,rr):
    # Search all single-segment lines, with no supplied breaks.
    line=next(r for r in rr[169] if r.n==2).sites
    words=tuple(map(full,line[17:29]))
    matches=[]
    for scan in sorted(SCANS):
        p=ps[scan-1]
        for r in rr[scan]:
            if r.kind!='line':continue
            u=r.sites
            codes=tuple(full(x) if x.codes else None for x in u)
            for i in range(len(u)-8):
                if codes[i:i+9]!=words[2:11]:continue
                v=u[i:i+9]
                if len({x.seg for x in v})!=1:continue
                lo,hi=max(i-2,0),i+10
                extended=u[lo:hi]
                whole=codes[lo:hi]==words and len({x.seg for x in extended})==1
                target=extended if whole else v
                matches.append(dict(scan=scan,folio=p['label'],row=r.n,whole12=int(whole),
                    first=target[0].ink,last=target[-1].ink,box=box(target),
                    coreStart=v[0].ink,cut=v[3].ink,coreEnd=v[-1].ink,
                    before=gap(u[i-1],v[0]) if i else "",after=gap(v[-1],u[i+9]) if i+9<len(u) else "",
                    gaps=' '.join(str(gap(a,b)) for a,b in pairwise(target)),
                    spaces=' '.join(str(a.ink) for a in target[:-1] if p['evidence'][a.idx][0]=='space')))
    write(OUT/'copies.tsv',matches)

def main():
    ps=edition()
    rr=rows(ps)
    follow(ps,rr)
    summary,examples,refs=[],[],{}
    for mode in ('book','px'):
        cuts=extract(ps,rr,mode)
        for n in (3,4,5,6):
            compare(mode,cuts,n,1,summary,examples,refs)
        compare(mode,cuts,5,0,summary,examples,refs)
        if mode=='book':
            for c in cuts:
                if c['cut']==137014041:
                    v=next(r for r in rr[137] if r.n==14)
                    w=tuple(full(x) for x in v.sites)
                    assert w[33:37]==w[37:41]==w[42:46]
                    q=next(m for m in cuts if m['cut']==137014059)
                    assert key(c,'b',5)==key(q,'b',5)
                    refs[q['cut']]=describe(q,5)
    write(OUT/'scores.tsv',summary)
    write(OUT/'matches.tsv',examples)
    write(OUT/'references.tsv',[refs[k] for k in sorted(refs)])
    src=[t for t in table(HERE/'twosides19/sources.tsv') if int(t['scan']) in SCANS]
    assert len(src)==len(SCANS)
    for t in src:
        p=ps[int(t['scan'])-1]
        f=HERE.parents[2]/p['source']
        assert f.is_file() and str(f)==t['local'] and t['yale']==p['yale']

if __name__=='__main__':main()
