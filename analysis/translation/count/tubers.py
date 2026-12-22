"""Candidate on f94v against f25v and the two possible captions on f89r2."""
from diagram import *
import pairs
queries={'plantain':'G64 G5 G296 G75','short':'G5 G296 G75','right':'G2 G296 G87 G64 G75','left':'G2 G296 G75 G63'}
def forms():
    for k,s in queries.items():
        w=tuple(s.split())
        yield k,w
        if k not in ('right','left'):continue
        for n in range(2,len(w)-1):
            if k=='right' or n!=2:
                yield ('both-first2' if n==2 else k+'-first'+str(n)),w[:n]
            yield k+'-last'+str(n),w[-n:]

def compare(h,dr):
    near=pairs.selector(h)
    a,b='H047','H128'
    def group(x):return [k for k in near[x] if dr[k]['scan'] not in ('50','170') and dr[k].get('plant')!=25][:12]
    controls=[(x,y) for x,y in itertools.product(group(a),group(b)) if dr[x]['scan']!=dr[y]['scan']
              and dr[x].get('plant',x)!=dr[y].get('plant',y)]
    common=[];details=[];checks=[]
    for mode,st in itertools.product(('index','trial','line'),(1,0)):
        d={k:candidates(ll,mode,st) for k,ll in h.items()}
        freq=Counter(q for v in d.values() for q in v)
        def score(x,y):
            keys=d[x].keys() & d[y].keys()
            return dict(number=len(keys),longest=max(map(len,keys),default=0),rarity=min([freq[q] for q in keys] or [130]))
        for q in sorted(d[a].keys() & d[b].keys()):
            common.append(dict(mode=mode,strict=st,form=' '.join(q),others=freq[q]-2,
              H047=' / '.join(map(addr,d[a][q])),H128=' / '.join(map(addr,d[b][q]))))
        z=score(a,b);c=[score(x,y) for x,y in controls]
        for (x,y),t in zip(controls,c):checks.append(dict(mode=mode,strict=st,a=x,b=y,**t))
        details.append(dict(mode=mode,strict=st,**z,total=len(c),as_many=sum(r['number']>=z['number'] for r in c),
          as_long=sum(r['longest']>=z['longest'] for r in c),as_rare=sum(r['rarity']<=z['rarity'] for r in c)))
    out('tubers-pairs',details);out('tubers-shared',common,['mode','strict','form','others','H047','H128'])
    out('tubers-controls',checks)
def targets(pp,h):
    ll=dict(h)
    ll['F237']=select(pp[182],lambda m:m.kind=='line' and 1<=m.seg<=8)
    ll['second_tier']=select(pp[182],lambda m:m.kind=='line' and 9<=m.seg<=14)
    ll['f89r2']=select(pp[162],lambda m:m.kind=='line' and m.box[0]>=5800)
    assert len(ll['F237'])==8 and len(ll['second_tier'])==6
    probes={q:k for k,q in forms()}
    assert len(probes)==len(list(forms()))
    stats=[];detail=[]
    for k,lines in ll.items():
        for mode in ('index','trial'):
            c=Counter();n=0
            for line in lines:
                words=list(units([line],mode));n+=len(words)
                first={id(z[0]) for z in words};last={id(z[-1]) for z in words}
                for i,m in enumerate(line):
                    for length in range(2,6):
                        z=line[i:i+length];q=seq(z)
                        if len(z)<length or q not in probes or not all(t.certain for t in z):continue
                        name=probes[q]
                        within=not any(id(t) in first for t in z[1:])
                        left=id(m) in first;right=id(z[-1]) in last
                        vals=dict(whole=int(within and left and right),edge=int(within and (left or right)),inside=int(within),any=1)
                        for field,v in vals.items():c[name,field]+=v
                        detail.append(dict(context=k,mode=mode,name=name,form=' '.join(q),scan=m.scan,ink=addr(z),
                            box=boxes(z),**vals))
            for name,q in forms():
                stats.append(dict(context=k,mode=mode,name=name,form=' '.join(q),units=n,positions=sum(map(len,lines)),
                  **{field:c[name,field] for field in ('whole','edge','inside','any')}))
    out('tubers-sites',detail);out('tubers',stats)
if __name__=='__main__':
    pp=pages();dr=plants()
    h={k:v for k,v in herbal(pp,dr).items() if k not in ('H051','H079','H083','H087','H120')}
    assert len(h)==129
    compare(h,dr)
    targets(pp,h)
