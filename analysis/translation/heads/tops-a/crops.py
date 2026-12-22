from pathlib import Path
import csv,hashlib,os
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
repo=here.parents[3]
scans=[67,68,107,87,109,32,86,56,23,42]
with (repo/'index.csv').open() as f:
    files={int(r['order']):r for r in csv.DictReader(f)}
with (repo/'analysis/star-pages/sources.csv').open() as f:
    dated={r['sha256']:r['reviewed'] for r in csv.DictReader(f)}
def contact():
    sheet=Image.new('RGB',(2020,1150),'white')
    d=ImageDraw.Draw(sheet)
    for i,k in enumerate(scans):
        r=files[k]
        with Image.open(repo/r['file']) as im:
            im.thumbnail((400,546))
            x=(i%5)*404
            y=(i//5)*575
            d.text((x+180,y+4),str((k,r['yale_label'])),fill='black')
            sheet.paste(im,(x+(404-im.width)//2,y+22))
    sheet.save(here/'all.jpg',quality=94)
if __name__=='__main__': contact()
boxes={67:(370,145,1635,1640),68:(1380,1210,2520,1945),107:(900,65,2410,1110),87:(1170,220,2480,1950),109:(560,1220,2080,2040),32:(1100,200,2790,2110),86:(145,925,2660,2400),56:(1350,900,2830,2420),23:(800,865,2430,2470),42:(1300,755,2620,2300)}
def crops():
    with (here/'sources.tsv').open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['scan','folio','crop_ltrb','local','original_url','author','version','retrieval','sha256'])
        for k,b in boxes.items():
            r=files[k]
            path=repo/r['file']
            assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
            writer.writerow([k,r['yale_label'],','.join(map(str,b)),os.path.relpath(path,here),r['yale_original_url'],'Yale University Library, Beinecke MS 408',r['image_id'],'original date unknown, held locally by '+dated[r['sha256']],r['sha256']])
            with Image.open(path) as im:
                crop=im.crop(b)
                crop.thumbnail((1320,1250))
                crop.save(here/f'{k}.jpg',quality=96)
if __name__=='__main__': crops()
def count23():
    marks=[(370,154),(520,126),(651,120),(791,151),(930,190),(1070,270),(1180,389),(1181,483),(1175,677),(1148,788),(169,282),(231,356),(147,455),(120,650),(165,795),(363,327),(492,283),(641,290),(782,284),(903,344),(1068,417),(726,425),(609,394),(453,427),(357,480),(517,516),(337,626),(806,717),(983,628)]
    with Image.open(here/'23.jpg') as im:
        d=ImageDraw.Draw(im)
        for n,(x,y) in enumerate(marks,1):
            d.ellipse((x-20,y-20,x+20,y+20),outline='#ea7c11',width=2)
            d.rectangle((x+15,y-32,x+31,y-18),fill='white')
            d.text((x+16,y-32),str(n),fill='black')
        im.save(here/'count23.jpg',quality=96)
if __name__=='__main__': count23()
