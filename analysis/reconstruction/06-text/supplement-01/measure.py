from compare import *
def gaps(a,x,y,X,Y,threshold):
 g=np.array(a.crop((x,y,X,Y)).convert('L'))
 blank=(g>=threshold).all(axis=0)
 return [(x+int(i),x+int(j)) for i,j in np.where(np.diff(np.r_[False,blank,False].astype(int)))[0].reshape(-1,2) if j-i>=8 and i and j<X-x]
if __name__=='__main__':
 for i,s in enumerate(safe):
  lo,hi=safe[s];y=ys[s][6];x=start[s]-80
  im=Image.open('plates/%d-500.png'%s) if y>590 else Image.open('plates/%d-100.png'%s)
  y0=500 if y>590 else 100
  a=im.crop((50+x-lo,24+y-82-y0,50+x-lo+730,24+y+74-y0))
  k=i%6
  if not k:sheet=Image.new('RGB',(740,6*190),'white')
  sheet.paste(a,(0,k*190+25));d=ImageDraw.Draw(sheet)
  d.text((0,k*190),f'{s} y{y}',fill='black',font_size=14)
  for u in range(100,731,50):d.text((u,k*190+7),str(x+u),fill='black',font_size=14,anchor='mt')
  print(s,y,*(f'{x+i}-{x+j}' for i,j in gaps(a,0,73,730,93,155) if j-i>=12))
  for v in [73,93]:d.line((0,k*190+25+v,10,k*190+25+v),fill='red')
  if k==5 or s==205:sheet.crop((0,0,740,(k+1)*190)).save(f'gap-{i//6}.png')
# x through an apparent opening, y through low forms on both sides. Spatial row 7.
choices={183:(600,563),184:(794,592),185:(620,657),186:(662,609),191:(789,603),192:(696,527),193:(571,592),194:(818,646),195:(673,535),196:(1039,547),197:(482,629),198:(1250,643),199:(348,585),200:(738,608),201:(731,623),202:(831,663),203:(494,618),204:(769,640),205:(641,594)}
def intervals(s,x,y):
 lo,hi=safe[s]
 w=500 if y>590 else 100
 a=Image.open(f'plates/{s}-{w}.png').crop((50,24,50+hi-lo,624))
 for t in (125,145,152,162,172):
  g=gaps(a,x-lo-65,y-w-10,x-lo+65,y-w+10,t)
  p=[(i+lo,j+lo) for i,j in g if i+lo<=x<j+lo]
  yield p[0] if p else ('','')
if __name__=='__main__':
 with open('lead-gaps.csv','w') as f:
  wr=csv.writer(f);wr.writerow('scan row target_x y0 y1 threshold x0 x1 clear_columns side location'.split())
  for i,(s,(x,y)) in enumerate(choices.items()):
   vals=list(intervals(s,x,y));print(s,vals)
   for t,(l,r) in zip((125,145,152,162,172),vals):
    wr.writerow([s,7,x,y-10,y+10,t,l,r,r-l if l else '', 'preceding right cluster',f'gap-{i//6}.png#{i%6+1}'])
