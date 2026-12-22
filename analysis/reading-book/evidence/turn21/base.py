from ..twosides19.base import ROOT,HERE,table,book,rows,write,band,leaf,STAR,SCANS,full,gap,box
from ..chain20.test import align
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import groupby,pairwise
from statistics import median,mean
SHA='2cad92b4ed069fd506283146817f22637a1ed5b2b44203f748e47a48ce379f3b'
OUT=HERE/'turn21'
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition20')
