"""Supply the two readers with low-body intervals, no model or editorial calls."""
from ..model import *
from ..decisions import assign
from PIL import Image,ImageDraw,ImageFont
from random import Random
folder=HERE/'inspection'
temp=Path('/tmp/ms408new/sheets')
temp.mkdir(parents=True,exist_ok=True)
def generate():
    ps=book()
    rs=assign(ps)
    targets={(int(t['scan']),int(t['ink'])) for t in table(folder/'before.tsv') if t['kind']=='line' and t['previous']!=t['proposal']}
    assert len(targets)==615
    chosen=[]
    control=[]
    for s,rr in rs.items():
        pg=ps[s-1]
        for row in rr:
            if row.kind!='line':continue
            for a,b,role,l,r in row.contexts():
                if role!='line':continue
                t=dict(scan=s,row=row.n,left=a.ink,right=b.ink,x=(a.box[2]+b.box[0])//2,y=(a.box[1]+a.box[3]+b.box[1]+b.box[3])//4,
                       left_center=(a.box[2]+a.box[0])//2,right_center=(b.box[2]+b.box[0])//2)
                if (s,a.ink) in targets:chosen.append(t)
                elif pg['evidence'][a.idx][1] in ('joined','strong') and a.codes and b.codes:control.append(t)
    rng=Random(1701)
    chosen+=rng.sample(control,85)
    chosen.sort(key=lambda t:(t['scan'],t['row'],t['x']))
    assert len(chosen)==700
    for i in range(10):write(folder/f'{i}.tsv',chosen[70*i:70*i+70])
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
    for i in range(70):
        sheet=Image.new('RGB',(1400,1300),'white')
        draw=ImageDraw.Draw(sheet)
        for scan,items in groupby(enumerate(chosen[10*i:10*i+10]),key=lambda v:v[1]['scan']):
            pg=ps[scan-1]
            with Image.open(HERE.parents[2]/pg['source']) as orig:
                for j,t in items:
                    x,y=t['x'],t['y']
                    l=j%2*700
                    top=j//2*260
                    sheet.paste(orig.crop((x-340,y-110,x+340,y+110)),(l+10,top+29))
                    draw.text((l+12,top+2),f"{t['left']} / {t['right']}    x{x} y{y}",font=font,fill='black')
                    for h in (top+27,top+250):
                        draw.line((l+350,h,l+350,h+(-8 if h==top+27 else 8)),fill='red',width=2)
        sheet.save(temp/f'{i:02}.png')
if __name__=='__main__':generate()
