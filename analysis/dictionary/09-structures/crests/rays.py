from collect import *
R=C/'rays'
def make():
 raw=json.loads((C/'initial.js').read_text().split('=',1)[1].split(';')[0])
 jobs=[r for r in raw if r[4]in ('BN1-','BN2-')and r[7]in ('BRDK','BPDK') or r[0]in (10406,10415)]
 last=None;rows=[]
 for j,r in enumerate(jobs):
  i,n,k=r[:3];o=j%20;s=j//20+1
  if last!=n:
   with Image.open(D/pages[n-1]['file'])as inp:im=np.asarray(inp.convert('RGB'))
   last=n
  if o==0:
   canvas=Image.new('RGB',(1260,1920),'#faf7f0')
   pen=ImageDraw.Draw(canvas)
  b=boxes[n,k].copy()
  if i in (10406,10415):b['turn']=90
  w,h=size(b);scale=min(1.,520/w,142/h)
  x=26+630*(o//10);y=2+192*(o%10)
  canvas.paste(tile(im,b,w,h,scale),(x,y))
  pen.text((x-21,y+86),str(o+1),fill='#172418')
  for u in (-1,1):
   for v in (-1,1):
    a=x+300+u*(round(w*scale/2)+2);t=y+94+v*(round(h*scale/2)+2)
    pen.line([(a-7*u,t),(a,t),(a,t-7*v)],fill='#ce1111',width=2)
  rows.append(dict(sheet=s,item=o+1,id=i,scan=n,box=k,section=layout(n),kind=r[11],original=save(b['b']),turn=b.get('turn',r[12]),profile=r[7],interior=r[4],link=f'../../index.html#bar/{i}'))
  if o==19 or j==len(jobs)-1:canvas.save(R/f'sheets/{s}.jpg',quality=97,subsampling=0)
 write('rays/key.csv',rows)
if __name__=='__main__':make()
