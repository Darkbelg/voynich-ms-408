"""Check the ordinary Yale TIFFs against the existing source manifest."""
import csv, hashlib
from .collect import ROOT, OUT, table, write

if __name__=='__main__':
    data=list(table(OUT/'cases.tsv'))
    scans={int(t['scan']):(t['local'],t['yale']) for t in data}
    sources=[]
    with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
        for t in csv.DictReader(f):
            s=int(t['order'])
            if s not in scans:continue
            src=ROOT/t['file']
            assert scans[s]==(str(src),t['yale_original_url'])
            with src.open('rb') as img:
                assert hashlib.file_digest(img,'sha256').hexdigest()==t['sha256']
            sources.append(dict(t,local=str(src)))
    assert len(sources)==len(scans)
    write(OUT/'sources.tsv',sources)
