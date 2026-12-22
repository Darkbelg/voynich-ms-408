from PIL import Image,ImageDraw
import csv
rows={r['id'][1]:r for r in csv.DictReader(open('windows.csv'))}
a=[('2',1910,601),('2',1500,602),('2',1275,680),('2',1250,750),('6',1090,423),('6',775,434),('7',478,2295),('7',690,2308),('8',550,108),('8',1090,185),('8',980,242),('8',784,247),('2',1710,583),('2',1710,646),('7',780,2237),('7',1390,2270)]
out=Image.new('RGB',(1400,8*290),'white')
for i,(k,x,y) in enumerate(a):
 r=rows[k]
 image=Image.open('inputs/R'+k+'.png')
 X=x-int(r['cx']);Y=y-int(r['cy'])
 u=i%2*700;v=i//2*290
 out.paste(image.crop((X,Y,X+166,Y+66)).resize((664,264)),(u,v+23))
 d=ImageDraw.Draw(out)
 for m in range(0,166,10):
  d.text((u+m*4,v+4),str(x+m),fill='black')
  d.line((u+m*4,v+15,u+m*4,v+22),fill='black')
 for m in range(0,66,10):d.text((u+664,v+22+m*4),str(y+m),fill='black')
out.save('review/extra.png')
