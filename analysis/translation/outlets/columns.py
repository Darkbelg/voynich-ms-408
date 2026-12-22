"""What else can four consecutive rows sharing a second group tell us?"""
from root import *

def series(pp):
    starts=[];blocks=[];adj=[];tallies=[]
    dr=plants()
    ids=defaultdict(list)
    for k,ll in herbal(pp,dr).items():
        if ll:ids[ll[0][0].scan].append(k)
    for mode,style in product(('index','trial'),('strict','tips','bar')):
        def norm(g):
            q=code(g,style if style!='bar' else 'tips')
            return tuple('G2' if k=='G5' and style=='bar' else k for k in q)
        target=[list(units([l],mode)) for l in pp[120] if 6<=l[0].line<=9]
        sequence=[norm(z[0]) for z in target]
        key=norm(target[2][1])
        meta=dict(mode=mode,style=style)
        counts=Counter()
        for s,ll in pp.items():
            w=[list(units([l],mode)) if l[0].kind=='line' else [] for l in ll]
            x=[[norm(u) if ok(u) else () for u in us] for us in w]
            for i,z in enumerate(x):
                if not z:continue
                for j,q in enumerate(z):
                    if len(q)<3:continue
                    if q==key or q==norm(target[0][1]):
                        lo=max(j-1,0);hi=min(j+2,len(z))
                        starts.append(dict(**meta,position=j+1,previous=string(z[j-1]) if j else '',following=string(z[j+1]) if j+1<len(z) else '',target=addr(w[i][j]),**loc(sum(w[i][lo:hi],[]))))
                    if i and len(x[i-1])>j and x[i-1][j]==q:continue
                    k=i+1
                    while k<len(x) and len(x[k])>j and x[k][j]==q:k+=1
                    if k-i>=3:
                        counts['three']+=1
                        if k-i>=4:counts['four']+=1
                        if k-i>=4 and len(q)>=5:counts['four_long']+=1
                        if k-i>=4 and len(q)>=5 and j==1:counts['four_second']+=1
                        blocks.append(dict(**meta,scan=s,drawing=string(ids[s]),position=j+1,number=k-i,length=len(q),
                            form=string(q),inks=' / '.join(addr(w[r][j]) for r in range(i,k)),boxes=' / '.join(boxes(w[r][j]) for r in range(i,k))))
                for off in range(4):
                    if z[0]!=sequence[off]:continue
                    h=1
                    while off+h<4 and i+h<len(x) and x[i+h] and x[i+h][0]==sequence[off+h]:h+=1
                    adj.append(dict(**meta,scan=s,first=off+1,number=h,ink=addr(w[i][0]),box=boxes(w[i][0]),form=string(z[0]),
                        next=string(z[1]) if len(z)>1 else ''))
        tallies.append(dict(**meta,**{k:counts[k] for k in ('three','four','four_long','four_second')}))
    put('columns',blocks);put('column-ink',starts);put('column-counts',tallies);put('prefixes',adj)

def shared(pp,cp):
    table=[];dots=[];stats=[];sheets=[]
    sample=prepare(pp,cp)
    levels={143:(1925,2630),145:(1320,1930),146:(2990,3530),149:(2500,3540),150:(2450,3440)}
    sheets_by_scan={int(r[k]):int(r['sheet']) for r in rows(HERE/'pose-audit/sides.tsv') for k in ('left','right')}
    for mode,p in product(['index','trial'],[0,1]):
        meta=dict(mode=mode,prefix=p)
        t=[r for r in rows(D/'balance.tsv') if r['mode']==mode and int(r['prefix'])==p]
        for half in (0,1):
            values=defaultdict(list)
            for r in t:
                a,b=int(r['cup']),int(r['cross'])
                if a+b+half:
                    values[sheets_by_scan[int(r['scan'])]].append(Fraction(2*a+half,2*(a+b+half)))
            def diff(g):
                x=[sum(v)/len(v) for s,v in values.items() if s in g]
                y=[sum(v)/len(v) for s,v in values.items() if s not in g]
                return sum(x)/len(x)-sum(y)/len(y)
            obs=diff([1,4]);tail=sum(diff(g)>=obs for g in combinations(values,2))
            sheets.append(dict(**meta,half=half,means=string(str(round(float(sum(values[s])/len(values[s])),4)) for s in range(1,6)),
                               change=float(obs),tail=tail,total=10))
        for pad,b in product([65,0],('cup','cross')):
            q=('G1',)*p+(M if b=='cup' else N)
            prob=Counter({0:1});n=actual=0
            for s,(top,last) in levels.items():
                ll=sorted([l for l in sample[s] if s!=146 or not 2140<=height(l)<2990],key=height)
                flags=[top-pad<=height(l)<=last+pad for l in ll]
                nearby=[list(occurrences(l,q,mode)) for l in ll]
                cnt=[len(a) for a in nearby]
                for i,g in enumerate(nearby):
                    for u in g:dots.append(dict(**meta,term=b,pad=pad,near=int(flags[i]),y=height(ll[i]),**loc(u)))
                length=len(ll);perm=[sum(cnt[(i+r)%length] for i,v in enumerate(flags) if v) for r in range(length)]
                table.append(dict(**meta,term=b,pad=pad,scan=s,eligible=length,rows=sum(flags),total=sum(cnt),actual=perm[0],expected=sum(perm)/length))
                if s==150:continue
                actual+=perm[0];n+=sum(cnt)
                tmp=Counter()
                for (i,u),(j,v) in product(prob.items(),Counter(perm).items()):tmp[i+j]+=u*v
                prob=tmp
            total=sum(prob.values())
            stats.append(dict(**meta,term=b,pad=pad,total=n,actual=actual,expected=sum(i*c for i,c in prob.items())/total,
                              high=sum(c for i,c in prob.items() if i>=actual)/total,low=sum(c for i,c in prob.items() if i<=actual)/total))
    put('sheets',sheets);put('local',table);put('local-ink',dots);put('local-tests',stats)
if __name__=='__main__':
    pp=pages()
    series(pp);shared(pp,caption_list(pp))
