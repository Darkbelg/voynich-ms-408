a={}
for s in open('initial190.txt'):
 n,l,t,b,*rs=s.split();a[l]=[t,b,rs]
for k,x in [(23,133),(24,136),(25,142)]:
 t,b,r=a[str(k)];i=next(i for i,s in enumerate(r) if int(s.split(':')[0])==x)
 p=a[str(k-1)];p[2].extend(r[i:]);p[1]=b;a[str(k)][2]=r[:i]
with open('raw.txt','w') as f:
 for l,(t,b,rs) in a.items(): print(190,l,t,b,*rs,file=f)
