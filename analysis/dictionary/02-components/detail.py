"""Directed audit of nearby counterparts and a supplemental field."""
from catalogue import *
from passages import extent
from PIL import ImageDraw

def build():
    out=HERE/"development"
    scans,rs=release("development")
    sites=[]
    checks=[(5,"s005-006",[(742,2495),(582,2590),(840,2589),(672,2658),(980,2660),(870,2737)]),
            (6,"s006-001",[(967,707),(1137,719),(950,784),(1080,792),(1196,803),(1232,883)]),
            (13,"s013-002",[(666,416),(812,421),(659,483),(897,490),(709,561),(867,559)])]
    for n,parent,points in checks:
        scan=scans[n]
        r=rs[parent]
        with Image.open(ROOT/scan["source"]) as im:
            s=next(f for f in rows(out/"fields.jsonl") if f["scan"]==n)
            x,y=s["center"]
            im.crop((x-250,y-170,x+250,y+170)).resize((1000,680),Image.Resampling.NEAREST).save(out/f"check{n}.png")
            sheet=Image.new("RGB",(1080,1020),"#242424")
            draw=ImageDraw.Draw(sheet)
            for i,(x,y) in enumerate(points):
                box=extent(x,y,0,34,65,scan)
                context=extent(x,y,0,128,112,scan)
                ident=f"d{n:03}-{x}-{y}"
                sites.append(dict(id=ident,scan=n,source=scan["source"],yale_id=scan["yale_id"],panel=r["panel"],
                    box=box,context_box=context,center=[x,y],ccw=0,parent_id=parent,
                    orientation_ref=f"../01-orientation/development/regions.csv#{parent}",
                    exposure_group=None,pool=f"bar-{n}",opportunity="low horizontal between two bent ends",
                    feature="short raised arch above bar",sheet=n,slot=i+1,
                    probes=dict(paper=[x-20,y-63,x-12,y-56],cuts=[["y",k] for k in (22,30,40,50,59,65)])))
                l,t=i%2*540+10,i//2*340+10
                sheet.paste(im.crop(context),(l,t+48))
                sheet.paste(im.crop((x-40,y-73,x+40,y+27)).resize((240,300),Image.Resampling.NEAREST),(l+268,t+10))
                draw.line([(l+128,t+40),(l+128,t+47)],fill="yellow",width=2)
                draw.line([(l+128,t+272),(l+128,t+280)],fill="yellow",width=2)
                draw.line([(l+256,t+160),(l+264,t+160)],fill="yellow",width=2)
                draw.text((l,t),f'{n}/{i+1}',fill="white")
            sheet.save(out/f"details{n}.png")
    write(out/"details.jsonl",sites)
    more=[]
    for parent,x,y,panel in [("s178-017",6187,1878,"101r-R"),("s157-005",2581,1991,"86v3")]:
        n=int(parent[1:4])
        scan=scans[n]
        r=rs[parent]
        a=float(r["ccw"])
        with Image.open(ROOT/scan["source"]) as im:
            view=im.crop((x-280,y-280,x+280,y+280)).rotate(a).crop((40,160,520,400))
            sheet=Image.new("RGB",(512,280),"#262626")
            draw=ImageDraw.Draw(sheet)
            sheet.paste(view,(16,20))
            for d in (140,372):
                for e in (11,260):draw.line([(d,e),(d,e+8)],fill="yellow",width=2)
            for d in (84,196):
                for e in (7,496):draw.line([(e,d),(e+8,d)],fill="yellow",width=2)
            sheet.save(out/f"extra{n}.png")
        ident=f"f{n:03}-{x}-{y}"
        more.append(dict(id=ident,scan=n,source=scan["source"],yale_id=scan["yale_id"],panel=panel,
            box=extent(x,y,a,116,56,scan),context_box=extent(x,y,a,240,120,scan),center=[x,y],ccw=a,
            parent_id=parent,orientation_ref=f"../01-orientation/development/regions.csv#{parent}",
            exposure_group=parent if n==157 else None,pool=ident,opportunity="central band in continuous field",
            feature="raised return enclosing pale space",sheet=n,slot=1))
    write(out/"extra.jsonl",more)
if __name__=="__main__":build()
