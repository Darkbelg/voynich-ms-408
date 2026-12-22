from assembly import *
from PIL import ImageDraw,ImageFilter
from collections import defaultdict
Path('checks').mkdir(exist_ok=True)
def build(n,rr,rows):
 f=by_scan[n];im=Image.open(f['local']);W,H=im.size
 a,b=[mask([d for d in rows if d['reader']==r],(H,W)) for r in rr]
 data=[]
 for tag in ['top','upper','lower','band','edge']:
  t=next((z for z in regions if z['scan']==n and z['region']==tag),None)
  if not t:continue
  x,y,X,Y=bounds(t)
  view=im.crop((x,y,X,Y));arr=np.array(view)
  l=np.asarray(view.convert('L'),dtype='int16')
  mean=np.asarray(view.convert('L').filter(ImageFilter.BoxBlur(7)),dtype='int16')
  outside=~(a|b)[y:Y,x:X]
  eligible=(l<145)&(mean-l>33)&outside
  h,w=min(36,Y-y),min(52,X-x)
  ss=np.pad(eligible,((1,0),(1,0))).cumsum(0,dtype='int32').cumsum(1,dtype='int32')
  scores=ss[h:,w:]-ss[h:,:-w]-ss[:-h,w:]+ss[:-h,:-w]
  for i in range(9 if tag!='edge' else 3):
   v,u=map(int,np.unravel_index(scores.argmax(),scores.shape));peak=int(scores[v,u])
   if peak<7:break
   data.append(dict(scan=n,region=tag,rank=i+1,x0=x+u,y0=y+v,x1=x+u+w,y1=y+v+h,pixels=peak))
   scores[max(0,v-50):v+51,max(0,u-85):u+86]=0
 if not data:return []
 board=Image.new('RGB',(5*264,170*((len(data)+4)//5)),'white');pen=ImageDraw.Draw(board)
 for j,d in enumerate(data):
  x,y,X,Y=bounds(d);u=j%5*264;v=j//5*170
  board.paste(im.crop((x-104,y-55,x+156,y+91)),(u,v+20))
  pen.text((u,v),f"{d['region']} {d['rank']}  {x},{y}",fill='black',font_size=14)
  for xx in [u+103,u+156]:
   for yy in [v+74,v+111]:pen.rectangle((xx-1,yy-1,xx+1,yy+1),fill='#ed006b')
 board.save('checks/'+n+'.png')
 return data
if __name__=='__main__':
 import sys
 for n in sys.argv[1:]:
  rr=[t['reader'] for t in pairs if n in [t['first'],t['second']]]
  data=build(n,rr,[d for r in rr for d,t in records(r) if d['scan']==n and not t['held']])
  if data:write('checks/'+n+'.csv',data)
