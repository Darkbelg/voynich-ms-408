from pathlib import Path
import sys
M=Path(__file__).resolve().parent
sys.path.insert(0,str(M.parent/'recuts'))
from panels import *
def selected():
 for r in read(M/'start.csv',','):
  n,k=addr(r)
  if int(r['exposure_warning']) or n in (2,207,208)or any(g<=n<=g+5 for g in (37,83,127,145,178,195)):continue
  yield n,k
def key(v):
 x,y,a,b=boxes[v]['b']
 return (v[0],(y+b)//130,x,y)
def make():
 last=None
 jobs=sorted(selected(),key=key)
 print(len(jobs),len(set(n for n,k in jobs)),flush=True)
 with open(M/'key.csv','w')as f:
  wr=csv.writer(f);wr.writerow('id sheet item scan box width height scale original map'.split())
  for i,(n,k) in enumerate(jobs):
   j=i//24+1;idx=i%24
   if n!=last:
    with Image.open(D/pages[n-1]['file'])as inp:im=np.asarray(inp.convert('RGB'))
    last=n
   if not idx:
    page=Image.new('RGB',(1016,1656),'#f8f6ef');pen=ImageDraw.Draw(page)
   b=boxes[n,k];w,h=size(b);s=min(1.,406/w,98/h)
   l,t=idx//12*508+28,idx%12*138+2
   ink=tile(im,b,w,h,s).crop((62,27,538,161))
   page.paste(ink,(l,t));pen.text((l-24,t+60),str(idx+1),fill='#171a15')
   for p in (1,-1):
    for q in (1,-1):
     x=l+238+p*(round(w*s/2)+2);y=t+67+q*(round(h*s/2)+2)
     pen.line([(x-7*p,y),(x,y),(x,y-7*q)],fill='#ce1111',width=2)
   wr.writerow([i+1,j,idx+1,n,k,w,h,round(s,6),','.join(map(str,b['b'])),f'../index.html#map/{n}/{k}'])
   if idx==23 or i+1==len(jobs):
    page.save(M/f'sheets/{j}.jpg',quality=96,subsampling=0)
    if j%100==0:print(j,flush=True)
if __name__=='__main__':make()
