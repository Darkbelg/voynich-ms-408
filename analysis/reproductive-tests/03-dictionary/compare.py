from packets import page,Image,ImageDraw
import csv
rows=[
 (136,585,1388,752,1460),(139,1980,495,2180,580),(136,790,1417,958,1485),(151,493,2059,715,2155),
 (136,1207,1488,1401,1565),(140,985,152,1144,260),(153,1405,412,1517,495),(153,1668,401,1810,487),
 (153,1896,412,2034,491),(153,246,810,376,960),(151,882,2092,1082,2169),(151,1168,2047,1341,2116)]
out=Image.new('RGB',(1530,4*330),'#eee')
with open('details.csv','w') as f:
 w=csv.writer(f); w.writerow('detail scan x0 y0 x1 y1'.split())
 for i,(n,*a) in enumerate(rows):
  im=page(n).crop(a);im=im.resize((im.width*2,im.height*2))
  x=i%3*510;y=i//3*330
  out.paste(im,(x+35,y+(330-im.height)//2));ImageDraw.Draw(out).text((x+3,y+10),str(i+1),'black',font_size=21)
  w.writerow([i+1,n,*a])
out.save('details.png')
