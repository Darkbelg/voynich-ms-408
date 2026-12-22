"""Show ordinary Yale f67v in the direction in which the right-hand panel's strokes stand upright."""
from pathlib import Path
import math, csv, subprocess, hashlib
here=Path(__file__).resolve().parent
root=here.parents[2]
src=next(r for r in csv.DictReader(open(root/'index.csv')) if r['order']=='122')
tiff=root/src['file']
assert hashlib.sha256(tiff.read_bytes()).hexdigest()==src['sha256']
def generate(entries):
 for name,x,y,theta in entries:
    a=math.radians(theta-90)
    c,s=math.cos(a),math.sin(a)
    for k,(w,h,x0,y0,scale) in [('context',(940,366,140,196,1)), ('near',(972,420,150,225,2.6))]:
        m=' '+' '.join(str(v*scale) for v in (c,s,-s,c))
        out=here/f'{name}-{k}.png'
        subprocess.run(['vips','affine',str(tiff),str(out),m,'--oarea',f'0 0 {w} {h}',f'--idx={-x}',f'--idy={-y}',f'--odx={x0}',f'--ody={y0}','--interpolate=bicubic'],check=True)
if __name__=='__main__':
 generate([('east',4136,1495,92), (210,3436,1935,210),(228,3302,1853,228),
           (246,3266,1699,246),(261,3218,1592,261),(285,3230,1390,285),(309,3332,1206,309),(332,3448,1116,332)])
