from register import *
rows=table('new-spans.tsv')
ref=defaultdict(list)
for r in rows:
 if r['status'] in ['ink','isolated','unreadable','unfinished']:ref[r['scan'],r['reader']].append(r)
def parts(r,others):
 x,y,t,v=rect(r);spans=[]
 for o in others:
  l,b,h,d=rect(o);a=max(x,l);c=min(t,h)
  if c<=a or min(v,d)<=max(y,b):continue
  # Body-height similarity protects against the high stroke of another band.
  if min(v,d)-max(y,b)<.35*min(v-y,d-b) or abs((b+d)-(y+v))>76:continue
  spans.append((a,c,o))
 cuts=sorted({x,t}|{k for a,c,_ in spans for k in (a,c)})
 for a,c in zip(cuts,cuts[1:]):
  matches=[z for l,h,z in spans if l<=a and c<=h]
  yield a,c,matches
def ids(m):return ' '.join(z['line']+'/'+z['order'] for z in m)
def intervals(m):return ' '.join(f'{l}-{h}' for l,h in union(m))
registered=[];counts=defaultdict(Counter)
for (s,r),data in sorted(ref.items(),key=lambda z:(int(z[0][0]),z[0][1])):
 other=f'r{((int(r[1:])-1)^1)+1:02}'
 for z in data:
  first=[];extra=[];single=[];uncertain=[];inside=set();elsewhere=set();doubt=set()
  for a,c,m in parts(z,ref[s,other]):
   good=[p for p in m if p['status'] in ['ink','isolated']]
   weak=[p for p in m if p['status'] in ['unreadable','unfinished']]
   same=[p for p in good if p['line'][:3]==z['line'][:3]]
   new=[p for p in good if p not in same]
   if same:first.append((a,c))
   elif new:extra.append((a,c))
   elif weak:uncertain.append((a,c))
   else:single.append((a,c))
   inside.update(ids(same).split());elsewhere.update(ids(new).split());doubt.update(ids(weak).split())
  if z['status'] in ['unreadable','unfinished']:status=z['status']
  elif not first and not extra:status='one description'
  elif single or uncertain:status='partial overlap'
  elif first:status='paired extent'
  else:status='other view only'
  counts[int(s)][status]+=1
  registered.append([s,z['panel'],r,z['line'],z['order'],z['status'],*rect(z),other,status,intervals(first),intervals(extra),intervals(uncertain),intervals(single),' '.join(sorted(inside)),' '.join(sorted(elsewhere)),' '.join(sorted(doubt))])
write('registration.csv','scan panel reader line order raw_status x0 y0 x1 y1 other_reader registration paired_x other_view_only_x other_unclear_only_x single_x same_view_refs other_view_refs unclear_refs',registered)
print(Counter(r[11] for r in registered))
from pathlib import Path
columns=['paired extent','other view only','partial overlap','one description']
cov=read('coverage.csv')
for rec in cov:
 s=int(rec['scan'])
 for c in columns:
  rec[c.replace(' ','_')]=counts[s][c] if s in dev else ''
write('coverage.csv',' '.join(cov[0]),[r.values() for r in cov])
with open('readers.md','w') as f:
 print('# Reports by reader and batch\n\nEach cell links the independent notes, the original records and the coordinate assignment in traversal order. The views in each list are relative to the supplement root.\n\nReader | A | B | C | D | E | F | G\n---|---|---|---|---|---|---|---',file=f)
 for i in range(1,11):
  d=f'r{i:02}'
  print(d+' | '+' | '.join(f'[notes]({d}/{b}.md) [raw]({d}/{b}.tsv) [list]({d}/{b}.csv)' for b in 'ABCDEFG'),file=f)
