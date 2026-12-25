"""Prespecified G75 comparisons at screened interruptions. Print only requested partition."""
from geometry import *
from collections import defaultdict, Counter
from statistics import mean
import random
EXCLUDE={54,60,153,286,330,37,42,70,90,131,173,220,284,300}
def positions(a,ix,role,z):
    return [dict(**z,role=role,num=n,ink=a[n].ink,part=a[n].part,aliases=' '.join(map(str,a[n].aliases)),box=' '.join(map(str,a[n].box)),word=a[n].word,base=a[n].base,variant=a[n].strict,tentative=a[n].tentative) for n in ix]
def frame(batch):
    evidence=[];entries=[]
    for n,(s,a,j,gap,y,xmin,xmax) in enumerate(sites(),1):
        if (s<=54)!=(batch=='explore'):continue
        z=dict(no=n,scan=s,leaf=(s+1)//2,folio=sources[s]['yale_label'],row=a[0].line,plant=int(n not in EXCLUDE))
        # Count only certain endpoints. For controls require both neighbours.
        eligible=lambda m:m.certain and bool(m.base) and m.base.startswith('G')
        if not (eligible(a[j-1]) and eligible(a[j])):continue
        for mode in ('width','index'):
            controls=[]
            for i,(l,r) in enumerate(itertools.pairwise(a),1):
                if l.ink==r.ink or l.seg!=r.seg or not eligible(l) or not eligible(r):continue
                g=r.box[0]-l.box[2]
                if g<=80 and (g>=20 if mode=='width' else l.word!=r.word):controls.append(i)
            if not controls:continue
            for side,offset,t,near in [('before',-1,len(a)-1,a[-1].box[2]>=xmax-150),('after',0,0,a[0].box[0]<=xmin+150)]:
                idx=[i+offset for i in controls]
                c=[a[i].base for i in idx];outer=a[t]
                w=dict(**z,mode=mode,side=side)
                entries.append(dict(**w,target=a[j+offset].base,margin=outer.base if eligible(outer) else '',near=int(near),n=len(c),G75=c.count('G75'),G799=c.count('G799')))
                evidence+=positions(a,[j+offset],'plant',w)+positions(a,idx,'ordinary',w)+positions(a,[t],'edge',w)
    save(batch+'-ink.tsv',evidence);save(batch+'-rows.tsv',entries)
    return entries
def boot(deltas):
    # Re-draw whole leaf clusters with replacement. Deterministic percentile band.
    vals=[(sum(v),len(v)) for v in deltas.values()]
    rand=random.Random(408)
    def draw():
        p=rand.choices(vals,k=len(vals))
        return sum(q[0] for q in p)/sum(q[1] for q in p)
    arr=sorted(draw() for _ in range(5000))
    return round(100*arr[124],2),round(100*arr[4874],2)
def run(batch):
    entries=frame(batch);out=[]
    for mask in ('plant','all'):
      for m in ['width','index']:
       for c,side in [('G75','before'),('G75','after'),('G799','before')]:
        current=[a for a in entries if a['side']==side and a['mode']==m and (mask=='all' or a['plant'])]
        for scope in ('baseline','line','near'):
            sub=[a for a in current if scope=='baseline' or (a['margin'] and (scope=='line' or a['near']))]
            x=sum(a['target']==c for a in sub)
            y=sum(a[c]/a['n'] for a in sub)
            edge=sum(a['margin']==c for a in sub) if scope!='baseline' else ''
            leaf=defaultdict(list)
            for a in sub:
                leaf[a['leaf']].append((a['target']==c)-(a[c]/a['n'] if scope=='baseline' else (a['margin']==c)))
            lo,hi=boot(leaf)
            rec=dict(screen=mask,mode=m,code=c,side=side,scope=scope,leaves=len(leaf),rows=len(sub),drawing=x,mean_controls=round(y,3),ordinary=sum(a[c] for a in sub),sites=sum(a['n'] for a in sub),edge=edge,difference_pp=round(100*(x-(y if scope=='baseline' else edge))/len(sub),2),low_pp=lo,high_pp=hi)
            out.append(rec)
            if mask=='plant':print(*rec.values())
    save(batch+'-scores.tsv',out)
if __name__=='__main__':
    assert sys.argv[1] in ('explore','held')
    run(sys.argv[1])
