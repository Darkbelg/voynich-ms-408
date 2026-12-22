"""Sample references and both candidate types before the full-context readings."""
from assemble import *
from retrieval.build import describe
N=M/'named'
def eligible():
 old={addr(r):r for r in table(M/'start.csv')}
 prior={addr(r):r for r in table(D/'outlines/observations.csv')}
 references={r['link'].split('#entry/')[1]:r for r in table(M/'before.csv')}
 references={s:r for s,r in references.items()if r['role']in ('example','variant') and not r['source'].startswith('inspection/')and not re.search('partial|unresolved',r['visible'],re.I)}
 def fit(b,site):
  l,t,r,d=b['b'];x,y,a,v=rect(site)
  return max(0,min(r,a)-max(l,x))*max(0,min(d,v)-max(t,y))>=.8*max((r-l)*(d-t),(a-x)*(v-y))
 jobs=defaultdict(list)
 sources=defaultdict(list)
 targets=defaultdict(list)
 for r in table(M/'observations.csv'):
  k=addr(r);n,box=k;b=boxes[k]
  p=r['profile'];v=r['inside'];prev=prior.get(k,{})
  if not p or '?'in p+v or not p.endswith('K')or r['why']=='excluded':continue
  if (p[1]=='N')!=(v[0]=='N')or not any(c.isdigit()for c in v[2:]):continue
  if any(r[s]not in ('','K')for s in ('recut','review')):continue
  if prev['second']not in ('',p)or r['again']not in ('',v):continue
  z=zones.get(b.get('zone'),{})
  if z.get('kind')!='box'or z.get('state')!='inspected'or abs((float(z['ccw']or 180)+180)%360-180)>12:continue
  code=p[:3]+v
  for s in old[k]['close'].split():
   if s in references and fit(b,references[s])and int(references[s]['clockwise'])%360==0:
    sources[s.rsplit('/',1)[0]].append((k,code,s))
  if old[k]['coverage']=='open':targets[p[:3]].append((k,code))
  jobs[b['zone']].append(k)
 features={}
 for zone,ks in jobs.items():
  with Image.open(O/zones[zone]['view'])as im:
   gray=im.convert('L')
   for k in ks:features[k]=describe(gray.crop(boxes[k]['uv']))
 return sources,targets,features,references
def choose():
 groups,targets,features,sites=eligible()
 rng=random.Random(408988)
 for name in sorted(groups):rng.shuffle(groups[name])
 used=set();items=[];jobs=defaultdict(list)
 while len(items)<160:
  j=len(items)
  for entry in sorted(groups):
   while groups[entry]:
    k,code,s=groups[entry].pop();n,box=k
    if k in used or features[k]is None:continue
    def best(same,avoid):
     scores=[(round(float(features[k]@features[pos]),6),pos,c) for pos,c in targets[code[:3]] if pos not in used and abs(pos[0]-n)>=5 and pos[0]!=avoid and (code==c)==same and features[pos]is not None]
     if scores:return max(scores)
    first=best(True,None)
    if not first:continue
    second=best(False,first[1][0])
    if not second:continue
    used.update([k,first[1],second[1]])
    z=int(s.rsplit('/',1)[1])
    i=len(items)+1
    row=dict(trial=i,entry=entry,site=z,scan=n,box=box,features=code,reference=' '.join(map(str,rect(sites[s]))),same=rng.choice('AB'),guide=f'../../index.html#entry/{entry}/{z}')
    jobs[n].append((i,0,dict(b=rect(sites[s]))))
    for col,opt in enumerate('AB',1):
     sim,pos,c=first if row['same']==opt else second
     row[opt+'scan'],row[opt+'box']=pos
     row[opt+'features']=c;row[opt+'similarity']=sim
     row[opt+'map']=f'../../index.html#map/{pos[0]}/{pos[1]}'
     jobs[pos[0]].append((i,col,boxes[pos]))
    items.append(row);break
   if len(items)>=160:break
  if len(items)==j:break
 print(len(items),len(set(r['entry']for r in items)),len(used),flush=True)
 dump('named/key.csv',items)
 return jobs
def sheets(jobs):
 sheets={}
 for n,rows in sorted(jobs.items()):
  with Image.open(D/pages[n-1]['file'])as inp:im=np.asarray(inp.convert('RGB'))
  for i,col,b in rows:
   j=(i-1)//8+1
   if j not in sheets:sheets[j]=Image.new('RGB',(1840,1580),'#faf7f0')
   pic=sheets[j];draw=ImageDraw.Draw(pic)
   w,h=size(b);s=min(1.,400/w,114/h)
   l,t=30+col*603,24+((i-1)%8)*194
   pic.paste(tile(im,b,w,h,s),(l,t))
   draw.text((l+290,5),('Base','A','B')[col],fill='black')
   if not col:draw.text((3,t+85),str(i),fill='black')
   for p in (1,-1):
    for q in (1,-1):
     xx=l+300+p*(round(w*s/2)+2);yy=t+94+q*(round(h*s/2)+2)
     draw.line([(xx-8*p,yy),(xx,yy),(xx,yy-8*q)],fill='#ce1111',width=2)
 for j,img in sheets.items():img.save(N/f'sheets/{j}.jpg',quality=96,subsampling=0)
if __name__=='__main__':sheets(choose())

