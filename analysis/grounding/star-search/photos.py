"""Use original Yale colour TIFFs for comparison, no adjustment of the ink."""
from pathlib import Path
import tempfile,subprocess,csv,math
base=Path(__file__).parent
def v(*args):subprocess.run(['vips',*map(str,args)],check=True)
sources={int(r['order']):r for r in csv.DictReader(open(base/'../sources.tsv'),delimiter='\t')}
def crop(name,n,x,y,ccw,w,h):
    src=base.parent/sources[n]['file']
    dst=base/f'{name}.jpg[Q=95]'
    if not ccw:
        v('crop',src,dst,x-w//2,y-h//2,w,h)
        return
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        a,b=Path(tmp)/'raw.v',Path(tmp)/'turned.v'
        d=min(2*x,2*y,2*(int(sources[n]['width'])-x),2*(int(sources[n]['height'])-y),int(math.hypot(w,h))+14)
        v('crop',src,a,x-d//2,y-d//2,d,d)
        v('rotate',a,b,(-ccw)%360)
        v('smartcrop',b,dst,w,h,'--interesting','centre')
pairs=[('radial',124,4300,2202,116,728,304),('aries',128,1635,2807,182,728,304),('s23',123,448,1663,0,410,222),('b79',143,1357,2812,0,420,222),('s37',123,1785,2508,0,510,226),('b78',141,923,645,0,510,226),('p106',189,1041,1110,0,510,226),('s31',123,1105,2056,0,500,240),('s30',123,682,2082,0,400,206),('p108',193,675,949,0,440,210)]
if __name__=='__main__':
    for fields in pairs:crop(*fields)
extra=[('s28',123,1614,1914,0,414,204),('p34',67,475,841,0,414,204),('p41',82,1191,2627,0,414,204),('p28',55,1306,973,0,436,214),('p36',71,926,1078,0,436,214),('p40',79,1980,1080,0,436,214),('s58',123,3388,1265,-8,404,188),('p22',43,438,1712,0,404,188),('p54',108,864,908,0,404,188),('z233',132,1450,2571,192,422,210),('p31',62,1430,1075,0,422,210),('p56',111,554,492,0,610,308),('p116',206,720,567,0,500,236)]
if __name__=='__main__':
    for fields in extra:crop(*fields)
if __name__=='__main__':
    crop('p30',59,1963,777,0,410,210)
    crop('p67',122,1831,1350,0,410,210)
if __name__=='__main__':
    crop('p1',3,1055,788,0,500,244)
    crop('p18',36,1538,1130,0,500,244)
    crop('s18',123,1165,1460,0,428,212)
if __name__=='__main__':
    crop('g28',55,1892,911,0,390,182)
    crop('g1',3,2228,1935,0,390,182)
if __name__=='__main__':
    crop('r118',123,5677,2098,295,434,204)
    crop('z22',127,2625,1214,44,434,204)
