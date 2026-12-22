"""Export after independent reading. No joining or resegmentation of observed strings."""
from compare import *
from contextlib import ExitStack
def table(out,name,cols):
 f=out.enter_context(open(name,'w',encoding='utf-8',newline=''))
 w=csv.writer(f,delimiter='\t' if name.endswith('.tsv') else ',',lineterminator='\n')
 w.writerow(cols.split() if isinstance(cols,str) else cols)
 return w.writerow
# Broad middle seam including alternative assignments, irrespective of individual window edges.
middle={183:(25,26),184:(23,24),185:(20,21),186:(21,22),191:(24,25),192:(23,25),193:(22,25),194:(22,24),195:(27,28),196:(24,27),197:(22,23),198:(21,23),199:(23,25),200:(23,24),201:(22,23),202:(21,22),203:(22,23),204:(22,23),205:(24,25)}
def scope(s,n):
 if n<7 or n>len(ys[s])-2:return 'prior boundary'
 if middle[s][0]<=n<=middle[s][1]:return 'middle seam'
 return 'intervening'
def inter(r,p):
 x,y,X,Y=bounds([r]);j,k,J,K=bounds([p])
 return x<J and j<X and y<K and k<Y
def clips(s,y,Y):
 return ' '.join(f'plates/{s}-{i}.png' for i in range(100,3000,400) if y<min(3400,i+600) and Y>i)
def ranges(u,v):
 # Horizontal support of actual windows within a row. Do not assign semantics to spaces.
 intervals=[[(int(r['x0']),int(r['x1'])) for r in g] for g in (u,v)]
 cuts=sorted({x for g in intervals for p in g for x in p})
 prev=None
 for x,X in zip(cuts,cuts[1:]):
  code=sum(1<<i for i,g in enumerate(intervals) if any(j<=x and X<=k for j,k in g))
  if prev==code:last=X;continue
  if prev!=None:yield first,last,prev
  first,last,prev=x,X,code
 if prev!=None:yield first,last,prev
def label(s,a,l):
 if l.isdigit():return int(l)
 return None
