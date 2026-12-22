from sites import *
from collections import Counter
import sys
a,b=map(int,sys.argv[1:])
seen=Counter();cache={}
chosen=[]
for r in rows('candidates.csv'):
    s=r['group']
    if a<=seen[s]<b:
        n=int(r['n'])
        z=cache.setdefault(n//100,Image.open(f'loc/{n//100}.png'))
        X=n%5*204
        Y=n%100//5*96
        w=int(r['w'])
        chosen.append(z.crop((X,Y+w//2,X+204,Y+7*w//2)))
    seen[s]+=1
for j in range(0,len(chosen),120):
    out=Image.new('RGB',(1020,68*math.ceil(len(chosen[j:j+120])/5)),'#333333')
    for i,img in enumerate(chosen[j:j+120]):out.paste(img,(i%5*204,i//5*68))
    out.save(f'loc/view{a}-{j//120}.png')
