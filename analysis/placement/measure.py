"""Descriptive follow-up on two pages. Coordinates refer to the unscaled PNGs."""
from pathlib import Path
from PIL import Image

# Page, visual row, inclusive outer edges of two low feet, body band [top,bottom),
# estimated horizontal centre of upper curl. None for a plain comparison.
examples = [
    ('D',1,507,554,298,312,534),
    ('D',1,1268,1313,328,341,1302),
    ('D',2,1266,1306,386,400,1293),
    ('D',3,893,944,434,448,926),
    ('D',4,593,636,490,505,None),
    ('D',5,958,1007,560,573,994),
    ('D',5,1317,1367,556,570,1348),
    ('D',6,873,921,621,635,898),
    ('D',6,1042,1092,626,641,None),
    ('E',1,545,591,374,389,568),
    ('E',2,372,418,449,464,397),
    ('E',3,420,469,521,536,None),
]
here=Path(__file__).resolve().parent
print('window,row,left,right,top,bottom,curl_x,offset_from_middle,gap120,gap140,gap160')
for page,row,left,right,top,bottom,curl in examples:
    with Image.open(here/'windows'/f'{page}.png') as im:
        gaps=[]
        for threshold in (120,140,160):
            def dark(x):
                return sum(im.getpixel((x,y))[1]<threshold for y in range(top,bottom))>=2
            # Starting just inside the left foot, find the clear run to its left.
            start=next(x for x in range(left+8,left-8,-1) if dark(x))
            end=next(x for x in range(start-1,left-12,-1) if not dark(x))
            prev=next(x for x in range(end-1,left-150,-1) if dark(x) and dark(x-1))
            gaps.append(end-prev)
    print(page,row,left,right,top,bottom,curl or '',curl-(left+right)/2 if curl else '',*gaps,sep=',')
