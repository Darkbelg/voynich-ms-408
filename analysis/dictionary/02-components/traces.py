"""Loss-aware geometric searches in every released upright view."""
import gzip
import math
import sys
import csv
from collections import Counter
from passages import inputs, to_source
from catalogue import HERE, ORIENT, Image, np, write, table
from measure import contrast

FIELDS = ["weak","middle","strong","horizontal","vertical","down_right","down_left",
          "four_way","between4","row_starts","gap1","gap2_5","gap6_12","gap13plus"]
HEAD = ["id","scan","yale_id","panel","parent_id","x0","y0","x1","y1",
        "u0","v0","u1","v1","ccw","status"]+FIELDS

def measures(im):
    # No reduction in resolution. Keep original pixel pitch in the supplied views.
    d=contrast(im)
    h,w=d.shape
    m=d>=18
    def cells(a):
        return np.pad(a,((0,-h%64),(0,-w%64))).reshape((h+63)//64,64,(w+63)//64,64)
    def count(a):
        return cells(a).sum(axis=(1,3))
    values=[count(d>=6),count(m),count(d>=36)]
    padded=np.pad(m,6)
    def sample(x,y):
        return padded[6+y:6+y+h,6+x:6+x+w]
    for dx,dy in [(6,0),(0,6),(4,4),(-4,4)]:
        hit=m & sample(dx,dy) & sample(-dx,-dy) & sample(dx//2,dy//2) & sample(-dx//2,-dy//2)
        values.append(count(hit))
        if dx==6: horizontal=hit
        if dx==0: values_cross=count(horizontal & hit)
    values.append(values_cross)
    values.append(bounded_cells(m,cells))
    starts=m & ~sample(-1,0)
    values.append(count(starts))
    x=np.arange(w,dtype=np.int32)
    previous=np.maximum.accumulate(np.where(m,x,-1),axis=1)
    prev=np.pad(previous[:,:-1],((0,0),(1,0)),constant_values=-1)
    gap=np.where(starts & (prev>=0),x-prev-1,0)
    values.extend(count(event) for event in (gap==1,(gap>=2)&(gap<=5),(gap>=6)&(gap<=12),gap>=13))
    return np.stack(values,axis=-1).tolist()

def bounded_cells(m,cells):
    a=cells(m)
    both=~a
    for axis in (1,3):
        both &= np.logical_or.accumulate(a,axis=axis)
        if axis==1:
            both &= np.logical_or.accumulate(a[:,::-1,:,:],axis=axis)[:,::-1,:,:]
        else:
            both &= np.logical_or.accumulate(a[:,:,:,::-1],axis=axis)[:,:,:,::-1]
    return both.sum(axis=(1,3))

def run(phase):
    scans,regions,layout,rings,repeats=inputs(phase)
    out=HERE/phase
    summary=[]
    with gzip.open(out/"traces.tsv.gz","wt",encoding="utf-8",newline="") as stream:
        writer=csv.writer(stream,delimiter="\t",lineterminator="\n")
        writer.writerow(HEAD)
        for key,r in regions.items():
            n=int(r["scan"])
            scan=scans[n]
            arc=rings.get(key,{})
            path=arc.get("view",r["view"])
            start=stop=0
            offset=int(arc.get("u_offset",0))
            with Image.open(ORIENT/path) as image:
                start=int(r["overlap"]) if arc and path==r["view"] else 54 if arc else 0
                stop=image.width-start
                if stop<=start: raise ValueError(key)
                im=image.crop((start,0,stop,image.height))
                data=measures(im)
            h,w=len(data),len(data[0])
            # Project all four corners. Expand ring arcs for curvature between endpoints.
            v,u=np.indices((h+1,w+1))
            us=np.minimum(u*64,im.width)+start+offset
            vs=np.minimum(v*64,im.height)
            xs,ys=to_source(r,us,vs)
            tally=Counter()
            for j,line in enumerate(data):
                for i,counts in enumerate(line):
                    u0,u1=int(us[j,i]),int(us[j,i+1])
                    v0,v1=int(vs[j,i]),int(vs[j+1,i])
                    x=xs[j:j+2,i:i+2]
                    y=ys[j:j+2,i:i+2]
                    a=float(r["ccw"] or 0)
                    margin=0
                    if arc:
                        period=int(arc["period"])
                        middle=(u0+u1)/2
                        if a==180:middle=int(r["width"])-middle
                        a=(a+360*(middle-int(r["overlap"]))/period)%360
                        margin=(abs(float(r["radius"]))+im.height/2)*(math.pi*(u1-u0)/period)**2/2
                    bounds=[0,0,scan["width"],scan["height"]] if arc else [int(r[k])for k in ("x0","y0","x1","y1")]
                    box=[max(bounds[0],math.floor(x.min()-margin+1e-8)),max(bounds[1],math.floor(y.min()-margin+1e-8)),
                         min(bounds[2],math.ceil(x.max()+margin-1e-8)),min(bounds[3],math.ceil(y.max()+margin-1e-8))]
                    if box[0]>=box[2] or box[1]>=box[3]:
                        tally["padding"]+=1
                        continue
                    status=("linked" if key in repeats else "possible_repeat" if r["duplicate"] else
                            "unresolved" if r["state"]!="inspected" or r["ccw"]=="" else "measured")
                    tally[status]+=1
                    if counts[1]==0:tally["no_middle"]+=1
                    writer.writerow([f"t02-{key}-{u0}-{v0}",n,scan["yale_id"],r["panel"],key,*box,u0,v0,u1,v1,
                                     round(a,4) if r["ccw"]!="" else "",status,*counts])
            summary.append(dict(parent_id=key,scan=n,source=scan["source"],view="../01-orientation/"+path,
                                panel=r["panel"],yale_id=scan["yale_id"],offset=offset,trim=start,
                                repeat_of=repeats.get(key),duplicate=r["duplicate"],counts=tally))
    write(out/"regions.jsonl",summary)

if __name__=="__main__":
    run(sys.argv[1])
