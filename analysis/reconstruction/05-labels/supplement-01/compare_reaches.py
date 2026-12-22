from local import *
from collections import defaultdict
t=defaultdict(list)
for f in sorted(Path('.').glob('r??/?.tsv')):
 for r in read(f):
  name=r['line'].split('.')[0];t[name].append(r)
for name,rows in sorted(t.items()):
 if len(set(r['reader'] for r in rows))!=2:continue
 for r in rows:
  x,y,X,Y=box(r)
  if not any(j['reader']!=r['reader'] and abs((int(j['y0'])+int(j['y1']))-(y+Y))<80 and min(X,int(j['x1']))>max(x,int(j['x0'])) for j in rows):
   if name in ['A03','A08','A11','C16','B21','C27','D23','B28','A28','A30','B31','D31','D34','D25','A33','A36','A37','C51','C01','E15','E21','E14','E18','A16','A15','B17','C28','C36','C35','E19']:
    print(r['reader'],r['line'],x,y,X,Y,r['observed'])
