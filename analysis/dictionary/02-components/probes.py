"""Directed source diagnostics after independent notes. No parameter used as a decision rule."""
from catalogue import *
from measure import runs, connected, arms

def build():
    out=HERE/"development"
    scans,regions=release("development")
    cases=[]
    for n,box in [(85,[921,390,971,460]),(141,[811,647,888,711])]:
        with Image.open(ROOT/scans[n]["source"]) as im:
            crop=im.crop(box)
            crop.resize((crop.width*6,crop.height*6),Image.Resampling.NEAREST).save(out/f"point{n}.png")
            if n==85:
                d=np.asarray(crop.convert("L"))
                cases.append(dict(site_id="f085-960-438",box=box,center=[941,418],radii=[6,8,10,12],
                    intervals={str(t):[arms(d<t,(20,28),r) for r in (6,8,10,12)]for t in (125,140,155)}))
    box=[6130,1850,6220,1880]
    with Image.open(ROOT/scans[178]["source"]) as im:
        d=np.asarray(im.crop(box).convert("L"))
        cases.append(dict(site_id="f178-6187-1878",box=box,
            horizontal=[dict(y=y,below=t,runs=[[a+6130,b+6130]for a,b in runs(d[y-1850]<t)])
                        for y in (1861,1864,1867,1870) for t in (125,133,141)]))
    bridges=[("d005-840-2589",[842,2550,866,2586],(859,2559),(849,2583)),
             ("d006-1080-792",[1076,752,1094,789],(1086,757),(1083,786)),
             ("d013-709-561",[700,517,720,555],(710,523),(706,551))]
    for key,box,p,q in bridges:
        n=int(key[1:4])
        with Image.open(ROOT/scans[n]["source"]) as im:
            d=np.asarray(im.crop(box).convert("L"))
            a,b=[(x-box[0],y-box[1]) for x,y in (p,q)]
            result=[]
            for diag in (False,True):
                lo,hi=0,255
                while lo<hi:
                    t=(lo+hi)//2
                    if connected(d<=t,a,b,diag):hi=t
                    else:lo=t+1
                result.append(lo)
            cases.append(dict(site_id=key,box=box,anchors=[p,q],min_L4_8=result,
                              levels=np.percentile(d,[25,50,75]).tolist()))
    write(out/"diagnostics.jsonl",cases)
if __name__=="__main__":build()
