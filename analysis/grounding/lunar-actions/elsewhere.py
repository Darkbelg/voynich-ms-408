"""Look up the frozen predictions by section and at independently located illustrations."""
from actions import *
sets={'bath':list(range(135,155)),'grow':list(range(4,114)),'potion':[*range(161,167),*range(175,183)]}
features={r['test']:r['form'] for r in read('candidates.tsv')}
inv=co.defaultdict(list)
for r in read('../bull-test/inventory.tsv'):
    if r['flags'] or not r['box']:continue
    a,b,c,e=map(int,r['box'].split())
    r['xy']=((a+c)/2,(b+e)/2)
    r['clean']=('?' not in r['signs'] and '1' not in r['tentative'])
    r['firm']='possible' not in (r['before'],r['after'])
    inv[int(r['scan'])].append(r)
def ok(r,strict):
    return r['clean'] and (not strict or r['firm'])
def locations(kind,side):
    return [x for f in (d.parent/'readers').glob(kind+'-'+side+'*.tsv') for x in read(f) if int(x['scan']) in sets[{'flora':'grow','figures':'bath','pharma':'potion'}[kind]]]
def captions(side):
    found=co.defaultdict(set)
    for r in locations('figures',side):
        if r['class']=='none':continue
        n=int(r['scan']);pt=(float(r['x']),float(r['y']))
        distance,w=min((math.dist(t['xy'],pt),t['run']) for t in inv[n])
        if distance<=130:found[n,w].add(r['class'])
    return {k:next(iter(v)) for k,v in found.items() if len(v)==1}
def pictures():
    a,b=[captions(who) for who in 'ab']
    for (n,w),cls in a.items():
        if b.get((n,w))==cls and cls in ('bath','person','pipe'):
            yield 'bath',n,cls=='bath',cls,[r for r in inv[n] if r['run']==w]
    a,b=[{int(r['scan']):r for r in locations('flora',who)} for who in 'ab']
    for n,r in sorted(a.items()):
        if r['plant']==b[n]['plant']=='1' and r['bloom']==b[n]['bloom'] and r['bloom'] in '01':
            yield 'grow',n,r['bloom']=='1','bloom'+r['bloom'],inv[n]
    for n in sets['potion']:
        a,b=[[(r['class'],float(r['x']),float(r['y'])) for r in locations('pharma',who) if int(r['scan'])==n and r['class'] in ('vessel','plain','taper','dome')] for who in 'ab']
        pairings=sorted((math.dist(v[1:],w[1:]),i,j) for i,v in enumerate(a) for j,w in enumerate(b) if v[0]==w[0])
        useda=set();usedb=set();agree=[]
        for gap,i,j in pairings:
            if i in useda or j in usedb or gap>150:continue
            useda.add(i);usedb.add(j)
            agree.append((a[i][0],((a[i][1]+b[j][1])/2,(a[i][2]+b[j][2])/2),[]))
        if not agree:continue
        for r in inv[n]:
            gap,i=min((math.dist(pt,r['xy']),i) for i,(cls,pt,ex) in enumerate(agree))
            if gap<=260:agree[i][2].append(r)
        for cls,pt,ex in agree:yield 'potion',n,cls=='vessel',cls,ex
def main():
    pic=list(pictures())
    loc=[];scores=[];places=[]
    for act,form in features.items():
        for n,rs in inv.items():
            for r in rs:
                if r['signs']==form and ok(r,False):
                    loc.append(dict(test=act,scan=n,**{k:r[k] for k in ('run','signs','box','angle','before','after','inks')}))
        for strict in (False,True):
            for area,scans in sets.items():
                eligible=[r for n in scans for r in inv[n] if ok(r,strict)]
                hits=[r for r in eligible if r['signs']==form]
                scores.append(dict(test=act,form=form,strict=int(strict),area=area,scans=len(scans),hit_scans=len({r['scan'] for r in hits}),runs=len(eligible),matches=len(hits)))
            if act in sets:
                for target in [True,False]:
                    sub=[(n,[r for r in rs if ok(r,strict)]) for ax,n,t,cl,rs in pic if ax==act and t==target]
                    hits=[n for n,rs in sub if any(r['signs']==form for r in rs)]
                    places.append(dict(test=act,strict=int(strict),positive=int(target),mapped=len(sub),readable=sum(bool(rs) for n,rs in sub),hits=len(hits),scans=' '.join(map(str,hits))))
    save('all-sites.tsv',loc);save('sections.tsv',scores);save('pictures.tsv',places)
if __name__=='__main__':main()
