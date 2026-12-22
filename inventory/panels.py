"""Concordance for navigation. Bounds approximate, in unrotated TIFF pixels."""
from pathlib import Path
import csv
root=Path(__file__).resolve().parent
scans={int(r['order']):r for r in csv.DictReader(open(root.parent/'index.csv'))}
# First visit and next panel start in left-to-right scan order. A second y band on 158.
splits={
121:('67r1 67r2',[2500]),122:('67v2 67v1',[2510]),
123:('68r1 68r2 68r3',[2450,4510]),124:('68v3 68v2 68v1',[3520,5590]),
126:('69v 70r1 70r2',[3030,5340]),127:('70v2',[]),128:('70v1',[]),
130:('71v 72r1 72r2 72r3',[2330,4290,6010]),131:('72v3 72v2',[3540]),132:('72v1',[]),
155:('85r1',[]),156:('85r2 86v4 86v6',[3010,5410]),157:('86v5 86v3',[2280]),
158:('85v2 86r4 86r6 85v1 86r3 86r5',[3100,5620]),
162:('88v 89r1 89r2',[2850,5210]),163:('89v2',[]),164:('89v1 90r1 90r2',[2990,5370]),
165:('90v2',[]),166:('90v1',[]),170:('94v 95r1 95r2',[2960,5380]),171:('95v2',[]),172:('95v1',[]),
178:('100v 101r-L 101r-R',[2910,5200]),179:('101v2',[]),180:('101v1 102r1 102r2',[2870,5230]),
181:('102v2',[]),182:('102v1',[]),208:('flyleaf-v inside-back-cover',[2620])}
notes={
2:'Lining partly behind flap. Exposed adjacent page edge belongs to 003.',
99:'Ink in flower opening probably repeats 101. Do not count as a separate label.',
100:'Reverse of opening on 099. Background visible.',
101:'Likely actual source of lettering seen through 099.',
122:'Far-right strip may repeat the exposed edge of 123.',
123:'Right wheel crosses a vertical crease near x6460.',124:'Spiral crosses crease near x1580.',
126:'Right diagram and paragraph cross crease near x7360.',
127:'Left sliver repeats green rays of 126. Fold through fish wheel.',128:'Separate ram wheel.',
130:'Four wheels. Creases through outer illustrations. Hole on 72r1 shows another surface. Compare 132.',131:'Two wheels. Left one spans a fold.',
132:'Separate balance wheel. Reverse of hole on 130.',155:'Folded view. Left sliver from adjacent page.',
156:'Three distinct panels. Two diagrams then dense text.',157:'Foliated panel then rotated blocks.',
158:'One continuous composition across six physical panels. Nine circles. Middle tier crosses horizontal fold.',
160:'Vertical writing at left visible again as exposed edge on later views.',
162:'Exposed narrow strip at left repeats adjacent writing. Outer text crosses a fold near x7350.',
163:'Foliated foldout portion. Compare exposed neighbouring strip.',164:'Third panel differs from 165. Exposed left strip.',
165:'Yale says 90r. Numbered face corresponds to 90v2 in conventional numbering. No repeated plant from 164.',
166:'Separate panel with blue flowers.',170:'Narrow exposed strip at left. Three primary illustrated faces.',
171:'Numbered face. Left sliver shows part of 170.',172:'Different plant from 171.',
178:'One continuous 101r field across a fold. L and R are physical subdivisions.',
179:'Numbered face. Distinct from left of 180. ZL joins the side under 101v.',
180:'Three fields. Far right has a flap and crease near x7220.',181:'Numbered portion. Strip of 103r behind.',
182:'Separate portion. Large stain.',207:'Flyleaf recto. Check impressions separately.',208:'Flyleaf verso and inside cover. Flap hides part.'}
def panels(n):
    s=scans[n];w=int(s['width']);h=int(s['height'])
    if n not in splits:return [(s['yale_label'],(0,0,w,h))]
    names,edges=splits[n]
    xs=[0]+edges+[w];ys=[0,3600,h] if n==158 else [0,h]
    boxes=[(x,y,r,b) for y,b in zip(ys,ys[1:]) for x,r in zip(xs,xs[1:])]
    assert len(names.split())==len(boxes)
    return list(zip(names.split(),boxes))
def at(n,x,y):
    return next((k for k,(l,t,r,b) in panels(n) if l<=x<r and t<=y<b),'edge')
if __name__=='__main__':
    with open(root/'panels.csv','w') as f:
        out=csv.writer(f);out.writerow(['scan','yale_label','image_id','file','panel','left','top','right','bottom','view_note'])
        for n,s in scans.items():
            for panel,box in panels(n):
                out.writerow([n,s['yale_label'],s['image_id'],s['file'],panel,*box,notes.get(n,'')])
