import csv,hashlib
from pathlib import Path
from PIL import Image
def rows(p):
    with open(p) as f:return list(csv.DictReader(f))
dev={int(r['scan']) for r in rows('../../10-checks/split.csv') if r['split']=='development' and 61<=int(r['scan'])<=104}
panels={int(r['scan']):r for r in rows('../panels.csv') if int(r['scan']) in dev}
assert set(panels)==dev and len(dev)==38 and all('view_note' not in p for p in panels.values())
boxes={int(d['scan']):[tuple(int(d[k]) for k in ('x0','y0','x1','y1'))] for d in rows('../residuals.csv')}
for l in Path('additional.txt').read_text().splitlines():
    n,*box=map(int,l.split());boxes[n].append(box)
assert set(boxes)==dev
tasks=[]
for s,bs in boxes.items():
    p=panels[s]
    for i,(x,y,X,Y) in enumerate(bs):
        t=str(s)+chr(65+i)
        loc=[max(0,x-125),max(0,y-140),min(int(p['right']),X+125),min(int(p['bottom']),Y+140)]
        tasks.append([s,p['panel'],t,x,y,X,Y,*loc,'views/'+t+'.png'])
for ri in range(1,11):
    r=f'{ri:02}';d=Path('readers')/r;d.mkdir(exist_ok=True)
    with (d/'targets.csv').open('w') as f:
        w=csv.writer(f);w.writerow('scan panel target x0 y0 x1 y1 crop_x0 crop_y0 crop_x1 crop_y1 path'.split())
        for a in rows('../assignment.csv'):
            if a['reader']==r:w.writerows(t for t in tasks if t[0]==int(a['scan']))
for s in sorted(dev):
    with Image.open('../../../../'+panels[s]['file']) as im:
        for t in tasks:
            if s==t[0]: im.crop(t[7:11]).save(t[-1],compress_level=2)

for s,key,box,loc,readers in [
    (93,'93C',(1430,750,2010,990),(1180,590,2160,1110),('07','08')),
    (103,'103D',(1200,769,1250,787),(1060,620,1390,936),('09','10'))]:
    p=panels[s];dest='views/'+key+'.png'
    with Image.open('../../../../'+p['file']) as im:im.crop(loc).save(dest)
    for r in readers:
        with open('readers/'+r+'/addendum.csv','w') as f:
            csv.writer(f,lineterminator='\r\n' if s==93 else '\n').writerow([s,p['panel'],key,*box,*loc,dest])
