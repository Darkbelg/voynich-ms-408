"""Straighten selected local colour windows. No tracing or enhancement."""
from census import here, runs
from subprocess import run
from pathlib import Path
import tempfile
src=next((here.parents[2]/'images').glob('130_*.tif'))
(here/'packet').mkdir(exist_ok=True)
def vips(*args):
    run(['vips', *map(str,args)], check=True)
def shot(dest,x,y,a,w=330,h=180):
    with tempfile.TemporaryDirectory(dir=here) as tmp:
        tmp=Path(tmp)
        vips('crop',src,tmp/'a.v',x-210,y-210,420,420)
        vips('rotate',tmp/'a.v',tmp/'b.v',a%360)
        vips('smartcrop',tmp/'b.v',dest,w,h,'--interesting','centre')
if __name__=='__main__':
    mapping=[]
    ids=[98,51,70,126,108,97,96,53,109,99,48,128,133,130,100,13,168,52]
    for i,s in enumerate(ids,1):
        boxes=[list(map(int,r['box'].split())) for r in runs[s]]
        x=(min(a[0] for a in boxes)+max(a[2] for a in boxes))//2
        y=(min(a[1] for a in boxes)+max(a[3] for a in boxes))//2
        a=-int(runs[s][0]['rotation'])
        key=f'{i:02d}'
        shot(here/'packet'/(key+'.png'),x,y,a)
        mapping.append(f'{key}\t{s}\t{x}\t{y}\t{a}')
    (here/'packet.tsv').write_text('card\tsegment\tx\ty\trotation\n'+'\n'.join(mapping)+'\n')
