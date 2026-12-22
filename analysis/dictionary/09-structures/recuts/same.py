import rank as engine
from rank import *
engine.M=T/'same'
chosen=[]
for r in read(M/'ranking.csv',','):
 n,k,a,b=r['scan'],r['box'],r['whole'],r['parts']
 if (a,r['left'],r['right'])==(b,r['first'],r['last']):
  chosen.append((len(chosen)+1,'same',int(r['id']),int(n),k,int(a),r['left'],r['right'],int(a),r['left'],r['right'],'A'))
with open(engine.M/'key.csv','w')as f:
 w=csv.writer(f);w.writerow('trial id scan box other left right'.split())
 for t in chosen:w.writerow([t[0],*t[2:8]])
sheets(chosen)
for path in (engine.M/'sheets').glob('*.jpg'):
 with Image.open(path)as im:pic=im.crop((0,0,1234,1580))
 pic.save(path,quality=97,subsampling=0)
