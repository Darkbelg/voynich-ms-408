import csv,math,statistics as s
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
B='./'
im=Image.open(B+'images/123_68r_1006196.tif').convert('L')
o={'none':[],'lab':[]}
for r in csv.DictReader(open(B+'analysis/sky/challenge/centres.csv')):
    if r['panel']!='M':continue
    x,y=int(r['x_px']),int(r['y_px']);c=im.crop((x-90,y-90,x+91,y+91));p=c.load()
    bg=s.median(c.getdata());T=bg-28
    seen={(a,b) for a in range(80,101) for b in range(80,101) if p[a,b]<T+10};st=list(seen)
    while st:
        a,b=st.pop()
        for d in range(-2,3):
            for e in range(-2,3):
                q=(a+d,b+e)
                if 0<=q[0]<=96 and 0<=q[1]<181 and q not in seen and p[q]<T: seen.add(q);st.append(q)
    R=max(math.dist(q,(90,90)) for q in seen if q[0]<=92) # left half only, labels sit right
    o['none' if r['adjacent_short_run']=='none' else 'lab'].append((round(R),int(r['number'])))
for k,v in o.items(): print(k,len(v),'median',s.median(a for a,_ in v),sorted(v))
