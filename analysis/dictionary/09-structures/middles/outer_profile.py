"""Join the late edge readings separately. Never feed them back to the original trials."""
from outer_sheets import *
def read_votes(pattern,expected):
 d={}
 for f in (U/'votes').glob(pattern+'*.txt'):
  for line in f.read_text().splitlines():
   if not line.strip():continue
   j,*cs=line.split();j=int(j)
   assert j not in d and len(cs)==(22 if j==269 else 24),(f,j,len(cs))
   assert all(re.fullmatch('[AODUXSBCTZ?][NRLPHT?][AODUXSBCTZ?][KFJI?]',v)for v in cs),(f,j,line)
   d[j]=(f.stem,cs)
 assert set(d)==set(expected),(set(expected)-d.keys(),d.keys()-set(expected))
 return d
def supplement(rows,earlier):
 a=read_votes('o',range(1,270));b=read_votes('v',range(5,270,10))
 results=[];info={}
 for pos in table(U/'key.csv'):
  j=int(pos['sheet']);i=int(pos['item'])-1
  first,L=a[j];second,R=b.get(j,('',[]))
  r=rows[int(pos['id'])-1]
  assert not r['profile']and addr(r)==addr(pos)
  p=L[i];q=R[i]if R else ''
  r['profile']=p
  earlier[addr(r)]=dict(second=q)
  results.append(dict(**pos,profile=p,second=q,reader=first,checker=second))
  info[r['id']]=[j,i+1,first,second]
 dump('outer/observations.csv',results)
 (U/'index.js').write_text('const lateEdges='+save(info)+';\n')
 print('outer',len(results),Counter(o['profile'][3]for o in results))
 checks=[r for r in results if r['second']]
 print('double',len(checks),sum(r['profile']==r['second']for r in checks))
 agrees=[]
 for j in range(4):
  complete=[r for r in checks if '?'not in (r['profile'][j],r['second'][j])]
  agrees.append(dict(field=j+1,readable=len(complete),agree=sum(r['profile'][j]==r['second'][j]for r in complete),unclear=len(checks)-len(complete)))
 dump('outer/agreement.csv',agrees)
def search(rows,records):
 hits=[]
 for r in rows:
  p=r['profile']
  if not re.fullmatch('O[RLPHT]D.',p)or r['inside']not in ('PY1-','PY0-'):continue
  o=records[addr(r)]
  hits.append(dict(scan=r['scan'],id=r['id'],box=r['box'],profile=p,check=o['earlier'],first=r['inside'],second=r['again'],flag=o['flag'],kind=o['kind'],original=r['original'],link='../'+r['local']))
 dump('outer/wheel.csv',hits)
 print('hits',Counter((r['first'],bool(r['flag']))for r in hits))
 for h in hits:
  if h['scan']in ('133','134','153'):print(*h.values())
