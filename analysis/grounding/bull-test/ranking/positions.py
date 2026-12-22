"""Enumerate actual contexts. Stop at invalid runs and line ends. Close only mapped circular bands."""
from trials import *
from random import Random
from math import comb
from statistics import mean

index=defaultdict(list)
for r in allrows:
    key=('band',r['panel'],r['band']) if r['band'] else ('line',r['scan'],r['segment'])
    index[key].append(r)
def neighbour(group,i,delta):
    if group[i]['band']:return group[(i+delta)%len(group)]
    return group[i+delta] if 0<=i+delta<len(group) else None
def mark(r):return 'A' if occ(A,r) else 'B' if occ(B,r) else '?'
def join(rr,field):
    return ' '.join(x[field] if x else '-' for x in rr)
def f(r):
    if not r:return ''
    if r['use']!='1':return '['+r['signs']+']'
    return r['signs']
def collect():
    windows=[];links=Counter();bb=[];pairs=defaultdict(list); bypanel=defaultdict(list)
    for (mode,_,_),group in index.items():
        for i,r in enumerate(group):
            if r['use']!='1':continue
            bypanel[r['panel']].append(r)
            l=neighbour(group,i,-1)
            t=neighbour(group,i,1)
            if t and t['use']=='1':
                pairs[r['signs'],t['signs']].append((r,t))
                if r['signs']==t['signs']:bb.append((r,t))
                if '?' not in mark(r)+mark(t):links[mark(r)+mark(t)]+=1
            if mark(r)=='?':continue
            pre=neighbour(group,i,-2);post=neighbour(group,i,2)
            v=[pre,l,r,t,post]
            windows.append(dict(slot=mark(r),**r,left2=f(pre),left=f(l),right=f(t),right2=f(post),context=' '.join(f(x) or '|' for x in v),ids=join(v,'run'),codes=' '.join(mark(x) if x else '-' for x in v),photo='../groups/'+r['run']+'.jpg'))
    save('windows.tsv',windows)
    save('adjacent.tsv',[dict(pattern=mark(a)+mark(b),panel=a['panel'],section=a['section'],first=a['run'],second=b['run'],between=a['after']+'/'+b['before'],firm=int(a['firm']==b['firm']=='1'),box1=a['box'],box2=b['box']) for (aa,bb_),pp in pairs.items() if aa in (A,B) and bb_ in (A,B) for a,b in pp])
    print('adjacent',links,[(r['run'],s['run']) for r,s in pairs[A,B]],[(r['run'],s['run']) for r,s in pairs[B,B]])
    eligible=Counter(r['signs'] for r in known)
    near=[key for key,v in eligible.items() if 30<=v<=42]
    dup=Counter(r['signs'] for r,s in bb)
    save('doubles.tsv',[dict(signs=s,n=eligible[s],doubles=dup[s],ids=' '.join(r['run'] for r,t in pairs[s,s])) for s in near])
    print('doubles near',len(near),sum(dup[s]>0 for s in near))
    # Test the *same* exact two-term assignment, no per-position synonyms.
    # A and B have one fixed expansion per trial even when the target repeats.
    defs={r['run']:r for r in windows}
    def subst(r,values):
        return ' '.join(values.get(defs[w]['slot'],'·') if w in defs else '|' if w=='-' else '·' for w in r['ids'].split())
    subs=[]
    for a,b in list(product(['']+glosses,glosses))+[(g,'') for g in glosses]:
        vals={'A':a or '·','B':b or '·'}
        subs.append(dict(A=a,B=b,**{r['run']:subst(r,vals) for r in windows if r['slot']=='B'}))
    save('substitutions.tsv',subs)
    # Intersect A-centred continuations and predecessors with outside subjects.
    controls=[]
    for direction in ('left','right'):
        for x,y in [('Pisces','Cancer'),('Aries','Sagittarius'),('Taurus','Virgo'),('Taurus','Libra')]:
            def counter(s):
                return set(w[direction] for w in windows if w['slot']=='A' and w['subject']==s and w['band'] and w[direction] and '[' not in w[direction])
            q,z=counter(x),counter(y)
            controls.append(dict(first=x,second=y,side=direction,first_choices=' '.join(sorted(q)),second_choices=' '.join(sorted(z)),shared=' '.join(sorted(q&z))))
    save('followers.tsv',controls)
    # Actual opportunities for adjacent A,B in plant, mixed and non-bull passages.
    for sec in ['plant','sky','zodiac','all']:
        lines=[g for g in index.values() if sec=='all' or g[0]['section']==sec]
        both=[g for g in lines if {'A','B'}<={mark(t) for t in g}]
        print(sec,'segments with both',len(both),[g[0]['run'] for g in both])
    print('all AB neighbours',[(w['panel'],w['left2'],w['right'],w['ids']) for w in windows if w['slot']=='B' and w['left']==A])
    # Whole AB among the bulls, how many equal or longer adjacent matches on OTHER paired wheels?
    wpairs=defaultdict(lambda:defaultdict(set))
    for (x,y),pp in pairs.items():
        for a,b in pp:
            if a['band']:
                wpairs[a['panel']]['all'].add((x,y))
                if a['inner']=='1':wpairs[a['panel']]['inner'].add((x,y))
    comp=[]
    for x,y in combinations(dict.fromkeys(r['panel'] for r in bands),2):
        for m in ['all','inner']:
            shared=wpairs[x][m]&wpairs[y][m]
            comp.append(dict(x=x,y=y,scope=m,shared=len(shared),as_long=sum(len(a+b)>=len(A+B) for a,b in shared),pairs=' | '.join(a+' '+b for a,b in sorted(shared))))
    save('wheel-pairs.tsv',comp)
    for m in ('all','inner'):
        print('wheel pairs',m,sum(bool(q['shared']) for q in comp if q['scope']==m),sum(bool(q['as_long']) for q in comp if q['scope']==m))
    # Distinct longer windows common around B, crossing only verified band joins.
    ext=[]
    for size in range(2,11):
        for offset in range(size):
            groups=[]
            for g in index.values():
                for j,el in enumerate(g):
                    if occ(B,el):
                        vv=[neighbour(g,j,k-offset) for k in range(size)]
                        if all(v and v['use']=='1' for v in vv):
                            groups.append((el['panel'],tuple(v['signs'] for v in vv),slist(vv)))
            same=set(q[1] for q in groups if q[0]=='f71v')&set(q[1] for q in groups if q[0]=='f72r1')
            ext.append(dict(length=size,B_position=offset+1,both_bulls=len(same),shared=' | '.join(' '.join(t) for t in sorted(same)),other_locations=' | '.join(q[2] for q in groups if q[0] not in ('f71v','f72r1') and q[1] in same)))
    save('extensions.tsv',ext)
    # No made-up sequences when gaps are ambiguous. Check embedded and gap-free alternatives.
    flex=[]
    for g in index.values():
        rr=[];idx=[];size=0
        for r in g:
            t=r['signs'] if r['use']=='1' else '?'
            rr.append(t);idx.extend([r]*len(t));size+=len(t)
        line=''.join(rr)
        if g[0]['band']:line+=line[:len(A+B)-1];idx.extend(idx[:len(A+B)-1])
        for kind,s in [('A',A),('B',B),('AB',A+B),('BA',B+A)]:
            j=0
            while (j:=line.find(s,j))>=0 and j<size:
                gr=[next(t) for k,t in groupby(idx[j:j+len(s)],key=lambda x:x['run'])]
                exact=''.join(mark(x) for x in gr)==kind
                flex.append(dict(form=kind,section=g[0]['section'],panel=gr[0]['panel'],runs=slist(gr),whole=int(exact),surrounding=join(gr,'signs'),gaps=' '.join(x['after'] for x in gr[:-1])))
                j+=1
    save('flexible.tsv',flex)
    print('flexible',Counter((t['form'],t['whole']) for t in flex))
    return windows

