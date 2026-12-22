"""Preserve reader intervals at the measured view positions. No consensus segmentation."""
import numpy as np
from extract import ROOT,table,map_view
from integrate_boundaries import LAYOUT,OUTPUT,save,combine
from spans import observations

# Transcribed from the individual accounts. All intervals are half-open in the named view.
MEASUREMENTS=[
 ('k','s009-004',[120,142],[(240,262),(328,337),(343,358),(372,377),(398,403),(425,431),
                             (460,480),(549,571),(578,600),(608,624),(653,662),(684,690)]),
 ('l','s009-004',[120,140],[(240,261),(328,337),(343,359),(373,377),(398,403),(425,430),
                             (460,488),(511,518),(549,571),(577,600),(606,625),(653,661),(683,690)]),
 ('m','s134-011',[102,119],[(497,507),(525,531),(558,561),(573,577),(588,589),(600,602),
                             (604,651),(689,698),(718,720),(727,733),(740,750),(759,766),
                             (778,782),(800,804),(823,830),(842,843),(851,907)]),
 ('n','s134-011',[108,116],[(601,652),(659,674),(689,698),(717,720),(727,733),(739,750),(853,907)]),
 ('o','s170-008',[82,96],[(58,67),(75,91),(131,141),(167,169),(185,196),(203,215),(224,231),
                            (243,257),(266,272),(279,317),(345,357),(366,374),(385,396),
                            (409,413),(431,435),(460,466),(493,497)]),
 ('p','s170-008',[74,94],[(58,67),(74,91),(131,141),(166,169),(246,257),(266,272),(279,318),
                            (345,358),(366,374),(384,396),(409,413),(430,436),(461,467),
                            (493,498),(510,515)]),
 ('q','s197-001',[120,153],[(1072,1111),(1136,1150),(1159,1169),(1182,1194),(1257,1268),(1314,1353),
                              (1381,1395),(1415,1436)]),
 ('r','s197-001',[115,145],[(1136,1150),(1159,1169),(1182,1194),(1214,1216),(1231,1232),
                              (1257,1267),(1315,1353),(1381,1395)])]


def notes():
    regions={r['id']:r for r in table(LAYOUT,'regions')}
    windows={r['id']:r for r in table(LAYOUT,'rings')}
    for reader,k,band,intervals in MEASUREMENTS:
        row=regions[k]
        window=windows.get(k)
        convert=map_view(row,window)
        for a,b in intervals:
            u=np.arange(a,b+1)
            x,y=convert(u,sum(band)/2)
            X,Y=convert(u[None,:],np.array(band)[:,None])
            yield dict(id=f'close-{reader}-{k}-{a}',reader=reader,scan=int(row['scan']),
                       image_id=row['image_id'],panel=row['panel'],parent_ids=[k],
                       plane='view',band=band,edges=[a,b],columns=b-a,
                       source_arc=round(float(np.hypot(np.diff(x),np.diff(y)).sum()),3),
                       box=[int(np.floor(X.min())),int(np.floor(Y.min())),int(np.ceil(X.max())),int(np.ceil(Y.max()))],
                       evidence=[f'reserve/readers/{reader}.md',str(ROOT/row['source']),str(ROOT/(window or row)['view'])],
                       uncertain_colour_edge=(k=='s009-004' and a in (460,511)))


def reviews():
    notes={
      's071-010':([135,1110,1095,1650],'Pale horizontal shading underneath the dark rows, green edge at right. No reliable facing edges.'),
      's106-008':([1310,2540,2150,3130],'Very faint grey bands left of the brown stalk. No clear returns or defensible division.'),
      's198-004':([325,0,750,450],'Faint near-vertical streaks below top edge, possibly transferred. Cannot resolve flanks or orientation.')}
    seen=set()
    for r in observations(OUTPUT/'relations.jsonl'):
        if r['lines']: continue
        key=r['parent_ids'][0]
        seen.add(key)
        context,note=notes[key]
        yield dict(id='review-'+key,note=note,context=context,probes=[],
                   **{k:r[k] for k in ('scan','image_id','panel','parent_ids','box','source','view','ccw')})
    assert seen==notes.keys()


if __name__=='__main__':
    save('close.jsonl',notes())
    save('exceptions.jsonl',reviews())
    for name in ('close.jsonl','exceptions.jsonl'):
        combine(name)
