from prepare import *
import math,csv
def strips(i,tab,outname):
 a=load(i); out=Image.new('RGB',(640,132*len(tab)),'white');d=ImageDraw.Draw(out)
 for j,(id,x,y,u,v) in enumerate(tab):
  mx=(x+u)/2;my=(y+v)/2
  ang=math.degrees(math.atan2(v-y,u-x))
  strip=a.crop((mx-425,my-425,mx+425,my+425)).rotate(ang,resample=Image.Resampling.BICUBIC).crop((150,359,700,491))
  out.paste(strip,(90,132*j));d.text((3,132*j+45),id,fill='black',font_size=21)
 out.save('views/'+outname+'.jpg',quality=98)
 with open(outname+'.csv','w') as f:
  w=csv.writer(f);w.writerow(['id','x1','y1','x2','y2']);w.writerows(tab)
# rows start at the star end or at nearby writing, rotate for local comparison only
strips(123,[('1',4968,1320,5165,1422),('2a',6376,1007,6458,787),('2b',6207,1344,6305,1137),('3a',6579,2149,6390,2061),('3b',6928,2137,6663,2015),('3c',6729,2453,6490,2340),('4a',5595,2255,5712,2032),('4b',5459,2514,5359,2770),('4c',5204,2542,5383,2340),('4d',5521,2753,5642,2474)],'sparse')
strips(123,[('L19',370,1878,527,1886),('M38',2770,1911,2992,1879),('L8',1560,1334,1865,1322),('M17',3809,1400,4118,1371),('L5',913,1144,1112,1194),('M13',3272,1280,3486,1265),('L28',495,2444,713,2393),('M7',3119,1097,3368,1136)],'nearest')
# 124 middle, nearest text on either side of four single stars
strips(124,[(n,*(round(3510+x/.6) if j%2==0 else round(700+x/.6) for j,x in enumerate(v))) for n,v in [
 ('NW-in',(500,450,358,354)),('NW-out',(358,354,260,260)),
 ('NE-in',(776,459,880,340)),('NE-out',(880,340,960,241)),
 ('SE-in',(820,705,935,795)),('SE-out',(935,795,1063,924)),
 ('SW-in',(536,755,470,905)),('SW-out',(470,905,410,1040))]],'singles')
