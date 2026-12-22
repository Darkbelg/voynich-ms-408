from compare import *
def check(records):
 for s in safe:
  a,b=pairs[s];ra=rows(s,a,records);rb=rows(s,b,records)
  def end(r):
   return max(r,default=6)
  print(s,'target',len(ys[s])-2,'ends',end(ra),end(rb),'diff>130',[(n,ra[n][2],rb[n][2]) for n in sorted(ra.keys()&rb.keys()) if abs(ra[n][2]-rb[n][2])>130 or abs(ra[n][0]-rb[n][0])>130])
  for a,r in zip((a,b),(ra,rb)):
   bad=[(n,y,ys[s][n-1],Y) for n,(x,y,X,Y) in r.items() if not y-5<=ys[s][n-1]<=Y+4]
   if bad:print('outside',a,bad)
 for (s,a,l),g in records.items():
  if any(int(r['x0'])>int(t['x0']) for r,t in zip(g,g[1:])):print('reverse',s,a,l)
if __name__=='__main__':check(load())
