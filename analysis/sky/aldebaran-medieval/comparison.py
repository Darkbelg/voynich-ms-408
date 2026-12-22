from PIL import Image, ImageDraw
import glob,random,csv
im=Image.open(glob.glob('../../../images/123_*')[0]).convert('RGB')
rows=list(csv.DictReader(open('../positions.csv')))
ids=[7,9,11,13,17,19,20,23,26,27,29,30,34,38,39,40,43,45,46,47,48,50,52,53]
random.Random(408).shuffle(ids)
def cut(p,n):
 row=next(r for r in rows if r['panel']==str(p) and r['id']==str(n))
 x,y=int(row['x']),int(row['y'])
 return (x-325,y-118,x+50,y+94) if (p,n) in [(2,19),(1,28)] else (x-45,y-118,x+330,y+94)
def build(name,entries,w):
 out=Image.new('RGB',(w*381,220*((len(entries)+w-1)//w)),'white')
 d=ImageDraw.Draw(out)
 for i,(tag,key,box) in enumerate(entries):
  x,y=i%w*381,i//w*220
  out.paste(im.crop(box),(x,y))
  d.rectangle((x,y,x+42,y+32),fill='white')
  d.text((x+3,y+1),tag,fill='black',font_size=24)
  reg.writerow([name,tag,key,*box])
 out.save('figures/'+name+'.jpg',quality=96)
with open('key.csv','w') as f:
 reg=csv.writer(f)
 reg.writerow(['plate','tile','sky_id','x0','y0','x1','y1'])
 build('targets',[(chr(65+i),'L'+str(n),cut(1,n)) for i,n in enumerate([8,26,4,29])]+[('E','R1',(4880,1270,5255,1482)),('F','R2',(5260,1255,5635,1467))],3)
 build('options',[(str(i+1),'M'+str(n),cut(2,n)) for i,n in enumerate(ids)],4)
with open('second-key.csv','w') as f:
 reg=csv.writer(f)
 reg.writerow(['plate','tile','sky_id','x0','y0','x1','y1'])
 q=list(range(1,30))
 random.Random(68).shuffle(q)
 build('choices',[(str(i+1),'L'+str(n),cut(1,n)) for i,n in enumerate(q)],5)
 a=Image.open('../views/sparse.jpg')
 s=Image.new('RGB',(1100,660),'white')
 d=ImageDraw.Draw(s)
 for j,i in enumerate([5,2,7,9,1,6,0,4,8,3]):
  x,y=j%2*550,j//2*132
  s.paste(a.crop((110,i*132,640,i*132+132)),(x+20,y))
  d.text((x,y+55),chr(65+j),fill='black',font_size=22)
  reg.writerow(['queries',chr(65+j),list(csv.DictReader(open('../sparse.csv')))[i]['id'],110,i*132,640,i*132+132])
 s.save('figures/queries.jpg',quality=97)
