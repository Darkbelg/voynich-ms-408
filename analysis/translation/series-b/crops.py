"""Recreate unmodified context and enlarged comparison strips with margin rulers."""
from pathlib import Path
from PIL import Image,ImageDraw
import csv,hashlib,os
here=Path(__file__).resolve().parent
repo=here.parents[2]
boxes={4: (561,2508,980,2639),88:(1631,424,2039,529),46:(1172,1124,2178,1251)}
with (repo/'index.csv').open() as f:
    files={int(r['order']):r for r in csv.DictReader(f)}
with (repo/'analysis/star-pages/sources.csv').open() as f:
    dated={r['sha256']:r['reviewed'] for r in csv.DictReader(f)}
def main():
    with (here/'sources.tsv').open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['scan','folio','target_ltrb','context_ltrb','local','original_url','author','version','retrieval','sha256'])
        for k,b in boxes.items():
            r=files[k]
            path=repo/r['file']
            assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
            x,y,a,z=b
            context=(x-320,y-150,a+320,z+155)
            writer.writerow([k,r['yale_label'],','.join(map(str,b)),','.join(map(str,context)),os.path.relpath(path,here),r['yale_original_url'],'Yale University Library, Beinecke MS 408',r['image_id'],'original date unknown, held locally by '+dated[r['sha256']],r['sha256']])
            with Image.open(path) as im:
                im.crop(context).save(here/f'{k}.png')
                starts=[(x-60,a+60)] if k!=46 else [(1100,1630),(1630,2240)]
                for n,(l,t) in enumerate(starts):
                    strip=im.crop((l,y,t,z)).resize(((t-l)*3,(z-y)*3))
                    sheet=Image.new('RGB',(strip.width,strip.height+40),'white')
                    sheet.paste(strip,(0,20))
                    d=ImageDraw.Draw(sheet)
                    for i in range(l,t):
                        if i%10: continue
                        q=(i-l)*3
                        for h in [19,strip.height+20]:
                            d.line((q,h,q,h+(-5 if h==19 else 5)),fill='black')
                            if not i%20: d.text((q-10,h+(-19 if h==19 else 6)),str(i),fill='black')
                    sheet.save(here/f'{k}-{n}.png')
if __name__=='__main__': main()

def details():
    for k,b in {4:[(549,2480,694,2617),(780,2517,992,2640)],88:[(1785,416,2050,526)],46:[(1340,1130,1524,1247),(2020,1095,2202,1222)]}.items():
        with Image.open(repo/files[k]['file']) as im:
            for n,(x,y,a,z) in enumerate(b):
                im.crop((x,y,a,z)).resize(((a-x)*6,(z-y)*6)).save(here/f'{k}-extra{n}.png')
if __name__=='__main__': details()

def wide():
    with Image.open(repo/files[46]['file']) as im:
        im.crop((300,765,2580,1550)).resize((1824,628)).save(here/'46-wide.png')
if __name__=='__main__': wide()
