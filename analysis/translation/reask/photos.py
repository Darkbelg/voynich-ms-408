"""Lossless windows in the original Yale coordinate system. Never redraw or join ink."""
from pathlib import Path
import hashlib,subprocess
from choices import *
from corpus import ROOT
windows=[
(13,'f6r',707,411,450,260),(31,'f16r-top',1105,563,457,245),(31,'f16r-low',699,1196,457,245),
(37,'f19r',463,905,756,268),(45,'f23r',818,619,610,250),(47,'f24r',620,1640,690,232),
(53,'f27r',1326,615,765,268),(64,'f32v',936,480,716,265),
(72,'f36v',1040,599,600,139),(87,'f44r',1120,1810,762,293),
(88,'f44v',1170,1150,600,149),(88,'f44v-wide',927,1050,905,341),
(93,'f47r',1040,790,680,204),(93,'f47r-wide',916,586,896,1009),
(98,'f49v',1831,2040,691,304),(112,'f56v',740,2600,1320,456),
(126,'f70r2',6500,584,650,427),(136,'f75v',1556,2040,921,274),
(148,'f81v',1801,467,652,244),(150,'f82v',1093,965,888,256),
(154,'f84v',1435,935,673,271),(164,'f90r1',4646,1146,489,285),
(168,'f93v',1280,190,1540,601),(175,'f99r',336,2160,1064,346),(179,'f101v',1730,34,740,871),
(194,'f108v',493,1480,976,331),(202,'f114v',1800,1070,791,284)]
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def photos():
    src={int(x['order']):x for x in rows(ROOT/'analysis/dictionary/10-review/corpus/sources.csv')}
    crops=[]
    for scan,name,x,y,width,height in windows:
        r=src[scan];f=ROOT/r['file'];dest=D/(name+'.png')
        assert digest(f)==r['sha256']
        subprocess.run(['vips','crop',str(f),str(dest)+'[strip]',str(x),str(y),str(width),str(height)],check=True)
        crops.append(dict(plate=dest.name,crop_hash=digest(dest),x=x,y=y,w=width,h=height,**r))
    store('photos',crops)
if __name__=='__main__':photos()
