from PIL import Image
import sys,glob
n=sys.argv[1]
im=Image.open(glob.glob('../../../../../../images/'+n+'_*.tif')[0])
w,h=im.size
l,r,bot,left,right={'183':(115,2688,3230,380,2320),'184':(350,2630,3120,660,2450),'185':(150,2677,3110,420,2440),'186':(300,2590,3080,500,2450)}[n]
with open('notes.md','a') as f:
 for s,box in zip('MBLRF',[(0,1420,r,1740),(0,bot-240,r,bot+100),(l,550,left,bot),(right,550,r,bot),(l,bot,r,h)]):
  a=im.crop(box)
  if s in 'LR':a=a.transpose(Image.Transpose.ROTATE_90)
  a.save(n+s+'.png')
  print(n+s+'.png',*box,file=f)
  if s in 'LRF': a.resize((a.width//2,a.height//2)).save(n+s+'s.png')
