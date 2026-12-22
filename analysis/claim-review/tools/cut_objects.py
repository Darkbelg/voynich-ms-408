"""Cut the documented control objects out of their pictures. Order is random (fixed seed)."""
import csv, os, random, hashlib, io
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R='./'; C=R+'analysis/canister-parallels/'; K=R+'analysis/claim-review/sources/object-controls/'
OUT=R+'analysis/claim-review/packets/objects/control/'
MET='https://www.metmuseum.org/art/collection/search/'; CMA='https://www.clevelandart.org/art/'
G=C+'alchemy/originals/'
SHI='https://digital.sciencehistory.org/works/1jcqz5i/viewer/'
# kind, container, date, path, url, box(None = whole), why, rendering
L=[
('albarello or pharmacy jar','yes','c. 1400-1420',C+'ceramics/originals/cma-1953.287.jpg',CMA+'1953.287',None,'Museum record names an albarello, a pharmacy jar for dried herbs','photograph'),
('albarello or pharmacy jar','yes','14th century',C+'ceramics/originals/cma-1945.28.jpg',CMA+'1945.28',None,'Museum record names an albarello from Paterna','photograph'),
('albarello or pharmacy jar','yes','c. 1450',C+'ceramics/originals/cma-1954.258.jpg',CMA+'1954.258',None,'Museum record names a pharmacy jar (albarello), closed with parchment or cloth','photograph'),
('albarello or pharmacy jar','yes','c. 1475-1480',C+'ceramics/originals/cma-1941.550.jpg',CMA+'1941.550',None,'Museum record names a pharmacy jar; scroll on the back names a peony compound','photograph'),
('albarello or pharmacy jar','yes','14th century',C+'islamic/originals/david.jpg','https://islamicart.museumwnf.org/',(0,30,682,960),'David Collection 6/2006, catalogued as an albarello','photograph'),
('albarello or pharmacy jar','yes','1400-1425',C+'islamic/originals/damascus.jpg','https://dgcollectionprod.blob.core.windows.net/media/images/PO.308.2006.5.MQ.width-2048_nv5Ohdb.jpg',None,'Qatar Museums PO.308.2006, catalogued as an albarello for apothecary ointments and herbs','photograph'),
('turned wooden box','yes','about 1500',C+'wood/originals/mak184980-1.jpg','https://sammlung.mak.at/en/collect/apothecary-container_184980',None,'MAK H 1723-1, apothecary container in limewood from Krems; other views show the lid off. Not one of the Heidelberg imitations','photograph'),
('turned wooden box','yes','by July 1545',C+'wood/originals/maryrose.jpg','https://maryrose.org/artefacts/wooden-canister/',(0,60,900,775),'Mary Rose 80A1537, turned poplar canister found in the surgeon\'s chest with residue of its contents','photograph'),
('turned wooden box','yes','c. 1620-1650',K+'met-856907.jpg',MET+'856907',(1830,420,2740,3440),'Met 2022.89, turned maple and plum cup with its original case; the crop shows the lidded turned case','photograph'),
('turned wooden box','yes','15th century',K+'met-195675.jpg',MET+'195675',(1050,700,2900,2700),'Met 26.284.2a, b, lidded box of tooled leather over a turned wood core','photograph'),
('covered cup','yes','c. 1470',C+'goldsmiths/originals/DP-17418-001.jpg',MET+'464509',None,'Met 17.190.615a, b, covered beaker; other views show the cover off','photograph'),
('covered cup','yes','15th century',C+'goldsmiths/originals/sf14-40-662abs1.jpg',MET+'463677',None,'Met 14.40.662a, b, covered cup of rock crystal; other views show the cover off','photograph'),
('covered cup','yes','1533/34',C+'goldsmiths/originals/DP-29347-001.jpg',MET+'193595',(700,500,2650,3950),'Met 17.190.622a, b, coconut cup with cover','photograph'),
('covered cup','yes','c. 1550-1600',C+'glass/originals/ES287.jpg',MET+'192369',None,'Met 13.158.9a, b, glass goblet with cover; another view shows the cover off','photograph'),
('covered cup','yes','1526',C+'goldsmiths/originals/albertina.jpg','https://sammlungenonline.albertina.at/en/objects/40561/',(15,15,807,1185),'Albertina 3185, Durer, design titled Doppelpokal (double cup)','period drawing'),
('covered cup','yes','1411-1416',C+'illumination/details/chantilly13.jpg','https://les-tres-riches-heures.chateaudechantilly.fr/explication108.html',(230,200,640,780),'Tres Riches Heures f. 52r, gift vessel of a kneeling king in the Adoration of the Magi. Less certain than the museum objects: no opening is shown','period painting'),
('church vessel (pyx)','yes','c. 1250',K+'cma-1969.306.jpg',CMA+'1969.306',None,'Cleveland 1969.306, catalogued as a pyx','photograph'),
('church vessel (ciborium)','yes','late 14th-early 15th century',K+'met-466111.jpg',MET+'466111',None,'Met 1983.410, catalogued as a ciborium','photograph'),
('church vessel (ciborium)','yes','16th century',K+'met-466345.jpg',MET+'466345',None,'Met 21.25.19, catalogued as a ciborium','photograph'),
('church vessel (pyx)','yes','15th century',K+'met-471552.jpg',MET+'471552',None,'Met 54.177.2a, b, catalogued as a pyx with separate cover','photograph'),
('church vessel (ciborium)','yes','15th or early 16th century',C+'liturgical/details/tuulos.png','https://www.skas.fi/wp-content/uploads/2020/04/Immonen_part_II_catalogue.pdf#page=59',None,'Tuulos, Immonen catalogue 4.7, catalogued as a ciborium with hinged lid','photograph'),
('distillation gear','yes','1512',G+'great-32.jpg',SHI+'4w3w3pz',(3385,925,4090,2090),'Brunschwig 1512 f. 37r; the text beside it calls for glasses in which one can digest','period print'),
('distillation gear','yes','1512',G+'great-32.jpg',SHI+'4w3w3pz',(1660,2265,2280,3440),'Brunschwig 1512 f. 37r; the text beside it names a circulatorium','period print'),
('distillation gear','yes','1512',G+'great-32.jpg',SHI+'4w3w3pz',(1525,3625,2310,4860),'Brunschwig 1512 f. 37r; the text beside it names another circulatorium','period print'),
('distillation gear','yes','c. 1450-1475',G+'ms2-085.jpg','https://digital.sciencehistory.org/works/3arao9u/viewer/zqd0s3l',(690,634,1330,1860),'Othmer MS 2 f. 41r; the heading above reads sublimatoria vasa','period drawing'),
('furnace','yes','1512',G+'great-68.jpg',SHI+'rfk6tar',(395,3395,2350,6000),'Brunschwig 1512 f. 142r, brick furnace with still head and receiver, in the text on distilling','period print'),
('furnace','yes','1512',G+'great-141.jpg',SHI+'onm2o63',(780,4235,3920,6560),'Brunschwig 1512, brick furnace with registers, following the text on boiling in a balneum mariae','period print'),
('jar in a shop picture','yes','1496 (Wellcome dating)',C+'workshops/originals/wellcome.jpg','https://wellcomecollection.org/works/d7hz6sn7',(1395,640,1580,895),'Jar on the shelves of an apothecary shop with a man at the mortar','period print'),
('jar in a shop picture','yes','1512',G+'great-140.jpg',SHI+'x8zphyo',(2600,3230,2880,3600),'Brunschwig 1512, jar on the table of an apothecary shop, beside an open one with its lid off','period print'),
('jar in a shop picture','yes','1512',G+'great-67.jpg',SHI+'7r3wc44',(2900,2170,3140,2610),'Brunschwig 1512 f. 141r, jar on the counter of an apothecary shop','period print'),
('jar in a shop picture','yes','15th century','BOLOGNA','https://bulletin.rijksmuseum.nl/article/download/12231/13732#page=3',(1018,312,1106,412),'Bologna MS 2197 f. 492r, jar on the shelves of an apothecary shop; Rijksmuseum Bulletin 70 (2022) p. 128','period painting'),
('jar in a shop picture','yes','second quarter of the 15th century',C+'workshops/originals/ub/MII180(1).jpg','https://kdih.badw.de/datenbank/handschrift/87/2/17',(345,112,424,232),'Salzburg M II 180 f. 1v, covered jar on an apothecary\'s table','period drawing'),
('candlestick','no','early 1500s',K+'cma-1974.185.jpg',CMA+'1974.185',None,'Cleveland 1974.185, pricket candlestick','photograph'),
('candlestick','no','late 1400s',K+'cma-1915.573.1.jpg',CMA+'1915.573',None,'Cleveland 1915.573.1, carved wooden candlestick','photograph'),
('candlestick','no','15th century',K+'met-467951.jpg',MET+'467951',None,'Met 41.190.124, pricket candlestick','photograph'),
('candlestick','no','c. 1560-1580',K+'met-460229.jpg',MET+'460229',None,'Met 1975.1.1001, maiolica candlestick. Hollow ceramic, but it stores nothing','photograph'),
('candlestick','no','mid-1500s',K+'cma-1927.362.jpg',CMA+'1927.362',(60,60,1520,3225),'Cleveland 1927.362, design titled as a candlestick','period drawing'),
('candlestick','no','1470-1475',K+'cma-1956.744.jpg',CMA+'1956.744',(1360,1835,1790,3345),'Schongauer, Death of the Virgin; the standing candlestick holds a visible candle','period print'),
('candelabrum design','no','c. 1490s',K+'cma-1956.41.jpg',CMA+'1956.41',(330,330,840,2440),'Cleveland 1956.41, design titled as a candelabrum','period drawing'),
('candelabrum design','no','c. 1550-1580',K+'met-625438.jpg',MET+'625438',(80,180,970,3900),'Met 2014.466, design titled as a candelabra','period drawing'),
('border ornament','no','c. 1485-1536',K+'met-399650.jpg',MET+'399650',None,'Met 2012.136.735, candelabra grotesque, a flat ornament print. The design includes bowls and vases as motifs','period print'),
('column base','no','c. 1525-1550',K+'cma-1978.81.b.jpg',CMA+'1978.81.b',None,'Cleveland 1978.81.b, print titled as a base. The engraved Latin caption at the right is painted over','period print'),
('capital','no','c. 1525-1550',K+'cma-1978.82.jpg',CMA+'1978.82',None,'Cleveland 1978.82, print titled as a base and capital; this part is the capital','period print'),
('capital','no','1200s',K+'cma-1916.2050.jpg',CMA+'1916.2050',None,'Cleveland 1916.2050, stone, catalogued as a column; the picture shows its capital','photograph'),
('column','no','c. 1510',K+'cma-2011.65.jpg',CMA+'2011.65',(690,330,830,810),'Painted column between two calendar scenes in a Book of Hours leaf; it carries the arches','period painting'),
('column','no','1496 (Wellcome dating)',C+'workshops/originals/wellcome.jpg','https://wellcomecollection.org/works/d7hz6sn7',(2270,1180,2490,3340),'Column carrying the arch that frames a woodcut of an apothecary shop','period print'),
('finial','no','late 14th-16th century',K+'met-453310.jpg',MET+'453310',None,'Met 1988.346, turned and carved wooden finial, possibly from a cenotaph','photograph'),
('baluster','no','16th century',K+'met-197251.jpg',MET+'197251',None,'Met 32.106.4, oak baluster','photograph'),
('baluster','no','first half of the 17th century',K+'met-197254.jpg',MET+'197254',None,'Met 32.106.7, walnut baluster','photograph'),
('table support','no','1565-1570',K+'met-787884.jpg',MET+'787884',(110,95,1610,850),'Met 2018.839.58.17, first of three table designs; the table top is visible above it','period print'),
('table post','no','1560-1590, later restorations',K+'met-197166.jpg',MET+'197166',(740,430,910,935),'Met 32.100.329, one of the posts under a walnut draw-top table','photograph'),
('chair post','no','second half of the 16th century (woodwork)',K+'met-461333.jpg',MET+'461333',(420,2400,760,3640),'Met 1975.1.1995, turned front post of a walnut armchair','photograph'),
]
TELL={
'albarello or pharmacy jar':'Open mouth with an everted rim, recessed neck, sharp shoulder, tall straight or waisted wall, low foot. No stem and no fitted lid',
'turned wooden box':'Parallel lathe grooves, one seam where a lid of nearly the same width lifts off, flat base, no stem',
'covered cup':'Bowl on a stem or feet, overhanging lid at the widest or upper part, knob on top. No cross',
'church vessel (ciborium)':'As a covered cup, plus one of: hinge and pin at the seam, spire or cone roof, cross. Without these it cannot be told from a cup',
'church vessel (pyx)':'Drum with a cone or domed lid, hinge or cross on top; stem optional',
'distillation gear':'Rounded bottom, narrow neck, spout or two bulbs joined at a collar. Shown on a hearth or ground, no decorated foot',
'furnace':'Brick courses, fire door, air holes or registers, smoke or a still head on top',
'jar in a shop picture':'Told by shelf or counter and by the row of like jars. The single jar is a plain cylinder with one band under a lid ring',
'candlestick':'Spike, socket or drip pan at the top; stacked rings with no seam that opens; wide or tripod base',
'candelabrum design':'Stacked vase forms and pans with a flame or pan on top. The vase members look like vessels; only the ends show otherwise',
'border ornament':'Flat, symmetrical, runs to the edges of its field; motifs balance on each other without real support',
'column base':'Square plinth below, broken shaft bed above, no opening',
'capital':'Leaf or figure block that widens to a flat slab; nothing closes it',
'column':'Carries an arch or beam; long plain shaft between base and capital',
'finial':'Bulb on a narrow neck, short plug at the bottom for fixing. The outline alone reads as a stoppered bottle',
'baluster':'Square blocks at both ends for joining, swelling between them',
'table support':'Table top above it. Without the top it reads as a vase on a foot',
'table post':'Capital or block above and plinth below, both joined to a frame',
'chair post':'Joined to rails above and below',
}
if __name__=='__main__':
    idx=list(range(len(L))); random.Random(4082026).shuffle(idx)
    os.makedirs(OUT,exist_ok=True); rows=[]
    for n,i in enumerate(idx,1):
        kind,cont,date,path,url,box,why,rend=L[i]; oid=f'OC{n:02d}'
        if path=='BOLOGNA':
            path=C+'pharmacy_ms/originals/rijks.pdf'; src=R+'analysis/claim-review/sources/object-controls/bologna-2197-f492r.jpg'; path=src
        im=Image.open(path).convert('RGB')
        if 'cma-1978.81.b' in path:
            from PIL import ImageDraw
            d=ImageDraw.Draw(im); d.rectangle((2600,730,3290,880),fill=im.getpixel((3000,560)))
        box=box or (0,0)+im.size; c=im.crop(box); native=c.size
        s=1200/max(c.size); c=c.resize((max(1,round(c.width*s)),max(1,round(c.height*s))),Image.LANCZOS)
        c.save(OUT+oid+'.jpg',quality=92)
        rows.append([oid,kind,cont,date,os.path.relpath(path,R),url,','.join(map(str,box)),why,TELL[kind],rend,f'{native[0]}x{native[1]}',hashlib.sha256(open(OUT+oid+'.jpg','rb').read()).hexdigest()])
    with open(R+'analysis/claim-review/design/object-controls.tsv','w',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow('id kind container date source_path url crop_box why_certain what_tells_it_apart rendering native_crop_size sha256'.split()); w.writerows(rows)
    print(len(rows))
