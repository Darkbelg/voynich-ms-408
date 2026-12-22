from sources import *
# Visual edits keyed to original y. Only landmarks in the central lane.
drop={183:[122,192],184:[168],185:[189],186:[167],191:[111,1221,1922,3267],192:[126,2765],193:[139,222],195:[199],196:[150],199:[197,352,2802],200:[127,221],201:[989,1484,1638,1903],202:[111,1677,1893,2112,3118],203:[125,223,2413],204:[126],205:[2003]}
add={183:[1037,1446],195:[1115],196:[1370]}
def corrected():
 for line in open('lead/anchors.txt'):
    s,*ys=map(int,line.split())
    yield s,sorted((set(ys)-set(drop.get(s,[])))|set(add.get(s,[])))
