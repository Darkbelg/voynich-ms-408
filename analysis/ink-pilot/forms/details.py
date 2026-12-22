from PIL import Image,ImageDraw
import csv
rows={r['id']:r for r in csv.DictReader(open('../pilot.csv'))}
def detail(i,x,y,w,h):
 r=rows[i]
 x+=int(r['x0'])-60
 y+=int(r['y0'])-60
 a=x-int(r['crop_x0'])
 b=y-int(r['crop_y0'])
 return Image.open('../'+r['context']).crop((a,b,a+w,b+h)).resize((w*2,h*2)),(x,y,x+w,y+h)
def sheet(spec,name):
 page=Image.new('RGB',(1400,((len(spec)+2)//3)*200),'white')
 d=ImageDraw.Draw(page)
 for j,(i,x,y) in enumerate(spec):
  a,box=detail(i,x,y,230,85)
  l=j%3*466;t=j//3*200
  page.paste(a,(l,t+20));d.text((l,t),i+' '+str(box),fill='black')
 page.save('views/'+name+'.jpg',quality=97)
sheet([('A1',140,410),('A2',818,345),('A3',435,325),('B1',106,177),('B3',353,439),('B4',173,261),('C1',752,276),('C3',310,245),('D1',1014,82),('D3',786,458),('E1',641,90),('E3',660,313)],'slants')
sheet([('A1',620,103),('A2',481,208),('A3',71,74),('A4',1120,287),('B1',993,107),('B3',832,485),('C1',400,102),('C3',912,124),('C4',90,368),('D1',365,331),('D4',713,163),('E2',896,355)],'posts')
sheet([('A2',228,126),('A2',607,126),('A2',875,116),('A2',117,219),('A2',755,262),('A2',215,369),('B4',501,43),('B4',461,128),('B4',136,182),('B4',399,195),('B4',519,253),('B4',839,348),('C3',634,188),('C3',990,194),('C3',537,255)],'counts')
recs=list(csv.DictReader(open('ledger.csv')))
page=Image.new('RGB',(6*202,12*155),'white')
d=ImageDraw.Draw(page)
for j,r in enumerate(recs):
 i=r['id'];x=int(r['approx_x'])-int(rows[i]['x0'])+60;y=int(r['approx_y'])-int(rows[i]['y0'])+60
 a,box=detail(i,x-30,y-50,128,88)
 l=j%6*202;t=j//6*155
 page.paste(a.resize((192,132)),(l,t+16));d.text((l,t),str(j+1)+'   '+i+' '+r['anchor']+r['result']+'  '+r['approx_x'],fill='black')
page.save('views/ledger.jpg',quality=97)
sheet([('C3',1170,375),('B4',991,340),('D3',1160,455),('A4',1120,382),('B1',85,53),('C4',1180,266)],'limits')
