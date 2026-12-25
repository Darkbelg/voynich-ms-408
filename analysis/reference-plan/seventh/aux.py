"""Look for a repeated neighbouring expression at the positions supplied by F218."""
import sys
from pathlib import Path
from collections import Counter
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent/'fourth/full'))
import find as f
c=f.c
def key(g):
    return tuple(m.strict if m.base=='G13' else m.base for m in g)
def spelling(g):
    return ' '.join(key(g))
sites=[];sums=[];hits=[]
for mode in ('index','trial'):
    for s,ll in f.book.items():
        for line in ll:
            if not line or line[0].kind!='line':continue
            groups=list(c.units([line],mode))
            for i,g in enumerate(groups):
                if not all(m.certain for m in g) or g[0].seg!=g[-1].seg:continue
                q=key(g);has=q[:1]==('G75',)
                q=q[has:]
                if len(q)!=2 or q[0] not in ('G64','G3') or q[-1] not in ('G13.1','G13.2'):continue
                h=dict(mode=mode,scan=s,line=g[0].line,ink=c.addr(g),box=c.boxes(g),has=int(has),middle=q[0],tip=g[-2].strict,slants=int(q[-1][-1]),firm=int(f.solid([g])),target=spelling(g))
                for col,j in [('next',1),('previous',-1),('fourth_before',-4)]:
                    a=i+j
                    u=groups[a] if 0<=a<len(groups) else []
                    if u and not all(m.certain and m.seg==g[0].seg for m in u):u=[]
                    h[col]=spelling(u)
                    h[col+'_ink']=c.addr(u)
                sites.append(h)
    for subset in ('all','other'):
        for strict in (0,1):
            for mark in [1,0]:
                for n in (1,2):
                    for what in ('next','previous','fourth_before'):
                        r=[t for t in sites if t['mode']==mode and t['slants']==n and (subset=='all' or t['scan']!=3)
                           and t['has']==mark and (not strict or t['tip'] in ('G64','G3b'))]
                        a,b=([t for t in r if t['middle']==m] for m in ('G64','G3'))
                        ca,cb=(Counter(t[what] for t in v if t[what]) for v in (a,b))
                        common=sorted(ca.keys()&cb.keys())
                        meta=dict(mode=mode,subset=subset,loop_required=strict,prefix=mark,slants=n,side=what)
                        sums.append(dict(**meta,lobes=len(a),shafts=len(b),lobes_seen=sum(ca.values()),shafts_seen=sum(cb.values()),shared=len(common)))
                        for w in common:
                            hits.append(dict(**meta,phrase=w,lobes=ca[w],shafts=cb[w],examples=' / '.join(t['ink'] for t in a+b if t[what]==w)))
c.save(d/'verbal.tsv',sites);c.save(d/'grammar.tsv',sums)
if hits:c.save(d/'partners.tsv',hits)
print('f1r',[(t['ink'],t['tip'],t['target'],t['next'],t['fourth_before']) for t in sites if t['scan']==3 and t['has'] and t['mode']=='index'])
