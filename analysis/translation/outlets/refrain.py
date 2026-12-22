"""Two groups move together in several lines. Test recurrence without fixing position."""
from shelf import *
arch=('G1','G87','G3','G57','G54')
oval=('G1',)+N
short=('G2','G296','G64','G75')
def unraised(q):return tuple('G2' if k=='G5' else k for k in q)
def label_lookup(pp):
    lookup=defaultdict(set)
    ids={m.word:[] for ll in pp.values() for l in ll for m in l}
    for ll in pp.values():
        for l in ll:
            for m in l:ids[m.word].append(m)
    for r in rows(HERE/'crowns/captions.tsv'):
        if r['mode']!='index' or r['certain']!='1' or r['role']!='mapped':continue
        u=sum((ids[int(w)] for w in r['words'].split()),[])
        assert addr(u)==r['ink']
        if len(u)>=3:lookup[code(u)].add(r['figure'])
    return lookup

def main(pp):
    lab=label_lookup(pp)
    dr=plants()
    mapped={v:[d for d in r['specimens'].split() if d in dr] for r in rows(D/'shelves.tsv') for v in [r['vessel']]}
    block={m.word:v for v,ll in shelves(pp).items() for l in ll for m in l}
    streak=[];sites=[];imitations=[];follows=[];roots=[]
    for mode in ('index','trial'):
        study=defaultdict(list)
        for s,ll in pp.items():
            track=defaultdict(list)
            for i,l in enumerate(ll):
                if l[0].kind!='line':continue
                U=list(units([l],mode))
                z=[code(u) if ok(u) else () for u in U]
                for j,q in enumerate(z):
                    if not q:continue
                    a=z[j-1] if j else ()
                    b=z[j+1] if j+1<len(z) else ()
                    v=block.get(U[j][0].word,'')
                    if unraised(q)==first:
                        rec=dict(mode=mode,block=v,slot=j+1,word_count=len(z),previous=string(a),following=string(b),
                                 prior_labels=string(sorted(lab.get(a,[]))),after_labels=string(sorted(lab.get(b,[]))),
                                 local=string(sorted((lab.get(a,set())|lab.get(b,set()))&set(mapped.get(v,[])))),**loc(U[j]))
                        roots.append(rec)
                        if v:study[q].append((v,j,rec,z))
                    if not b:continue
                    if q in (arch,oval) and unraised(b) in (short,first):
                        p=z[j-1] if j else ()
                        after=z[j+2] if j+2<len(z) else ()
                        sites.append(dict(mode=mode,opening=q[-2],ring=int(unraised(b)==first),bar=b[0],slot=j+1,
                            previous=string(p),following=string(after),before_labels=string(sorted(lab.get(p,[]))),
                            after_labels=string(sorted(lab.get(after,[]))),**loc(U[j]+U[j+1])))
                    if q==E and b in (arch,oval):
                        follows.append(dict(mode=mode,form=b[-2],next=string(z[j+2]) if j+2<len(z) else '',**loc(U[j]+U[j+1])))
                    for style in ('strict','tips','bar'):
                        w=tuple(code(t,'strict') for t in U[j:j+2]) if style=='strict' else (q,b) if style=='tips' else (unraised(q),unraised(b))
                        track[style,w].append((i,j+1,U[j]+U[j+1]))
            for (sty,pair),matches in track.items():
                sample={i:(j,u) for i,j,u in reversed(matches)}
                for i in sorted(sample):
                    if i-1 in sample or i+2 not in sample or i+1 not in sample:continue
                    k=i+3
                    while k in sample:k+=1
                    span=[sample[t] for t in range(i,k)]
                    streak.append(dict(mode=mode,style=sty,scan=s,n=k-i,first=string(pair[0]),second=string(pair[1]),
                        places=string(str(j) for j,u in span),ink=' / '.join(addr(u) for j,u in span),boxes=' / '.join(boxes(u) for j,u in span)))
        for q,samples in study.items():
            for (v,j,r,z),(t,h,b,y) in combinations(samples,2):
                if v==t:continue
                for direction in [-1,1]:
                    n=0
                    while 0<=j+(n+1)*direction<len(z) and 0<=h+(n+1)*direction<len(y):
                        a=z[j+(n+1)*direction]
                        if not a or a!=y[h+(n+1)*direction]:break
                        n+=1
                    if n:
                        imitations.append(dict(mode=mode,block=v,other=t,form=string(q),dir=direction,n=n,
                            extra=' / '.join(string(z[j+k*direction]) for k in range(1,n+1)),left=r['ink'],right=b['ink']))
    put('refrains',streak);put('refrain-ink',sites);put('following',follows);put('neighbours',roots)
    put('shared-next',imitations,['mode','block','other','form','dir','n','extra','left','right'])
if __name__=='__main__':main(pages())
