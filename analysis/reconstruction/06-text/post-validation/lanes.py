from lead import *
def lanes():
 for i,s in enumerate(S):
  a,b,c,d=safe[s]
  x=860 if s<190 else 950
  v=Image.new('RGB',(475,1750),'white')
  pic=crop(s,a,c,x,d)
  v.paste(pic.resize((pic.width//2,pic.height//2)),(60,c//2))
  dr=ImageDraw.Draw(v)
  dr.text((90,6),str(s),font_size=21,fill='black')
  for y in range(150,3400,50):
   dr.text((5,y//2),str(y),font_size=14,anchor='lm',fill='black')
   dr.line((43,y//2,60,y//2),fill='blue')
  if i%2==0:sh=Image.new('RGB',(950,1750),'white')
  sh.paste(v,(475*(i%2),0))
  if i%2==1:sh.save(f'lane-{s}.jpg',quality=96)
if __name__=='__main__':lanes()
