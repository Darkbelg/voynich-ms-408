from assemble import *
C=M/'passages'
C.mkdir(exist_ok=True)
keys={addr(r):r['id'] for r in table(M/'key.csv')}
def targets():
 model={(r['id'],r['model']):r for r in table(M/'predictions.csv')}
 for kind in ('bends','slants'):
  for win in ('width','combined'):
   for k,i in keys.items():
    if (i,win)not in model:continue
    a,b=[model[i,m]for m in ('width','combined')]
    if a['task']==kind and a['correct']!=b['correct']and model[i,win]['correct']=='1':
     yield kind+'-'+win,k,None,''
     break
def choices():
 trials=table(M/'named/key.csv')
 scores={(r['trial'],r['profile']):r for r in table(M/'named/scores.csv')}
 def take(choice):
  for mode in ('weaker','any','NN','PP'):
   for t in trials:
    i=t['trial'];u,v=[scores[i,p]for p in (choice,'three'if choice=='seven'else 'seven')]
    if mode in ('NN','PP'):
     if choice=='three'and v['score']==mode:return t,mode
    elif u['score']=='FF'and v['score']!='FF'and(mode=='any'or float(u['similarity'])<float(v['similarity'])):return t,mode
  return None,'none'
 for choice in ('seven','three'):
  t,mode=take(choice)
  if t is None and len(trials)==1 and choice=='seven':t,mode=trials[0],'single'
  if t is None:continue
  for s in ('','A','B'):
   k=int(t[s+'scan']),t[s+'box']
   yield choice+'-'+mode,k,None if s else list(map(int,t['reference'].split())),t['trial']+(s or 'ref')
def build(jobs,start,path):
 rows=[]
 for j,(reason,k,ref,test)in enumerate(jobs,start):
  n,name=k;p=pages[n-1];i=keys[k]
  l,t,r,d=ref or boxes[k]['b']
  with Image.open(D/p['file'])as inp:im=inp.convert('RGB')
  w,h=im.size
  x=max(0,min(w-1660,(l+r)//2-830));y=max(0,min(h-560,(t+d)//2-280))
  crop=im.crop((x,y,min(w,x+1660),min(h,y+560)))
  draw=ImageDraw.Draw(crop)
  for a,dx in ((l-x-4,9),(r-x+4,-9)):
   for b,dy in ((t-y-4,9),(d-y+4,-9)):
    draw.line([(a+dx,b),(a,b),(a,b+dy)],fill='#d10022',width=2)
  crop.save(C/f'{j}.png')
  draw=ImageDraw.Draw(im);draw.rectangle((l-6,t-6,r+6,d+6),outline='#d10022',width=6)
  im.thumbnail((1300,1180))
  im.save(C/f'{j}-page.jpg',quality=94)
  rows.append(dict(panel=j,reason=reason,trial=test,scan=n,folio=p['label'],box=name,x0=l,y0=t,x1=r,y1=d,offset_x=x,offset_y=y,id=i,link=f'../../index.html#middle/{i}'))
 dump('passages/'+path,rows)
if __name__=='__main__':
 if 'named'in sys.argv:build(choices(),5,'comparisons.csv')
 else:build(targets(),1,'forecasts.csv')
