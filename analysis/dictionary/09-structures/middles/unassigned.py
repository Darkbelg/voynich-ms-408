from choose import *
N=M/'unassigned'
def choose():
 _,targets,features,_=eligible()
 groups=defaultdict(list)
 for rows in targets.values():
  for k,code in rows:
   if code[2]=='D'and code[4]=='Y'and code[5].isdigit():task='bends'
   elif code[2]=='U'and code[6].isdigit():task='slants'
   else:continue
   groups[task].append((k,code))
 prior={(int(r[s+'scan']),r[s+'box'])for r in table(M/'named/key.csv')for s in ('','A','B')}
 rng=random.Random(408990)
 for name in sorted(groups):rng.shuffle(groups[name])
 used=set(prior);items=[];jobs=defaultdict(list)
 while len(items)<160:
  j=len(items)
  for entry in sorted(groups):
   while groups[entry]:
    k,code=groups[entry].pop();n,box=k
    if k in used or features[k]is None:continue
    def best(same,avoid):
     scores=[(round(float(features[k]@features[pos]),6),pos,c) for pos,c in targets[code[:3]] if pos not in used and abs(pos[0]-n)>=5 and pos[0]!=avoid and (code==c)==same and features[pos]is not None]
     if scores:return max(scores)
    first=best(True,None)
    if not first:continue
    second=best(False,first[1][0])
    if not second:continue
    used.update([k,first[1],second[1]])

    i=len(items)+1
    row=dict(trial=i,task=entry,scan=n,box=box,features=code,reference=' '.join(map(str,boxes[k]['b'])),same=rng.choice('AB'),guide=f'../../index.html#map/{n}/{box}')
    jobs[n].append((i,0,boxes[k]))
    for col,opt in enumerate('AB',1):
     sim,pos,c=first if row['same']==opt else second
     row[opt+'scan'],row[opt+'box']=pos
     row[opt+'features']=c;row[opt+'similarity']=sim
     row[opt+'map']=f'../../index.html#map/{pos[0]}/{pos[1]}'
     jobs[pos[0]].append((i,col,boxes[pos]))
    items.append(row);break
   if len(items)>=160:break
  if len(items)==j:break
 print(len(items),len(set(r['task']for r in items)),len(used),flush=True)
 dump('unassigned/key.csv',items)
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

