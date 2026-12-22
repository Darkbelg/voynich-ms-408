from pathlib import Path
import hashlib, csv, subprocess as sp
here=Path(__file__).parent.resolve()
root=here.parents[2]
def read(p):
    with open(root/p) as f:return list(csv.DictReader(f))
targets={163:(235,2380,1940,1410,750,3170,420,230),178:(1620,315,2000,1580,2640,1210,340,220),180:(1200,155,1920,1660,2070,920,320,220)}
I={r['order']:r for r in read('index.csv')}
rows=[]
for r in read('analysis/dictionary/10-review/corpus/sources.csv'):
    s=int(r['order'])
    if s not in targets:continue
    assert I[r['order']].items()<=r.items()
    file=root/r['file']
    with file.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
    rows.append(dict(r,file='../../../'+r['file']))
    x,y,w,h,a,b,c,d=targets[s]
    sp.run(['vipsthumbnail',str(file),'--size','1650x1250','-o',str(here/f'{s}.jpg')+'[Q=95]'],check=True)
    for name,args in [('context',(x,y,w,h)),('site',(a,b,c,d))]:
        sp.run(['vips','crop',str(file),str(here/f'{s}-{name}.png'),*map(str,args)],check=True)
    sp.run(['vips','resize',str(here/f'{s}-site.png'),str(here/f'{s}-large.png'),'4','--kernel','nearest'],check=True)
with open(here/'source.tsv','w') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
    writer.writeheader(); writer.writerows(rows)
    # Make smaller context copies and focused pixel views.
for s,(left,top,width,height) in {163:(841,3225,234,121),178:(2748,1268,124,111),180:(2171,994,120,72)}.items():
    sp.run(['vips','copy',str(here/f'{s}-context.png'),str(here/f'{s}-context.jpg')+'[Q=95]'],check=True)
    a,b=targets[s][4:6]
    sp.run(['vips','crop',str(here/f'{s}-site.png'),str(here/f'{s}-tight.png'),str(left-a),str(top-b),str(width),str(height)],check=True)
    sp.run(['vips','resize',str(here/f'{s}-tight.png'),str(here/f'{s}-smooth.png'),str(7 if s==163 else 12)],check=True)
