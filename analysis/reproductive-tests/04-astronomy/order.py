"""Descriptive comparisons, not blind inference. Run in this directory."""
from math import atan2,degrees
from itertools import product
from pathlib import Path
import csv,re
def orders(src,ref):
    for d,k in product([1,-1],range(len(src))):
        seq=''.join(src[(k+d*j)%len(src)] for j in range(len(src)))
        yield (src,ref,d,k,seq,sum(a==b for a,b in zip(seq,ref)))
# S Saturn, J Jupiter, M Mars, A Sun, V Venus, E Mercury, B Moon.
with open('seven.csv','w') as f:
    o=csv.writer(f)
    o.writerow(['moving','target','step','zero_based_start','arranged','matches'])
    for a,b in [('SJMAVEB','BEVAMJS'),('SJVE BAM'.replace(' ',''),'EMSABJV'),('SJVEBAM','SJMAVEB'),('EMSABJV','SJMAVEB')]:
        for src in ([a] if b=='BEVAMJS' else [a,a.translate(str.maketrans('AB','BA'))]):
            variants=list(orders(src,b))
            o.writerows(variants)
            print(max(variants,key=lambda v:v[-1]))
txt=Path('../../../handoff/sources/ZL3b-n.txt').read_text()
labels=re.findall(r'^<f69v\.\d+,@Ri>\s+<![^>]+>(\S+)',txt,re.M)
assert len(labels)==28
with open('stations.csv','w') as f:
    o=csv.writer(f)
    o.writerow(['direction','locus3','locus4','locus10','text3','text4','text10'])
    for d,k in product([1,-1],range(28)):
        ix=[(k+i*d)%28 for i in [0,1,7]]
        o.writerow([d]+[j+4 for j in ix]+[labels[j] for j in ix])
# Continuous free rotation and either reflection. Necessary pairwise separation test.
stars=list(csv.DictReader(open('../../sky/challenge/centres.csv')))
mini=[r for r in stars if r['group']=='mini']
group=tuple(sum(int(r[t]) for r in mini)/len(mini) for t in ['x_px','y_px'])
targets=[group,(4963,1297),(5200,2530)]
with open('angles.csv','w') as f:
    o=csv.writer(f)
    o.writerow(['cx','cy','clockwise_from_top3','angle4','angle10','short_3_to_4','short_3_to_10'])
    for x,y in product([5880,5930,5980],[1760,1810,1860]):
        ang=[degrees(atan2(u-x,y-v))%360 for u,v in targets]
        row=[x,y]+ang+[abs((v-ang[0]+180)%360-180) for v in ang[1:]]
        o.writerow(row)
        print([round(i,2) for i in row])
