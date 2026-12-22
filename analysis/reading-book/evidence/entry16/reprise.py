"""Exploratory suffix matches after examining first and last groups."""
from more import layout
from test import *

def hits(x,y):
    n=0
    while n<min(len(x),len(y)) and x[-1-n]==y[-1-n]:n+=1
    return n

def main():
    ps=source()
    v=layout(ps)+collect(ps)
    source_blocks={(b.s,b.r,b.t):b for b in v if b.mode=='book' and b.kind!='unmarked'}
    cases=[]
    for s,rr in rows(ps).items():
        if s not in {b.s for b in source_blocks.values()}:continue
        p=ps[s-1]
        g={r.n:r for r in rr if r.kind=='line' and not r.bad and not r.unsure
            and r.n not in p.get('detachedRows',[]) and len({a.seg for a in r.sites})==1}
        for r,t in itertools.combinations(sorted(g),2):
            if any(k not in g for k in range(r,t+1)) or any(g[k].next is not g[k+1] for k in range(r,t)):continue
            a,b=edge(g[r],p,'book',False),edge(g[t],p,'book',True)
            if not (a and b and all(q.codes for q in a+b)):continue
            x,y=key(a),key(b)
            orig=source_blocks.get((s,r,t+1))
            cases.append(dict(scan=s,folio=p['label'],row=r,endrow=t,lines=t-r+1,
                actual=orig.kind if orig else '',sample=orig.sample if orig else '',
                opening=a[0].ink,closing=b[-1].ink,a=words(x),b=words(y),
                la=len(x),lb=len(y),overlap=hits(x,y),expand=int(len(x)==1+len(y) and x[1:]==y),
                a_box=' '.join(map(str,box(a))),b_box=' '.join(map(str,box(b))),
                local=str(HERE.parents[2]/p['source']),yale=p['yale']))
    z=[t for t in cases if t['actual']]
    matched={(t['scan'],t['row'],t['endrow']+1) for t in z}
    assert matched=={k for k,b in source_blocks.items() if b.clean or b.kind=='star'}
    write(OUT/'edge-cases.tsv',[t for t in cases if t['actual'] or t['overlap']>=4 or t['expand']])
    tbl=[]
    for name in ('layout','star'):
        elig=[t for t in z if t['actual']==name]
        for trial,fit in [('any',lambda a,b:True),('lines',lambda a,b:a['lines']==b['lines']),
                          ('opening',lambda a,b:a['opening']==b['opening']),
                          ('closing',lambda a,b:a['closing']==b['closing']),
                          ('both_lengths',lambda a,b:a['la']==b['la'] and a['lb']==b['lb'])]:
            pairs=[(t,[u for u in cases if u['scan']==t['scan'] and not u['actual'] and fit(t,u)]) for t in elig]
            pairs=[(t,c) for t,c in pairs if c]
            for k,fn in [('two',lambda a:a['overlap']>=2),('three',lambda a:a['overlap']>=3),('four',lambda a:a['overlap']>=4),
                         ('five',lambda a:a['overlap']>=5),('first_plus',lambda a:a['expand'] and a['lb']>=3)]:
                tbl.append(dict(kind=name,rule=trial,test=k,entries=len(pairs),controls=sum(len(c) for _,c in pairs),
                    successes=sum(int(fn(t)) for t,c in pairs),expected=round(sum(mean(fn(u) for u in c) for t,c in pairs),5)))
    write(OUT/'edge-check.tsv',tbl)
    print(Counter((a['actual'],a['overlap']) for a in cases))
    print(Counter((a['actual'],a['lb']) for a in cases if a['expand']))
    # Count aligned other sequences of five at any point in the page, preserving tips.
    locations=[]
    needle=next(t['b'] for t in z if t['scan']==144 and t['row']==23)
    for s,rr in rows(ps).items():
        for r in rr:
            if r.kind!='line' or r.bad or r.unsure:continue
            for i in range(len(r.sites)-4):
                u=r.sites[i:i+5]
                if u[0].seg!=u[-1].seg or not all(a.codes for a in u) or words(key(u))!=needle:continue
                l=r.sites[i-1] if i and u[0].seg==r.sites[i-1].seg else None
                v=r.sites[i+5] if i+5<len(r.sites) and u[-1].seg==r.sites[i+5].seg else None
                p=ps[s-1]
                locations.append(dict(scan=s,folio=p['label'],row=r.n,first=u[0].ink,last=u[-1].ink,box=' '.join(map(str,box(u))),
                    prefix=words(key([l])) if l else '',suffix=words(key([v])) if v else '',
                    left=p['evidence'][l.idx][:2] if l else '',right=p['evidence'][u[-1].idx][:2],
                    gap_left=u[0].box[0]-l.box[2] if l else '',gap_right=v.box[0]-u[-1].box[2] if v else '',
                    local=str(HERE.parents[2]/p['source']),yale=p['yale']))
    write(OUT/'f79v.tsv',locations)
    print('Parallel groups',len(locations))
if __name__=='__main__':main()
