"""Existing Omniglot evaluation trajectories. Pass archive path as argument."""
from collections import defaultdict, Counter
from zipfile import ZipFile
from pathlib import Path
import sys,hashlib
from crossings import Image,ImageDraw,np,write
def read(z,n):
 lines=z.read(n).decode().splitlines(); paths=[];p=[]
 assert lines[0]=='START'
 for t in lines[1:]:
  if t=='BREAK':
   assert p; paths.append(p);p=[]
  elif t.strip():
   x,y,t=t.split(',');p.append((float(x),-float(y)))
 if p: paths.append(p)
 xy=np.array([q for p in paths for q in p])
 lo=xy.min(0);hi=xy.max(0);c=(hi+lo)/2;scale=54/max(1e-8,max(hi-lo))
 return [[tuple(map(round,(np.array(pt)-c)*scale+31.5)) for pt in path] for path in paths]
def render(paths,width=5,colour=False):
 im=Image.new('RGB' if colour else 'L',(64,64),'white' if colour else 0)
 d=ImageDraw.Draw(im);w=width//2
 for j,ps in enumerate(paths):
  ink=['#164e6c','#b33224','#219265','#8152ad','#a36b11'][j%5] if colour else 1
  d.line(ps,ink,width=width)
  for x,y in ps:d.ellipse((x-w,y-w,x+w,y+w),ink)
  if colour:
   x,y=ps[0];d.ellipse((x-2,y-2,x+2,y+2),'black')
 return im
def main(archive):
 assert hashlib.sha256(Path(archive).read_bytes()).hexdigest()=='17185a39049e62d6e6a26070fa5c58e5ce7dbaff826a9f78595bdd7881d2070b'
 z=ZipFile(archive);grp=defaultdict(list)
 for n in sorted(z.namelist()):
  if n.startswith('strokes_evaluation/') and n.endswith('.txt'):grp[n.rsplit('/',1)[0]].append(n)
 assert len(grp)==659 and {len(v) for v in grp.values()}=={20}
 rows=[];best=[]
 for key,names in grp.items():
  pp=[read(z,n) for n in names]
  ns=[len(p) for p in pp]
  for width in [3,5,7]:
   tiles=[np.asarray(render(p,width),bool) for p in pp]
   scores=[(tiles[0]&t).sum()/(tiles[0]|t).sum() for t in tiles[1:]]
   k=int(np.argmax(scores))+1
   for i,sc in enumerate(scores,1):
    r=dict(alphabet=key.split('/')[1],target=key.split('/')[2],width=width,
     first=Path(names[0]).stem,other=Path(names[i]).stem,pen_down_1=ns[0],pen_down_2=ns[i],
     iou=round(sc,6),closest=int(i==k),different=int(ns[0]!=ns[i]),distinct_counts=len(set(ns)))
    rows.append(r)
    if i==k:best.append(r)
 print('counts vary',sum(r['width']==5 and r['distinct_counts']>1 for r in best))
 for w in [3,5,7]:
  for choice in ['closest','second']:
   sel=[r for r in rows if r['width']==w and (r['closest'] if choice=='closest' else r['other'].endswith('_02'))]
   print(w,choice,len(sel),sum(r['different'] for r in sel),np.median([r['iou'] for r in sel]))
 write('copy_pairs',rows)
 # Show three most similar with nonmatching counts and first agreeing case by score.
 rank=sorted((r for r in best if r['width']==5),key=lambda r:-r['iou'])
 shown=[r for r in rank if r['different']][:3]+[next(r for r in rank if not r['different'])]
 out=Image.new('RGB',(1080,945),'white');d=ImageDraw.Draw(out)
 d.text((15,12),'Same target, different pen contacts',fill='black',font_size=28)
 d.text((15,56),'Selected pairs from recorded drawings. Left in black, right separated by recorded breaks. Dots mark starts.',fill='black',font_size=18)
 for j,r in enumerate(shown):
  y=98+196*j
  d.text((15,y+20),r['alphabet']+' '+r['target'],fill='black',font_size=18)
  d.text((15,y+56),r['first']+' and '+r['other'],fill='black',font_size=17)
  d.text((15,y+91),f"Overlap {r['iou']:.2f}",fill='black',font_size=17)
  d.text((15,y+124),f"{r['pen_down_1']} and {r['pen_down_2']} recorded paths",fill='black',font_size=17)
  for i,t in enumerate(('first','other')):
   paths=read(z,'strokes_evaluation/'+r['alphabet']+'/'+r['target']+'/'+r[t]+'.txt')
   for k in range(2):
    a=render(paths,5,k==1)
    if k==0:a=a.point(lambda s:255*(1-s) if s<=1 else 0)
    out.paste(a.resize((182,182)),(295+188*i+392*k,y))
 d.text((15,901),'Omniglot, Lake, Salakhutdinov & Tenenbaum (2015). Uniform rendering of digital trajectories. No manuscript data.',fill='black',font_size=17)
 out.save('copy.png')
if __name__=='__main__':main(sys.argv[1])
