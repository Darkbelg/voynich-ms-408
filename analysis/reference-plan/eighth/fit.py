"""Spacing check at the level of low letter bodies. All x below are relative to the row crop."""
from pathlib import Path
from statistics import median
import csv
d=Path(__file__).resolve().parent
reader=lambda path:list(csv.DictReader(open(path),delimiter='\t'))
# Target narrow rule on each side as read in the photograph. Probe 8 px above/below to show waviness.
# fields are low body centre, approximate x positions in ink/row.png
limits=[(93,61,249),(162,47,235),(130,252,455),(192,240,446),(170,465,671),(232,453,660),(200,688,896),(269,678,886),(236,907,994),(293,892,987),(245,1010,1117),(312,1001,1111),(262,1134,1273),(320,1125,1264),(277,1286,1441),(335,1281,1436),(303,1455,1610),(366,1444,1605)]
def score():
 from PIL import Image
 im=Image.open(d/'ink/row.png').convert('L')
 records=reader(d/'../third/pools/inventory.tsv')
 out=[]
 for i,(y,l,r) in enumerate(limits):
    def trace(x):
        return [min(range(x-9,x+10),key=lambda xx:sum(im.getpixel((xx,j+yy)) for j in range(-1,2))) for yy in range(y-8,y+9)]
    ll,rr=trace(l),trace(r)
    rows=[row for row in records if row['scan']=='136' and int(row['words'].split()[0])//100==136000+23+i and row['class1'] in ('pipe','mixed','')]
    txt=sum(len(row['actual'].split()) for row in rows)
    first,last=rows[0],rows[-1];bbox=[int(row['box'].split()[q]) for row,q in ((first,0),(last,2))]
    widths=[b-a for a,b in zip(ll,rr)]
    out.append(dict(space=i//2+1,part=['upper','lower'][i%2],segment=23+i,y=y+1260,left=int(median(ll))+520,right=int(median(rr))+520,width=int(median(widths)),low=min(widths),high=max(widths),positions=txt,box_width=bbox[1]-bbox[0],addresses=' / '.join(row['ink'] for row in rows)))
 with open(d/'room.tsv','w') as f:
    w=csv.DictWriter(f,fieldnames=out[0],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(out)
if __name__=='__main__':score()
