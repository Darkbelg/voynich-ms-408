"""Rotation study. Only head coordinates and lengths enter rotation scores."""
import csv, json, math, collections, statistics as st, itertools, pathlib
from math import dist
d=pathlib.Path(__file__).resolve().parent
def read(n):
    with open(d/n) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(n,rs):
    with open(d/n,'w') as f:
        out=csv.DictWriter(f,fieldnames=rs[0],delimiter='\t',lineterminator='\n');out.writeheader();out.writerows(rs)
centres={1:(1455,1420),2:(3230,1390),3:(5135,1410),4:(7000,1450),5:(1255,1737),6:(1690,1709)}
names=['','Pale bull','Red bull','Gemini','Cancer','Scorpio','Sagittarius']
folios=['','71v','72r1','72r2','72r3','73r','73v']
def angle(c,p):return math.degrees(math.atan2(p[0]-c[0],c[1]-p[1]))%360
def wrap(a):return (a+180)%360-180
inv={r['run']:r for r in read('../bull-test/inventory.tsv') if r['scan'] in ['130','133','134']}
def box(refs):
    if not refs:return [0]*4
    a,b,c,e=zip(*(map(int,inv[i]['box'].split()) for i in refs))
    return [min(a),min(b),max(c),max(e)]
def middle(refs):
    x,y,a,b=box(refs)
    return (x+a)/2,(y+b)/2
def fields(refs):
    forms=' '.join(inv[k]['signs'] for k in refs)
    ids=[u for k in refs for u in inv[k]['inks'].split()]
    return dict(refs=' '.join(refs),signs=forms,n=len(forms.replace(' ','')) or None,inks=len(set(ids)) or None,ink=ids[0] if ids else '',box=' '.join(map(str,box(refs))))
def rings130():
    result=collections.defaultdict(list)
    for r in read('../zodiac130/spaces.tsv'):
        if r['band']!='top':result[int(r['panel']),r['band']].append(((int(r['x']),int(r['y'])),r['refs'].split()))
    return result
def heads73(which):
    a,b=[read('head-'+who+'.tsv') for who in 'ab']
    assert len(a)==len(b)==52
    def loc(r):return int(r['x']),int(r['y'])
    pos=collections.defaultdict(list);errors=[]
    for row in a:
        x=loc(row);r=min(b,key=lambda t:dist(x,loc(t)));b.remove(r);y=loc(r)
        assert r['scan']==row['scan'] and row['ring']==r['ring']
        errors.append(dist(x,y))
        pos[int(r['scan'])-128,r['ring']].append({'a':x,'b':y,'mid':tuple((i+j)/2 for i,j in zip(x,y))}[which])
    if which=='mid':print('Head disagreement mean/max',st.mean(errors),max(errors))
    return pos
def rings73(which='mid',force=False,verbose=False):
    pos=heads73(which)
    labels=collections.defaultdict(list)
    for r in read('../lunar-actions/label_test.tsv'):
        if r['wheel'] not in ['73r','73v'] or r['kind']!='figure':continue
        refs=r['runs'].split()
        if int(inv[refs[0]]['segment'])<30:continue
        p=int(inv[refs[0]]['scan'])-128;c=centres[p]
        pt=middle(refs)
        ring=min(('outer','inner'),key=lambda s:abs(st.mean(dist(c,k) for k in pos[p,s])-dist(c,pt)))
        labels[p,ring].append((angle(c,pt),refs))
    result={}
    for (p,s),pts in pos.items():
        c=centres[p];pts.sort(key=lambda t:angle(c,t))
        angles=[angle(c,t) for t in pts]
        lens=[(angles[(i+1)%len(angles)]-k)%360 for i,k in enumerate(angles)]
        labs=sorted(labels[p,s])
        groups=[[] for _ in pts]
        if force:
            assert len(labs)==len(pts)
            losses=[sum(wrap(k+lens[i]/2-labs[(i+j)%len(labs)][0])**2 for i,k in enumerate(angles)) for j in range(len(pts))]
            pick=losses.index(min(losses))
            groups=[labs[(i+pick)%len(labs)][1] for i in range(len(pts))]
        else:
            for a,refs in labs:
                i=min(range(len(angles)),key=lambda i:(a-angles[i])%360)
                groups[i].extend(refs)
        if verbose:print(p,s,len(labs),len(pts),'exceptional gaps',[(i+1,g) for i,g in enumerate(groups) if len(set(w[:-2] for w in g))!=1])
        result[p,s]=list(zip(pts,groups))
    return result
def measure(rings):
    out={}
    for (p,s),g in rings.items():
        rows=[]
        for i,(pt,refs) in enumerate(g):
            c=centres[p];a=angle(c,pt);b=angle(c,g[(i+1)%len(g)][0])
            rows.append(dict(panel=p,ring=s,head=i+1,x=pt[0],y=pt[1],degrees=(b-a)%360,theta=a,relative=(b-a)%360*len(g)/360,**fields(refs)))
        assert abs(sum(r['degrees'] for r in rows)-360)<1e-4
        out[p,s]=rows
    return out
def stats(seq):
    if len(seq)<2:return 0,0,0
    mx=st.mean(a for a,b in seq); my=st.mean(b for a,b in seq)
    return sum((a-mx)**2 for a,b in seq),sum((b-my)**2 for a,b in seq),sum((a-mx)*(b-my) for a,b in seq)
def rho(xx,yy,xy):return xy/math.sqrt(xx*yy) if xx*yy>0 else 0
def fit(rings,key='n',slope=None):
    vals=[stats([(r['relative'],r[key]) for r in g if r[key]]) for g in rings.values()]
    xx,yy,xy=map(sum,zip(*vals))
    if slope is None:slope=xy/xx
    return dict(slope=slope,r=rho(xx,yy,xy),gain=(2*slope*xy-slope*slope*xx)/yy,base=yy,errors=yy-2*slope*xy+slope*slope*xx)
def scores(g,key='n'):
    return [[rho(*stats([(x['relative'],g[(i*step+j)%len(g)][key]) for i,x in enumerate(g) if g[(i*step+j)%len(g)][key]])) for j in range(len(g))] for step in (1,-1)]
def ranks(rings,key='n'):
    result=[]
    for (p,s),g in rings.items():
        f,b=scores(g,key)
        result.append(dict(panel=p,ring=s,metric=key,slots=len(g),observed=round(f[0],5),best=f.index(max(f)),rank=1+sum(v>f[0]+1e-9 for v in f),win=int(f[0]>max(f[1:])+1e-9),both=int(f[0]>max(f[1:]+b)+1e-9),best_reverse=round(max(b),5),forward=' '.join('%.5f'%v for v in f),reverse=' '.join('%.5f'%v for v in b)))
    return result
def totals(records):return sum(r['win'] for r in records),sum(r['both'] for r in records)
if __name__=='__main__':
    train=measure(rings130()); main=measure(rings73(verbose=True))
    for k in ('n','inks'):
        model=fit(train,k)
        print(k,'train',model,totals(ranks(train,k)))
        for who,force in itertools.product(['mid','a','b'],[False,True]):
            tmp=measure(rings73(who,force))
            print(who,force,fit(tmp,k,model['slope']),totals(ranks(tmp,k)))
    both={**train,**main}
    a=ranks(both)+ranks(both,'inks')
    save('ranks.tsv',a);save('gaps.tsv',[r for g in both.values() for r in g])
    for r in a[:len(both)]:print(*(r[k] for k in ['panel','ring','slots','observed','best','rank','win','both','best_reverse']))

