"""Small deterministic check on locations missed by every orientation rectangle."""
from catalogue import *
from PIL import ImageDraw

def build():
    out=HERE/"development"
    scans,regions=release("development")
    def rank(n):return hashlib.sha256(f"02-outer-{n}".encode()).digest()
    chosen=[]
    for n in sorted(scans,key=rank):
        scan=scans[n]
        with np.load(out/f"grid/{n:03}.npz",allow_pickle=False) as g:
            data=g["counts"]
        bounds=[[int(r[k])for k in ("x0","y0","x1","y1")] for r in regions.values() if int(r["scan"])==n]
        for kind,keep in [("none",data[:,:,0]==0),("weak",(data[:,:,0]>=32)&(data[:,:,1]==0))]:
            if sum(s["kind"]==kind for s in chosen)>=6:continue
            opts=np.argwhere(keep)
            if not len(opts):continue
            start=int.from_bytes(rank(n)[:4],"big")%len(opts)
            for i in range(len(opts)):
                j,k=opts[(start+i)%len(opts)].tolist()
                x,y=k*32+16,j*32+16
                context=[x-128,y-96,x+128,y+96]
                if not inside(context,frame(scan)) or any(intersection(context,b)for b in bounds):continue
                chosen.append(dict(scan=n,yale_id=scan["yale_id"],kind=kind,source=scan["source"],
                                   context_box=context,box=[x-16,y-16,x+16,y+16],counts=data[j,k].tolist()))
                break
        if len(chosen)==12:break
    plate=Image.new("RGB",(1120,920),"#222222")
    draw=ImageDraw.Draw(plate)
    for i,r in enumerate(chosen):
        x,y=(i%4)*280+12,i//4*230+24
        with Image.open(ROOT/r["source"]) as im:plate.paste(im.crop(r["context_box"]),(x,y))
        draw.text((x,y-20),str(i+1),fill="white")
        for u in (112,144):draw.line([(x+u,y-6),(x+u,y-1)],fill="yellow")
        for v in (80,112):draw.line([(x-6,y+v),(x-1,y+v)],fill="yellow")
    plate.save(out/"outside.png")
    write(out/"outside.jsonl",chosen)
if __name__=="__main__":build()
