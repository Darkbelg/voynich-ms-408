"""Track the disputed ring in the transferred pair, without overwriting any reading."""
from parallel import *
from itertools import combinations
from fractions import Fraction

first=('G2','G296','G87','G64','G75')
right=('G87','G7a','G87','G63','G13.1')
labels={'left':('G2','G296','G75','G63'),'first':first,'raised':('G5',)+first[1:],
        'open':('G2','G296','G296','G64','G75'),'open-raised':('G5','G296','G296','G64','G75'),
        'right':right,'end':right[2:]}
pairs={k:v+('G1',)+N for k,v in [('single',E),('double',B),('bar',C)]}
def transfer(pp):
    look={v:k for k,v in {**labels,**pairs}.items()}
    targets=[];joint=[];plant=[]
    tests=['H072','H132','H119','H047','H032','H049','H122','H037','H117','H128']
    dr=plants();h=herbal(pp,dr)
    mapping=defaultdict(set)
    for k,ll in h.items():
        for l in ll:
            for m in l:mapping[m.word].add(k)
    for ll in pp.values():
        for l in ll:
            z=code(l)
            hits=[]
            for i in range(len(l)):
                for n in {3,4,5,11,12}:
                    if i+n>len(l):continue
                    name=look.get(z[i:i+n])
                    if not name:continue
                    u=l[i:i+n]
                    drawings=string(sorted(set.intersection(*(mapping[m.word] for m in u))))
                    meta=dict(name=name,drawings=drawings,left=int(u[0].before),right=int(u[-1].after),
                         trial_left=int(i==0 or l[i-1].trial!='none'),trial_right=int(i+n==len(l) or u[-1].trial!='none'))
                    targets.append(dict(**meta,**loc(u)))
                    if ok(u):hits.append((i,i+n,name))
            for (i,j,a),(k,r,b) in combinations(hits,2):
                if j>k or (a in pairs and b in pairs):continue
                if a not in pairs and b not in pairs and {a,b}<=set(labels)-{'left','right','end'}:continue
                if j<k and (not l[j-1].after or not l[k].before or any(m.after for m in l[j:k-1])):continue
                u=l[i:r]
                joint.append(dict(first=a,last=b,gap=int(k>j),aligned=int(u[0].before and u[-1].after and l[j-1].after and l[k].before),
                    trial=int((i==0 or l[i-1].trial!='none') and (r==len(l) or l[r-1].trial!='none') and l[j-1].trial!='none' and l[k-1].trial!='none'),
                    between=string(z[j:k]),**loc(u)))
    for k,name in product(tests+['all'],look.values()):
        t=[r for r in targets if r['name']==name and r['drawings'] and (k=='all' or k in r['drawings']) and not r['tentative']]
        plant.append(dict(drawing=k,name=name,anywhere=len(t),whole=sum(r['left']*r['right'] for r in t),
            trial=sum(r['trial_left']*r['trial_right'] for r in t),panels=string(sorted(set(v for r in t for v in r['drawings'].split())))))
    put('roots',targets);put('adjacent',joint);put('medicines',plant)

def vessel(pp):
    sites=[];counts=[]
    names={'core':(), 'register':('G13.0',),'hook':('G296','G63'),'arch':('G57',)}
    for use_parts in [0,1]:
        query={}
        for second,name in product(('G87','G54'),names):
            ending=('G57','G9') if use_parts and name=='register' else names[name]
            query[('G87',second,'G296','G87','G296','G64')+ending]=(second,name)
        for ll in pp.values():
            for l in ll:
                # Match physical parts first and return whole bounding locations.
                flat=[(g,i) for i,m in enumerate(l) for g in (code([m],'expanded') if use_parts else (m.strict,))]
                w=tuple(g for g,i in flat)
                for j,x in enumerate(w):
                    if x!='G87':continue
                    for n in (6,7,8):
                        if j+n>len(w) or w[j:j+n] not in query:continue
                        sec,tag=query[w[j:j+n]]
                        a,b=flat[j][1],flat[j+n-1][1]
                        u=l[a:b+1]
                        full=(j==0 or flat[j-1][1]!=a) and (j+n==len(w) or flat[j+n][1]!=b)
                        sites.append(dict(parts=use_parts,second=sec,name=tag,cut_part=int(not full),
                            index=int(u[0].before and u[-1].after and full),
                            trial=int((a==0 or l[a-1].trial!='none') and (b+1==len(l) or l[b].trial!='none') and full),**loc(u)))
        for sec,tag in query.values():
            t=[r for r in sites if r['parts']==use_parts and r['second']==sec and r['name']==tag and not r['tentative']]
            counts.append(dict(parts=use_parts,second=sec,name=tag,anywhere=len(t),index=sum(r['index'] for r in t),trial=sum(r['trial'] for r in t)))
    put('rim',sites);put('rim-counts',counts)
def pool(pp,cp):
    sample=prepare(pp,cp)
    types={int(r['scan']):r['class'].split('_')[0] for r in rows(HERE/'baths/scans.tsv') if int(r['scan']) in S}
    pageset=sorted(s for s in S-{139,150} if types[s] in ('pools','individual'))
    sites=[];test=[]
    for mode,p in product(['index','trial'],[0,1]):
        data={}
        for s in pageset:
            counted=Counter(code(u) for u in units(sample[s],mode) if ok(u))
            m,n=[counted[('G1',)*p+w] for w in (M,N)]
            sites.append(dict(mode=mode,prefix=p,scan=s,picture=types[s],all=sum(counted.values()),cup=m,cross=n))
            data[s]=(m,n)
        for drop in (False,True):
            group=[s for s in pageset if not drop or s!=146]
            pools=[s for s in group if types[s]=='pools']
            for correction in ('none','half'):
                f={s:Fraction(2*m+(correction=='half'),2*(m+n)+2*(correction=='half')) for s,(m,n) in data.items() if correction=='half' or m+n}
                known=[s for s in group if s in f]
                a=[s for s in pools if s in f]
                total=sum(f[s] for s in known)
                def diff(g):
                    subtotal=sum(f[s] for s in g)
                    return subtotal/len(g)-(total-subtotal)/(len(known)-len(g))
                obs=diff(a);values=[diff(g) for g in combinations(known,len(a))]
                tail=sum(x>=obs for x in values)
                test.append(dict(mode=mode,prefix=p,omit146=int(drop),correction=correction,pools=len(a),other=len(known)-len(a),
                                 difference=float(obs),tail=tail,total=len(values),p=tail/len(values)))
    put('balance',sites);put('pool',test)
if __name__=='__main__':
    pp=pages();cp=caption_list(pp)
    transfer(pp);vessel(pp);pool(pp,cp)