def process(records):
 prev=defaultdict(list)
 pending=defaultdict(list)
 for i,t in enumerate(read('pending.csv'),2):pending[int(t['scan'])].append((i,t))
 for r in read('../lines.csv'):
  if int(r['scan']) in safe:prev[int(r['scan']),r['reader']].append(r)
 prior={int(r['scan']):r for r in read('../coverage.csv')}
 assign=read('assignment.csv')
 with ExitStack() as out:
  save=table(out,'new-spans.tsv',head)
  prove=table(out,'provenance.csv','export_row scan panel reader raw_file raw_row raw_line raw_order export_line export_order scope v1_intersecting_envelopes source context plates gap_basis side traversal exception pending_csv_rows reading_limit')
  log=table(out,'ledger.csv','reader agent model effort context role scans status instructions notes raw spans visual_gaps gap_side traversal')
  detail=table(out,'row-register.csv','scan row approx_body_y scope a a_line a_box b b_line b_box status horizontal_support_px_a_only b_only both neither action')
  parts=table(out,'stretches.csv','scan row approx_body_y x0 x1 support reader_ids scope')
  coverage=table(out,'coverage.csv','scan panel split scope x0 y0 x1 y1 target_rows paired_rows single_rows neither_rows seam_rows main_spans other_spans extra_boundary_spans continuation source')
  extra=table(out,'other.csv','scan reader line order x0 y0 x1 y1 observed alternatives status export_row')
  source=table(out,'sources-offline.csv','scan local original institution image_id sha256 original_download local_access')
  counts=Counter();idx=1;seen=set()
  for (s,a,l),g in sorted(records.items(),key=lambda z:(z[0][0],z[0][1],not z[0][2].isdigit(),int(z[0][2]) if z[0][2].isdigit() else z[0][2])):
   n=label(s,a,l)
   area=scope(s,n) if n!=None else 'separate'
   for k,r in enumerate(g,1):
    x,y,X,Y=bounds([r]);lo,hi=safe[s]
    assert a in pairs[s] and r['panel']==sources[s]['panel'] and 0<=x<X<=int(cov[s]['width']) and 0<=y<Y<=int(cov[s]['height']) and r['observed']
    assert not r['gap_px'] or r['gap_px'].isdigit()
    ex=[]
    if not (lo<=x<X<=hi and 100<=y<Y<=3400):ex.append('bounds extend beyond plate')
    if s==193 and l=='6' and a=='06':ex.append('native detail readers/06/193-6.png')
    if s==193 and l=='7' and x<727:ex.append('possible earlier sixth')
    if s==200 and l=='7' and X>1379:ex.append('possible earlier sixth')
    if s==202 and x<495 and Y>1880 and y<2500:ex.append('partial mask')
    line=l;order=k
    if n==None and any(z['order']==r['order'] for z in g[:k-1]):
     line=f"{l}@{r['num']}";order=int(r['order']);ex.append('reused side label')
    if int(r['order'])!=order:ex.append('sequence restart')
    key=(s,a,line,order);assert key not in seen;seen.add(key)
    idx+=1
    save([dict(r,line=line,order=order)[h] for h in head])
    cross=' '.join(t['batch']+'/'+t['raw_line'] for t in prev[s,a] if inter(r,t))
    limits=' '.join(str(i) for i,t in pending[s] if inter(r,t))
    lim='unresolved' if a=='02' and r['observed']=='?' else ''
    prove([idx,s,r['panel'],a,r['file'],r['num'],l,r['order'],line,order,area,cross,sources[s]['local'],f'plates/{s}-overview.jpg',clips(s,y,Y),'visual estimate' if r['gap_px'] else 'unmeasured','preceding left' if r['gap_px'] else '','increasing x' if n!=None else 'local',' | '.join(ex),limits,lim])
    if n==None:extra([s,a,line,order,x,y,X,Y,r['observed'],r['alternatives'],r['status'],idx])
    counts[s,area]+=1;counts[a]+=1;counts[a,'gaps']+=int(bool(r['gap_px']))
  for a in sorted(set(t['reader'] for t in assign)):
   ss=[int(t['scan']) for t in sorted(assign,key=lambda r:int(r['position'])) if t['reader']==a]
   done=all(records.get((s,a,str(i))) for s in ss for i in range(7,len(ys[s])-1))
   log([a,'/root/r'+a,'inherited','low','resumed original fresh-context reader','visual reader',' '.join(map(str,ss)),'delivered - all target labels present' if done else 'partial','instructions.md',f'readers/{a}/notes.md',f'readers/{a}/spans.tsv',counts[a],counts[a,'gaps'],'preceding left if measured, otherwise unknown','increasing x for main runs'])
  for s in range(183,214):
   if split[s]!='development':
    coverage([s,'',split[s],'excluded']+['']*12+['entire scan reserved','']);continue
   p=prior[s]
   if s not in safe:
    coverage([s,p['panel'],split[s],'V1 only - '+p['status']]+['']*12+[p['remaining']+' - see pending.csv','../'+p['source']]);continue
   src=sources[s]
   source([s,src['local'],src['yale'],src['institution'],src['version'],src['sha256'],orig[s]['original_download'],src['access']])
   a,b=pairs[s];c=Counter();todo=[]
   for n,y in enumerate(ys[s],1):
    area=scope(s,n);u,v=(records.get((s,t,str(n)),[]) for t in (a,b))
    status={0:'unexamined',1:'single',2:'paired'}[bool(u)+bool(v)]
    act=[]
    if area=='prior boundary':
     status='V1 only' if not u and not v else 'boundary overlap'
    else:
     c[status]+=1;c[area]+=1
     if not u or not v:
      todo.append(f'r{n} y{y} for '+('' if u else a)+('' if v else b))
      act.append('resume missing reader across plate')
    px=Counter()
    for x,X,m in ranges(u,v):
     parts([s,n,y,x,X,['neither','single','single','paired'][m],['',a,b,a+' '+b][m],area]);px[m]+=X-x
    if u and v:
     i,j,I,J=bounds(u);k,l,K,L=bounds(v)
     if abs(i-k)>130 or abs(I-K)>130:act.append('different extents - inspect ends')
     if not (j<=y<J and l<=y<L):act.append('body anchor outside at least one envelope')
    def info(a,g):return [a,str(n) if g else '', ' '.join(map(str,bounds(g))) if g else '']
    detail([s,n,y,area,*info(a,u),*info(b,v),status,px[1],px[2],px[3],px[0],' | '.join(act)])
   coverage([s,p['panel'],split[s],'dense',safe[s][0],100,safe[s][1],3400,len(ys[s])-8,c['paired'],c['single'],c['unexamined'],c['middle seam'],counts[s,'middle seam']+counts[s,'intervening'],counts[s,'separate'],counts[s,'prior boundary'],' | '.join(todo) or 'see pending.csv and single or neither stretches',src['local']])
if __name__=='__main__':process(load())
