from panels import *
M=T/'match'
images=[(20,390,793,1850,1480),(60,710,440,2170,1500),(98,630,1170,2490,1840),(124,5510,1840,6900,2900),(156,3060,240,4500,1350),(3,490,2360,1850,3000)]
def context(targets,folder):
 with open(folder/'context.csv','w')as f:
  w=csv.writer(f);w.writerow('panel scan x0 y0 x1 y1 label source yale'.split())
  for i,(n,x,y,a,b) in enumerate(targets,1):
   p=pages[n-1]
   a=min(a,p['w']);b=min(b,p['h'])
   with Image.open(D/p['file'])as inp:inp.crop((x,y,a,b)).convert('RGB').save(folder/f'page{i}.png')
   w.writerow([i,n,x,y,a,b,p['label'],('../' if folder==T else '../../')+p['file'],p['url']])
if __name__=='__main__':context(images,T)
def passages():
 context([(190,865,1490,2500,2140),(203,696,1960,2395,2570),(139,330,1900,2010,2550),(184,515,60,2200,760),(153,1270,810,2900,1530)],M)
if __name__=='__main__':passages()
def shared():
 context([(143,1310,855,2610,1430),(137,1150,1440,2450,2020)],T/'same')
if __name__=='__main__':shared()
def errors():
 context([(138,1020,93,2600,850),(135,375,2130,2050,3060)],T/'angle')
if __name__=='__main__':errors()
if __name__=='__main__':
 with Image.open(T/'angle/page2.png')as im:
  for i,x in enumerate((0,665)):
   im.crop((x,457,x+720,743)).resize((1440,572)).save(T/f'angle/row{i}.png')
