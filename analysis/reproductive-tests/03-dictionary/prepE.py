"""f73r clockwise from twelve o'clock, outer band between the two outer text rings.
Vertices are in the unrotated E-context frame. Polygon boxes in CSV are
half-open, in full scan coordinates. Angles are counterclockwise in degrees.
"""
from packets import page, Image, ImageDraw
import csv
import random

context = (1120,650,2330,2780)
# [rotation, outline] for each clockwise gap after a figure
ink = [
 (13,[(205,287),(307,287),(378,343),(348,407),(196,364)]),
 (33,[(451,411),(494,389),(544,391),(583,444),(602,474),(587,524),(559,511),(441,440)]),
 (54,[(665,571),(777,573),(779,640),(751,693),(677,684),(657,602)]),
 (74,[(853,807),(935,833),(895,953),(825,950),(823,845),(827,814)]),
 (96,[(888,1085),(942,1153),(865,1275),(774,1263),(815,1161),(823,1100),(856,1097)]),
 (127,[(773,1428),(820,1451),(787,1524),(715,1586),(660,1557),(724,1470)]),
 (151,[(572,1635),(578,1702),(517,1759),(452,1749),(432,1712),(517,1664)]),
 (175,[(309,1864),(93,1870),(72,1770),(294,1765)])
]
figures = [
 (3,[(24,179),(63,124),(176,120),(181,171),(195,165),(225,105),(340,119),(324,213),(258,234),(189,306),(160,454),(8,466),(50,312),(23,294),(23,228)]),
 (24,[(257,267),(429,238),(468,196),(551,206),(570,267),(524,324),(493,357),(546,333),(598,236),(682,272),(674,381),(583,372),(495,391),(454,399),(420,519),(321,484),(315,419),(350,408),(379,343),(305,283)]),
 (45,[(494,572),(524,511),(541,481),(557,491),(588,516),(603,470),(581,443),(596,431),(667,382),(716,353),(800,382),(782,452),(837,427),(906,475),(867,569),(770,562),(674,565),(607,626),(583,630)]),
 (68,[(642,699),(696,689),(757,693),(814,697),(855,665),(985,669),(1022,702),(1003,761),(943,789),(972,805),(1042,790),(1062,881),(1004,915),(946,873),(940,838),(865,810),(822,807),(820,862),(731,920)]),
 (90,[(762,956),(900,969),(980,979),(1087,1022),(1076,1121),(1058,1136),(1092,1176),(1064,1254),(969,1237),(951,1153),(908,1109),(899,1081),(865,1096),(839,1115),(765,1103)]),
 (115,[(732,1282),(850,1283),(918,1308),(984,1416),(1018,1518),(957,1521),(924,1493),(914,1523),(971,1563),(923,1645),(837,1652),(825,1566),(864,1518),(820,1450),(771,1427),(736,1446),(672,1423)]),
 (137,[(537,1602),(608,1515),(666,1560),(708,1592),(764,1561),(787,1544),(805,1580),(743,1642),(731,1716),(774,1784),(703,1839),(640,1787),(627,1823),(660,1867),(593,1932),(526,1886),(554,1792),(573,1785),(581,1701),(575,1632),(546,1640)]),
 (164,[(317,1720),(393,1684),(444,1761),(473,1864),(397,1928),(439,1999),(323,2018),(273,1985),(240,1997),(153,2044),(39,2039),(72,1960),(133,1909),(225,1938),(304,1875),(332,1790)])
]

def crop(photo,spec):
 angle,poly = spec
 mask = Image.new("L",photo.size,0)
 ImageDraw.Draw(mask).polygon(poly,fill=255)
 box = mask.getbbox()
 result = Image.new('RGB',photo.size,'#ddd')
 result.paste(photo,mask=mask)
 turned = result.crop(box).rotate(angle,Image.Resampling.BICUBIC,expand=True,fillcolor='#ddd')
 bounds = mask.crop(box).rotate(angle,expand=True).getbbox()
 return turned.crop(bounds), [v+context[i%2] for i,v in enumerate(box)]

def main():
 photo=page(133).crop(context).convert('RGB')
 photo.save("E-context.png")
 order=list(range(8))
 random.Random(133).shuffle(order)
 sheet=Image.new('RGB',(1100,1400),'#ddd')
 pic=Image.new('RGB',(2040,920),'#ddd')
 with open('E-locations.csv','w',newline='') as f:
  w=csv.writer(f)
  w.writerow('card scan folio place direction alternative ink_x0 ink_y0 ink_x1 ink_y1 ink_deg_ccw figure_x0 figure_y0 figure_x1 figure_y1 figure_deg_ccw context_x0 context_y0 context_x1 context_y1'.split())
  for i,j in enumerate(order):
   label,ib=crop(photo,ink[j])
   figure,fb=crop(photo,figures[j])
   card='E'+str(i+1)
   w.writerow([card,133,'f73r',j+1,'gap clockwise of figure',j+2 if j<7 else 'next clockwise outside sample',*ib,ink[j][0],*fb,figures[j][0],*context])
   label=label.resize((label.width*2,label.height*2),Image.Resampling.BICUBIC)
   x,y=i%2*550,i//2*350
   assert label.width < 550 and label.height < 350
   sheet.paste(label,(x+(550-label.width)//2,y+(350-label.height)//2))
   ImageDraw.Draw(sheet).text((x+10,y+8),card,'black',font_size=22)
   x,y=j%4*510,j//4*460
   assert figure.width < 510 and figure.height < 460
   pic.paste(figure,(x+(510-figure.width)//2,y+(460-figure.height)//2))
   ImageDraw.Draw(pic).text((x+10,y+8),str(j+1),'black',font_size=22)
 sheet.save('E-ink.png')
 pic.save('E-picture.png')

if __name__=='__main__':
 main()
