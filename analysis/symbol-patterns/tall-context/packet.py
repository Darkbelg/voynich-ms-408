from compare import *
import subprocess, random
p=out/'packet'
p.mkdir(exist_ok=True)
index={int(w['order']):w for w in rows(here.parents[1]/'index.csv',',')}
lookup={t['ink']:t for t in rows(out/'sites.tsv')}
cards=[]
for t in rows(out/'pairs.tsv'):
    if (t['scan'],t['row']) not in {('8','2'),('25','1'),('25','5'),('61','1'),('137','5'),('144','29')}: continue
    for field in ('diamondInk','cupInk'):
        s=lookup[t[field]]
        x,y,a,b=map(int,s['box'].split())
        cards.append((s,(x+a)//2-110,(y+b)//2-86))
random.Random(123).shuffle(cards)
coords=[]
for i,(s,x,y) in enumerate(cards,1):
    img=index[int(s['scan'])]['file']
    subprocess.run(['vips','crop',here.parents[1]/img,p/f'{i:02}.png',str(x),str(y),'244','172'],check=True)
    coords.append(dict(window=i,image=img,x=x,y=y,ink=s['ink'],chart=s['left']+s['mid']+s['right']))
save('windows.tsv',coords)
for n,plate,x,y,w,h in [(25,'13r',1120,600,725,420),(137,'76r',415,350,700,360)]:
    subprocess.run(['vips','crop',here.parents[1]/index[n]['file'],out/(plate+'.png'),*map(str,[x,y,w,h])],check=True)
