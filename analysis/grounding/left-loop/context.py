from prepare import *
from itertools import combinations
GG=defaultdict(list)
marks=read('key.tsv')+read('additional.tsv')
for r in marks:GG[(int(r['scan']),int(r['segment']))].append(r)
sel=[]
for k,vv in GG.items():
 for a,b in combinations(sorted(vv,key=lambda x:int(x['ink'])),2):
  if a['sample']!='supplement' and {a['prefix'],b['prefix']}=={'◇▲','▲'} and a['suffix']==b['suffix'] and a['firm']==b['firm']=='1':
   sel.append((k,[a,b]))
sel=sorted(sel,key=lambda s:s[0])
for k in [(29,2),(55,3),(79,18),(125,4),(200,22),(201,32)]:
 parts=sorted((r for r in GG[k] if r['suffix'] in (A[2:],B[2:]) and r['prefix'] in ('▲','◇▲')),key=lambda x:int(x['ink']))
 sel.append((k,parts))
by={r['run']:r for r in read(src)}
dest=here/'contexts';dest.mkdir(exist_ok=True)
table=[]
for i,((n,s),rs) in enumerate(sel,1):
 assert len(rs)>=2
 boxes=[list(map(int,by[r['run']]['box'].split())) for r in rs]
 x,y,a,b=zip(*boxes)
 ss=sources[str(n)]
 l=max(0,min(x)-128);t=max(0,min(y)-157);w=min(int(ss['width']),max(a)+128)-l;h=min(int(ss['height']),max(b)+139)-t
 v('crop',base/ss['file'],dest/f'{i:02}.png',l,t,w,h)
 table.append(dict(id=i,scan=n,folio=rs[0]['panel'],segment=s,crop=f'{l} {t} {w} {h}',targets=' / '.join(r['ink']+' '+r['box'] for r in rs)))
save('contexts/sites.tsv',table)
print(len(table),[q['targets'] for q in table])
