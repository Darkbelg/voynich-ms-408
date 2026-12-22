"""Measure nine ways to assign stars to lines."""
from .base import *
TEST={191,192,199,200}
LEAD={183,187,188}
METHODS='body first head middle half before after midBefore midAfter'.split()
def sample(s):
    return 'reserve' if s in TEST else 'leads' if s in LEAD else 'other'
def geometry(ps):
    rr=rows(ps)
    stars=list(table(ROOT/'analysis/blocks/tests/stars.tsv'))
    assert len(stars)==299
    retain,block=align()
    frames=[]
    assignments=[]
    for s in sorted(STAR):
        page=ps[s-1]
        lines=[r for r in rr[s] if r.kind=='line']
        first=[r.sites[0] for r in lines]
        def ok(r):
            return not r.bad and not r.unsure and r.n not in page.get('detachedRows',[])
        body=[median(mean(a.box[1::2]) for a in (r.sites[1:6] or r.sites)) for r in lines]
        pitch=median(b-a for a,b in pairwise(body))
        right=[max(a.box[2] for a in r.sites) for r in lines]
        edge=sorted(right)[(9*len(lines)-1)//10]
        left=median(a.box[0] for a in first)
        pos={}
        for i,r in enumerate(lines):
            a=first[i]
            y=body[i]
            b=y+first[i-1].box[1]-body[i-1]
            j=(i+1)%len(lines)
            h=y+first[j].box[1]-body[j]
            pos[r.n]=dict(zip(METHODS,(y,mean(a.box[1::2]),a.box[1],(y+a.box[1])/2,y-pitch/2,b,h,(y+b)/2,(y+h)/2),strict=True))
        hit=defaultdict(list)
        for t in stars:
            if int(t['scan'])!=s:continue
            x,y=float(t['x']),float(t['y'])
            eligible=[r.n for r in lines if x-50<=r.sites[0].box[0]<=left+300]
            out=dict(scan=s,set=sample(s),order=t['order'],x=x,y=y,old=t['row'])
            for k in METHODS:
                (d,n),(d2,n2)=sorted((abs(y-pos[n][k]),n) for n in eligible)[:2]
                hit[n,k].append(t['order'])
                out.update({k:n,k+'Dist':d,k+'Lead':d2-d})
            assignments.append(out)
        for i,r in enumerate(lines):
            a=first[i]
            q=lines[i-1] if i else None
            prev=q.sites[-1] if q else None
            valid=bool(q and q.next is r and ok(q) and ok(r))
            blank=(edge-right[i-1])/(edge-left) if i else None
            frames.append(dict(scan=s,set=sample(s),row=r.n,start=a.ink,cut=prev.ink if i else '',valid=int(valid),blank=blank,
                initial=full(a),box=box([a]),y=body[i],pitch=pitch,retained=int((s,r.n) in retain),blocked=int((s,r.n) in block),
                decision=page['evidence'][prev.idx][0] if prev else '',**{k:' '.join(hit[r.n,k]) for k in METHODS}))
    return frames,assignments
def main():
    fr,ass=geometry(edition())
    write(OUT/'lines.tsv',fr);write(OUT/'stars.tsv',ass)
    stats=[]
    for name in ['all','leads','other','reserve']+list(sorted(STAR)):
        pool=[t for t in fr if name in ('all',t['set'],t['scan'])]
        for cut in (.10,.15,.20):
            for k in METHODS:
                n=Counter((bool(t[k]),t['blank']>=cut) for t in pool if t['valid'])
                stats.append(dict(sample=name,blank=cut,method=k,placed=sum(len(t[k].split()) for t in pool),
                    duplicates=sum(max(0,len(t[k].split())-1) for t in pool),first=sum(bool(t[k]) for t in pool if t['row']==1),
                    excluded=sum(bool(t[k]) for t in pool if not t['valid'] and t['row']!=1),matched=n[1,1],missed=n[0,1],extra=n[1,0],ordinary=n[0,0]))
    write(OUT/'scores.tsv',stats)
    for k in METHODS:
        print(k,[(t['sample'],t['matched'],t['extra'],t['duplicates']) for t in stats if t['sample'] in ('all','leads','other','reserve') and t['blank']==.15 and t['method']==k])
if __name__=='__main__':main()
