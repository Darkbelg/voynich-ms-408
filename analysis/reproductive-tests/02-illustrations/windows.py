from pairs import *
def yale(k,box):
 return Image.open('../../../'+rows[k]['file']).crop(box).convert('RGB')
for k,b,n in [(136,(270,954,2370,2060),'75v'),(153,(55,70,2470,910),'84r'),(141,(1090,1090,2370,3520),'78r'),(154,(1310,305,2660,2720),'84v'),(130,(4340,980,5500,2310),'gemini')]:
 yale(k,b).save('plates/'+n+'.png')

im=Image.open('plates/84r.png')
p=ImageDraw.Draw(im)
for x0,x1,y in [(0,330,480),(330,555,379),(555,617,541),(617,891,401),(891,1180,423),(1180,1520,430),(1520,1780,415),(1780,2120,414),(2120,2415,406)]:
 p.rectangle((x0,y,x1,910),fill='#eae6de')
im.crop((0,160,2415,550)).save('plates/blind.png')
