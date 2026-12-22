"""Following marks after the two sequences, and an alternative based on line position."""
from third import *
def ending(pp):
    known={87,88,98,112,126,202}
    patterns={'direct':('G64','G75'),'long0':('G64','G57','G799'),'long1':('G64','G57','G8','G799'),
              'open0':('G64','G57','G9'),'open1':('G64','G57','G8','G9')}
    candidates={tuple(r['stem'].split()) for r in rows(D/'varieties.tsv')}|{head}
    crosses=[];edges=[];counts=[]
    for s,ll in pp.items():
        for l in ll:
            if l[0].kind!='line':continue
            groups_here={mode:list(units([l],mode)) for mode in ('index','trial')}
            full={mode:{addr(u) for u in w} for mode,w in groups_here.items()}
            for mode,w in groups_here.items():
                z=[code(u) if ok(u) else () for u in w]
                for i,q in enumerate(z):
                    if q[-1:]!=('G54',) or q[:-1] not in candidates:continue
                    preceded=i>0 and z[i-1]==q[:-1]+('G3','G75')
                    nxt=w[i+1][0] if i+1<len(w) else None
                    crosses.append(dict(mode=mode,selection=int(s in known),stem=string(q[:-1]),pair=int(preceded),
                              following=('end' if nxt is None else nxt.strict if nxt.certain else '?'),
                              next_ink=nxt.ink if nxt else '',**locations(w[i-int(preceded):i+1])))
            for i,m in enumerate(l):
                if m.base!='G64' or not m.certain:continue
                q=[]
                for j in range(i,min(i+4,len(l))):
                    b=l[j]
                    if not b.certain:break
                    q.extend([p[0] for p in b.components] if b.components else [b.base])
                    for name,t in patterns.items():
                        if tuple(q)!=t:continue
                        seg=l[i:j+1]
                        edges.append(dict(selection=int(s in known),form=name,last=int(j==len(l)-1),
                            **{k:int(addr(seg) in v) for k,v in full.items()},**loc(seg)))
                    if len(q)>=4:break
    for name in patterns:
        for mode in ['any','index','trial']:
            samples=[r for r in edges if not r['selection'] and r['form']==name and r.get(mode,1)]
            counts.append(dict(form=name,division=mode,n=len(samples),last=sum(r['last'] for r in samples)))
    store('crosses',crosses);store('terminal',edges);store('terminal-counts',counts)
if __name__=='__main__':ending(pages())
