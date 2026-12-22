"""Join independent votes by the frozen panels. Include every selected location."""
import csv,json
from collections import Counter
from pathlib import Path
T=Path(__file__).resolve().parent
def load(file,sep=','):
 with open(T/file)as f:return list(csv.DictReader(f,delimiter=sep))
rows=load('key.csv')
votes={}
for side in ('left','right'):
 for j in ('1','2'):
  rs=load(side+j+'.tsv','\t')
  assert len(rows)==len(rs)==274
  for i,r in enumerate(rs,1):
   assert int(r['id'])==i and r['vote']in ('Y','N','?') and None not in r and r['note'],(i,r)
  votes[side+j]=rs
def both(one,two):
 return one if one==two else '?'
seen=Counter()
for i,r in enumerate(rows,1):
 assert int(r['site'])==i
 key=r['scan'],r['row']
 seen[key]+=1;r['rank']=seen[key]
 for name,rs in votes.items():
  rec=rs[int(r[name[:-1]])-1]
  r[name]=rec['vote'];r[name+'_note']=rec['note']
 r['arm']=both(r['left1'],r['left2'])
 r['return']=both(r['right1'],r['right2'])
 r['result']='abstain' if '?'in (r['arm'],r['return']) else 'hit' if r['arm']==r['return']else 'miss'
 r['link']=f'../../index.html#return/{i}'
with open(T/'scores.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
(T/'data.js').write_text('const splitViews='+json.dumps(rows,ensure_ascii=False)+';')
with open(T/'performance.csv','w')as f:
 w=csv.writer(f);w.writerow('part left right selected scored omitted Y_Y Y_N N_Y N_N same yes no reverse first'.split())
 subsets={'all':rows,**{n:[r for r in rows if r['scan']==n] for n in dict.fromkeys(r['scan']for r in rows)},'initial':[r for r in rows if r['rank']==1],'later':[r for r in rows if r['rank']>1]}
 for n,subset in subsets.items():
  for a,b in [('arm','return'),('left1','right1'),('left1','right2'),('left2','right1'),('left2','right2')]:
   valid=[r for r in subset if '?'not in (r[a],r[b])]
   c=Counter(r[a]+r[b]for r in valid)
   yes,no=c['YY']+c['NY'],c['NN']+c['YN']
   same=c['YY']+c['NN']
   first=sum((r['rank']==1)==(r[b]=='Y') for r in valid)
   line=[n,a,b,len(subset),len(valid),len(subset)-len(valid),*[c[k]for k in ('YY','YN','NY','NN')],same,yes,no,len(valid)-same,first]
   w.writerow(line)
   if n=='all'or a=='arm':print(*line)
for s in ('left','right'):print(s,Counter(r[s+'1']+r[s+'2']for r in rows))
