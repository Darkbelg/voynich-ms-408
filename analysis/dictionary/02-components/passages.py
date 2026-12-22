"""One fixed close field per panel, independent of the feature question."""
import math
import sys
from pathlib import Path
from PIL import ImageDraw
from catalogue import (HERE, ROOT, COORD, ORIENT, release, write, table, Image, np)
sys.path.insert(0,str(ORIENT))
from geometry import to_source

def inputs(phase):
    scans, regions = release(phase)
    layout = "development" if phase == "development" else "all"
    rings = {r["id"]:r for r in table(ORIENT/layout/"rings.csv")}
    repeats = {r["id"]:r["related"] for r in table(ORIENT/layout/"repeats.csv")}
    return scans, regions, layout, rings, repeats

def locate(r, rings, scan):
    arc = rings.get(r["id"],{})
    with Image.open(ORIENT / arc.get("view",r["view"])) as im:
        w,h = im.size
        u = w//2 if w<600 else max(230,w//3)
        v = h//2 if h<=300 or arc else min(h//2,180)
        # Recenter vertically on the densest nearby 41-row band, preserving blank examples.
        y0,y1=max(0,v-100),min(h,v+100)
        sub = im.crop((max(0,u-155),y0,min(w,u+155),y1))
        q = np.asarray(sub.convert("L"),dtype=np.int16)
        if q.shape[0]>41:
            scores=(np.median(q)-q>=38).sum(axis=1)
            cs = np.cumsum(np.pad(scores,(1,0)))
            totals = (cs[41:]-cs[:-41]).tolist()
            if max(totals)>0:
                v=y0+20+max(range(len(totals)),key=lambda i:(totals[i],-abs(y0+i+20-v)))
        offset=int(arc.get("u_offset",0))
        cx,cy=to_source(r,u+offset+.5,v+.5)
        angle=float(r["ccw"] or 0)
        if arc:
            angle=(360*(u+offset+.5-int(r["overlap"]))/int(arc["period"])+angle)%360
            if float(r["ccw"] or 0)==180:
                angle=(360*(int(r["width"])-u-offset-.5-int(r["overlap"]))/int(arc["period"])+180)%360
        return round(cx),round(cy),angle,[u,v]

def extent(x,y,angle,w,h,scan):
    t=math.radians(angle)
    c,s=abs(math.cos(t)),abs(math.sin(t))
    a,b=math.ceil(c*w+s*h-1e-8),math.ceil(s*w+c*h-1e-8)
    return [max(0,x-a),max(0,y-b),min(scan["width"],x+a),min(scan["height"],y+b)]

def build(phase):
    scans,rs,layout,rings,repeats=inputs(phase)
    out=HERE/phase
    (out/"fields").mkdir(exist_ok=True,parents=True)
    (out/"readers").mkdir(exist_ok=True)
    sites=[]
    cur=None
    for p in table(COORD/("development.csv" if phase=="development" else "reserve.csv")):
        n=int(p["scan"])
        scan=scans[n]
        if n!=cur:
            if cur is not None: im.close()
            im=Image.open(ROOT/scan["source"])
            cur=n
        options=[r for r in rs.values() if int(r["scan"])==n and p["panel"] in r["panel"].split("|") and r["view"]]
        def priority(r):
            w=int(rings.get(r["id"],r)["width"])
            return (r["id"] not in repeats, r["panel"]==p["panel"], r["state"]=="inspected",
                    not r["duplicate"], r["kind"]=="ring" and w>600,
                    min(1200,w)*min(260,int(r["height"])))
        options.sort(key=priority,reverse=True)
        for r in options:
            x,y,a,anchor=locate(r,rings,scan)
            if 0<=x<im.width and 0<=y<im.height:
                break
        else:
            x,y= (int(p["left"])+int(p["right"]))//2,(int(p["top"])+int(p["bottom"]))//2
            a,anchor=0,None
            r=dict(id=f"s{n:03}",ccw="",duplicate="",kind="frame",state="unexamined")
        k=len(sites)
        ident=f"f{n:03}-{x}-{y}"
        site=dict(id=ident,scan=n,source=scan["source"],yale_id=scan["yale_id"],panel=p["panel"],
           box=extent(x,y,a,116,56,scan),context_box=extent(x,y,a,240,120,scan),
           center=[x,y],ccw=a if r["ccw"]!="" else None,anchor=anchor,parent_id=r["id"],
           orientation_ref=f"../01-orientation/{layout}/"+("regions.csv" if anchor else "scans.csv")+"#"+r["id"],
           exposure_group=repeats.get(r["id"]),duplicate=r["duplicate"],layout_state=r["state"],
           pool=ident,opportunity="central band in continuous field",feature="raised return enclosing pale space",
           sheet=k//6+1,slot=k%6+1)
        sites.append(site)
        view=im.crop((x-280,y-280,x+280,y+280)).rotate(a,fillcolor="black").crop((40,160,520,400))
        if k%6==0:
            sheet=Image.new("RGB",(1024,840),"#262626")
            draw=ImageDraw.Draw(sheet)
        l,t=(k%2)*512+16,(k%6//2)*280+20
        sheet.paste(view,(l,t))
        draw.text((l,t-17),ident,fill="white")
        for d in (124,356):
            for e in (-9,240):
                draw.line([(l+d,t+e),(l+d,t+e+8)],fill="yellow",width=2)
        for d in (64,176):
            for e in (-9,480):
                draw.line([(l+e,t+d),(l+e+8,t+d)],fill="yellow",width=2)
        sheet.save(out/"fields"/f'{site["sheet"]:02}.png') if k%6==5 else None
    if len(sites)%6:sheet.save(out/"fields"/f'{sites[-1]["sheet"]:02}.png')
    im.close()
    write(out/"fields.jsonl",sites)

if __name__=="__main__":
    build(sys.argv[1])
