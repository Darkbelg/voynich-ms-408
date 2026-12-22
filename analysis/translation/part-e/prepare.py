from pathlib import Path
import csv,hashlib
from PIL import Image,ImageFont,ImageDraw
D=Path(__file__).resolve().parent
R=D.parents[2]
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,cols,rows):
    with (D/(name+'.tsv')).open('w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n');out.writerow(cols.split());out.writerows(rows)
def records(p):
    with p.open() as f: yield from csv.DictReader(f,delimiter='\t' if p.suffix=='.tsv' else ',')
index={r['order']:r for r in records(R/'index.csv') if 178<=int(r['order'])<=182}
specimens={r['id']:(r['scan'],r['box']) for r in records(D.parent/'labels/register.tsv') if 178<=int(r['scan'])<=182 and r['id'].startswith('F')}
def make():
    for sc,rec in index.items():
        path=R/rec['file']
        assert sha(path)==rec['sha256']
        im=Image.open(path)
        keys=[k for k in specimens if specimens[k][0]==sc]
        panels=[(0,im.width)]
        if sc=='178':panels=[(0,2960),(2880,5160),(4960,im.width)]
        if sc=='180':panels=[(0,3030),(2840,5730),(5520,im.width)]
        for n,(x0,x1) in enumerate(panels):
            a=im.crop((x0,0,x1,im.height));a.thumbnail((1420,1730));d=ImageDraw.Draw(a);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
            for k in keys:
                l,t,r,b=map(int,specimens[k][1].split())
                if (l+r)/2<x0 or (l+r)/2>x1:continue
                dx=a.width/(x1-x0);dy=a.height/im.height
                d.text(((l-x0)*dx+8,t*dy+8),k,font=font,fill='#260038',stroke_fill='white',stroke_width=2)
            a.save(D/f'{sc}-{n+1}.jpg',quality=97,subsampling=0)
        print(sc,len(keys),' '.join(keys))
    save('targets','id scan box',[[k]+list(v) for k,v in specimens.items()])
if __name__=='__main__':make()
