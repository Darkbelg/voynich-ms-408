"""Join the original visual judgments. Keep every abstention and second reading."""
from pathlib import Path
import sys
C=Path(__file__).resolve().parent
sys.path.insert(0,str(C.parent/'middles'))
from assemble import *
def write(file,data):
 with open(C/file,'w',newline='')as f:
  w=csv.DictWriter(f,list(data[0]));w.writeheader();w.writerows(data)
def votes():
 groups={}
 for assignment in (C/'work.txt').read_text().splitlines():
  reader,*jobs=assignment.split()
  f=C/'votes'/f'{reader}.txt'
  assert f.with_suffix('.md').is_file(),reader
  items={}
  for line in f.read_text().splitlines():
   if not line.strip():continue
   j,*cs=line.split()
   assert j not in items and len(cs)==(14 if j=='1148'else 24),(reader,j,len(cs))
   assert all(re.fullmatch('[-?]|[LRIS?][NTP?](?:[HOF][JG?]|[BX?]-)',c)for c in cs),(reader,line)
   items[j]=cs
  assert list(items)==jobs,(reader,list(items))
  for j,cs in items.items():
   assert (reader[0],j)not in groups
   groups[reader[0],j]=(reader,cs)
 return groups
def mark(v):
 if len(v)!=4:return ''
 if v[2]=='B':return '0'
 if v[2]in 'HOF':return '1'
 return ''
def combine():
 raw=json.loads((M/'data.js').read_text().split('=',1)[1].split(';')[0])
 sources={addr(r):r for r in table(M/'key.csv')}
 test=set(sorted({r[1]for r in raw})[2::3])
 omit={119,138,156,189,204}
 reviewed={int(r['id']) for r in read(M/'corrections.tsv')}
 sides=defaultdict(dict)
 for link in table(D/'outlines/crossings.csv'):
  n=int(link['scan'])
  for x,y in [('left','right'),('right','left')]:
   sides[n,link[x]][y]=link[y]
 groups=votes();rows={}
 for i,n,k,_,v,_,u,p,q,flag,state,kind,turn,code,lead in raw:
  r=sources[n,k];b=boxes[n,k]
  assert int(r['id'])==i
  j=r['sheet'];o=int(r['item'])-1
  first,L=groups['c',j];second,R=groups.get(('v',j),('',[]))
  c=L[o];d=R[o]if R else ''
  z=zones.get(b.get('zone'),{})
  if n in omit:why='discovery'
  elif not z or z['state']!='inspected' or b.get('weak'):why='guide'
  elif i in reviewed:why='review'
  elif not p.startswith('B'):why='other edge'
  elif not code:why='no repeated set'
  elif q not in ('',p)or u not in ('',v):why='prior disagreement'
  elif not c.startswith('LN'):why='new bar condition'
  elif not mark(c):why='unresolved mark'
  else:why=''
  rows[n,k]=dict(id=i,scan=n,box=k,section=layout(n),kind=kind,turn=turn,original=r['original'],width=r['width'],sheet=j,item=o+1,reader=first,first=c,checker=second,second=d,profile=p,oldcheck=q,inside=v,oldinside=u,features=code,stage='omit'if n in omit else 'test'if n in test else 'fit',why=why,marked=mark(c),link=f'../index.html#bar/{i}')
 for (n,k),r in rows.items():
  for side,j in (('left',2),('right',0)):
   other=rows.get((n,sides[n,k].get(side)))
   r[side]=other['id']if other else ''
   p=other['profile'] if other else ''
   r[side+'_edge']=p[j]if p and p[3]=='K'and p[j]!='?'and other['oldcheck']in ('',p)and other['id']not in reviewed else ''
 write('observations.csv',list(rows.values()))
 print('exclusions',Counter(r['why']for r in rows.values()))
 return list(rows.values())
def agreement(rows):
 fields=dict(link=lambda v:'?'if v=='?'else 'N'if v=='-'else 'Y',location=lambda v:v[0],crossing=lambda v:v[1],raised=lambda v:v[2],present=mark,contact=lambda v:v[3])
 details=[];results=[]
 for f,call in fields.items():
  conf=Counter()
  for r in rows:
   a,b=r['first'],r['second']
   if not b:continue
   if f!='link' and min(len(a),len(b))<4:continue
   if f=='contact'and not mark(a)==mark(b)=='1':continue
   conf[call(a)or '?',call(b)or '?']+=1
  details.extend(dict(field=f,first=a,second=b,n=v)for (a,b),v in sorted(conf.items()))
  scored=sum(v for (a,b),v in conf.items()if '?'not in(a,b))
  hits=sum(v for (a,b),v in conf.items()if a==b!='?')
  results.append(dict(field=f,total=sum(conf.values()),clear=scored,agree=hits,disagree=scored-hits,abstain=sum(conf.values())-scored))
  print(results[-1])
 write('confusion.csv',details);write('agreement.csv',results)
if __name__=='__main__':agreement(combine())

