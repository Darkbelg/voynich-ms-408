from plates import *
src={int(t['scan']):t for t in read('sources.csv')}
def crop(s,x,y,X,Y):
 return Image.open(src[s]['local']).crop((x,y,X,Y))
def stack(path,boxes,w,h):
 sh=Image.new('RGB',(w,h*len(boxes)),'white');dr=ImageDraw.Draw(sh)
 for i,(s,x,y,X,Y) in enumerate(boxes):
  p=crop(s,x,y,X,Y);p.thumbnail((w,h-24))
  sh.paste(p,(0,h*i+24));dr.text((5,h*i+3),f'{s}   {x} {y} {X} {Y}',font_size=16,fill='black')
 sh.save(path+'.jpg',quality=97)
if __name__=='__main__':
 stack('upper',[(187,145,98,2530,480),(188,245,80,2540,390),(189,130,100,2530,408),(190,310,88,2540,370)],1620,280)
 stack('lower',[(187,163,2820,2520,3340),(188,255,2620,2530,3220),(189,152,3040,2510,3460),(190,330,3030,2520,3440)],1440,345)
