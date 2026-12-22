from review import *
from itertools import chain
header='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split()
assignment=read('assignment.csv')
pairs={s:[t['reader'] for t in assignment if int(t['scan'])==s] for s in S}
readers=sorted(set(chain(*pairs.values())))
def context(s,b):
 x,y,X,Y=b;a,A,c,d=safe[s]
 paths=[]
 for v in range(c,d,420):
  z=min(v+630,d)
  paths.append((min(Y,z)-max(y,v),min(y-v,z-Y),f'plates/{s}-{v}.png'))
 best=max(paths)
 return best[2]
def overlaps(bs):
 return any(a[2]>b[0] for a,b in zip(bs,bs[1:]))
def between(bs):
 return [(a[2],b[0]) for a,b in zip(bs,bs[1:]) if a[2]<b[0]]
def anchor(s,r,n,o):
 if not n.isnumeric():return ''
 n=int(n)
 if s!=187 or n<10:return n
 if n>11:return n-1
 if r=='01':return '10H' if n==10 and o>=8 else 10
 return '10H' if n==10 else 10
def canonical(r,i,t):
 if r=='04' and (686<=i<=691 or 740<=i<=744):
  assert t['scan']=='189' and t['line']==('28' if i<=691 else '34')
  return dict(t,order=str(4+int(t['order'])))
 return t
def record():
 raw=[];prov=[];fields=[];notes=[];rows=defaultdict(list);margins=[]
 survey=read('regions.csv')
 for r in readers:
  path=f'readers/{r}/spans.tsv'
  data=account(r)
  seq=[int(t['scan']) for t in assignment if t['reader']==r]
  assert list(data[0])==header
  ids=set();gaps=Counter()
  for i,t in enumerate(data,2):
   initial=t['order'];t=canonical(r,i,t)
   s,n,o=int(t['scan']),t['line'],int(t['order'])
   assert s in seq and t['reader']==r and src[s]['panel']==t['panel'] and o>0 and t['observed'] and t['status'],t
   assert (s,n,o) not in ids,(r,s,n,o)
   ids.add((s,n,o))
   x,y,X,Y=b=box(t)
   assert 0<=x<X<=int(src[s]['width']) and 0<=y<Y<=int(src[s]['height']),t
   a,A,c,d=safe[s];flags=['continuation order +4'] if int(initial)!=o else []
   if not (a<=x<X<=A and c<=y<Y<=d):flags.append('extends outside field')
   if s==188 and ((x<1100 and y<161) or (x<1750 and y<142)):flags.append('mask overlap')
   if t['gap_px']:
    gaps[s]+=1
    if o==1:flags.append('gap on first span')
   landmark=anchor(s,r,n,o)
   if landmark:
    assert (s,landmark) in left or landmark=='10H',(r,s,n)
    rows[s,landmark,r].append(t)
   else:margins.append([s,r,n,o,*b,t['observed'],t['alternatives'],t['status'],i])
   if flags:notes.append([r,i,s,n,o,*b,' | '.join(flags)])
   raw.append(t)
   prov.append([len(raw)+1,s,r,n,o,initial,landmark,path,i,f'readers/{r}/notes.md',src[s]['local'],context(s,b),f'plates/{s}-face.jpg',' | '.join(flags)])
  for pos,s in enumerate(seq,1):
   sub=[t for t in data if int(t['scan'])==s]
   fields.append([r,s,pos,'original /root/r'+r,'inherited original session','low','resumed and filed',len(sub),len(set(t['line'] for t in sub if t['line'].isnumeric())),sum(not t['line'].isnumeric() for t in sub),gaps[s],path,f'readers/{r}/notes.md',' '.join(str(f) for f in sorted(Path(path).parent.iterdir()) if f.is_file()),'see incidents.md'])
 with open('spans.tsv','w') as f:
  w=csv.DictWriter(f,delimiter='\t',fieldnames=header,lineterminator='\n');w.writeheader();w.writerows(raw)
 write('ledger.csv','reader scan position role model effort execution spans numeric_rows other_spans reported_gaps source notes all_files interruption',fields)
 write('provenance.csv','export_line scan reader line order initial_order register reader_file file_line key_and_qualifications tiff native_context face_context flags',prov)
 write('flags.csv','reader file_line scan line order x0 y0 x1 y1 issue',notes)
 write('other.csv','scan reader line order x0 y0 x1 y1 observed alternatives status reader_file_line',margins)
 return raw,rows
def track(raw,rows):
 summ=[];detail=[];parts=[];g=read('lead-gaps.csv')+read('extra-gaps.csv')+read('lastprobe.csv')
 for s,ys in bodies.items():
  rs=pairs[s];counts=Counter();tot=Counter();unmatched=[]
  items=list(enumerate(ys,1))
  if s==187:
   items.insert(10,('10H',1148));left[s,'10H']=1595;right[s,'10H']=2440
  for n,y in items:
   k=s,n;bs={};stats=[];cuts={left[k],right[k]}
   for r in rs:
    rr=rows[s,n,r]
    bs[r]=[box(t) for t in rr]
    for x,_,X,_ in bs[r]:cuts.update((x,X))
    if not rr:stats.extend([r,0]+['']*7);continue
    ix,iy,iX,iY=zip(*bs[r])
    stats.extend([r,len(rr),min(ix),min(iy),max(iX),max(iY),int(overlaps(bs[r])),' '.join(f'{a}-{b}' for a,b in between(bs[r])),sum(bool(t['gap_px']) for t in rr)])
   state={2:'paired',1:'single',0:'absent'}[sum(bool(ee) for ee in bs.values())]
   counts[state]+=1
   detail.append([s,n,y,left[k],right[k],state,*stats])
   cuts=sorted(cuts);runs=[]
   for i,j in zip(cuts,cuts[1:]):
    who=' '.join(r for r in rs if any(x<=i and j<=X for x,_,X,_ in bs[r]))
    reg='within rough limits' if left[k]<=i and j<=right[k] else 'beyond rough limits'
    if runs and runs[-1][2:]==[who,reg]:runs[-1][1]=j
    else:runs.append([i,j,who,reg])
   for i,j,who,reg in runs:
    state={2:'paired',1:'single',0:'no window'}[len(who.split())]
    tot[state]+=1
    if not who and j-i>=40:unmatched.append(f'{n}/{i}-{j}')
    parts.append([s,n,y,i,j,state,who,reg])
  sub=[t for t in raw if int(t['scan'])==s]
  summ.append([s,src[s]['panel'],'writing visible',*rs,len(ys),len(items),counts['paired'],counts['single'],counts['absent'],len(sub),sum(not t['line'].isnumeric() for t in sub),sum(bool(t['gap_px']) for t in sub),sum(int(t['scan'])==s and bool(t['width151']) for t in g),tot['paired'],tot['single'],tot['no window'],' '.join(unmatched),'stretches.csv and exceptions.md','regions.csv outside detail and lead edge',' '.join(f'readers/{r}/spans.tsv' for r in rs),src[s]['local']])
 write('coverage.csv','scan panel surface reader_a reader_b low_rows register_entries paired_rows single_rows absent_rows spans other_spans reader_gaps lead_probes_measured paired_intervals single_intervals no_window_intervals no_window_ge40_row_x remaining unexamined reader_files source',summ)
 h='reader spans x0 y0 x1 y1 overlap_in_line internal_box_spaces gap_count'.split()
 write('rows.csv','scan row y_anchor approx_left approx_right support '+' '.join(key+'_'+z for z in 'ab' for key in h),detail)
 write('stretches.csv','scan row y_anchor x0 x1 window_support readers guide',parts)
if __name__=='__main__':track(*record())
