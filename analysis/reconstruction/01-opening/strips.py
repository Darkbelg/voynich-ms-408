from prepare import *
strips=[]
for s in sorted(dev-{1,2}):
 i=(s-1)//12*2+1
 starts=[]
 for j in (i,i+1):
  a=[r for r in csv.DictReader(open(f'r{j:02}/spans.tsv'),delimiter='\t') if int(r['scan'])==s and r['line'] in ['A','top']]
  starts.append((int(a[0]['x0']),int(a[0]['y0'])))
 x=min(t[0] for t in starts)//50*50
 y=max(t[1] for t in starts)//50*50
 strips.append((s,x,y))
with open('strips.csv','w') as f:
 w=writer(f,'scan x y');w.writerows(strips)
for i in range(5):
 o=Image.new('RGB',(1200,1150),'white');d=ImageDraw.Draw(o)
 for j,(s,x,y) in enumerate(strips[i*10:i*10+10]):
  a=j%2*600;b=j//2*230
  im=Image.open(root/index[s]['file']).crop((x,y,x+550,y+205));o.paste(im,(a,b+22))
  d.text((a,b),f'{s} @ {x} {y}',fill='black')
  for k in range(100,550,100):d.text((a+k,b+6),str(k),fill='black');d.line((a+k,b+16,a+k,b+24),fill='red')
  for k in range(0,205,25):d.text((a+550,b+16+k),str(k),fill='black')
 o.save(f'context/runs{i}.jpg',quality=95)
o=Image.new('RGB',(600,1380),'white');d=ImageDraw.Draw(o)
for j,(s,x,y) in enumerate(r for r in strips if r[0] in (17,18,28,35,40,47)):
 y+=100;b=j*230
 im=Image.open(root/index[s]['file']).crop((x,y,x+550,y+205));o.paste(im,(0,b+22))
 d.text((0,b),f'{s} @ {x} {y}',fill='black')
 for k in range(100,550,100):d.text((k,b+6),str(k),fill='black');d.line((k,b+16,k,b+24),fill='red')
 for k in range(0,205,25):d.text((550,b+16+k),str(k),fill='black')
o.save('context/runs5.jpg',quality=95)
