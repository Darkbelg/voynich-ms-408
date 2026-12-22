from register import *
groups,targets,*_=collect(True)
out=[]
for line in open('anchors.txt'):
 tid,ha,hb,x,y,text=line.strip().split(' ',5);x=int(x);y=int(y)
 row=[tid,targets[tid]['scan'],x,y,text]
 for d,h in zip(sorted(groups[tid]),[ha,hb]):
  i=tid+'.'+h;rr=seed(groups[tid][d][i])
  found=[]
  for r in rr:
   a,b,c,f=rect(r)
   if a<=x<c and b<=y<f:found.append(r)
  if not found:print('outside',d,tid,h,x,y,[(rect(r),r['observed']) for r in rr if int(r['x0'])-10<=x<=int(r['x1'])+10])
  row.extend([d,i,' '.join(r['order'] for r in found),' / '.join(r['observed'] for r in found)])
 out.append(row)
write('anchors.csv','target scan x y visible_near_point reader_a line_a spans_a observed_a reader_b line_b spans_b observed_b',out)
