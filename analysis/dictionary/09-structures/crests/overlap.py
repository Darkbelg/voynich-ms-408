from lines import *
def overlaps():
 rows=defaultdict(list);p=[]
 for r in table(C/'observations.csv'):
  n=int(r['scan']);x,y,u,v=boxes[addr(r)]['b']
  for j,l,t,a,b in rows[n]:
   area=max(0,min(u,a)-max(x,l))*max(0,min(v,b)-max(y,t))
   frac=area/max((a-l)*(b-t),(u-x)*(v-y))
   if frac>.50:p.append((n,j,r['id'],round(frac,3)))
  rows[n].append((r['id'],x,y,u,v))
 return p
def show():
 rows=table(C/'observations.csv');out=[]
 for j,(n,i,k,f)in enumerate(overlaps(),161):
  r=rows[int(i)-1];b=boxes[addr(r)];w,h=size(b);s=rows[int(k)-1]
  yield C,j,n,b,w//2,h//2,(0,0,w,h),s['box']
  out.append(dict(panel=j,scan=n,one=i,two=k,fraction=f,first=r['original'],second=s['original'],a=r['link'],b=s['link']))
 write('overlap.csv',out)
if __name__=='__main__':build(list(show()),'overlap.csv')
