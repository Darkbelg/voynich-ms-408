"""Specify disjoint pairs and sliding triples using geometry only, before reading votes."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
T=D/'outlines'
maps=json.load(open(D/'maps.json'))
regs={z['id']:z for p in pages for z in p['regions']}
rows=read(T/'key.csv',',')
locations={(int(r['scan']),r['box']):i for i,r in enumerate(rows)}
assert len(locations)==len(rows)
scans=sorted(set(n for n,_ in locations))
test=set(scans[4::5])
def layout(n):return 1 if n in scans[:len(scans)//3]else 2 if n<135 else 3 if n<156 else 4 if n<178 else 5
def group(b):return b['zone'],b['guide']
def gap(b,c):return c['uv'][0]-b['uv'][2]
def valid(b,c):
 return group(b)==group(c) and not b['weak'] and not c['weak'] and 0<=gap(b,c)<=60 and int(c['id'].split('.')[1])==int(b['id'].split('.')[1])+1 and c['proposal']==b['proposal']+1
def make():
 pairs=[];triples=[]
 for n in scans:
  zones=defaultdict(list)
  for b in maps[str(n)]:
   if (n,b['id']) in locations and 'zone'in b and regs[b['zone']]['state']=='inspected':
    zones[group(b)].append(b)
  for (z,g),bs in zones.items():
   bs.sort(key=lambda t:t['uv'][0])
   used=set()
   for i,(b,c) in enumerate(zip(bs,bs[1:])):
    if not valid(b,c):continue
    a=[n,'test'if n in test else 'fit',layout(n),z,g,b['id'],c['id'],gap(b,c)]
    if i not in used:
     pairs.append(a);used.add(i+1)
    if i+2<len(bs)and valid(c,bs[i+2]):triples.append(a+[bs[i+2]['id'],gap(c,bs[i+2])])
 for name,records in [('pairs',pairs),('triples',triples)]:
  with open(T/(name+'.csv'),'w')as f:
   w=csv.writer(f);w.writerow('scan split section region guide first second gap'.split()+(['third','gap2']if name=='triples'else []));w.writerows(records)
  print(name,len(records),Counter(r[1]for r in records))
 print('test scans',sorted(test))
if __name__=='__main__':make()
