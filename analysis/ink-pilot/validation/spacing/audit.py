from score import *
a=measure(list(csv.DictReader(open('map.csv'))))
pairs=[r for r in a if 'control' in r]
for r in register:
 d=r['id']
 im=Image.open('../'+r['context']).convert('RGB')
 g=ImageDraw.Draw(im)
 x,y=int(r['crop_x0']),int(r['crop_y0'])
 for i,q in enumerate(pairs,1):
  if q['id']!=d:continue
  for p,col in [(q,'red'),(q['control'],'blue')]:
   H=int(p['H'])
   u,v=int(p['mid_x'])-x,int(p['mid_y'])-y
   for edge,side in [('x0',-1),('x1',1)]:
    b=int(p[edge])-x
    g.rectangle((min(b,b+side*H),v+.7*H,max(b,b+side*H),v+1.37*H),outline=col)
   if p is q:g.text((u,v),str(i),anchor='mm',fill=col,stroke_width=1,stroke_fill='white')
 im.crop((160,int(r['y0'])-y-70,1360,int(r['y0'])-y+320)).save('maps/'+d+'audit.jpg',quality=95)
for i,q in enumerate(pairs,1):
 print(i,q['id'],q['track'],q['mid_x'],q['Ldown']+q['Rdown'],q['control']['Ldown']+q['control']['Rdown'],delta(q))
