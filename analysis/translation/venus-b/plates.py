from PIL import Image,ImageDraw
from pathlib import Path
import math,csv
p=Path(__file__).resolve().parent
repo=p.parents[2]
pts={121:[(3072,1312,-75),(3545,854,-12),(4174,1117,36),(4287,1376,75),(4294,1718,110),(4036,2026,143),(3179,1868,-140)],
130:[(6880,1157,-22),(7130,1141,26),(7356,1375,74),(7254,1758,143),(6890,1810,-160),(6699,1577,-109),(6681,1360,-78)]}
def render():
 for scan,targets in pts.items():
  photo=Image.open(next((repo/'images').glob(str(scan)+'_*tif')))
  area={121:(2550,300,4750,2630),130:(5990,450,7890,2350)}[scan]
  context=photo.crop(area)
  context.save(p/f'{scan}-context.jpg',quality=96)
  for j,(x,y,a) in enumerate(targets):
   name=str(scan)+chr(65+j)
   detail=photo.crop((x-250,y-250,x+250,y+250)).rotate(a,resample=Image.Resampling.BICUBIC).crop((90,150,450,350))
   detail.save(p/(name+'.png'))
   im=detail.resize((1440,800))
   d=ImageDraw.Draw(im)
   for xx in range(0,360,10):
    for yy in (0,780):
     d.text((xx*4,yy),str(xx),fill='#103f6b')
     d.line((xx*4,yy,xx*4,yy+22),fill='#103f6b')
   for yy in range(0,200,10):
    for xx in (0,1415):
     d.text((xx,yy*4),str(yy),fill='#103f6b')
     d.line((xx,yy*4,xx+22,yy*4),fill='#103f6b')
   im.save(p/(name+'-grid.jpg'),quality=98)
if __name__=='__main__': render()
# Ordered candidate regions in the upright views, x0 y0 x1 y1. Overlaps are intentional.
items={
'121A':'G64 53 84 83 122;G87? 81 95 103 122;G54? 99 84 133 129;G2 135 94 174 114;G63? 171 70 203 112;G87 199 88 222 112;G64? 224 77 259 113;G75 234 93 273 136',
'121B':'G87 102 95 124 117;G3a 127 61 162 114;G57 158 95 186 116;G54 169 95 210 139',
'121C':'G87 49 69 75 94;G3a? 72 35 123 96;G57 94 76 126 100;G8 130 84 144 106;G9a 146 81 183 116;G57? 202 106 230 133;G799 218 96 266 183',
'121D':'G87 75 92 95 112;G7 62 45 136 110;G2 110 89 156 112;G87 156 88 180 111;G54 153 85 202 126;G64 207 76 237 116;G75 232 97 261 153',
'121E':'G87? 30 88 51 113;G7 30 43 94 106;G57 78 87 111 111;G63 110 61 135 106;G87 157 88 182 112;G296 187 90 207 110;G87 208 87 232 110;G54 205 79 256 132;G64 258 72 284 112;G57 285 91 312 116;G9a 310 70 344 121',
'121F':'G75 59 96 101 153;G3b 89 49 138 114;G87 125 90 154 112;G57 158 87 183 112;G8 185 92 203 111;G8 203 92 217 109;G9a? 218 73 253 111',
'121G':'G75 86 87 132 134;G7 99 36 189 112;G57 147 96 173 116;G8 173 97 187 117;G9a 187 84 218 123',
'130A':'G87 107 102 126 121;G7 104 58 155 116;G57? 139 102 156 117;G54 145 94 175 139;G57 174 97 197 116;G54 171 91 217 149',
'130B':'G75 105 93 126 137;G7 105 52 156 111;G57 136 94 160 110;G63 160 72 178 107;G75 173 87 207 152',
'130C':'G87 80 101 98 116;G63 98 79 126 112;G57 128 96 148 110;G8 150 98 161 110;G8 165 97 175 109;G63 174 75 198 112;G57? 200 96 220 116;G54 177 94 234 137',
'130D':'G75 57 105 76 137;G3b 64 61 99 114;G87 100 96 117 109;G57? 119 89 142 104;G63 142 69 162 100;G5 177 59 207 101;G57 211 84 228 100;G63 228 72 253 103',
'130E':'G87 121 85 134 104;G4 135 51 181 106;G87 179 90 194 105',
'130F':'G87? 118 92 139 108;G63 140 68 158 104;G57 161 88 185 104;G54 175 80 204 132',
'130G':'G87 115 102 130 116;G54? 123 95 146 126;G296 145 96 157 114;G3b 148 69 189 112;G57 174 99 197 115;G54 164 97 215 145'}
def boxes():
 with (p/'boxes.tsv').open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(['view','centre_x','centre_y','ccw_deg','part','candidate','x0','y0','x1','y1','rotated_x0','rotated_y0','rotated_x1','rotated_y1'])
  for name,entries in items.items():
   x,y,a=pts[int(name[:3])][ord(name[-1])-65]
   c=math.cos(math.radians(a));s=math.sin(math.radians(a))
   total=[]
   for n,e in enumerate(entries.split(';'),1):
    g,*coords=e.split();x0,y0,x1,y1=map(int,coords)
    corners=[(x+c*(i-160)-s*(j-100), y+s*(i-160)+c*(j-100)) for i in [x0,x1] for j in [y0,y1]]
    X,Y=zip(*corners)
    b=(math.floor(min(X)),math.floor(min(Y)),math.ceil(max(X)),math.ceil(max(Y)))
    total.append(b)
    w.writerow([name,x,y,a,n,g,*b,x0,y0,x1,y1])
   b=(min(i[0] for i in total),min(i[1] for i in total),max(i[2] for i in total),max(i[3] for i in total))
   w.writerow([name,x,y,a,'all','',*b])
   print(name,*b)
if __name__=='__main__': boxes()
