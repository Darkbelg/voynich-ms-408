"""Show the original and a neighbourhood in local orientation without resampling the original frame."""
from seams import *
def views():
 if 'seams'in sys.argv:
  rows=table(S/'key.csv')
  for s in table(S/'selection.csv'):
   r=rows[int(s['id'])-1];n=int(r['scan'])
   b=boxes[n,r['left']]
   x=(int(r['x'])+int(r['u']))//2-b['uv'][0];y=int(r['y'])-b['uv'][1]
   a=x-int(r['gap'])//2
   yield S,int(s['panel']),n,b,x,y,(a,y-44,a+int(r['gap']),y+44),r['right']
 else:
  rows=table(C/'observations.csv')
  for j,s in enumerate(table(C/'examples.csv'),1):
   r=rows[int(s['id'])-1];n=int(r['scan'])
   b=boxes[n,r['box']];w,h=size(b);end=''
   if s['reason']in ('change','both marked'):
    end=rows[int(r['right'])-1]['box']
    w=boxes[n,end]['uv'][2]-b['uv'][0]
   yield C,j,n,b,w//2,h//2,(0,0,w,h),end
def stamp(im,rect,penwidth=2):
 l,t,r,d=rect
 pen=ImageDraw.Draw(im)
 for a,dx in ((l,8),(r,-8)):
  for b,dy in ((t,8),(d,-8)):
   pen.line([(a+dx,b),(a,b),(a,b+dy)],fill='#ce1111',width=penwidth)
def render_long(im,b,x,y):
 canvas=Image.new('RGB',(1190,330))
 for i in range(-2,3):
  for j in range(-1,2):
   canvas.paste(render(im,b,x+238*i,y+110*j),((i+2)*238,(j+1)*110))
 return canvas
def build(tasks,filename='positions.csv'):
 rows=[];last=None
 for folder,j,n,b,x,y,rect,end in sorted(tasks,key=lambda q:q[2]):
  p=pages[n-1]
  path=folder/'passages';path.mkdir(exist_ok=True)
  if n!=last:
   with Image.open(D/p['file'])as inp:im=inp.convert('RGB')
   last=n;w,h=im.size;arr=np.asarray(im)
  points=footprint(b,rect);xx,yy=zip(*points)
  l,t,r,d=map(round,[min(xx),min(yy),max(xx),max(yy)])
  a=max(0,min(w-1660,(l+r)//2-830));c=max(0,min(h-560,(t+d)//2-280))
  crop=im.crop((a,c,min(w,a+1660),min(h,c+560)))
  stamp(crop,(l-a-3,t-c-3,r-a+3,d-c+3))
  crop.save(path/f'{j}.png')
  page=im.copy()
  ImageDraw.Draw(page).rectangle((l-6,t-6,r+6,d+6),outline='#d10022',width=7)
  page.thumbnail((1300,1180))
  page.save(path/f'{j}-page.jpg',quality=94)
  local=render_long(arr,b,x,y)
  u,v,e,f=rect
  stamp(local,(595+u-x,165+v-y,595+e-x,165+f-y))
  local.save(path/f'{j}-local.png')
  rows.append(dict(panel=j,scan=n,folio=p['label'],box=b['id'],end=end,x0=l,y0=t,x1=r,y1=d,offset_x=a,offset_y=c,outline=save(points),zone=b.get('zone',''),turn=b.get('turn','')))
 if rows:write(folder.relative_to(C)/'passages'/filename,sorted(rows,key=lambda r:r['panel']))
if __name__=='__main__':build(list(views()))
