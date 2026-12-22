"""Index the independent measurements, without averaging differences away."""
from extract import ROOT,table,map_view
from pathlib import Path
import numpy as np
import json

# Reader, location, plane, half-open band, recorded facing gaps (see originals).
data=[
 ('a','s003-002','view',[190,226],[(157,174),(215,218),(246,263),(284,346),(373,393),(402,412)]),
 ('b','s003-002','view',[192,226],[(157,175),(216,218),(246,263),(284,345)]),
 ('c','s121-004','view',[159,176],[(143,153),(175,191),(222,226),(245,248),(266,278),(301,308)]),
 ('d','s121-004','view',[157,175],[(143,153),(176,191),(222,226),(245,248),(266,278),(302,308),(330,363),(475,509)]),
 ('e','s157-005','view',[82,106],[(57,63),(75,83),(122,127),(148,151),(173,199)]),
 ('f','s157-005','view',[87,101],[(56,64),(75,84),(121,128),(147,152),(172,200),(221,224)]),
 ('g','s158-022','spiral',[79,96],[(1286,1288),(1313,1318),(1344,1347),(1361,1373),(1393,1404)]),
 ('h','s158-022','spiral',[80,100],[(933,949),(989,1008),(1033,1039),(1239,1245),(1360,1373),(1392,1405)]),
 ('i','s206-001','source',[211,233],[(927,932),(944,951),(964,968),(980,986),(993,1004)]),
 ('j','s206-001','source',[214,230],[(965,967),(981,985),(993,1003),(1023,1027)])]


def compile_notes():
    folder=ROOT/'development'
    regions={r['id']:r for r in table(folder,'regions')}
    for reader,k,plane,band,gaps in data:
        r=regions[k]
        spiral=table(folder,'spiral') if plane=='spiral' else None
        convert=map_view(r,None,spiral) if plane!='source' else lambda u,v:(u,v+0*u)
        for a,b in gaps:
            u=np.arange(a,b+1)
            x,y=convert(u,sum(band)/2)
            X,Y=convert(u[None,:],np.array(band)[:,None])
            yield dict(id=f'close-{reader}-{k}-{a}',reader=reader,scan=int(r['scan']),
                       image_id=r['image_id'],panel=r['panel'],parent_ids=[k] if not spiral else [k,'s158-023'],
                       plane=plane,band=band,edges=[a,b],columns=b-a,
                       source_arc=round(float(np.hypot(np.diff(x),np.diff(y)).sum()),3),
                       box=[int(np.floor(X.min())),int(np.floor(Y.min())),int(np.ceil(X.max())),int(np.ceil(Y.max()))],
                       evidence=['readers/'+reader+'.md',str(ROOT/r['source']),
                                 str(folder/'spiral.png' if spiral else ROOT/r['view'])])


if __name__=='__main__':
    with Path('development/close.jsonl').open('w') as stream:
        for record in compile_notes():
            stream.write(json.dumps(record,separators=(',',':'))+'\n')
