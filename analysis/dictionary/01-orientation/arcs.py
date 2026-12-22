"""Approximate limits clockwise in source bearing, north=0. Include surrounding ink."""
import math,re
import numpy as np
from PIL import Image

limits={
  (2,8):(146,214),(114,1):(305,324),(114,6):(34,79),(114,7):(118,162),
  (114,8):(190,232),(115,3):(53,112),(123,36):(228,490),
  (124,7):(207,274),(124,8):(245,327),(124,9):(310,371),(124,10):(320,445),
  (124,11):(58,127),(124,12):(66,160),(124,13):(130,194),(124,14):(165,238),
  (126,2):(245,301),(126,35):(321,376),(128,20):(235,295),(129,22):(58,124),
  (158,4):(70,121),(158,22):(95,392),(158,23):(97,418),(158,125):(292,597)
}

def extent(row):
    n,i=int(row['scan']),int(row['id'].split('-')[-1])
    b=row['basis']
    if b.startswith('details/'):
        return {123:(65,119),124:(253,287),125:(73,108)}[n]
    if b.startswith('second/'):
        if n==114 and int(row['radius'])==248:return 240,304
        if n==158 and int(row['radius']) in (375,215,146):
            return {375:(102,231),215:(218,426),146:(49,395)}[int(row['radius'])]
        if n==2:return 150,210
        return 0,360
    match=re.search(r'(?:sector|framed arc) (\d+)–(\d+) degrees clockwise',b)
    if match:return tuple(map(int,match.groups()))
    return limits.get((n,i),(0,360))

def cut(row,out):
    start,end=extent(row)
    width,overlap=int(row['width']),int(row['overlap'])
    length=width-2*overlap
    inward=int(row['ccw'] or 0)==180
    left,right=(360-end,360-start) if inward else (start,end)
    first=math.floor(length*left/360)
    last=math.ceil(length*right/360)
    if (start,end)==(0,360):
        path=row['view']
        offset=0
        span=width
    else:
        offset=first+overlap-54
        span=last-first+108
        path=str(out/'arcs'/(row['id']+'.png'))
        with Image.open(row['view']) as strip:
            columns=overlap+(np.arange(span)+offset-overlap)%length
            Image.fromarray(np.asarray(strip)[:,columns]).save(path,compress_level=1)
    return dict(id=row['id'],start_deg=start,end_deg=end,view=path,u_offset=offset,width=span,
                height=row['height'],period=length)
