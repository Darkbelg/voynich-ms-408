from seams import *
def assemble_gaps():
 groups={}
 for assignment in (S/'work.txt').read_text().splitlines():
  reader,*jobs=assignment.split()
  f=S/'votes'/f'{reader}.txt'
  assert f.with_suffix('.md').is_file(),reader
  items={}
  for line in f.read_text().splitlines():
   if not line.strip():continue
   j,*cs=line.split()
   assert j not in items and list(map(len,cs))==([12]if j=='263'else [14]*5),(reader,j,cs)
   assert set(''.join(cs))<=set('BNYA?'),(reader,line)
   items[j]=''.join(cs)
  assert list(items)==jobs,(reader,list(items))
  for j,cs in items.items():
   assert (reader[0],j)not in groups
   groups[reader[0],j]=(reader,cs)
 raw=table(S/'key.csv')
 old={(r['scan'],r['left'],r['right'])for r in table(D/'outlines/contact/decisions.csv')}
 for i,r in enumerate(raw,1):
  j=r['sheet'];o=int(r['item'])-1
  first,L=groups['a',j];second,R=groups.get(('b',j),('',[]))
  r.update(id=i,reader=first,first=L[o],checker=second,second=R[o]if R else '',prior=int((r['scan'],r['left'],r['right'])in old or r['scan']=='94'))
 write('seams/observations.csv',raw)
 print('survey',Counter(r['first']for r in raw),'checks',Counter((r['first'],r['second'])for r in raw if r['second']))
 return raw
def comparison(raw):
 rates=[];models=[]
 for mode in ('all','new'):
  group=[r for r in raw if mode=='all'or not int(r['prior'])]
  def assess(title,cond):
   freq={}
   for t in '01':
    a=Counter(r['first']for r in group if r['weak']==t and cond(int(r['gap'])))
    if not a:continue
    rates.append(dict(mode=mode,width=title,weak=t,**{v:a[v] for v in 'BYAN?'},total=sum(a.values())))
    if sum(a.values())>a['?']:freq[t]=sum(a.values())-a['?'],a['B']
   return freq
  for x,y in [(0,14),(15,24),(25,39),(40,80)]:assess(f'{x}-{y}',lambda k:x<=k<=y)
  den=0;z=Counter()
  for g in range(81):
   a=assess(g,lambda k:k==g)
   if len(a)==2:
    weight=min(n for n,v in a.values());den+=weight
    for t,(n,v)in a.items():z[t]+=v*weight/n
  print(mode,den,{k:v/den for k,v in z.items()})
  for method,rule in [('path',lambda r:int(r['strength'])>=10),('width',lambda r:int(r['gap'])<=14)]:
   c=Counter()
   for r in group:
    if r['strength']=='':continue
    c['total']+=1
    if r['first']=='?':c['abstain']+=1;continue
    hit=r['first']in 'BY'
    c['tp' if hit and rule(r) else 'fn'if hit else 'fp'if rule(r)else 'tn']+=1
   print(mode,method,c)
   models.append(dict(mode=mode,method=method,**{k:c[k]for k in 'total abstain tp fn fp tn'.split()}))
 write('seams/rates.csv',rates);write('seams/finders.csv',models)
def sample(raw):
 from random import Random
 follow={r['id']:'B'for r in raw if 'B'in (r['first'],r['second'])}
 anchors=[r for r in raw if r['id']in follow]
 for k in 'Y?':
  for r in [r for r in raw if r['id']not in follow and r['first']==k][:12]:
   follow[r['id']]=k
 for a in anchors:
  cand=[r for r in raw if r['scan']==a['scan']and r['first']=='N'and r['second']in ('','N')and r['id']not in follow]
  if cand:
   v=min(cand,key=lambda r:abs(int(r['gap'])-int(a['gap'])))
   follow[v['id']]='N'
   if list(follow.values()).count('N')==12:break
 ids=list(follow);Random(940817).shuffle(ids)
 print(len(ids),Counter(follow.values()))
 write('seams/selection.csv',[dict(panel=j,id=i,reason=follow[i],link=raw[i-1]['link'])for j,i in enumerate(ids,1)])
if __name__=='__main__':
 raw=assemble_gaps()
 comparison(raw)
 sample(raw)
