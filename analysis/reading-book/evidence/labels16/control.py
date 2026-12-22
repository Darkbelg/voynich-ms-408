"""Measure the 15-pixel benchmark as more context is restored to the left."""
from .test import *

def main():
 ps=edition()
 out=[]
 for s,r,x in lines(rows(ps)):
  if r.n in ps[s-1].get('detachedRows',[]) or s in (60,61):continue
  t=tags(x)
  for i in range(4,len(x)):
   if t[i-1]!=('G54',) or t[i] not in [('G2',),('G64',)] or None in t[i-4:i]:continue
   g=[b.box[0]-a.box[2] for a,b in zip(x[i-4:i],x[i-3:i+1])]
   if max(g)>150:continue
   k=1
   while k<4 and t[i-k-1]==(('G87',),('G296',),('G5',))[k-1]:k+=1
   out.append(dict(next=t[i][0],shared=k,scan=s,row=r.n,last=x[i-1].ink,gap=g[-1],wide=int(g[-1]>=15),book=url(s,x[i-1])))
 write(OUT/'controls.tsv',out)
 for n in ('G2','G64'):
  for l in range(1,5):
   z=[t for t in out if t['next']==n and t['shared']>=l]
   print(n,l,len(z),sum(t['wide'] for t in z))
if __name__=='__main__':main()
