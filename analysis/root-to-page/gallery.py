from PIL import Image,ImageDraw,ImageFont
import json,sys
data=json.load(open('key.json'))
codes={v['id']:k for k,v in data.items()}
codes.update({v['folio']:k for k,v in data.items() if k.startswith('Y')})
def sheet(ids,name,w=345,h=395,c=4):
 im=Image.new('RGB',(c*w,h*((len(ids)+c-1)//c)),'#ddd')
 d=ImageDraw.Draw(im)
 for i,a in enumerate(ids):
  b=Image.open('crops/'+codes[a]+'.jpg');b.thumbnail((w-3,h-23))
  x=i%c*w;y=i//c*h;im.paste(b,(x+(w-b.width)//2,y+22));d.text((x+3,y),a,fill='black',font=ImageFont.truetype('/System/Library/Fonts/Monaco.ttf',17))
 im.save(name,quality=91)
if __name__=='__main__':sheet(sys.argv[2:],sys.argv[1])
