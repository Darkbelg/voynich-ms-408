from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from photos import *
folder=base/'return'
def take(name,n,x,y,r,w,h):
    crop(folder/name,n,x,y,r,w,h)
def proofs(tag):
    rows=list(csv.DictReader(open(folder/(tag+'.tsv')),delimiter='\t'))
    files=[]
    for i,r in enumerate(rows):
        x,y,a,b=map(int,r['box'].split())
        name=tag+str(i+1)
        take(name,int(r['scan']),(x+a)//2,(y+b)//2,int(r['view_ccw']),348,174)
        files.append(str(folder/(name+'.jpg')))
    v('arrayjoin',' '.join(files),folder/(tag+'.jpg[Q=95]'),'--across',3,'--shim',6)
if __name__=='__main__':
    for t in ('pale','small','compare'):proofs(t)
    for j in [('otheraries',129,2018,1777,94,716,286),('double',164,2448,1580,0,770,300),('last',195,1843,1780,0,564,222),('other',193,1960,1338,0,568,214),('dot',124,4234,2342,116,132,90),('cup',128,1544,2798,188,132,90),('ram',129,2020,1768,95,132,90)]:
        take(*j)
    for nm in ['dot','cup','ram']:
        v('resize',folder/(nm+'.jpg'),folder/(nm+'x.jpg[Q=96]'),4)
examples=[
 ('bull',130,3721,644,32,590,232),
 ('crab',130,7800,2239,136,604,229),
 ('plant',86,1478,1170,0,594,226),
 ('line',197,507,556,0,592,221),
 ('final',194,1737,670,0,588,225),
 ('band',128,1635,2807,182,588,225),
 ('spoke',124,4300,2202,116,620,242),
 ('paler',129,2018,1777,94,474,202),
 ('jarone',164,2300,1586,0,474,202),
 ('jartwo',164,2585,1627,0,474,202),
 ('nearby',124,4537,2253,97,440,208),
 ('longer',185,855,456,0,582,208),
 ('longer2',193,1900,2952,0,582,208)]
if __name__=='__main__':
    for t in ['gaps','rings']:proofs(t)
    for row in examples:take(*row)
follow=[
    ('rim2',130,4125,1527,96,590,236),
    ('line3',197,1201,354,0,590,236),
    ('rim3',130,2658,711,320,590,236),
    ('line13',197,1200,974,0,590,236),
    ('margin',197,941,712,0,1780,1200)]
if __name__=='__main__':
    for fields in follow:take(*fields)
    proofs('check')
tails=[('hook1',130,4131,1493,91),('hook2',197,1377,356,0),('hook3',130,2726,645,324),('hook4',197,1334,976,0)]
if __name__=='__main__':
    for nm,n,x,y,r in tails:
        take(nm,n,x,y,r,130,86)
        v('resize',folder/(nm+'.jpg'),folder/(nm+'x.jpg[Q=96]'),3)
if __name__=='__main__':
    proofs('long')
    take('taurus',130,3668,619,28,700,245)
    take('six',197,605,560,0,700,245)
    proofs('leaf')
    take('recto',193,989,2680,0,792,255)
    take('verso',194,1645,670,0,792,255)
edge_crops=[('v71',130,1320,1572,213,680,360),('v73',134,1924,785,15,780,282),('v78',142,1550,761,0,926,264),('v84',154,1176,1134,0,834,264),('v107',192,1445,2104,0,738,265),('v113',200,1220,324,0,658,242)]
if __name__=='__main__':
    proofs('edges')
    for row in edge_crops:take(*row)
    for tag,x,y in [('side',1120,318),('bowl',1284,318)]:
        take(tag,200,x,y,0,124,80)
        v('resize',folder/(tag+'.jpg'),folder/(tag+'x.jpg[Q=96]'),4)
    take('cups',130,1498,1674,170,155,90)
    v('resize',folder/'cups.jpg',folder/'cupsx.jpg[Q=96]',5)
    take('r105',187,2240,1810,0,594,226)
