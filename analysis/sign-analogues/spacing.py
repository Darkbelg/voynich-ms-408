"""Scale-free rectangular text samples. Baselines are estimated by eye, independent of darkness."""
from pathlib import Path
from itertools import groupby
import csv
from PIL import Image

root=Path(__file__).parent
rows = [
# id, source, short body height, x-left, y-top, crop height, five y pairs (middle of low band left and right)
('f37v','../../images/074_37v_1006147.tif',21,800,1730,470,[(1805,1843),(1883,1916),(1961,2015),(2048,2090),(2133,2173)]),
('f103r','../../images/183_103r_1006254.tif',15,624,330,270,[(375,367),(416,416),(470,476),(524,529),(568,577)]),
('Prague 1437','imperial/originals/bsb00009144_00317.jpg',20,620,425,250,[(454,442),(500,491),(547,535),(594,581),(642,626)]),
('Graz 1441','imperial/originals/bsb00009144_00324.jpg',21,1270,735,325,[(781,763),(842,826),(905,893),(966,955),(1029,1015)]),
('Buchau 1443','medical/originals/ljs463-view147.jpg',11,275,512,194,[(541,536),(576,578),(614,612),(652,644),(687,673)]),
('Mk 102 of 1419','prague/details/plate-11.png',10,160,135,113,[(146,147),(171,166),(190,189),(210,206),(234,229)]),
]
def quant(hist,p):
    n=sum(hist)*p
    for v,h in enumerate(hist):
        n -= h
        if n<=0: return v

def measure():
    for name,file,h,left,top,height,ys in rows:
        width=h*24
        box=left,top,left+width,top+height
        im=Image.open(root/file).crop(box).convert('L')
        hist=im.histogram()
        dark,paper=quant(hist,.01),quant(hist,.80)
        mids=[(l+r)/2 for l,r in ys]
        pitch=(mids[-1]-mids[0])/4
        for strength in (.4,.5,.6):
            cut=paper-strength*(paper-dark)
            pix=im.load()
            full=100*sum(n for v,n in enumerate(hist) if v<cut)/(width*height)
            blank=total=long_blank=0
            for y0,y1 in ys:
                light=[]
                for x in range(width):
                    y=round(y0+x*(y1-y0)/(width-1))-top
                    band=[pix[x,z] for z in range(y-h//2,y-h//2+h)]
                    blank+=int(min(band)>=cut)
                    light.append(min(band)>=cut)
                    total+=1
                for empty,run in groupby(light):
                    count=len(list(run))
                    if empty and 2*count>=h:
                        long_blank+=count
            yield [name,file,*box,h,' '.join(f'{a},{b}' for a,b in ys),round(pitch,2),
                   round(pitch/h,2),strength,round(full,1),round(blank*100/total,1),round(long_blank*100/total,1)]
if __name__=='__main__':
    with (root/'spacing.tsv').open('w',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow('passage file left top right bottom body_px row_centres_left_right pitch_px pitch_per_body darkness dark_area_pct unmarked_columns_pct wide_gaps_pct'.split())
        out.writerows(measure())
