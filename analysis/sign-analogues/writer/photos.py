"""Copy rectangular views of original scans using vips, without resampling."""
from test import d,table,save
from pathlib import Path
import subprocess,hashlib,csv
root=d.parents[2]
src={int(r['order']):r for r in table(root/'analysis/dictionary/10-review/corpus/sources.csv',',')}
loc={int(r['word']):r for r in table(d/'locations.tsv')}
seen=set()
rect=[]
def crop(name,i,x,y,w,h):
    r=src[i]
    p=root/r['file']
    if i not in seen: assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
    seen.add(i)
    subprocess.run(['vips','crop',p,d/(name+'.png'),*map(str,(x,y,w,h))],check=True)
    rect.append([name+'.png',i,x,y,w,h,r['file']])
crop('f103r',183,242,1950,2070,400)
crop('f114r',201,145,1618,990,275)
for n,r in enumerate(table(d/'frames.tsv'),1):
    if r['sides']!='2':break
    for v in ['long','short']:
        w=int(r[v])
        x,y,R,b=zip(*(map(int,loc[t]['box'].split()) for t in (w-1,w,w+1)))
        crop(str(n)+v,int(loc[w]['scan']),min(x)-120,min(y)-109,max(R)-min(x)+240,max(b)-min(y)+218)
save('views','detail scan x y width height source_from_root',rect)
ledger=[]
for i in sorted(seen):
    r=src[i]
    ledger.append(['../../../'+r['file'],r['yale_original_url'],r['institution'],r['retrieved'],r['image_id'],r['sha256']])
for r in table(root/'analysis/germanic/ref/sources.tsv'):
    ledger.append(['../../germanic/ref/'+r['path'],r['url'],r['authors'],r['retrieved_utc'],r['version'],r['sha256']])
save('sources','file url author retrieved version sha256',ledger)
