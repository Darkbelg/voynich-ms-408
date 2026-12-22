"""Recheck source and derivative hashes. Scan and page identifiers remain unchanged."""
from register import *
from concurrent.futures import ThreadPoolExecutor
def verify(pair):
    target,digest=pair
    assert target.is_file() and sha(target)==digest,(target,digest)
def run():
    manifest={S/x['local']:x['sha256'] for x in read(S/'sources.tsv')}
    print('Shelf original and metadata files',len(manifest))
    for k,x in views.items():
        assert S/x['original'].split('#')[0] in manifest
        for key in ['image','thumb']:manifest[S/x[key]]=x[key+'_sha256']
    print('With views and thumbnails',len(manifest))
    meta=read(A/'dictionary/10-review/corpus/sources.csv',',')
    for s,x in Y.items():
        assert meta[s-1]['sha256']==x['sha256'] and x['yale_original_url']==meta[s-1]['yale_original_url']
        manifest[A.parent/x['file']]=x['sha256']
    for k,obj in art.items():
        assert obj['sha256']==sha(A/'herbal-index/views'/(k+'.jpg')) or obj['sha256']==Y[int(obj['scan'])]['sha256']
    with ThreadPoolExecutor(max_workers=5) as pool:list(pool.map(verify,manifest.items()))
    print('Verified',len(manifest),'local files including 213 Yale originals')
if __name__=='__main__':run()
