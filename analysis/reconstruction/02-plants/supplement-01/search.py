"""Find dark narrow strokes outside both v1 sets of short windows. Selection only."""
from PIL import Image,ImageFilter,ImageDraw
import numpy as np,csv,collections
from pathlib import Path
def read(p):
    with open(p) as f:return list(csv.DictReader(f,delimiter='\t' if p.endswith('tsv') else ','))
dev={int(r['scan']) for r in read('../../10-checks/split.csv') if 61<=int(r['scan'])<=104 and r['split']=='development'}
idx={int(d['order']):d for d in read('../sources.csv') if int(d['order']) in dev}
windows=collections.defaultdict(list);bands=collections.defaultdict(list)
for d in read('../spans.tsv'):
    windows[int(d['scan'])].append([int(d[k]) for k in ('x0','y0','x1','y1')])
for l in Path('../bands.txt').read_text().splitlines():
    n,*box=map(int,l.split());bands[n].append(box)
def shortlist(s):
    with Image.open('../../../../'+idx[s]['file']) as im:
        xmin=min(b[0] for b in bands[s]);ymin=min(b[1] for b in bands[s])
        xmax=max(b[2] for b in bands[s]);ymax=max(b[3] for b in bands[s])
        rgb=im.crop((xmin,ymin,xmax,ymax))
        ygray=rgb.convert('L')
        sample=np.array(ygray,dtype=np.int16)
        mask=np.zeros_like(sample,dtype=bool)
        for x,y,X,Y in bands[s]:mask[y-ymin:Y-ymin,x-xmin:X-xmin]=True
        for x,y,X,Y in windows[s]:mask[max(0,y-ymin):max(0,Y-ymin),max(0,x-xmin):max(0,X-xmin)]=False
        r,g,b=(np.asarray(a,dtype=np.int16) for a in rgb.split())
        marks=mask&(sample<153)&(r>g+3)&(g>=b-2)&(np.asarray(ygray.filter(ImageFilter.BoxBlur(9)),dtype=np.int16)-sample>24)
        summed=np.pad(marks.astype(np.int32),((1,0),(1,0))).cumsum(0,dtype=np.int32).cumsum(1,dtype=np.int32)
        h,w=56,84
        score=summed[h:,w:]-summed[:-h,w:]-summed[h:,:-w]+summed[:-h,:-w]
        for j in range(3):
            y,x=map(int,np.unravel_index(score.argmax(),score.shape))
            if score[y,x]<24:break
            X,Y=x+xmin,y+ymin
            crop=(X-110,Y-75,X+w+110,Y+h+75)
            yield [s,j+1,X,Y,X+w,Y+h,int(score[y,x])],im.crop(crop)
            score[max(0,y-140):y+141,max(0,x-215):x+216]=0
rows=[]
Path('search').mkdir(exist_ok=True)
for i,s in enumerate(sorted(dev)):
    if i%5==0:
        canvas=Image.new('RGB',(960,1160),'white');d=ImageDraw.Draw(canvas)
    for row,im in shortlist(s):
        rows.append(row);u=320*(row[1]-1);v=232*(i%5)
        canvas.paste(im,(u,v+23))
        d.text((u+6,v+2),f'{s}/{row[1]}   {row[2]} {row[3]}    {row[6]}',fill='black',font_size=15)
        for a in (u+110,u+194):
            for b in (v+98,v+154):
                d.line((a,b,a+(7 if a==u+194 else -7),b),fill='red',width=2)
                d.line((a,b,a,b+(7 if b==v+154 else -7)),fill='red',width=2)
    if i%5==4 or s==max(dev):canvas.save(f'search/{i//5}.png')
with open('candidates.csv','w') as f:
    w=csv.writer(f);w.writerow('scan rank x0 y0 x1 y1 selected_pixels'.split());w.writerows(rows)
