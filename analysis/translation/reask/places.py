"""Sample co-occurring tall shafts and keep the photograph separate from any tip proposal."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from corpus import *
pp=pages()
hh=herbal(pp,plants())
seen=set()
order=[]
for k,ll in hh.items():
    for u in units(ll):
        if seq(u,False)==('G2','G87','G3','G75') and all(m.certain for m in u) and u[0].ink not in seen:
            seen.add(u[0].ink)
            order.append((k,u))
for i in range(3):
    v=[dict(key=f'S{i+1}-{j:02d}',scan=u[0].scan,x0_y0_x1_y1=boxes(u)) for j,(k,u) in enumerate(order[13*i:13*i+13],1)]
    save('reask/set'+str(i+1)+'.tsv',v)
assert len(order)==39
if __name__=='__main__':
    save('reask/places.tsv',[dict(key=f'S{i//13+1}-{i%13+1:02d}',drawing=k,scan=u[0].scan,box=boxes(u),
        start=u[0].ink,ink=addr(u),tip=u[2].ink,original=u[2].strict,word=u[0].word,aliases=str([m.aliases for m in u if m.aliases])) for i,(k,u) in enumerate(order)])
