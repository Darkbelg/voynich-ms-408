"""Directed local counterpart checks on the first three extension passages."""
from PIL import ImageDraw
from catalogue import HERE, Image, ROOT, release, write
from passages import extent
from assemble import interior

# Coordinates in the three unturned 01 parent boxes, before judgement.
TARGETS = {
    "s009-002": [(173,111),(298,102),(528,93),(803,78),(70,211),(224,201)],
    "s010-001": [(97,116),(374,105),(570,92),(754,104),(885,105),(130,188)],
    "s025-003": [(153,124),(360,106),(491,108),(795,93),(893,95),(1094,86)],
}

def build():
    out=HERE/"extension"
    scans,regions=release("extension")
    sites=[]
    for parent,points in TARGETS.items():
        r=regions[parent]
        assert float(r["ccw"])==0
        n=int(r["scan"])
        scan=scans[n]
        with Image.open(ROOT/scan["source"]) as im:
            sheet=Image.new("RGB",(1080,1020),"#242424")
            draw=ImageDraw.Draw(sheet)
            for i,(u,v) in enumerate(points):
                x,y=u+int(r["x0"]),v+int(r["y0"])
                context=extent(x,y,0,128,112,scan)
                ident=f"d{n:03}-{x}-{y}"
                site=dict(id=ident,scan=n,source=scan["source"],yale_id=scan["yale_id"],panel=r["panel"],
                    context_box=context,center=[x,y],ccw=0,parent_id=parent,
                    orientation_ref=f"../01-orientation/all/regions.csv#{parent}",
                    exposure_group=None,pool=f"bar-{n}",opportunity="low horizontal between two bent ends",
                    feature="short raised arch above bar",sheet=n,slot=i+1,
                    probes=dict(paper=[x-20,y-63,x-12,y-56],cuts=[["y",k] for k in (22,30,40,50,59,65)]))
                site["box"]=interior(site)
                sites.append(site)
                l,t=i%2*540+10,i//2*340+10
                sheet.paste(im.crop(context),(l,t+48))
                sheet.paste(im.crop((x-40,y-73,x+40,y+27)).resize((240,300),Image.Resampling.NEAREST),(l+268,t+10))
                draw.line([(l+128,t+40),(l+128,t+47)],fill="yellow",width=2)
                draw.line([(l+128,t+272),(l+128,t+280)],fill="yellow",width=2)
                draw.line([(l+256,t+160),(l+264,t+160)],fill="yellow",width=2)
                draw.text((l,t),f'{n}/{i+1}',fill="white")
            sheet.save(out/f"details{n}.png")
    write(out/"details.jsonl",sites)

if __name__=="__main__":build()
