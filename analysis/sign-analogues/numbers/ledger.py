"""Write an offline source register and verify every archived photograph."""
import csv, json, hashlib
from pathlib import Path
from PIL import Image
onb="Österreichische Nationalbibliothek"
oeaw="Austrian Academy of Sciences, manuscripta.at"
univie="University of Vienna"
sources=[
("manifest.json","https://api.onb.ac.at/iiif/presentation/v3/manifest/131D8789",onb,"Cod. 2440, IIIF Presentation v3, 131D8789"),
("record.xml","https://obv-at-oenb.alma.exlibrisgroup.com/view/sru/43ACC_ONB?version=1.2&operation=searchRetrieve&query=alma.other_system_number%3DAC13959377",onb,"SRU 1.2 AC13959377, see lines 228–245"),
("manu-2440-detail.html","https://manuscripta.at/_scripts/php/msDescription2_m1_NEU.php?ID=7472&IDinitia=",oeaw,"AT8500-2440 description, ID 7472"),
("manu-2440.html","https://manuscripta.at/?ID=7472",oeaw,"AT8500-2440, frame for description"),
("manu-list.html","https://manuscripta.at/lib.php?libcode=AT8500",oeaw,"ÖNB list, entry 7472"),
("manu-lit.html","https://manuscripta.at/lit_manu.php?ms=AT8500-2440",oeaw,"AT8500-2440 bibliography"),
("CMDA2.pdf","https://manuscripta.at/_scripts/php/cat2pdf.php?cat=CMDA2&ms_code=AT8500-2440","Franz Unterkircher via "+oeaw,"CMD-A II, 1971, p. 35 and plate 375, catalogue extract"),
("bio.html","https://universitaetsgeschichte.univie.ac.at/details.php?personenId=743",univie,"Person 743, Johannes von Gmunden"),
("viewer.html","https://digital.onb.ac.at/rep/access/onbdigital/131D8789",onb,"Viewer shell, redirects to https://onb.digital/result/131D8789"),
("onb.html","https://data.onb.ac.at/rec/AL00175863",onb,"Catalogue shell AC13959377"),
("record.json","https://search.onb.ac.at/primo-explore/rest/pub/pnxs/L/ONB_alma21303560060003338?vid=ONB",onb,"Catalogue shell, HTML in place of JSON, unused"),
("sru.xml","https://obv-at-oenb.alma.exlibrisgroup.com/view/sru/43ACC_ONB?version=1.2&operation=searchRetrieve&query=alma.mms_id%3D21303560060003338",onb,"SRU 1.2, empty lookup, unused"),
("kalendar.pdf","https://www.uni-kassel.de/upress/online/frei/978-3-89958-296-3.volltext.frei.pdf","Markus Mueller, kassel university press","Beherrschte Zeit, 2009, ISBN 978-3-89958-296-3, p. 42"),
("vienna.html","https://bibliotheca-gemnicensis.univie.ac.at/handschriften/kalendarium",univie,"Bibliotheca Gemnicensis, Gaming Cod. 638, unused lead"),
("manuscripta.html","https://manuscripta.at/?ID=5227",oeaw,"ID 5227, Gaming Cod. 638, unused frame")]
canvases=json.loads(Path('originals/manifest.json').read_text())['items']
for i,c in enumerate(canvases,1):
    p=f'c{i:03}.jpg'
    item=c['items'][0]['items'][0]['body']
    with Image.open('originals/'+p) as im:
        assert im.size==(item["width"],item["height"]) and im.format=="JPEG"
        im.verify()
    sources.append((p,item['id'],onb,f'Cod. 2440, IIIF Image v3, 131D8789 canvas {i}, full/max'))
assert len(canvases)==192
assert {p.name for p in Path("originals").iterdir()}=={i[0] for i in sources}
with open('sources.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['path','url','institution_or_author','retrieved','version_or_scope','sha256'])
    for p,url,owner,ver in sources:
        path=Path('originals')/p
        w.writerow([path,url,owner,"2026-12-23",ver,hashlib.sha256(path.read_bytes()).hexdigest()])
