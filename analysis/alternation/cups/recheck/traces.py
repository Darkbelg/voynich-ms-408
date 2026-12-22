"""Measure ink contrast along the top of a proposed link. Uses unmodified TIFF pixels."""
from details import *
from PIL import Image
from statistics import median
def inspect(no,l,r,t,b):
    d=assessed[no-1]
    with Image.open(src[int(d['scan'])]['file']) as im:
        pix=im.load()
        background=median([pix[x,y][1] for x in range(l-4,r+4) for y in range(t-5,b+6)])
        print(no,l,r,t,b,'paper',background)
        for y in range(t,b+1):
            print(y,''.join(' .:itOX#'[min(7,max(0,int((background-pix[x,y][1]+2)//10)))] for x in range(l,r+1)))
if __name__=='__main__':
    for bounds in [(1,1526,1563,662,671),(2,1992,2028,464,478),(3,2165,2202,500,512),(4,984,1018,1045,1057),(5,1586,1625,559,573),(6,1347,1395,1017,1030),(12,1011,1045,1147,1159),(21,407,436,2300,2310),(58,1000,1042,2142,2153)]:inspect(*bounds)