def control():
    # Keep split subjects intact. Switching words to a different band is a secondary test.
    bypanel=defaultdict(list)
    for r in known:
        if r['section']=='plant':bypanel[r['panel']].append(r)
    sizes=[len(g) for g in bypanel.values()]
    counts=[(sum(occ(A,r) for r in g),sum(occ(B,r) for r in g)) for g in bypanel.values()]
    hits=sum(a*b>0 for a,b in counts)
    # Relocate the B-positive panels within matched manuscript ranges and text length.
    # A occurrence is fixed. Exact convolution gives the distribution of co-location.
    for rule in ['all','range','range_length']:
        grouped=defaultdict(list)
        for g,(a,b) in zip(bypanel.values(),counts):
            grouped[(int(g[0]['scan'])//20 if rule!='all' else 0, (len(g)-1)//50 if rule=='range_length' else 0)].append((a>0,b>0))
        dist={0:1}
        for xs in grouped.values():
            n=len(xs);a=sum(x for x,y in xs);b=sum(y for x,y in xs)
            d={i:comb(a,i)*comb(n-a,b-i) for i in range(max(0,b+a-n),min(a,b)+1)}
            new=Counter()
            for u,v in d.items():
                for j,w in dist.items():new[j+u]+=v*w
            dist=new
        tot=sum(dist.values())
        print('joint plant panels',rule,hits,sum(i*v for i,v in dist.items())/tot,sum(v for i,v in dist.items() if i>=hits)/tot)
        save('plant-overlap-'+rule+'.tsv',[dict(both=k,observed=hits,arrangements=v,total=tot,probability=v/tot) for k,v in sorted(dist.items())])
    plantlines=[g for g in index.values() if g[0]['section']=='plant' and any(occ(B,r) for r in g)]
    # For A B adjacency, randomise within same panel keeping eligible slots only. Invalid runs stay put.
    slots=Counter()
    for g in index.values():
        if g[0]['section']=='plant':
            for x,y in zip(g,g[1:]):
                if x['use']==y['use']=='1':slots[x['panel']]+=1
    exp=sum(slots[p]*a*b/(n*(n-1)) for p,(a,b),n in zip(bypanel,counts,sizes) if n>1)
    print('expected AB adjacency by panel',exp)
    # f67r source positions and f68r crescent and tufted controls from earlier photographic studies.
    places={'f67r paired stars':(121,range(51,63)), 'f67r faces':(121,[85,89,93,97,101,105,109,113,118,123,127,131]),
        'f68r lower crescent':(123,range(38,43)), 'f68r upper crescent':(123,range(49,55)),
        'f68r upper tufts':(123,range(7,10)), 'f68r lower tufts':(123,range(79,86))}
    links=[]
    for site,(scan,segments) in places.items():
        for s in segments:
            cells=[r for r in allrows if int(r['scan'])==scan and int(r['segment'])==s]
            assert cells
            merged=''.join(r['signs'] if r['use']=='1' else '?' for r in cells)
            links.append(dict(site=site,segment=s,runs=slist(cells),observed=join(cells,'signs'),could_mask=int('?' in merged),A=int(A in merged or A[::-1] in merged),B=int(B in merged or B[::-1] in merged),boxes=' / '.join(r['box'] for r in cells)))
    save('anchors.tsv',links)
    for s in places:
        z=[r for r in links if r['site']==s]
        print('check',s,len(z),sum(r['could_mask'] for r in z),sum(r['A'] for r in z),sum(r['B'] for r in z))
if __name__=='__main__':collect();control()
