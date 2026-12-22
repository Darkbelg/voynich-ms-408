"""Run here, using only existing images. Boxes in source raster pixels."""
from pairs import *
import numpy as np
from pathlib import Path
from functools import lru_cache
def source(k):
 if type(k)==int:return '../../../'+rows[k]['file']
 if k.startswith('P'):return 'originals/p%03d-2000.jpg'%int(k[1:])
 if k.startswith('V'):return v(int(k[1:]))
 if k.startswith('M'):return m(int(k[1:]))
 return k
@lru_cache(2)
def rgb(p):return Image.open(p).convert('RGB')
log=[]
def card(k,box,title):return (source(k),box,title)
def plate(name,items,n,w,h):
 canvas=Image.new('RGB',(n*(w+16)+16,((len(items)+n-1)//n)*(h+53)+14),'#f4f1eb')
 d=ImageDraw.Draw(canvas)
 for i,(p,b,title) in enumerate(items):
  im=rgb(p);b=b or (0,0,*im.size);assert b[2]<=im.width and b[3]<=im.height
  crop=im.crop(b); s=min(w/crop.width,h/crop.height)
  crop=crop.resize((round(crop.width*s),round(crop.height*s)),Image.Resampling.LANCZOS)
  x=16+(i%n)*(w+16);y=14+(i//n)*(h+53)
  canvas.paste(crop,(x+(w-crop.width)//2,y+(h-crop.height)//2))
  d.text((x+3,y+h+8),title,font=ImageFont.load_default(size=min(22,w//18)),fill='#202d34')
  log.append([name,i+1,title,p,*b])
 canvas.save('plates/'+name+'.jpg',quality=96,subsampling=0)
C=card
plate('paired',[C(141,(1100,970,2360,3500),'MS 408   /   78r     7 above 8'),C(154,(1320,230,2720,2850),'MS 408   /   84v     7 above 8'),C(147,(45,180,2160,3350),'MS 408   /   81r     7 above 6')],3,544,1000)
plate('curls',[C(141,(1810,2460,2310,2810),'78r   /   by lower pool'),C(154,(2300,1670,2740,2040),'84v   /   by lower pool'),C(145,(486,70,1130,460),'80r   /   above the figures')],3,470,315)
plate('poses',[C(141,(1330,1565,2090,1945),'78r   /   three reclining'),C(154,(1920,645,2450,1050),'84v   /   upper pair'),C(154,(1920,2110,2450,2520),'84v   /   lower pair')],3,460,295)
plate('faces',[C(136,(655,1460,840,1660),'75v   /   second head'),C(153,(1820,1620,2010,1810),'84r   /   leaning over red'),C(132,(1550,555,1730,735),'72v   /   by star'),C(129,(1720,740,1930,934),'71r   /   in red'),C('P92',(1130,725,1310,922),'Pal. lat. 1726   /   44v'),C('P101',(866,906,1160,1192),'Pal. lat. 1726   /   49r'),C('german/originals/judith.jpg',(1810,3450,2290,3940),'Ludwig XV 9   /   61v'),C('german/originals/debate.jpg',(990,1100,1600,1880),'Ludwig XV 9   /   213v')],4,315,309)
plate('bodies',[C(132,(1200,520,1920,1090),'72v   /   star holders'),C(145,(265,78,1000,590),'80r   /   marginal figures'),C(147,(1240,210,2000,815),'81r   /   blue across thighs'),C('P92',(815,545,1600,1480),'Pal. lat. 1726   /   44v'),C('P97',(550,300,1630,1940),'Pal. lat. 1726   /   47r'),C('V4',(200,636,879,1070),'BH 838   /   4r')],3,490,458)
plate('dress',[C(129,(1510,660,2070,1180),'71r   /   roll and striped bodice'),C(130,(4830,1110,5360,1660),'72r   /   facing pair'),C('../../headwear/originals/fit-01.jpg',(0,355,868,1021),'BnF fr. 607   /   31v'),C('P87',(602,558,1470,1570),'Pal. lat. 1726   /   42r'),C('P101',(531,720,1460,2090),'Pal. lat. 1726   /   49r'),C('originals/m785.009r.jpg',(30,242,443,468),'M.785   /   9r, middle')],3,440,378)
plate('jars',[C(153,(650,1710,1030,2020),'84r   /   middle, left'),C(153,(1810,1610,2110,1960),'84r   /   middle, right'),C(153,(765,2800,1150,3210),'84r   /   bottom'),C('originals/g74.004ra.jpg',(34,367,332,564),'G.74   /   4r   Bulla'),C('V3',(260,675,900,1280),'BH 838   /   3r   Sudatorium'),C('V5',(402,590,908,1132),'BH 838   /   5r   Bulla')],3,460,404)
plate('copies',[C('M3',(62,72,296,430),'G.74   /   3r'),C('V4',(140,200,920,1280),'BH 838   /   4r'),C('M4',(62,67,296,440),'G.74   /   4r'),C('V5',(139,200,915,1280),'BH 838   /   5r'),C('M11',(67,76,290,450),'G.74   /   11r'),C('V12',(129,206,911,1290),'BH 838   /   12r'),C('M12',(55,78,294,445),'G.74   /   12r'),C('V13',(136,210,915,1290),'BH 838   /   13r')],4,365,520)
plate('registers',[C(136,(320,1180,2340,2040),'75v   /   ten heads, ten narrow descents'),C(153,(55,70,2470,910),'84r   /   twelve heads, seven descents'),C(148,(990,2050,2670,2960),'81v   /   eight above eight, no individual descents')],1,1560,645)
plate('gem',[C(130,(4000,300,6070,2800),'MS 408   /   scan 130, Gemini'),C('originals/m785.009r.jpg',None,'M.785   /   Gemini I'),C('originals/m785.009v.jpg',None,'M.785   /   Gemini II'),C('originals/m785.010r.jpg',None,'M.785   /   Gemini III')],4,405,565)
plate('hare',[C('originals/m785.009r.jpg',(309,500,451,657),'9r    /    caput leporis ...'),C('originals/m785.009v.jpg',(414,501,557,658),'9v    /    pectus leporis'),C('originals/m785.010r.jpg',(130,423,273,580),'10r    /    pes leporis')],3,385,385)
plate('styles',[C(142,(952,1330,2695,2100),'78v   /   three then six over a stepped base'),C(140,(480,140,2700,732),'77v   /   one, two, one contacts with the ends'),C(153,(239,1580,2170,2070),'84r   /   the complete middle row')],1,1510,505)
plate('arcades',[C(142,(1010,1390,1870,2070),'MS 408   /   78v, at the step'),C('M10',(117,323,246,440),'G.74   /   10r, Calatura'),C('V11',(235,680,911,1270),'BH 838   /   11r, Calatura'),C('M11',(72,292,248,442),'G.74   /   11r, Subvenit'),C('originals/g74.003ra.jpg',(45,339,346,567),'G.74   /   3r, Sulphatura'),C('V4',(258,753,878,1216),'BH 838   /   4r, Sulphatara')],3,454,367)
with open('crops.csv','w') as f:
 w=csv.writer(f);w.writerow(['plate','tile','caption','original','left','top','right_excl','bottom_excl']);w.writerows(log)
