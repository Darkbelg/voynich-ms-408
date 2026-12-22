from score import *
from retrieval.build import describe
M=T/'match'
def extract():
 status={addr(r):int(r['exposure_warning'])for r in read(T/'start.csv',',')}
 jobs=defaultdict(list)
 Q={};P={}
 for r in read(T/'observations.csv',','):
  n,k=addr(r);b=boxes[n,k];z=b.get('zone')
  if not z or zones[z]['kind']!='box' or zones[z]['state']!='inspected' or not r['vote'][-1].isdigit():continue
  w,h=size(b);d=int(r['vote'][-1])
  if w>=180 and w*min(d,10-d)>=600:
   l,t,a,y=b['uv'];x=l+json.loads(r['proposal'])['cut']
   jobs[z].append((Q,(int(r['id']),n,k),[b['uv'],(l,t,x,y),(x,t,a,y)]))
 for r in read(D/'outlines/crossings.csv',','):
  n=int(r['scan']);a,c=r['left'],r['right'];z=r['zone']
  b,e=boxes[n,a],boxes[n,c]
  if status[n,a]or status[n,c] or min(size(b)[0],size(e)[0])<60:continue
  assert n not in (2,207,208) and not any(g<=n<=g+5 for g in (37,83,127,145,178,195))
  assert b['zone']==e['zone']==z and zones[z]['kind']=='box'
  l,t,u,v=b['uv'];x,y,h,d=e['uv']
  jobs[z].append((P,(n,a,c),[(l,min(t,y),h,max(v,d)),b['uv'],e['uv']]))
 for z,group in jobs.items():
  with Image.open(O/zones[z]['view'])as orig:
   img=orig.convert('L')
   for out,key,rects in group:
    features=[describe(img.crop(r))for r in rects]
    if all(v is not None for v in features):out[key]=features
 print(len(Q),len(P),flush=True)
 return Q,P
def rank():
 Q,P=extract()
 qs=sorted(Q);ps=sorted(P)
 a=np.array([Q[k]for k in qs]);b=np.array([P[k]for k in ps])
 scans=np.array([k[0]for k in ps])
 results=[]
 for j in range(0,len(qs),128):
  with np.errstate(all='ignore'):
   w,l,r=[a[j:j+128,i]@b[:,i].T for i in range(3)]
  for (num,n,k),u,v in zip(qs[j:j+128],w,(l+r)/2):
   def top(s):
    assert np.isfinite(s).all()
    scores=np.rint(s*100000).astype(int)
    scores[abs(scans-n)<5]=-1
    best=scores.argmax()
    return (*ps[best],int(scores[best]))
   results.append((num,n,k,*top(u),*top(v)))
 with open(M/'ranking.csv','w')as f:
  wr=csv.writer(f);wr.writerow('id scan box whole left right joint_score parts first last parts_score'.split());wr.writerows(results)
 rng=random.Random(408903)
 pool=[r for r in results if r[3:6]!=r[7:10]]
 print(len(pool),'different')
 rng.shuffle(pool);chosen=[];used=set();rows=set()
 for scenario,limit,items in [('sample',80,pool),('lead',96,sorted(pool,key=lambda r:-r[-1]))]:
  for r in items:
   if len(chosen)>=limit:break
   num,n,k,s,a,c,u,m,x,y,v=r
   row=n,boxes[n,k]['zone'],boxes[n,k]['guide']
   keys={(s,a),(s,c),(m,x),(m,y)}
   if row in rows or keys&used:continue
   used.update(keys);rows.add(row)
   chosen.append((len(chosen)+1,scenario,num,n,k,*((s,a,c,m,x,y,'A')if rng.randrange(2)else (m,x,y,s,a,c,'B'))))
 with open(M/'key.csv','w')as f:
  wr=csv.writer(f);wr.writerow('trial set id scan box a al ar b bl br whole'.split());wr.writerows(chosen)
 return chosen
def sheets(chosen):
 jobs=defaultdict(list)
 for i,_,num,n,k,s,a,c,m,x,y,_ in chosen:
  jobs[n].append((i,0,boxes[n,k]))
  for col,scan,left,right in [(1,s,a,c),(2,m,x,y)]:
   b=boxes[scan,left];l,t,u,v=b['uv'];xx,yy,rr,dd=boxes[scan,right]['uv']
   jobs[scan].append((i,col,dict(b,uv=[l,min(t,yy),rr,max(v,dd)])))
 sheets={}
 for n,items in jobs.items():
  with Image.open(D/pages[n-1]['file'])as inp:im=np.asarray(inp.convert('RGB'))
  for i,col,b in items:
   j=(i-1)//8+1
   if j not in sheets:sheets[j]=Image.new('RGB',(1840,1580),'#faf7f0')
   pic=sheets[j];draw=ImageDraw.Draw(pic)
   w,h=size(b);s=min(1.,485/w,125/h)
   l,t=30+col*603,24+((i-1)%8)*194
   pic.paste(tile(im,b,w,h,s),(l,t))
   draw.text((l+290,5),('Base','A','B')[col],fill='black')
   if not col:draw.text((3,t+85),str(i),fill='black')
   for p in (1,-1):
    for q in (1,-1):
     xx=l+300+p*(round(w*s/2)+2);yy=t+94+q*(round(h*s/2)+2)
     draw.line([(xx-8*p,yy),(xx,yy),(xx,yy-8*q)],fill='#ce1111',width=2)
 for j,img in sheets.items():img.save(M/f'sheets/{j}.jpg',quality=96,subsampling=0)
if __name__=='__main__':sheets(rank())
