"""Measure the ten occurrences in released view 5. Run with Python 3 and Pillow."""
from pathlib import Path
import csv
from PIL import Image, ImageFilter

root = Path(__file__).resolve().parents[1]
with (root/'windows.csv').open() as f:
    window = next(r for r in csv.DictReader(f) if r['view'] == '5')
X, Y = int(window['left']), int(window['top'])
im = Image.open(root/'views/5.png').convert('L').filter(ImageFilter.MedianFilter(3))

# Row, centre y, extension, proposed meeting x if continuous, oval middle, first shaft
sites = [(1,278,390,403,420,441), (1,260,854,866,879,899),
         (4,436,952,967,979,999), (5,496,818,832,846,866),
         (5,487,1004,1014,1028,1049), (6,565,403,416,431,456),
         (6,554,800,814,828,850), (6,548,1010,1022,1035,1058),
         (7,623,453,463,479,503), (7,604,1022,1033,1047,1064)]

def gap(a,b,y,h,threshold,fallback):
    spans = []
    start = a
    for x in range(a,b+1):
        if min(im.getpixel((x,j)) for j in range(y-h,y+h+1)) < threshold:
            if x>start:
                spans.append((start,x))
            start=x+1
    assert start == b+1
    return max(spans, key=lambda span: span[1]-span[0], default=(fallback,fallback))

def measure(site,threshold,h):
    row,y,a,u,m,b = site
    i,j = gap(a,m,y,h,threshold,u)
    k,l = gap(m,b,y,h,threshold,(m+b)//2)
    left,right = j-i,l-k
    return (left,right,k-j,i+X,j+X,k+X,l+X)

main = [measure(site,145,5) for site in sites]
for index,site in enumerate(sites):
    row,y,a,u,m,b = site
    left,right,width,*bands = main[index]
    print(index+1,row,(X+a-20,Y+y-63,X+b+40,Y+y+46),Y+y,bands,width,left+right,
          [measure(site,t,h)[:2] for h in (5,8) for t in (145,130,160)],
          [j+1 for j,(p,q,w,*_) in enumerate(main) if j!=index and
           abs(p+q-left-right)<=3 and abs(w-width)<=5])
