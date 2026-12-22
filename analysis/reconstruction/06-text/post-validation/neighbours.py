from assemble import *
def inspect():
 adjacent=[];other=[];correspond=[]
 for s in S:
  a,b=pairs[s]
  for r in (a,b):
   obs=[canonical(r,i,t) for i,t in enumerate(account(r),2) if t['scan']==str(s)]
   groups=defaultdict(list)
   for t in obs:
    if t['line'].isnumeric():groups[int(t['line'])].append(t)
    else:other.append(t)
   for n in range(1,max(groups)):
    for u in groups[n]:
     for v in groups[n+1]:
      x,y,X,Y=intersect(u,v)
      if x<X and y<Y:adjacent.append([s,r,n,u['order'],n+1,v['order'],x,y,X,Y])
  for r,z in ((a,b),(b,a)):
   for t in other:
    if t['scan']!=str(s) or t['reader']!=r:continue
    contacts=[]
    for u in other:
     if u['scan']!=str(s) or u['reader']!=z:continue
     x,y,X,Y=intersect(t,u)
     if x<X and y<Y:contacts.append(u['line']+'/'+u['order'])
    correspond.append([s,r,t['line'],t['order'],*box(t),z,' '.join(contacts)])
 write('overlap.csv','scan reader upper_row upper_order lower_row lower_order x0 y0 x1 y1',adjacent)
 write('other-overlap.csv','scan reader line order x0 y0 x1 y1 counterpart other_windows',correspond)
def intersect(a,b):
 x,y,X,Y=box(a);l,t,r,d=box(b)
 return max(x,l),max(y,t),min(X,r),min(Y,d)
if __name__=='__main__':inspect()
