"""Generate blinded visual check of first guides. Do not change the visual book."""
import csv, subprocess, tempfile, sys
from random import Random
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'blocks'))
from study import read,save,TEST,OUT,ROOT,pages,FACES
def main():
    directory=ROOT/'initials'
    directory.mkdir(exist_ok=True)
    guide=list(read(here.parent/'parallel/review/late-guide/examples.tsv'))
    rng=Random(170408)
    rows=[r for r in read(OUT/'lines.tsv') if int(r['scan']) in TEST and int(r['eligible'])]
    targets=[r for r in rows if r['groups'].split()[0] in ('G7','G3','G6','G4','?')]
    assert len(targets)==111
    targets+=rng.sample([r for r in rows if r not in targets],9)
    rng.shuffle(targets)
    pgs=pages(TEST)
    records=[]
    for panel in range(1,7):
        with tempfile.TemporaryDirectory(dir=here) as td:
            paths=[];detail=[]
            for j,r in enumerate(targets[20*(panel-1):20*panel],1):
                n=int(r['scan']);i=int(r['row']);row=pgs[n][i]
                m=row.m[0]
                x=m.box[0]-28;y=round(row.y)-128
                out=Path(td)/f'{j}.png'
                src=ROOT.parents[1]/FACES[n]['file']
                subprocess.run(['vips','crop',src,out,str(x),str(y),'364','210'],check=True)
                paths.append(str(out))
                assert not any(int(g['scan'])==n and int(g['left'])<x+364 and int(g['right'])>x and int(g['top'])<y+210 and int(g['bottom'])>y for g in guide)
                d=dict(panel=panel,tile=j,ink=m.id,source=str(src.relative_to(ROOT.parents[1])),left=x,top=y)
                detail.append(d)
                records.append(dict(**d,scan=n,folio=r['folio'],row=i,star=r['star'],current=r['groups'].split()[0],box=' '.join(map(str,m.box))))
            subprocess.run(['vips','arrayjoin',' '.join(paths),directory/f'p{panel}.png','--across','4','--shim','10','--background','245'],check=True)
            save(directory/f'p{panel}.tsv',detail)
    save(here/'design/panel-key.tsv',records)
if __name__=='__main__':main()
