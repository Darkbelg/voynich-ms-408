"""Generate manual review sheets for 3U, 8U, 2L candidates. Requires libvips CLI."""
import csv, subprocess, tempfile
from pathlib import Path
from itertools import chain
def v(*args):
    return subprocess.check_output(['vips', *map(str,args)], text=True)
rows = list(csv.DictReader(open('../../../index.csv')))
def source(n):
    return '../../../'+ rows[n-1]['file']
with tempfile.TemporaryDirectory(dir='.') as tmp:
    path=Path(tmp)
    def f(name):
        return path/(str(name)+'.v')
    refs=[]
    for key,x,y,w,h in [(3,1021,1397,129,69),(8,1830,1510,119,58),(2,798,1422,118,56)]:
        v('crop',source(136),f('target'),x,y,w,h)
        v('extract_band',f('target'),f('seed'),1)
        for width in [17,20,23]:
            out=f('seed%d-%d'%(key,width))
            v('resize',f('seed'),out,width/w)
            v('gaussblur',out,f('blur'),1.7)
            new=f('flt%d-%d'%(key,width))
            v('subtract',out,f('blur'),new)
            out=new
            refs.append((key,width,out))
    for n in chain([136],range(138,155)):
        v('resize',source(n),f('thumb'),1/6)
        v('extract_band',f('thumb'),f('initial'),1)
        v('gaussblur',f('initial'),f('blur'),1.7)
        v('subtract',f('initial'),f('blur'),f('page'))
        scores=[]
        for key,width,out in refs:
            v('spcor',f('page'),out,f('score'))
            sc,xx,yy,_=v('max',f('score'),'--size','25','--out-array','--x-array','--y-array').splitlines()
            for s,x,y in zip(map(float,sc.split()),map(int,xx.split()),map(int,yy.split())):
                if x*6<180 or y*6<180 or y*6>3450 or x*6+120>int(rows[n-1]['width']) or y*6+65>int(rows[n-1]['height']): continue
                scores.append((s,key,width,x*6,y*6))
        chosen=[]
        for entry in sorted(scores,reverse=True):
            s,key,width,x,y=entry
            if any(abs(x-u)<50 and abs(y-v)<26 for _,_,_,u,v in chosen): continue
            if sum((k==2)==(key==2) for _,k,_,_,_ in chosen)>=(2 if key==2 else 6): continue
            chosen.append(entry)
            if len(chosen)==8:break
        print(n,chosen,flush=True)
        for i,(_,_,_,x,y) in enumerate(chosen):
            v('crop',source(n),f(str(n)+'-'+str(i)),x-120,y-65,240,130)
    for start in [136,143,149]:
        tiles=' '.join(str(f(str(n)+'-'+str(i))) for n in range(start, start+6+(start==136)) if n!=137 for i in range(8))
        v('arrayjoin',tiles,'filtered%d.jpg[Q=95]'%start,'--across',8,'--shim',2)
