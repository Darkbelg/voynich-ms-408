from sites import *
bad=set(map(int,Path('reject.txt').read_text().split()))
from collections import Counter
cnt=Counter()
im=Image.new('RGB',(1020,1500),'#333333')
i=0
for r in rows('candidates.csv'):
    n=int(r['n'])
    if n in bad:continue
    s=r['group']
    cnt[s]+=1
    if 16<=cnt[s]<=24:
        z=Image.open(f'loc/{n//100}.png')
        X=n%5*204
        Y=n%100//5*96
        w=int(r['w'])
        if cnt[s]==17:i+=0
        if s not in ['G065','G067','G071','G081','G083','G097','G103']:continue
        im.paste(z.crop((X,Y+w//2,X+204,Y+7*w//2)),(i%5*204,i//5*68))
        i+=1
im.crop((0,0,1020,68*math.ceil(i/5))).save('loc/more.png')
