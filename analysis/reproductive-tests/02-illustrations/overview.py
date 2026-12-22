from PIL import Image,ImageDraw,ImageFont
import csv,glob
rows={int(r['order']):r for r in csv.DictReader(open('../../../index.csv'))}
def sheet(name,pairs,n,w,h):
 canvas=Image.new('RGB',(w*n,(h+32)*((len(pairs)+n-1)//n)), '#f2efe9')
 d=ImageDraw.Draw(canvas)
 for i,(l,p) in enumerate(pairs):
  x=i%n*w;y=i//n*(h+32)
  im=Image.open(p);im.thumbnail((w-6,h))
  canvas.paste(im,(x+(w-im.width)//2,y))
  d.text((x+12,y+h+3),l,fill='#23272b',font=ImageFont.load_default(size=17))
 canvas.save('plates/'+name+'.jpg',quality=92)
if __name__=='__main__':
 for name,ids,n,w,h in [('rings',range(126,135),3,620,450),('pools',range(135,155),5,365,475)]:
  sheet(name,[(str(k)+'   f'+rows[k]['yale_label'],'../../../'+rows[k]['file']) for k in ids],n,w,h)
 sheet('costume',[(p.split('/')[-1],p) for p in sorted(glob.glob('../../headwear/originals/*jpg'))],4,315,285)
