"""An exploratory reversal on f44v and f114v. See turn-plan.md."""
from juice import *
from random import Random
from itertools import permutations
def run():
    pp=pages()
    h=herbal(pp,plants())
    herb={id(m):k for k in h_context() for l in h[k] for m in l}
    ss={}
    for x in rows(HERE/'formulas/stars.tsv'):
        if x['rule']=='group' and x['pooled']=='0':
            for j in range(int(x['start']),int(x['end'])+1):ss[int(x['scan']),j]=x['scan']+'-'+x['start']
    rng=Random(408129)
    checks=[];obs=[];outer=[];matches=[];perms=[];opportunities=[]
    for strict,mode in product((1,0),('index','trial')):
        settings=dict(strict=strict,mode=mode)
        ring=('G87','G3a','G13.2') if strict else ('G87','G3','G13')
        pop=forms['poppy']
        triples=defaultdict(list);natural=defaultdict(list);stars=[]
        def record(us):
            u=[m for v in us for m in v]
            return dict(scan=u[0].scan,row=u[0].line,ink=addr(u),box=boxes(u),codes=' / '.join(' '.join(seq(v)) for v in us))
        def basal(p):
            return p[1:] if p[:1]==('G1',) else p
        targets={q:' '.join(names) for mid,name in [(pop,'poppy'),(a,'long'),(b,'short')] for q,names in
            [(tuple(v[0] for v in vv),tuple(v[1] for v in vv)) for vv in permutations([(ring,'ring'),(mid,name),(Y,'juice')])]}
        for scan,ll in pp.items():
            for l in ll:
                if not l or l[0].kind!='line': continue
                us=list(units([l],mode))
                z=[seq(u,strict) if all(m.certain for m in u) else () for u in us]
                block=ss.get((scan,l[0].line))
                for i,(p,q) in enumerate(zip(z,z[1:])):
                    if p and q:natural[scan,p,q].append(addr(us[i]+us[i+1]))
                for i,(p,q,r) in enumerate(zip(z,z[1:],z[2:])):
                    if not (p and q and r):continue
                    us0=us[i:i+3]
                    pr=basal(p)
                    if (pr,r) in [(ring,Y),(Y,ring)] or (pr,q,r) in targets:
                        rec=dict(**settings,**record(us0),triangle=int(pr!=p),order=targets.get((pr,q,r),'other'))
                        outer.append(rec)
                    if min(len(p),len(q),len(r))<3:continue
                    if block:stars.append((scan,p,q,r,us0,(scan,len(r),int(i+3==len(us)))))
                    if not (len({p,q,r})==3 and herb.get(id(us0[0][0])) and herb.get(id(us0[0][0]))==herb.get(id(us0[-1][-1]))): continue
                    triples[r,q].append((p,us0))
        for plus in (0,1):
            banks=defaultdict(list);tasks=defaultdict(list)
            for s,p,q,r,us0,slot in stars:banks[slot].append(r)
            all_hits=twice=0
            for s,p,q,r,us0,slot in stars:
                key=basal(p) if plus else p
                if plus and key==p: continue
                alt=natural[s,key,q]
                cand=triples.get((key,q),[])
                if not cand:continue
                allowed=Counter(x for x,body in cand if len(x)==len(r))
                if not allowed:continue
                same=[u for u in alt if u!=addr(us0[0]+us0[1])]
                tasks[slot].append((allowed,int(bool(same))))
                opportunities.append(dict(**settings,triangle=plus,scan=s,line=us0[0][0].line,ink=addr(us0[0]+us0[1]+us0[2]),chances=sum(allowed.values()),
                    hits=allowed[r],second=int(bool(same)),bank=len(banks[slot]),expected=sum(allowed[v] for v in banks[slot])/len(banks[slot])))
                for x,body in cand:
                    if x!=r:continue
                    all_hits+=1;twice+=bool(same)
                    rr=record(body)
                    matches.append(dict(**settings,triangle=plus,herbal=rr['scan'],left=rr['ink'],left_box=rr['box'],read=rr['codes'],
                        **record(us0),other=' / '.join(same)))
            n=9999
            nx=[];ny=[]
            for step in range(n):
                y=x=0
                for slot,entries in tasks.items():
                    for r,(choice,multi) in zip(rng.sample(banks[slot],len(entries)),entries):
                        x+=choice[r]
                        if multi:y+=choice[r]
                nx.append(x);ny.append(y)
            for second,num,v in [(0,all_hits,nx),(1,twice,ny)]:
                checks.append(dict(**settings,triangle=plus,second=second,positions=sum(len(v) for v in tasks.values()),
                       opportunities=sum(sum(allowed.values()) for vec in tasks.values() for allowed,flag in vec if flag>=second),
                       hits=num,expected=round(sum(v)/n,4),shuffles=n,ge=sum(k>=num for k in v),any=sum(bool(k) for k in v)))
        for k in sorted(targets.values()):
            for pref in (0,1):
                group=[o for o in outer if all(o[x]==y for x,y in settings.items()) and o['order']==k and o['triangle']==pref]
                perms.append(dict(**settings,order=k,triangle=pref,hits=len(group),scans=' '.join(str(o['scan']) for o in group)))
    output('turn-tests',checks)
    output('turn-opportunities',opportunities)
    output('turn-hits',matches)
    output('turn-all',outer)
    output('turn-orders',perms)
if __name__=='__main__':run()
