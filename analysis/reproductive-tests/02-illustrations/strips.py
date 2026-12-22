from overview import *
def ink(n,b):
 return Image.open('../../../'+rows[n]['file']).crop(b).convert('RGB')
examples=[(141,(1988,2620,2224,2737)),(154,(2440,2365,2650,2479)),(141,(1710,1905,2040,2035)),(154,(2480,1723,2675,1806)),(136,(1510,1438,1638,1556)),(141,(2052,1905,2285,2035)),(154,(2460,1799,2725,1870)),(153,(1661,389,1818,490)),(153,(1890,390,2070,497))]
out=Image.new('RGB',(1080,505),'#f4f3ef');d=ImageDraw.Draw(out)
for i,(k,b) in enumerate(examples):
 im=ink(k,b);x=i%3*360;y=i//3*165
 out.paste(im,(x+(360-im.width)//2,y+8))
 d.text((x+154,y+140),'Ref' if not i else str(i),fill='black',font=ImageFont.load_default(size=17))
out.save('plates/strips.png')
