import math,glob
from PIL import Image,ImageDraw

im=Image.open(glob.glob('./images/121_*.tif')[0]).convert('RGB')
F=[(737,264,38),(1006,290,40),(1243,472,38),(1341,707,33),(1322,970,48),(1092,1238,38),(855,1320,37),(616,1282,42),(378,1085,42),(296,858,37),(321,641,31),(486,386,37)]
cx,cy=820,790
S=300; sheet=Image.new('RGB',(S*6,S*2),'white')
for i,(x,y,r) in enumerate(F):
    a=math.degrees(math.atan2(x-cx,cy-y)) # clockwise from up
    X,Y=x+2850,y+696
    c=im.crop((X-90,Y-90,X+90,Y+90)).resize((720,720),Image.LANCZOS).rotate(a,resample=Image.BICUBIC,fillcolor=(255,255,255))
    c=c.crop((160,160,560,560)).resize((S,S))
    ImageDraw.Draw(c).text((5,5),str(i+1),fill=(0,0,255))
    sheet.paste(c,((i%6)*S,(i//6)*S))
sheet.save('faces.jpg',quality=93)
