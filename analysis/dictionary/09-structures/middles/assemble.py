from panels_new import *
import re
def table(path):return read(path,',')
def dump(path,rows):
 with open(M/path,'w',newline='')as f:
  w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
def forms(pattern,expected):
 v={}
 for f in sorted((M/'votes').glob(pattern+'*.txt')):
  for line in f.read_text().splitlines():
   if not line.strip():continue
   j,*cs=line.split();j=int(j)
   assert j not in v and j in expected and len(cs)==(14 if j==1148 else 24),(f,j,len(cs))
   assert all(re.fullmatch('[NPBSM?][YN?][0-4?-][0-4?-]',c)for c in cs),(f,j,line)
   v[j]=(f.stem,cs)
 assert set(v)==set(expected),set(expected)-v.keys()
 return v
def layout(n):return 1 if n<114 else 2 if n<135 else 3 if n<156 else 4 if n<178 else 5
leave={135,137,138,139,143,151,184,186,190,194,203}
def assemble():
 first=forms('m',range(1,1149))
 second=forms('v',range(6,1149,12))
 raw=table(M/'key.csv');test=set(sorted(set(int(r['scan'])for r in raw))[3::4])
 assert sorted(selected(),key=key)==list(map(addr,raw))
 p={addr(r):r for r in table(D/'outlines/observations.csv')}
 w={addr(r):r for r in table(D/'recuts/observations.csv')}
 x={addr(w0)for r in read(D/'recuts/corrections.tsv')if r['status']=='exclude'for w0 in [table(D/'recuts/observations.csv')[int(r['id'])-1]]}
 tr={addr(r):r for r in table(D/'turns/observations.csv')}
 rows=[]
 for r in raw:
  n,k=pos=addr(r);b=boxes[pos];j=int(r['sheet']);i=int(r['item'])-1
  reader,codes=first[j];vote=codes[i]
  checker,more=second.get(j,('',[]));again=more[i]if more else ''
  z=zones.get(b.get('zone'),{})
  old=p.get(pos,{}).get('profile','')
  cut=w.get(pos,{});prior=tr.get(pos,{}).get('condition','')
  if pos in x:why='excluded'
  elif n in leave:why='discovery'
  elif not old:why='no prior profile'
  elif old[3]!='K'or '?' in old:why='earlier condition'
  elif z.get('kind')!='box'or z.get('state')!='inspected'or b.get('weak'):why='geometry'
  elif any(c not in ('','K')for c in (cut.get('vote',''),cut.get('again',''))):why='wider review'
  elif vote[0]not in 'PN'or (vote[0]=='N')!=(old[1]=='N'):why='shaft condition'
  else:why=''
  target='bends'if old.endswith('DK')and vote[1]=='Y' else 'slants' if old.endswith('UK') else ''
  count=vote[2]if target=='bends'else vote[3]if target else ''
  if not why and not count.isdigit():why='no resolved target'
  rows.append(dict(**r,reader=reader,inside=vote,checker=checker,again=again,profile=old,prior_turn=prior,recut=cut.get('vote',''),review=cut.get('again',''),section=layout(n),partition='prior'if n in leave else 'test'if n in test else 'fit',why=why,target=target,count=count,local=f'../index.html#middle/{r["id"]}'))
 dump('observations.csv',rows)
 return rows
if __name__=='__main__':assemble()
