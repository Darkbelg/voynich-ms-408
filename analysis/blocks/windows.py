"""Generate shuffled inspection strips from the originals with no row labels."""
from study import *
from random import Random
folder=ROOT/'look'
folder.mkdir(exist_ok=True)
data=list(read(OUT/'review.tsv'))
Random(76).shuffle(data)
for i,r in enumerate(data,1):
    n=int(r['scan'])
    src=ROOT.parents[1]/FACES[n]['file']
    x=max(int(r['x'])-120,0);y=int(float(r['y']))-166
    w=min(int(FACES[n]['width'])-x,max(int(r['right']),int(r['prev_right']))-x+140)
    r.update(item=i,left=x,top=y,width=w,height=302)
    rect=folder/f'{i:02}.png'
    subprocess.run(['vips','crop',src,rect,str(x),str(y),str(w),'302'],check=True)
    subprocess.run(['vips','resize',rect,folder/f'{i:02}.jpg','0.5'],check=True)
    subprocess.run(['vips','crop',rect,folder/f'{i:02}-start.png','0','0','460','302'],check=True)
save(OUT/'inspection.tsv',data)
