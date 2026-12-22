from make import *
from collections import Counter,defaultdict
seen=defaultdict(list)
for f in sorted(Path('.').glob('r??/?.tsv')):
 r=f.parent.name; t={w['id']:w for w in read(f.with_suffix('.csv'))}
 a=list(csv.DictReader(open(f),delimiter='\t'))
 issues=Counter()
 ids=set();keys=set()
 for e in a:
  i=e['line'][:3];ids.add(i)
  if i not in t:issues['id']+=1;continue
  if e['reader']!=r or e['scan']!=t[i]['scan'] or e['panel']!=t[i]['panel']:issues['metadata']+=1
  if len(e)!=13 or None in e or None in e.values():issues['fields']+=1;continue
  k=(e['line'],e['order'])
  if k in keys:issues['duplicates']+=1
  keys.add(k)
  x,y,h,v=[int(e[z]) for z in ('x0','y0','x1','y1')]
  if not int(t[i]['crop_x0'])<=x<h<=int(t[i]['crop_x1']) or not int(t[i]['crop_y0'])<=y<v<=int(t[i]['crop_y1']):issues['outside']+=1;print(f,e,t[i])
  if e['status'] not in ['ink','drawing','blank','isolated','unfinished','unreadable']:issues[e['status']]+=1
  seen[i].append(e)
 if issues or ids!=set(t):print(f,len(a),issues,ids-set(t),set(t)-ids)
print('files',len(list(Path('.').glob('r??/?.tsv'))),'rows',sum(map(len,seen.values())))
