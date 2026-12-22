from inputs import *
from collections import defaultdict,Counter
header='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'
def box(r):return tuple(int(r[q]) for q in 'x0 y0 x1 y1'.split())
def key(r):return r['reader'],r['line'],r['order']
def extent(rs):
 x,y,t,v=zip(*(box(r) for r in rs))
 return min(x),min(y),max(t),max(v)
def connected(a,b):
 x,y,t,v=box(a);l,k,h,j=box(b)
 return min(t,h)>max(x,l) and min(v,j)-max(y,k)>=.35*min(v-y,j-k) and abs(y+v-k-j)<=78
def union(pairs):
 out=[]
 for a,b in sorted(pairs):
  if out and a<=out[-1][1]:out[-1][1]=max(out[-1][1],b)
  else:out.append([a,b])
 return out
def fmt(pairs):return ' '.join(f'{a}-{b}' for a,b in union(pairs))
def widths(rs):return fmt((box(r)[0],box(r)[2]) for r in rs)
def refs(rs):return ' '.join(f"{r['line']}/{r['order']}" for r in rs)
good=('ink','isolated');unclear=('unreadable','unfinished')
sets=defaultdict(lambda:defaultdict(list));records=[];ledger=[];assigned=[];limits=[];keys=set();rawpaths={};labels=defaultdict(list)
windows={w['id']:w for w in read('views.csv')}
for p in pairs:
 d='r'+p['reader']
 for pos,k in enumerate(['first','second'],1):
  s=int(p[k]);panel=idx[s]['yale_label'];prefix=Path(d)/str(pos)
  schedule=read(prefix.with_suffix('.csv'))
  assert schedule==[w for w in windows.values() if int(w['scan'])==s]
  for j,w in enumerate(schedule,1):assigned.append([d,s,pos,j,w['id'],w['view']])
  for f in [prefix.with_suffix('.tsv')]+sorted(Path(d).glob(f'{pos}-*.tsv')):
   data=read(f,'\t');notes=f.with_suffix('.md')
   assert notes.stat().st_size>0
   ledger.append([d,'/root/'+d,'inherited','low','resumed',pos,s,panel,'filed',len(data),sum(bool(r['gap_px']) for r in data),'preceding increasing x',prefix.with_suffix('.csv'),f,notes])
   for r in data:
    assert list(r)==header.split() and None not in r.values(),(f,r)
    assert r['reader']==d and int(r['scan'])==s and r['panel']==panel,(f,r)
    assert r['status'] in good+unclear+('blank','drawing'),(f,r)
    assert key(r) not in keys and r['observed'].strip(),(f,r)
    keys.add(key(r));rawpaths[key(r)]=str(f)
    w=windows[r['line'][:4]];assert int(w['scan'])==s
    x,y,t,v=box(r);assert 0<=x<t<=int(idx[s]['width']) and 0<=y<v<=int(idx[s]['height']),(f,r)
    if y<int(w['crop_top']) or v>int(w['crop_bottom']):limits.append([s,*key(r),x,y,t,v,w['crop_top'],w['crop_bottom'],f])
    records.append(r);sets[s][d].append(r);labels[s,d,r['line']].append(r)
records.sort(key=lambda r:(int(r['scan']),r['reader'],r['line'],int(r['order'])))
write('spans.tsv',header,[r.values() for r in records],'\t')
write('ledger.csv','reader agent model effort context position scan panel status records gap_count gap_side assignment raw notes',ledger)
write('assignment.csv','reader scan position strip_order strip view',assigned)
write('crop-limits.csv','scan reader line order x0 y0 x1 y1 top bottom raw',limits)
write('runs.csv','scan reader line x0 y0 x1 y1 count readable_x unclear_x drawn_x blank_x source',[[s,d,l,*extent(rs),len(rs),*[widths([r for r in rs if r['status'] in kinds]) for kinds in (good,unclear,('drawing',),('blank',))],rawpaths[key(rs[0])]] for (s,d,l),rs in sorted(labels.items())])
write('unresolved.csv',header,[r.values() for r in records if r['status'] in unclear])
print('bounds',limits[:10],'total',len(limits))
print(len(records),len(ledger),len(labels),Counter(r['status'] for r in records))
# Cross-reference each observation individually without collapsing alternative divisions.
registration=[];counts=defaultdict(Counter)
for s,D in sorted(sets.items()):
 assert len(D)==2
 for d,rs in D.items():
  partner=next(h for h in D if h!=d)
  for r in rs:
   if r['status'] not in good+unclear:continue
   x,y,t,v=box(r)
   ms=[u for u in D[partner] if u['status'] in good+unclear and connected(r,u)]
   cuts=sorted({x,t}|{k for u in ms for k in box(u)[::2] if x<k<t})
   bins=defaultdict(list)
   for a,b in zip(cuts,cuts[1:]):
    kinds={u['status'] for u in ms if box(u)[0]<b and box(u)[2]>a}
    bins['paired' if kinds.intersection(good) else 'unclear' if kinds else 'sole'].append((a,b))
   st=r['status'] if r['status'] in unclear else 'one account' if not bins['paired'] else 'partial' if bins['sole'] or bins['unclear'] else 'full extent'
   counts[s][st]+=1
   registration.append([s,*key(r),x,y,t,v,r['status'],partner,st,fmt(bins['paired']),fmt(bins['unclear']),fmt(bins['sole']),refs(ms)])
write('registration.csv','scan reader line order x0 y0 x1 y1 status partner support readable_x uncertain_only_x unmatched_x partner_refs',registration)
# Reference tracks, traced geometrically before opening the reader reports.
tracks=[];numbers=Counter();missing=[]
for line in open('tracks.txt'):
 s,x,y,t,v=map(int,line.split());numbers[s]+=1
 base=[s,numbers[s],x,y,t,v]
 for d,rs in sorted(sets[s].items()):
  near=[]
  for r in rs:
   if r['status'] not in good+unclear:continue
   l,k,h,j=box(r);a=max(x,l);b=min(t,h)
   if a>=b:continue
   Y=y+(v-y)*((a+b)/2-x)/(t-x)
   if k-12<=Y<j+12 and abs((k+j)/2-Y)<=56:near.append(r)
  intervals=union((max(x,box(r)[0]),min(t,box(r)[2])) for r in near)
  gaps=[];last=x
  for a,b in intervals+[[t,t]]:
   if a>last:gaps.append((last,a))
   last=b
  tracks.append([*base,d,refs(near),fmt(gaps)])
  for a,b in gaps:
   if b-a>=65:missing.append([*base,d,a,b])
write('tracks.csv','scan track start_x start_y end_x end_y reader nearby_records open_x',tracks)
write('inspect.csv','scan track start_x start_y end_x end_y reader open_start open_end',missing)
print('wide intervals',len(missing))
coverage=[]
for s,D in sorted(sets.items()):
 c=Counter(r['status'] for rs in D.values() for r in rs)
 coverage.append([s,idx[s]['yale_label'],' '.join(sorted(D)),idx[s]['width'],idx[s]['height'],10,numbers[s],*map(c.__getitem__,good+unclear+('blank','drawing')),*[counts[s][k] for k in ['full extent','partial','one account']],sum(row[0]==s for row in missing),'see limits.md and reader files'])
write('coverage.csv','scan panel readers width height strips_per_reader tracks ink isolated unreadable unfinished blank drawing full_extent partial one_account wide_intervals limitations',coverage)
