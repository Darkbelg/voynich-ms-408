"""Show full reference contexts without rescaling the edge witnesses onto them."""
from PIL import Image, ImageDraw
from catalogue import HERE, ROOT, rows

def build():
    out=HERE/"extension"
    contexts=rows(out/"exposures.jsonl")
    sources={s["scan"]:s for phase in ("development","extension") for s in rows(HERE/phase/"sources.jsonl")}
    key=dict(physical_context="R1",scan=157,box=[2378,905,2784,3077],ccw=270)
    for name in ("R1","R2","R3"):
        panels=[r for r in [key]+contexts if r["physical_context"]==name]
        plate=Image.new("RGB",(2200,1090) if name=="R1" else (500,960),"#222222")
        draw=ImageDraw.Draw(plate)
        x=y=0
        for p in panels:
            n=p["scan"]
            with Image.open(ROOT/sources[n]["source"]) as im:
                crop=im.crop(p["box"]).rotate(p["ccw"],expand=True)
                draw.text((x+3,y+3),str(n),fill="white")
                assert x+crop.width<=plate.width and y+20+crop.height<=plate.height
                plate.paste(crop,(x,y+20))
                if name=="R1":y+=crop.height+24
                else:x+=crop.width+20
        plate.save(out/f"{name}.png")

if __name__=="__main__":build()
