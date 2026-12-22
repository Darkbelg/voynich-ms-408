from PIL import Image
from pathlib import Path
here=Path(__file__).resolve().parent
for n,box in [(190,(250,2960,2500,3460)),(145,(0,0,2590,813)),(9,(140,1280,1930,1770)),(149,(430,2120,2140,2630))]:
    img=Image.open(next((here.parents[2]/'images').glob('%03d_*.tif'%n)))
    img.crop(box).save(here/f'{n}.png')
a=Image.open(here/'190.png')
b=Image.new('RGB',(1400,800),'white')
for n,(x,y) in enumerate([(2330,3135),(835,3185),(1080,3180),(1610,3210),(1990,3220),(788,3242)]):
 x-=250;y-=2960
 b.paste(a.crop((x-112,y-44,x+112,y+44)).resize((672,264)),(n%2*700,n//2*266))
b.save(here/'detail.png')
for n,box in [(83,(390,1510,2000,1990)),(193,(650,2480,2400,2900))]:
    img=Image.open(next((here.parents[2]/'images').glob('%03d_*.tif'%n)))
    img.crop(box).save(here/f'{n}.png')
for i,(p,b) in enumerate([('cpp_10a_131/p-033',(421,1110,1302,1396)),('ljs236/p-087',(796,324,1561,538))]):
    img=Image.open(here.parents[1]/'manuscript-shelf/pages'/(p+'.jpg'))
    c=img.crop(b)
    c.resize((c.width*2,c.height*2)).save(here/f'v{i}.png')
for n,box,label in [(199,(215,1030,2130,1430),'199a'),(199,(280,2950,1910,3310),'199b'),(200,(270,1990,2490,2410),'200')]:
    img=Image.open(next((here.parents[2]/'images').glob('%03d_*.tif'%n)))
    img.crop(box).save(here/f'{label}.png')
for label,box in [('199a',(275,130,1430,248)),('199b',(372,113,1347,235)),('200',(200,150,1690,310))]:
    img=Image.open(here/f'{label}.png').crop(box)
    img.resize((img.width*2,img.height*2)).save(here/f'{label}-detail.png')
