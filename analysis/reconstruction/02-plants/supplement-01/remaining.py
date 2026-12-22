from audit import *
regions=[]
for c in rows('coverage.csv'):
    n=c['scan']
    if c['status']=='excluded test':continue
    targets_here=[bounds(d) for d in rows('targets.csv') if d['scan']==n and not d['held_apart']]
    if not targets_here:continue
    boxes=[bounds(d) for d,p in zip(rows('observations.tsv'),rows('provenance.csv')) if d['scan']==n and p['scope']=='local window']
    limits=sorted({y for x,y,X,Y in boxes+targets_here}|{Y for x,y,X,Y in boxes+targets_here})
    active={};area=0
    for v,V in zip(limits,limits[1:]):
        row=np.zeros(3000,bool)
        for group_,value in [(targets_here,True),(boxes,False)]:
            for x,y,X,Y in group_:
                if y<=v<Y:row[x:X]=value
        starts=np.flatnonzero(np.diff(np.r_[False,row,False])).reshape(-1,2)
        current={}
        for x,X in starts:
            area+=int(X-x)*(V-v)
            if (x,X) in active:rec=active[x,X];rec['y1']=V
            else:
                rec=dict(scan=n,x0=x,y0=v,x1=X,y1=V)
                regions.append(rec)
            current[x,X]=rec
        active=current
    assert area==int(c['unboxed_px']),(n,area)
write('survey-only.csv',regions)
print(len(regions),'rectangles')
