from rings import *
from tempfile import TemporaryDirectory
def v(*args):
    subprocess.run(['vips', *map(str,args)],check=True)
def source(n):
    return next((here.parents[2]/'images').glob('%03d_*.tif'%n))
def window(out,n,x,y,degrees,w,h):
    with TemporaryDirectory(dir=here) as tmp:
        a,b=Path(tmp)/'raw.v',Path(tmp)/'turned.v'
        d=max(w,h)+80
        v('crop',source(n),a,x-d//2,y-d//2,d,d)
        v('rotate',a,b,(-degrees)%360)
        v('smartcrop',b,out,w,h,'--interesting','centre')
if __name__=='__main__':
    dest=here/'packet'
    dest.mkdir(exist_ok=True)
    windows=[(130,1231,1546,232),(130,3010,1494,239),(125,1284,650,0),(130,1369,1185,346),(130,2994,1386,269),(130,3167,2000,183)]
    for i,coords in enumerate(windows,1):
        window(dest/f'{i}.png',*coords,530,294)
    v('arrayjoin',' '.join(str(f) for f in sorted(dest.glob('*.png'))),here/'inspect.png','--across',2,'--shim',6)
    (here/'cards.tsv').write_text('card\tscan\tx\ty\tangle_from_top\n'+''.join(str(i)+'\t'+'\t'.join(map(str,c))+'\n' for i,c in enumerate(windows,1)))
    import json
    guide=here/'wheels'
    guide.mkdir(exist_ok=True)
    for m in json.loads((here/'wheels.js').read_text()[13:-2]):
        name=m['folio']
        d=m['width']
        v('crop',source(m['scan']),str(guide/f'{name}.jpg')+'[Q=95]',m['x']-d//2,m['y']-d//2,d,d)
        x,y,X,Y=m['box']
        v('crop',source(m['scan']),guide/f'{name}.png',x-11,y-7,X-x+22,Y-y+14)
