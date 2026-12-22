from merge import *
scans={r['order']:r for r in read('../../index.csv')}
details=[]
def cut(k,box):
 r=data[codes[k]]
 if not box:box=tuple(int(r[c]) for c in ('left','top','right','bottom'))
 details.append(dict(item=k,scan=r['scan'],box=','.join(map(str,box))))
 return Image.open('../../'+scans[r['scan']]['file']).crop(box)
def plate(name,items):
 a=Image.new('RGB',(1480,1050),'#faf7ed');d=ImageDraw.Draw(a)
 for i,(k,b) in enumerate(items):
  c=cut(k,b);c.thumbnail((716,294));x=i%2*740;y=i//2*350
  d.text((x+15,y+9),k if k.startswith('f') else '#'+k,fill='#254c42',font=ImageFont.truetype('/System/Library/Fonts/Monaco.ttf',22))
  a.paste(c,(x+(740-c.width)//2,y+42+(294-c.height)//2))
 a.save(name,quality=94)
plate('two-roots.jpg',[('212',None),('213',None),('f18v',(475,2530,2760,3740)),('f23r',(195,2670,2600,3640)),('f22v',(200,2550,2750,3710)),('f43r',(85,2260,2670,3630))])
def extra(k,b,w,name):
 a=cut(k,b)
 if w:a.thumbnail((w,2200))
 a.save(name+'.jpg',quality=95)
extra('f1v',(700,2890,2470,3660),885,'base')
extra('f29r',(1270,485,1850,1485),0,'head')
extra('204',(2860,1900,5350,3730),1245,'pair')
a=Image.new('RGB',(800,530),'#faf7ed')
for i,(k,l,b) in enumerate([('f23r','7',(940,816,1470,930)),('f43r','1',(1830,372,2360,467)),('f43r','2',(880,464,1410,543)),('f43r','3',(1670,535,2200,608))]):
 a.paste(cut(k,b),(185,i*130+8))
 ImageDraw.Draw(a).text((20,i*130+33),k+'.'+l,fill='#254c42',font=ImageFont.truetype('/System/Library/Fonts/Monaco.ttf',22))
a.save('component.png')
save('details.csv',details)
