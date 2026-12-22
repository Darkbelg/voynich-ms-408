"""Original source cutouts and point checks after independent field notes."""
from catalogue import *
from PIL import ImageDraw

def build():
    out=HERE/"development"
    scans,regions=release("development")
    sites={r["id"]:r for r in rows(out/"sites.jsonl")}
    sheet=Image.new("RGB",(1280,920),"#222222")
    draw=ImageDraw.Draw(sheet)
    for i,ident in enumerate(["f085-960-438","f111-880-593","f113-961-356","f141-848-691"]):
        s=sites[ident]
        x,y=s["center"]
        a=s["ccw"] or 0
        with Image.open(ROOT/s["source"]) as im:
            detail=im.crop((x-210,y-210,x+210,y+210)).rotate(a).crop((58,110,362,310))
        l,t=i%2*640+16,i//2*460+35
        sheet.paste(detail.resize((608,400),Image.Resampling.NEAREST),(l,t))
        draw.text((l,t-28),ident,fill="white")
        for d in (72,536):
            for e in (-10,400):draw.line([(l+d,t+e),(l+d,t+e+9)],fill="yellow",width=2)
        for d in (88,312):
            for e in (-10,608):draw.line([(l+e,t+d),(l+e+9,t+d)],fill="yellow",width=2)
    sheet.save(out/"differences.png")
    with Image.open(ROOT/scans[178]["source"]) as im:
        im.crop((6087,1828,6307,1928)).resize((880,400),Image.Resampling.NEAREST).save(out/"slants.png")
    repeated=["s157-005"]+[r["id"] for r in table(ORIENT/"development/repeats.csv") if r["related"]=="s157-005"]
    plate=Image.new("RGB",(1200,1520),"#222222")
    draw=ImageDraw.Draw(plate)
    for i,k in enumerate(repeated):
        with Image.open(ORIENT/regions[k]["view"]) as im:
            plate.paste(im.crop((0,0,1200,min(im.height,170))),(0,190*i+20))
        draw.text((0,190*i),k,fill="white")
    plate.save(out/"exposures.png")
if __name__=="__main__":build()
