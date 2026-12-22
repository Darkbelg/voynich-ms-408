"""Direct unaltered regions from the Yale colour TIFFs, half-open coordinates."""
from sequence import *
from PIL import Image
import hashlib
idx={int(r['order']):r for r in rows(ROOT/'analysis/dictionary/10-review/corpus/sources.csv')}
plates={'three':(88,908,1016,2000,1440),'mirror':(202,1670,1010,2620,1390),'lower-pair':(202,1360,2590,2400,3050),'offer':(202,356,905,2620,1480),'twice':(32,400,1090,1820,1530),'follow':(33,260,1260,1490,1720),'shelf':(161,385,1900,1620,2390),'petasites':(25,314,932,1290,1390),'drink':(106,790,766,2260,1290),'star':(184,340,315,1430,862),'adjacent':(31,454,1070,1410,1540),'blue':(46,976,871,1740,1310),'shared-top':(160,1960,310,2785,805),'spray':(161,1000,196,1760,867),'front':(67,1550,392,2520,1008),'back':(68,1510,345,2790,919),'small':(162,3160,50,4280,910),'rival':(180,6220,796,7150,1350),'order':(164,3750,996,5120,1550),'first':(88,1050,210,2200,865),'four':(10,360,374,2560,1030),'other':(176,1655,2710,2520,3175),'band':(179,580,60,2580,1490),'names':(179,720,620,1940,1010),
        'same':(179,1510,55,2180,610),'below':(179,1810,2100,2410,2500),
        'crossing':(89,670,418,2070,825),'break':(10,1930,457,2540,872),
        'line3':(107,405,385,2140,890),'rowend':(107,1570,2240,2330,2695),
        'lower':(107,810,2360,1620,3010),'short':(175,2110,1470,2590,2000),
        'pair':(176,2160,1490,2710,2520),'root':(109,380,2860,2070,3730),
        'overlap':(32,1010,690,1730,1110),'shared':(86,1000,253,1800,680)}
plates.update({'house':(93,415,509,2005,1137),'interchange':(108,908,505,2320,1108),
               'opposite':(83,340,1220,2550,1710),'distant':(98,916,1218,2125,2215),
               'inside':(202,355,976,1820,1360),'three-two':(195,199,1920,2390,2360),
               'star-pair':(195,371,2010,1745,2270),'four-initial':(88,1260,253,2480,705)})
plates.update({'ancillary':(4,350,2210,1560,2870),'borage':(46,740,827,2380,1438),
               'steps':(198,900,326,2490,959),'fourcups':(96,896,209,1960,819),
               'longline':(155,164,535,2330,1013),'slope':(138,880,847,2705,1395)})
plates.update({'two-stars':(198,0,66,2610,1220),'left':(198,0,88,1020,1085)})
plates.update({'pattern':(197,124,884,2220,1449),'earlier':(62,505,368,2735,1079),
               'plants':(86,566,390,1730,1043)})
def render():
    table=[]
    for s in sorted(set(a[0] for a in plates.values())):
        row=idx[s]; img=ROOT/row['file']
        assert hashlib.file_digest(img.open('rb'),'sha256').hexdigest()==row['sha256']
        with Image.open(img) as im:
            for n,(scan,*b) in plates.items():
                if s!=scan:continue
                assert im.width>=b[2] and im.height>=b[3],(n,im.size)
                part=im.crop(b)
                file=D/(n+'.png')
                part.save(file)
                table.append(dict(plate=file.name,box=' '.join(map(str,b)),file='../../../'+row['file'],institution=row['institution'],
                                  folio=row['yale_label'],scan=s,source=row['yale_original_url'],retrieved=row['retrieved'],
                                  sha256=row['sha256'],crop_hash=hashlib.file_digest(file.open('rb'),'sha256').hexdigest()))
                if n in ('root','band','four'):
                    part.thumbnail((1024,840),Image.Resampling.LANCZOS)
                    part.save(D/(n+'-guide.png'))
    output('photos',table)
if __name__=='__main__':render()
