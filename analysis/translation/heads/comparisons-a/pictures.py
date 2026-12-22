"""Reproduce the contact sheets for the visual comparison using only scan locations."""
from pathlib import Path
from PIL import Image,ImageDraw
import csv,sys,hashlib
here=Path(__file__).resolve().parent
repo=here.parents[3]
small='F003 F024 F030 F088 F093 F113 F178 F179'.split()
with (repo/'index.csv').open() as f:
    files={r['order']:r for r in csv.DictReader(f)}
with (repo/'analysis/herbal-index/voynich.tsv').open() as f:
    loc={r['id']:(r['folio'],files[r['scan']],tuple(map(int,r['box'].split(',')))) for r in csv.DictReader(f,delimiter='\t')}
large=[k for k in loc if k[0]=='H']

def view(k,box=None):
    f,r,b=loc[k]
    with Image.open(repo/r['file']) as im:
        return im.crop(box or b)

def contact(which):
    for start in range(0,len(which),24):
        sheet=Image.new('RGB',(1740,1440),'white')
        draw=ImageDraw.Draw(sheet)
        for i,k in enumerate(which[start:start+24]):
            im=view(k)
            im.thumbnail((288,338))
            x=(i%6)*290
            y=(i//6)*360
            draw.text((x+120,y+1),k,fill='black')
            sheet.paste(im,(x+(290-im.width)//2,y+20))
        sheet.save(here/f'large-{start//24}.jpg',quality=92)
if __name__=='__main__':
    if 'small' in sys.argv:
        for k in small: view(k).save(here/(k+'.png'))
    if 'large' in sys.argv: contact(large)
inspect_groups=[
'051 048 083 003 042 122',
'018 072 074 055 071 080',
'081 045 010 097 102 089',
'116 004 123 094 053 110']
def detail():
    for g,group in enumerate(inspect_groups):
        sheet=Image.new('RGB',(1740,1580),'white')
        draw=ImageDraw.Draw(sheet)
        for i,k in enumerate(group.split()):
            k='H'+k
            im=view(k)
            im.thumbnail((578,766))
            x=(i%3)*580
            y=(i//3)*790
            draw.text((x+220,y+1),str((k,loc[k][0])),fill='black')
            sheet.paste(im,(x+(580-im.width)//2,y+20))
        sheet.save(here/f'detail-{g}.jpg',quality=95)
if __name__=='__main__' and 'detail' in sys.argv: detail()
boxes={
'H110':(580,2910,1830,3738),'H102':(1250,2470,2460,3764),
'H074':(1320,2980,2700,3769),'H072':(1100,2430,2510,3769),
'H051':loc['H051'][2],'H116':(460,1990,2130,3550),
'H003':(780,900,2500,3620),'H048':(660,970,2190,3710),
'H083':loc['H083'][2],'H018':(780,1540,2460,3739),
'H081':(450,610,2710,3610),'H045':(940,1380,2760,3680),
'H010':(170,1470,2590,3710),'H071':(950,1360,2420,3743),
'H080':(740,2510,1800,3610),'H004':(880,2630,2400,3650),
'H053':(920,2540,2010,3560),'H094':(810,2870,1620,3670),
'H097':(630,1180,2470,3490),'H042':(130,1000,2510,3500),
'H122':(5450,400,7750,3720)}
context=['F003','F024','F179','F088','F113']
def focus():
    for k,b in boxes.items():
        im=view(k,b)
        im.thumbnail((720,850))
        im.save(here/(k+'.jpg'),quality=94)
    for k in context:
        x,y,a,b=loc[k][2]
        view(k,(x-300,max(30,y-150),a+320,b+80)).save(here/(k+'-context.png'))
if __name__=='__main__' and 'focus' in sys.argv: focus()

def register():
    import os
    with (repo/'analysis/star-pages/sources.csv').open() as meta:
        reviewed={r['sha256']:r['reviewed'] for r in csv.DictReader(meta)}
    fields=['id','folio','scan','crop_ltrb','local','original_url','author','retrieval','sha256']
    with (here/'locations.tsv').open('w') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow(fields)
        for k in small+large:
            f,r,b=loc[k]
            writer.writerow([k,f,r['order'],','.join(map(str,boxes.get(k,b))),os.path.relpath(repo/r['file'],here),r['yale_original_url'],'Yale University Library, Beinecke MS 408','original date unknown, held locally by '+reviewed[r['sha256']],r['sha256']])
    with (here/'links.md').open('w') as stream:
        stream.write('# Sources for the eight small drawings and selected comparisons\n\nCoordinates are left, top, right, bottom from the upper left of each ordinary colour TIFF. See [locations](locations.tsv) for image IDs, URLs and checksums from the project index.\n\n| Drawing | Scan | Pixels | Original |\n|---|---|---|---|\n')
        for k in small+list(boxes):
            f,r,b=loc[k]
            path=repo/r['file']
            assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
            dim=','.join(map(str,boxes.get(k,b)))
            crop=k+('.png' if k.startswith('F') else '.jpg')
            stream.write(f"| [{k}]({crop}) {f} | {r['order']} | {dim} | [TIFF]({os.path.relpath(path,here)}) · [Yale {r['image_id']}]({r['yale_original_url']}) |\n")
if __name__=='__main__' and 'register' in sys.argv: register()
