from prepare import *
safe={187:(155,2540,165,3260),188:(235,2550,85,3200),189:(138,2520,148,3400),190:(320,2550,120,3400)}
if __name__=='__main__':
 for r in read('sources.csv'):
  s=int(r['scan']);a,b,c,d=safe[s];im=Image.open(r['local'])
  pic=im.crop((a,c,b,d))
  if s==188:
   pic.paste('white',(0,0,1100-a,161-c))
   pic.paste('white',(1100-a,0,1750-a,142-c))
  pic.resize((pic.width//2,pic.height//2)).save(f'plates/{s}-face.jpg',quality=95)
  for y in range(c,d,420):
   Y=min(d,y+630)
   w=b-a;h=Y-y
   sheet=Image.new('RGB',(w+100,h+48),'white');sheet.paste(pic.crop((0,y-c,w,Y-c)),(50,24))
   dr=ImageDraw.Draw(sheet)
   for x in range(((a+49)//50)*50,b,50):
    for v in (1,h+27):dr.text((x-a+50,v),str(x),fill='black' if x%100==0 else 'gray',anchor='mt',font_size=14)
   for v in range(y,Y,25):
    for x in (4,w+56):dr.text((x,v-y+24),str(v),fill='black',font_size=15,anchor='lm')
   sheet.save(f'plates/{s}-{y}.png',compress_level=1)
 write('plates.csv','scan x0 x1 y0 y1 native_y_starts',[[s,a,b,c,d,' '.join(map(str,range(c,d,420)))] for s,(a,b,c,d) in safe.items()])
