"""Sensitivity of the label and vessel readings to fresh readers' suggestions."""
from measure import *
more2=[
 dict(id='V7',query='G75 G3 G296 G87 G54 G64 G75'),
 dict(id='V7b',query='G75 G3b G296 G87 G54 G64 G75'),
 dict(id='V7u',query='G75 G3u G296 G87 G54 G64 G75'),
 dict(id='L4a',query='G87 G64 G87 G63'),
 dict(id='L10a',query='G87 G3a G296 G296 G87 G63 G57 G8 G8 G9a'),
 dict(id='T8',query='G87 G8 G57 G63 G87'),
 dict(id='TPa',query='G7a G87 G54')]
if __name__=='__main__':
    search.queries=more2
    search.out=R/'sensitivity'
    search.out.mkdir(exist_ok=True)
    table(search.out/'alternatives.tsv',more2)
    search.summary(load(True))
