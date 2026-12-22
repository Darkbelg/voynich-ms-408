"""Conservative exclusion where white pixels can affect the filter footprint."""
import json
from collections import Counter,defaultdict
import numpy as np
from PIL import Image
from build_index import HERE,THREE,C,rows

D=HERE/'development'
views={r['parent_ids'][0]:THREE/r['view'] for r in rows(C/'relations.jsonl') if r['kind']!='spiral'}
by_scan=defaultdict(Counter)
last=None
with (D/'catalogue.tsv').open() as meta, (D/'padding.tsv').open('x') as out:
    next(meta)
    for line in meta:
        key,scan,_,parent,scale,*tail=line.rstrip('\n').split('\t')
        if tail[-2]:
            continue
        if parent!=last:
            with Image.open(views[parent]) as im:
                white=np.asarray(im.convert('L'))==255
            h,w=white.shape
            sums=np.pad(white.cumsum(axis=0,dtype=np.int32).cumsum(axis=1,dtype=np.int32),((1,0),(1,0)))
            last=parent
        u,v,U,V=map(int,tail[4:8])
        x,y,X,Y=max(u-12,0),max(v-12,0),min(w,U+12),min(h,V+12)
        n=int(sums[Y,X]-sums[y,X]-sums[Y,x]+sums[y,x])
        if n>=16 or U>w:
            print(key,n,sep='\t',file=out)
            by_scan[int(scan)][scale]+=1
print(sum(by_scan.values(),Counter()))
with (D/'losses.jsonl').open('x') as out:
    for s in rows(D/'coverage.jsonl'):
        count=by_scan[s['scan']]
        print(json.dumps(dict(scan=s['scan'],padding=count,
                              ranked_pool=s.get('available',0)-sum(count.values()))),file=out)
