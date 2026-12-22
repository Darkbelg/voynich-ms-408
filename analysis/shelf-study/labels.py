from corpus import *
from math import hypot
def center(b):return (b[0]+b[2])/2,(b[1]+b[3])/2
def dx(x,l,r):return max(0,l-x,x-r)
def distance(x,y,b):
    l,t,r,v=b
    return hypot(dx(x,l,r),dx(y,t,v))+.22*abs(x-(l+r)/2)+.06*abs(y-(t+v)/2)
def rect(t):return tuple(map(int,t.split(',')))
def assigned(rr):
    vessels=[v for v in read(D/'vessels.tsv') if v['confidence']=='high' and v['object'].startswith('V')]
    frags=defaultdict(list)
    for k in art:
        s,b=artbox(k)
        if k.startswith('F'):frags[s].append((k,b))
    for r in rr:
        if r.k!='label' or not frags[r.s]:continue
        x,y=center(bbox(r.m))
        vs=next((v['object'] for v in vessels if int(v['scan'])==r.s and distance(x,y,rect(v['label_box']))<45),None)
        scores=sorted((distance(x,y,b),k) for k,b in frags[r.s])
        near,k=scores[0]
        nxt,k2=scores[1]
        yield dict(object=vs or k,alt=k if vs else k2,distance=round(near),gap=round(nxt-near),assigned='vessel' if vs else ('close' if near<130 and nxt-near>=45 else 'ambiguous'),**r.at(0,len(r.m)))
if __name__=='__main__':
    items=list(assigned(load()))
    table(D/'work/labels-fit.tsv',items)
    print(Counter(x['assigned'] for x in items))
    for x in items:
        if x['object'].startswith('V') or x['object'] in ('F120','F094'):print(x['object'],x['scan'],x['row'],x['actual'],x['assigned'],x['box'])
