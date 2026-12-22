"""Verify every local ordinary colour source used in both review packets."""
import csv,hashlib
from .compare import DIR,HERE,table,write
from collections import defaultdict
ROOT=HERE.parents[2]
def main():
    sources=defaultdict(set)
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        catalogue={int(t['order']):t for t in csv.DictReader(f)}
    for folder in (DIR,HERE/'isolation'):
        for filepath in sorted(folder.glob('*/locations.tsv')):
            for t in table(filepath):
                scan=int(t['file'].split('/')[-1][:3])
                assert catalogue[scan]['file']==t['file']
                sources[scan].add(str(filepath))
    for batch in ('early','late','leaf'):
        fp=DIR/(batch+'.tsv')
        for t in table(fp): sources[int(t['scan'])].add(str(fp))
    output=[]
    for scan in sorted(sources):
        meta=catalogue[scan]
        path=ROOT/meta['file']
        with path.open('rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()==meta['sha256']
        output.append(dict(scan=scan,folio=meta['yale_label'],local=str(path),url=meta['yale_original_url'],
             provider=meta['institution'],image_id=meta['image_id'],retrieved=meta['retrieved'],
             sha256=meta['sha256'],packets=' | '.join(sorted(sources[scan]))))
    write(DIR/'sources.tsv',output)
    print(len(output),'photographs verified')
if __name__=='__main__':main()
