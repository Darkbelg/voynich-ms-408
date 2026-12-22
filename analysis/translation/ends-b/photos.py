"""Read the source coordinates, extract and rotate selected f69v labels for inspection."""
from pathlib import Path
import math,csv,subprocess,hashlib
here=Path(__file__).resolve().parent
root=here.parents[2]
A=root/'analysis'
src=next(r for r in csv.DictReader(open(root/'index.csv')) if r['order']=='126')
tiff=root/src['file']
assert hashlib.sha256(tiff.read_bytes()).hexdigest()==src['sha256']
indices=(5,6,8,10,14,18,19,25)
source=A/'sky/scan-126/crops/coordinates.csv'
coordinates={int(r['file'][6:8]):r for r in csv.DictReader(open(source)) if r['region']=='spoke' and r['folio']=='f69v'}

def render(i):
    r=coordinates[i]
    x,y=int(r['tip_x_approx']),int(r['tip_y_approx'])
    t=math.atan2(1726-y,1860-x)
    c,s=math.cos(t),math.sin(t)
    subprocess.run(['vips','crop',str(tiff),str(here/f'{i}-around.png'),r['x0'],r['y0'],r['width'],r['height']],check=True)
    for k,(w,h,x0,y0,scale) in [('context',(530,324,321,173,1)), ('near',(920,500,784,286,3)),('detail',(984,438,930,246,4))]:
        m=' '+' '.join(str(v*scale) for v in (c,s,-s,c))
        out=here/f'{i}-{k}.png'
        subprocess.run(['vips','affine',str(tiff),str(out),m,'--oarea',f'0 0 {w} {h}',f'--idx={-x}',f'--idy={-y}',f'--odx={x0}',f'--ody={y0}','--interpolate=nearest' if k=='detail' else '--interpolate=bicubic'],check=True)

if __name__=='__main__':
    import tempfile
    with tempfile.TemporaryDirectory(dir=here) as folder:
        panel=Path(folder)/'panel.v'
        subprocess.run(['vips','crop',str(tiff),str(panel),'720','570','2310','2320'],check=True)
        subprocess.run(['vips','resize',str(panel),str(here/'left.jpg'),'0.56'],check=True)
    for i in indices:render(i)
