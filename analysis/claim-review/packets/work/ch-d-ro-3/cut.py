import sys
from PIL import Image
P='./analysis/manuscript-shelf/pages/cpp_10a_135/'
rows=[('p-011.jpg',(224,1200,1204,1330)),('p-012.jpg',(190,1170,1170,1270)),('p-014.jpg',(200,1450,1165,1535)),('p-016.jpg',(200,480,1175,570)),('p-018.jpg',(165,290,1190,370)),('p-021.jpg',(225,960,1262,1140)),('p-013.jpg',(200,200,1210,450))]
ims=[Image.open(P+a).crop(b) for a,b in rows]
ims=[i.resize((i.width*2,i.height*2),3) for i in ims]
W=max(i.width for i in ims);H=sum(i.height+15 for i in ims)
s=Image.new('RGB',(W,H),'white');y=0
for i in ims: s.paste(i,(0,y));y+=i.height+15
s.save('packets/work/ch-d-ro-3/latin.jpg',quality=88);print(s.size)
