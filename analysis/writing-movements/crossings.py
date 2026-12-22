"""Measure actual raw capture values. Run from this directory. Coordinates in
sites.csv are upright red frame pixels. For a raw TIFF use (v,6131-u)."""
from passages import root, page, Image, ImageDraw, csv
import numpy as np
from itertools import product
from pathlib import Path
ms=root/'multispectral'
manifest={(r['folio'][1:],r['capture']):r for r in csv.DictReader(open(ms/'lazarus.csv')) if r['group']=='raw'}
bands=['006','001','007','012','013','018']
# Yale centre, upright red centre, L R U D on ink and four adjacent clear sites.
sites={
 '26a':((329,425),[(584,1513),(565,1520),(601,1508),(586,1496),(583,1536),(566,1496),(601,1494),(565,1536),(602,1530)]),
 '26b':((1355,460),[(2483,1585),(2462,1585),(2501,1584),(2484,1570),(2482,1601),(2463,1571),(2500,1570),(2460,1607),(2506,1606)]),
 '26c':((1203,540),[(2199,1735),(2187,1737),(2211,1735),(2199,1723),(2196,1753),(2181,1715),(2210,1718),(2180,1755),(2209,1756)]),
 '26d':((1216,540),[(2224,1735),(2211,1735),(2242,1735),(2224,1717),(2225,1753),(2210,1718),(2244,1719),(2209,1756),(2247,1746)]),
 '47a':((315,504),[(900,1705),(884,1702),(922,1706),(900,1681),(899,1725),(883,1681),(923,1682),(882,1726),(923,1727)]),
 '47b':((993,825),[(2165,2334),(2152,2332),(2180,2334),(2168,2316),(2163,2352),(2151,2317),(2187,2311),(2150,2353),(2184,2353)]),
 '47c':((977,825),[(2136,2332),(2124,2332),(2147,2331),(2136,2316),(2134,2348),(2116,2312),(2151,2317),(2113,2346),(2150,2353)])}
# 47c added as other shaft after high magnification.
def write(name,rows):
 with open(name+'.csv','w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
def raw(f,b):
 r=manifest[f,b]; p=ms/('f'+f)/'raw'/r['file']
 assert p.stat().st_size==int(r['bytes'])
 a=np.rot90(np.asarray(Image.open(p)),-1)
 assert a.shape==(8176,6132) and a.dtype==np.uint16
 return a
def shift(a,ref,x,y):
 target=ref[y-75:y+75:2,x-75:x+75:2].flatten()
 def score(i,j):
  t=a[y-75+j:y+75+j:2,x-75+i:x+75+i:2].flatten()
  return np.corrcoef(target,t)[0,1]
 return max((score(i,j),i,j) for i,j in product(range(-6,7),repeat=2))
def gray(a):
 lo,hi=np.percentile(a,[1,99])
 return Image.fromarray(np.uint8(np.clip((a.astype(float)-lo)*240/(hi-lo)+8,0,255)))
def main(extra=False,last=False):
 rows=[]; points=[]; inputs=[]
 atlas=Image.new('RGB',(1490,1730),'white'); d=ImageDraw.Draw(atlas)
 d.text((16,8),'Beinecke MS 408    |    Yale and 2014 raw captures   /   individual contrast stretches for inspection only',fill='black',font_size=21)
 for j,label in enumerate(['Site','Yale','625RD','450RB','365UV','940IR','UVR25','RBB47']):
  d.text((10+185*j,50),label,fill='black',font_size=17)
 for f in ('26r','47r'):
  ref=raw(f,'006'); yale=page(f)
  primary=bands+["002","003","004","005","008","009","010","011"]
  follow=[f'{i:03d}' for i in range(14,31) if i!=18]
  if last:follow=[f"{i:03d}" for i in range(31,39)]
  for col,b in enumerate(follow if extra else primary):
   m=manifest[f,b]; a=raw(f,b) if b!='006' else ref
   inputs.append({k:m[k] for k in ['folio','capture','code','file','bytes','sha256','original']})
   for j,(name,((X,Y),pts)) in enumerate(sites.items()):
    if f[:2]!=name[:2]:continue
    x,y=pts[0]; sy=84+226*j
    if col==0 and not extra:
     d.text((10,sy+48),f'{name}    {f}',fill='black',font_size=18)
     d.text((10,sy+78),f'Yale {X}, {Y}',fill='black',font_size=15)
     d.text((10,sy+102),f'625  {x}, {y}',fill='black',font_size=15)
     atlas.paste(yale.crop((X-24,Y-24,X+24,Y+24)).resize((176,176)),(195,sy))
     for group,(u,v) in zip('X L R U D P1 P2 P3 P4'.split(),pts):
      points.append(dict(site=name,folio=f,yaleX=X,yaleY=Y,part=group,u=u,v=v,rawX=v,rawY=6131-u))
    corr,dx,dy=shift(a,ref,x,y)
    def sample(i,j):
     return np.array([np.median(a[v+j-1:v+j+2,u+i-1:u+i+2]) for u,v in pts])
    s=sample(dx,dy); bg=np.median(s[5:]); contrast=1-s/bg
    def excess(t):return (min(t[1:5])-t[0])/np.median(t[5:])
    trial=np.array([sample(dx+i,dy+j) for i,j in product(range(-2,3),repeat=2)])
    stress=[excess(t) for t in trial]
    independent=(trial[:,1:5].min()-trial[:,0].max())/bg
    rows.append(dict(site=name,code=m['code'],corr=round(corr,3),dx=dx,dy=dy,
        **dict(zip('X L R U D P1 P2 P3 P4'.split(),map(int,s))),
        **dict(zip('cX cL cR cU cD'.split(),np.round(contrast[:5],3))),
        patch_range=round(np.ptp(s[5:])/bg,3),excess=round(excess(s),3),
        stress_lo=round(min(stress),3),stress_hi=round(max(stress),3),independent_min=round(independent,3)))
    if extra:
     rows[-1]["capture"]=b
     continue
    if col>=len(bands):continue
    u=x+dx;v=y+dy
    tile=gray(a[v-44:v+44,u-44:u+44]).resize((176,176)); sx=380+185*col
    atlas.paste(tile,(sx,sy))
    for k,(px,py) in enumerate(pts):
     xx=sx+88+2*(px-x)+1; yy=sy+88+2*(py-y)+1
     d.rectangle((xx-4,yy-4,xx+4,yy+4),outline=['#ff6633','#009bff','#16ab72'][0 if k==0 else 1 if k<5 else 2])
    d.text((sx,sy+179),f'r {corr:.2f}    X {contrast[0]:+.2f}',fill='black',font_size=15)
 if extra:
  prefix='last_' if last else 'further_'
  write(prefix+'crossings',rows);write(prefix+'captures',inputs);return
 d.text((12,1665),'Orange = centre     Blue = four arms     Green = adjacent parchment     r = registration correlation     X = local contrast',fill='black',font_size=18)
 d.text((12,1698),'The Lazarus Project and The Chester F. Carlson Center for Imaging Science at Rochester Institute of Technology   |   Beinecke Rare Book & Manuscript Library MS 408, ff. 26r, 47r',fill='black',font_size=14)
 atlas.save('crossings.png')
 write('sites',points);write('crossings',rows);write('captures',inputs)
if __name__=='__main__':
 import sys
 main('--extra' in sys.argv or '--last' in sys.argv,'--last' in sys.argv)
