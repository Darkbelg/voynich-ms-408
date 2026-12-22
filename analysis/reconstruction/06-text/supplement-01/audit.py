from compare import *
def detail(s,records):
 print(s)
 for n,y in enumerate(ys[s],1):
  if n<7:continue
  info=[]
  for a in pairs[s]:
   z=records.get((s,a,str(n)))
   if not z:continue
   x,b,X,B=bounds(z);info.append(f'{a} {x}-{X} {b}-{B} [{round((b+B)/2-y):+}]')
  print(n,y,*info)
if __name__=='__main__':
 import sys
 rs=load()
 for s in sys.argv[1:]:detail(int(s),rs)
