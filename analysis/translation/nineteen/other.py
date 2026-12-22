"""What still holds after rechecking the ink and ingredients?"""
from powder import *
def main():
    pp=pages();ll=sample(pp)
    indexed={m.ink:u for vv in pp.values() for u in units(vv) for m in u}
    seeds=['A','B','C','D','E','F','G']
    locs=[196042016,196042021,196042026,196042029,196042033,196042037,196042042]
    primary=[indexed[x] for x in locs]
    def trial(u,reading):
        if reading=='book':return u
        out=[]
        for m in u:
            if m.ink==196042019:
                out.append(replace(m,strict='G296',base='G296',part=1,box=[1368,2557,1389,2581],after=False))
                m=replace(m,part=2,box=[1390,2557,1415,2581],before=False)
            if m.ink in (196042017,178012006,178013052):
                m=replace(m,strict='G3a')
            if m.ink==196042028 and reading=='one':
                m=replace(m,strict='G13.1',components=[m.components[0],*m.components[2:]])
            if m.ink==196042028 and reading=='cup':
                for i,c in enumerate(('G296','G8','G8','G9'),1):
                    out.append(replace(m,base=c,strict=c,components=[],part=i,after=i==4))
                continue
            out.append(m)
        return out
    out=[];v=[];props=[];controls=[]
    for mode in ('index','trial'):
        sources={k:list(units(t,mode)) for k,t in ll.items()}
        for rule in ('book','extra','one','cup'):
            reader={k:[trial(u,rule) for u in us if clean(u)] for k,us in sources.items()}
            for style in styles:
                metadata=dict(mode=mode,edition=rule,style=style)
                bank=defaultdict(set)
                for k,us in reader.items():
                    for u in us:bank[encode(u,style)].add(k)
                vals=[encode(trial(u,rule),style) for u in primary]
                for i,w in enumerate(vals[:6]):
                    sites=bank[w];goal=[A,B,C][min(2,i)]
                    out.append(dict(**metadata,letter=seeds[i],query=string(w),goal=goal,
                      unique=int(sites&{A,B,C}=={goal}),herbs=sum(k.startswith('H') for k in sites),
                      panels=sum(not k.startswith('H') for k in sites),contexts=string(sorted(sites))))
                    for k in [A,B,C]:
                        for u in reader[k]:
                            if encode(u,style)==w:v.append(dict(**metadata,letter=seeds[i],context=k,**location(u)))
    # Fixed neighbouring predictions. Look for actual companions, including the repeated verb in [10,2].
    p={k:seq(indexed[m]) for k,m in zip(['mint','wormwood','strawberry','cy1','cy2','plantain','vervain'],
                    [196042021,196042026,179105001,178113001,178113004,16001007,7020024])}
    p['vervain']=tuple('G87 G7a G2 G87 G54'.split())
    p['long']=('G64',)+p['plantain']
    p['cypress']=p['cy1']+p['cy2']
    assert p['strawberry']==('G57','G63','G87','G799')
    for s in rows(HERE.parent/'sentences/intervals.tsv'):
        if s['rule']!='excess':continue
        n=int(s['scan'])
        block=[l for l in pp[n] if l[0].kind=='line' and int(s['start'])<=l[0].line<=int(s['end'])]
        for mode,style in product(('index','trial'),('strict','tips')):
            def code(w):return tuple('G3' if style=='tips' and x in ('G3a','G3b','G3u') else x for x in w)
            us=list(units(block,mode))
            z=[encode(u,style) if clean(u) else () for u in us]
            q={k:code(w) for k,w in p.items()}
            def get(k):return [i for i,w in enumerate(z) if w==q[k]]
            if not (get('mint') or get('wormwood')):continue
            for i,j in product(get('mint'),get('wormwood')):
                a,b=sorted([i,j])
                X={w for w in z[:a] if w};Y={w for w in z[b+1:] if w}
                def plus(terms):return string(k for k in q if q[k] in terms)
                props.append(dict(mode=mode,style=style,scan=n,star=s['start'],delta=j-i,
                  left=plus(X),right=plus(Y),shared=' | '.join(string(w) for w in sorted(X&Y)),
                  before=addr(us[i]),after=addr(us[j]),
                  next=string(z[j+1]) if j+1<len(z) else '',second_after_mint=string(z[i+2]) if i+2<len(z) else ''))
            for k in ('plantain','long','mint'):
                for i in get(k):
                    for j in [i+1,i+2]:
                        if j>=len(z) or z[j]!=q['wormwood']:continue
                        controls.append(dict(mode=mode,style=style,name=k,scan=n,star=s['start'],distance=j-i,
                            previous=string(z[i-1]) if i else '',next=string(z[j+1]) if j+1<len(z) else '',ink=addr(sum(us[i:j+1],[]))))
    for k,t in [('new-reading',out),('new-sites',v),('new-list',props),('new-milk',controls)]:savefile(k,t)
if __name__=='__main__':main()
