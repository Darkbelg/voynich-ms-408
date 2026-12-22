"""Cross-checking group order above and beyond a single opening or closing."""
from .model import *
from .decisions import classify
from itertools import combinations

def units(rs,m):
    for s,rr in rs.items():
        if s in PARTS|{129,130}:continue
        for row in rr:
            if row.kind!='line' or row.bad:continue
            groups=defaultdict(list)
            for i,(a,b,role,l,r) in enumerate(row.contexts()):
                if role!='line' or not -25<=distance(a,b,role)<=150:
                    groups.clear()
                    continue
                decision,grade,_=classify(row,m,a,b,role,l,r)
                if grade=='open':groups['trial'].clear()
                for name,cut in [('recorded',a.reason in ('clear','possible')),('trial',decision=='space'),
                                 ('width',distance(a,b,role)>=15),('shift',decision=='space')]:
                    if not cut: continue
                    q=groups[name]
                    q.append(i+1+int(name=='shift'))
                    if len(q)<3:continue
                    x,y,z=q[-3:]
                    if z>=len(row.sites) or row.sites[z].seg!=row.sites[x].seg:continue
                    if any(not -25<=distance(row.sites[j-1],row.sites[j],'line')<=150 for j in (x,y,z)):continue
                    sites=row.sites[x:z]
                    if len(sites)!=z-x or sites[0].seg!=sites[-1].seg or not all(t.codes for t in sites):continue
                    codes=tuple(t.codes for t in sites)
                    tip=(sites[y-x].ms[0][2],sites[-1].ms[-1][2])
                    yield name,s,row.n,sites[0].ink,sites[y-x].ink,sites[-1].ink,codes[:y-x],codes[y-x:],tip

def analyse(pages):
    rs=rows(pages)
    m=next(fits(rs,[0]))[1]
    train=defaultdict(Counter)
    left=defaultdict(Counter)
    right=defaultdict(Counter)
    tests=defaultdict(list)
    for rule,s,n,start,cut,end,a,b,tip in units(rs,m):
        if s not in RESERVE:
            train[rule][a,b]+=1
            left[rule][a]+=1
            right[rule][b]+=1
        else:
            tests[rule,s,len(b),b[0][0],b[-1][-1]].append((n,start,cut,end,a,b,tip))
    scores=defaultdict(lambda:defaultdict(Counter))
    examples=[]
    for (rule,s,*_),data in tests.items():
        joint=train[rule]
        total=joint.total()+len(right[rule])+1
        def weight(a,b):
            return joint[a,b]+10*(right[rule][b]+1)/total
        for u,v in combinations(data,2):
            a,b,tip=u[-3:]
            c,d,tip2=v[-3:]
            if a==c or b==d or u[0]==v[0]:continue
            # Factors for the left sides cancel. No floating point tie for two unseen pairs.
            t=weight(a,b)*weight(c,d)
            alt=weight(a,d)*weight(c,b)
            result='win' if t>alt else 'lose' if alt>t else 'tie'
            echo=bool({a,c}&{b,d})
            for k,include in [('all',True),('without_echo',not echo),('tips',not echo and tip==tip2),
                              ('same_left_end',not echo and a[-1][-1]==c[-1][-1]),
                              ('common',not echo and min(right[rule][b],right[rule][d],left[rule][a],left[rule][c])>=10)]:
                if include:scores[rule,k][s][result]+=1
            if result!='tie' and rule=='trial' and not echo and tip==tip2:
                examples.append(dict(scan=s,row1=u[0],from1=u[1],second1=u[2],to1=u[3],row2=v[0],from2=v[1],
                                  second2=v[2],to2=v[3],result=result,original1=joint[a,b],original2=joint[c,d],
                                  exchanged1=joint[a,d],exchanged2=joint[c,b]))
    out=[]
    for (rule,k),counts in sorted(scores.items()):
        c=sum(counts.values(),Counter())
        prop=[(a['win']+a['tie']/2)/a.total() for a in counts.values()]
        out.append(dict(rule=rule,subset=k,wins=c['win'],ties=c['tie'],losses=c['lose'],pages=len(prop),
                        above_half=sum(x>.5 for x in prop),below_half=sum(x<.5 for x in prop),mean=round(mean(prop),4)))
    write(HERE/'order.tsv',out)
    if examples:write(HERE/'order-cases.tsv',examples)
if __name__=='__main__':analyse(book())
