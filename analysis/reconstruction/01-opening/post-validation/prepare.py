from inputs import *
assert len(nav)==len(S)==len(pairs)==8
assert {r['reader']:(int(r['first']),int(r['second'])) for r in pairs if r['team']=='01'}=={'01':(7,8),'02':(8,7),'03':(21,22),'04':(22,21),'05':(33,34),'06':(34,33),'09':(59,60),'10':(60,59)}
for fn,data in [('pairs',pairs),('navigation',nav)]:
 write(fn+'.csv',' '.join(data[0]),[r.values() for r in data])
for r in pairs:Path('r'+r['reader']).mkdir(exist_ok=True)
Path('views').mkdir(exist_ok=True)
sources=[];views=[]
for n in nav:
 s=int(n['scan']);i=idx[s];p=root/i['file'];w,h=int(i['width']),int(i['height'])
 assert [int(n[k]) for k in ('left','top','right','bottom')]==[0,0,w,h]
 assert p.stat().st_size==int(i['bytes']) and hashlib.sha256(p.read_bytes()).hexdigest()==i['sha256']
 sources.append([s,n['panel'],'Yale University Library',i['image_id'],p,i['yale_original_url'],'unknown','unknown','2026-12-17',w,h,i['bytes'],i['sha256']])
 im=Image.open(p);assert im.size==(w,h)
 im.resize((w//4,h//4),Image.Resampling.LANCZOS).save(f'views/{s:03}.jpg',quality=93)
 for j,y in enumerate(range(0,h,400),1):
  a=max(0,y-105);b=min(h,y+505);v=min(y+400,h);name=f'{s:03}{chr(64+j)}'
  o=Image.new('RGB',(w+90,b-a+48),'white');o.paste(im.crop((0,a,w,b)),(44,24));q=ImageDraw.Draw(o)
  for X in range(0,w,50):
   for Y in [4,b-a+29]:q.text((X+31,Y),str(X),fill='black')
   for Y in [19,b-a+24]:q.line((X+44,Y,X+44,Y+4),fill='black')
  for Y in range((a+24)//25*25,b,25):
   for X in [3,w+50]:q.text((X,Y-a+17),str(Y),fill='black')
  for Y in [y,v]:
   for X in [0,w+44]:q.line((X,Y-a+24,X+43,Y-a+24),fill='red',width=2)
  f=f'views/{name}.png';o.save(f)
  views.append([s,n['panel'],name,0,y,w,v,a,b,f])
write('sources.csv','scan panel institution image_id local yale retrieval_date revision verified width height bytes sha256',sources)
write('views.csv','scan panel id x0 y0 x1 y1 crop_top crop_bottom view',views)
for r in pairs:
 for j,k in enumerate(['first','second'],1):
  write('r'+r['reader']+'/'+str(j)+'.csv','scan panel id x0 y0 x1 y1 crop_top crop_bottom view',[v for v in views if v[0]==int(r[k])])
