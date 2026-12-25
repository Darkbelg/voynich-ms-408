"""Use current visual-book rows and ordinary Yale overviews. Draw only the space between neighbouring boxes."""
import csv,hashlib,itertools,sys
from pathlib import Path
from statistics import median
from PIL import Image,ImageDraw
D=Path(__file__).resolve().parent
R=D.parents[3]
C=R/'analysis/dictionary/10-review/corpus'
sys.path.insert(0,str(R/'analysis/translation'))
from corpus import pages,rows,VIS

def save(path,data):
    with (D/path).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
        out.writeheader();out.writerows(data)
sources={int(r['order']):r for r in rows(C/'sources.csv')}
def sites():
    for s,ll in sorted(pages().items()):
        if s not in {117,118,120,159,160,165,166,167,168,169,171,172,173,174}:continue
        lines=[a for a in ll if a and a[0].kind=='line']
        if not lines: continue
        xmin=sorted(a[0].box[0] for a in lines)[len(lines)//20]
        xmax=sorted(a[-1].box[2] for a in lines)[-1-len(lines)//20]
        for a in lines:
            cuts=[]
            for j in range(3,len(a)-2):
                l,b=a[j-1],a[j]
                if l.seg==b.seg or l.ink==b.ink or l.seg!=a[j-3].seg or b.seg!=a[j+2].seg:continue
                gap=b.box[0]-l.box[2]
                if gap<=80: continue
                def y(x):return median((q.box[1]+q.box[3])/2 for q in x)
                yl,yr=y(a[j-3:j]),y(a[j:j+3])
                if abs(yl-yr)<=50:cuts.append((gap,-j,int((yl+yr)/2)))
            if cuts:
                gap,j,y=max(cuts);j=-j
                yield s,a,j,gap,y,xmin,xmax
def geometry():
    records=[]; used={}
    art=[]
    for n,(s,a,j,gap,y,xmin,xmax) in enumerate(sites(),1):
        p=C/f'overview/{s:03}.jpg';r=sources[s]
        if s not in used:
            used[s]=dict(r,overview=str(p.relative_to(R)),overview_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),tiff_present=int((R/r['file']).is_file()))
            im=Image.open(p).convert('RGB')
        x1,x2=a[j-1].box[2]+3,a[j].box[0]-3
        crop=(x1,y-73,x2,y+73)
        sx=im.width/int(r['width']);sy=im.height/int(r['height'])
        tile=im.crop(tuple(round(v*k) for v,k in zip(crop,[sx,sy,sx,sy])))
        tile.thumbnail((193,85))
        art.append(tile)
        records.append(dict(no=n,scan=s,folio=r['yale_label'],row=a[0].line,left=a[j-1].ink,right=a[j].ink,gap=gap,crop=' '.join(map(str,crop)),outer_left=xmin,outer_right=xmax))
    save('late-photos.tsv',list(used.values()));save('late-sites.tsv',records)
    for k in range(0,len(art),96):
        pic=Image.new('RGB',(1404,954),'#f4f4f4');pen=ImageDraw.Draw(pic)
        for t,im in enumerate(art[k:k+96]):
            x=234*(t%6);y=10+59*(t//6)
            im.thumbnail((197,55))
            pic.paste(im,(x+30+(197-im.width)//2,y+(55-im.height)//2))
            pen.text((x+1,y+18),str(k+t+1),fill='#151515')
        pic.save(D/f'late-mask-{k//96+1}.jpg',quality=95)
    print(len(art),len(used))
if __name__=='__main__':geometry()
