from pathlib import Path
from PIL import Image,ImageDraw
import csv,hashlib,os
here=Path(__file__).resolve().parent
repo=here.parents[2]
with (repo/'index.csv').open() as f:
    files={int(r['order']):r for r in csv.DictReader(f)}
with (repo/'analysis/star-pages/sources.csv').open() as f:
    dates={r['sha256']:r['reviewed'] for r in csv.DictReader(f)}
def main():
    with (here/'sources.tsv').open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['scan','folio','local','original_url','author','version','retrieval','sha256'])
        for k in (50,160,84):
            r=files[k]
            path=repo/r['file']
            assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
            writer.writerow([k,r['yale_label'],os.path.relpath(path,here),r['yale_original_url'],'Yale University Library, Beinecke MS 408',r['image_id'],'original date unknown, held locally by '+dates[r['sha256']],r['sha256']])
            with Image.open(path) as im:
                im.resize((im.width//2,im.height//2)).save(here/f'{k}.jpg',quality=96)
if __name__=='__main__': main()
boxes={
'fan':(50,(940,735,2780,2985)), 'fanleft':(50,(1150,770,1980,1840)), 'fanright':(50,(1790,1420,2780,2390)),
'left':(160,(670,1250,1440,2600)), 'flowers':(160,(1330,456,2790,1150)),
'branches':(160,(1200,1045,2810,2590)), 'below':(160,(1110,2220,2750,2900)), 'above':(160,(750,350,2780,1190)),
'blades':(84,(1290,880,2800,2120)), 'tip':(84,(1880,175,2340,780)),
'roots':(160,(720,2435,2720,3550)), 'base':(84,(1250,2940,2800,3630))}
def details():
    for k,(s,b) in boxes.items():
        with Image.open(repo/files[s]['file']) as im:
            im.crop(b).save(here/f'{k}.jpg',quality=96)
if __name__=='__main__': details()
marks={
'left':[(111,556),(180,466),(301,405),(435,420),(367,506),(301,635),(523,581),(552,705),(436,781),(690,826)],
'flowers':[(429,77),(270,125),(115,171),(357,186),(483,157),(223,220),(95,269),(417,263),(286,285),(182,327),(456,350),(345,384),(204,425),(977,110),(1150,93),(1270,147),(1390,253),(1090,207),(947,211),(1248,261),(1030,272),(1157,316),(1330,349),(1258,351),(982,372),(1090,381),(1207,434),(1050,156),(1181,189),(1320,216)],
'branches':[(115,683),(117,267),(469,83),(867,271),(1345,48),(1578,205),(1577,835)],
'fan':[(735,48),(1117,337),(1483,119),(1513,457),(1350,816),(1711,784),(1641,1062),(1717,1515),(1333,1482),(1350,1896),(1228,2193),(680,1954),(398,1724),(1,1441),(213,864),(222,250),(726,553)],
'blades':[(81,419),(466,68),(945,303),(1339,409),(1450,689)]}
marks["fan"] = [(x+70, y) for x,y in marks["fan"]]
def number():
    with (here/'points.tsv').open('w') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow(['scan','crop','number','x','y'])
        for name,points in marks.items():
            s,(x0,y0,_,_)=boxes[name]
            with Image.open(here/f'{name}.jpg') as im:
                d=ImageDraw.Draw(im)
                for n,(x,y) in enumerate(points,1):
                    writer.writerow([s,name,n,x0+x,y0+y])
                    color='#942437' if (name=='flowers' and n>27) or (name=='branches' and n==4) or (name=='fan' and n in (5,10,17)) else '#133b54'
                    d.ellipse((x-13,y-13,x+13,y+13),fill=color,outline='white',width=2)
                    d.text((x,y),str(n),anchor='mm',fill='white')
                im.save(here/f'{name}-marked.jpg',quality=95)
if __name__=='__main__': number()
