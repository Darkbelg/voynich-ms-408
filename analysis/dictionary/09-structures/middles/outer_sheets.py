from assemble import *
U=M/'outer'
def make():
 tasks=[r for r in table(M/'observations.csv') if not r['profile']]
 key=[];last=None
 for i,r in enumerate(tasks):
  j=i//24+1;k=i%24
  if not k:
   pic=Image.new('RGB',(1016,1656),'#f8f6ef')
   pen=ImageDraw.Draw(pic)
  if last!=r['sheet']:
   im=Image.open(M/f"sheets/{r['sheet']}.jpg");last=r['sheet']
  a=int(r['item'])-1;x=a//12*508+28;y=a%12*138+2
  l=k//12*508+28;t=k%12*138+2
  pic.paste(im.crop((x,y,x+476,y+134)),(l,t))
  pen.text((l-24,t+60),str(k+1),fill='#171a15')
  key.append(dict(sheet=j,item=k+1,id=r['id'],scan=r['scan'],box=r['box'],original=r['original'],link='../'+r['local']))
  if k==23 or i+1==len(tasks):pic.save(U/f'sheets/{j}.png')
 dump('outer/key.csv',key)
 print(len(tasks),j,k+1)
if __name__=='__main__':make()
