"""Generate masked candidate cards. Takes one TIFF or unscaled development PNG."""
from PIL import Image, ImageFilter
import numpy as np
from pathlib import Path
import csv, sys

def nominate(im):
    # Fixed binary mask. Coordinates refer to the central axis at bar height.
    ink=np.asarray(im.convert('L').filter(ImageFilter.MedianFilter(3)))<150
    h,w=ink.shape
    def box(a,b,c,d):
        return (
            sums[60+d:h-60+d,60+c:w-60+c].astype('i')-
            sums[60+b:h-60+b,60+c:w-60+c]-
            sums[60+d:h-60+d,60+a:w-60+a]+
            sums[60+b:h-60+b,60+a:w-60+a])
    sums=np.pad(ink.astype('i'),((1,0),(1,0))).cumsum(0,dtype='i').cumsum(1,dtype='i')
    # Only use a local patch on and just left of the shaft.
    ok=(box(-2,-2,3,3)>=12)&(box(-14,-3,-5,4)>=17)&(box(-7,-12,2,-4)>=9)
    for k in (5,11,17):
        ok &= box(-4,k,4,k+6)>=4
    ok &= (box(-20,10,-7,26)<=9)&(box(6,10,9,26)<=10)&(box(-16,-28,3,-16)<=20)
    ok &= (box(-6,13,5,26)<=80)
    score=box(-1,2,2,26)+box(-14,-1,0,2)
    yy,xx=np.where(ok)
    seen=np.zeros_like(ink)
    out=[]
    for _,y,x in sorted(zip(-score[yy,xx],yy+60,xx+60)):
        if seen[y,x]:continue
        seen[y-18:y+19,x-12:x+13]=True
        out.append((int(x),int(y)))
    return sorted(out,key=lambda a:(a[1],a[0]))

def cards(im,anchors):
    sheet=Image.new('RGB',(16*48,84*max(1,(len(anchors)+15)//16)),'#999999')
    for j,(x,y) in enumerate(anchors):
        sheet.paste(im.crop((x-25,y-31,x+9,y+43)),(j%16*48+7,j//16*84+5))
    return sheet

if __name__=='__main__':
    im=Image.open(sys.argv[1])
    points=nominate(im)
    with open(sys.argv[2]+'.csv','x') as out:
        w=csv.writer(out);w.writerow(['id','x','y'])
        for j,(x,y) in enumerate(points,1):w.writerow([j,x,y])
    cards(im,points).save(sys.argv[2]+'.png')
