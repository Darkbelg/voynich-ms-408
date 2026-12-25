"""Line ends, interiors, and matched doublets. Work from the visual book, keep paths to each location."""
from collections import defaultdict, Counter
import sys
from pathlib import Path
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent/'eighth'))
import join as j
c=j.c
f=j.f
group={'early':range(4,121),'pools':range(137,155),'late':range(183,206),'leaf':[135,136]}
def seq(g,form):
    a=[]
    for m in g:
        if m.base=='G13' and form=='expanded':a.extend(x[0] for x in m.components)
        else:a.append(m.strict if form=='tagged' or m.base=='G13' else m.base)
    return tuple(a)
def fmt(q):return ' '.join(q)
def cases(zone,mode,form):
    for s in group[zone]:
        for row,state,groups in j.rows(s,mode):
            for i,g in enumerate(groups):
                if not i or not j.clean(g):continue
                h=groups[i-1]
                if h[-1].seg!=g[0].seg:continue
                if i+1==len(groups):
                    place='last'
                elif g[-1].seg!=groups[i+1][0].seg:place='break'
                else:place='inner'
                b=seq(g,form)
                if len(b)<2:continue
                prev=seq(h,form) if j.clean(h) else ()
                yield dict(zone=zone,mode=mode,form=form,scan=s,line=row,state=state,place=place,first=g[0].ink,
                      last=g[-1].ink,ink=c.addr(g),box=c.boxes(g),base=fmt(b[:-1]),near=b[-2],lastcode=b[-1],prior=fmt(prev),
                      priorink=c.addr(h),priorbox=c.boxes(h),strict=j.fmt(g),prevstrict=j.fmt(h),firm=int(f.solid([h,g])))
def comparison(z,rows):
    ctr=defaultdict(Counter)
    for r in rows:
        for v in ['*',r['near']]:ctr[v,r['place']][r['lastcode']]+=1
    for (a,place),s in sorted(ctr.items()):
        yield dict(**z,before=a,place=place,n=sum(s.values()),**{g:s[g] for g in ('G799','G54','G63','G75','G9','G87','G296','G64','G13.1','G13.2')},rest=' / '.join(str(g)+' '+str(n) for g,n in s.most_common() if g not in ('G799','G54','G63','G75','G9','G87','G296','G64','G13.1','G13.2')))
def matched(z,rs):
    seen=defaultdict(list)
    for r in rs:
        if r['place']=='inner' and r['prior']:seen[r['prior'],r['base']].append(r)
    for a in rs:
        if a['place']!='last' or not a['prior']:continue
        for b in seen[a['prior'],a['base']]:
            if a['scan']==b['scan'] and a['line']==b['line']:continue
            yield dict(**z,near=a['near'],end=a['lastcode'],inner=b['lastcode'],positions=len((a['prior']+' '+a['base']).split()),prior=a['prior'],base=a['base'],on_edge=a['first'],inside=b['first'],a=a['priorink']+' / '+a['ink'],b=b['priorink']+' / '+b['ink'],a_box=a['priorbox']+' / '+a['box'],b_box=b['priorbox']+' / '+b['box'],same_scan=int(a['scan']==b['scan']),firm=int(a['firm'] and b['firm']))
def series(name):
    ct=[];hits=[];loc=[]
    for mode,form in [('index','whole'),('index','expanded'),('trial','whole'),('index','tagged')]:
        z=dict(zone=name,mode=mode,form=form)
        w=list(cases(name,mode,form))
        if form=='whole' and mode=='index':loc=w
        ct.extend(comparison(z,w));hh=list(matched(z,w));hits.extend(hh)
        if form=='whole' and mode=='index':print(name,len(w),len(hh),Counter((t['near'],t['inner']) for t in hh if t['end']=='G799'))
    for fn,ts in [('rates',ct),('pairs',hits),('occurrences',loc)]:c.save(d/(name+'-'+fn+'.tsv'),ts or [{'zone':name}])
if __name__=='__main__':
    for name in sys.argv[1:]:series(name)
