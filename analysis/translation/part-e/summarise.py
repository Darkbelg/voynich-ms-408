from prepare import *
from collections import Counter
written={}
for line in (D/'decisions.txt').read_text().splitlines():
    ids,note=line.split(' | ')
    key,cls,extent,confidence=ids.split()
    key='F'+key
    assert key in specimens and key not in written
    assert cls in {'blade','root','both','other'}
    assert extent in {'whole','single','shoot','unclear','base'}
    assert confidence in {'high','medium','low'}
    written[key]=[key,*specimens[key],cls,extent,confidence,note]
assert set(written)==set(specimens)
data=[written[k] for k in specimens]
save('observations','id scan box class extent confidence observation',data)
for sc,rec in index.items():
    print(sc,Counter(x[3] for x in data if x[1]==sc))
    assert sha(R/rec['file'])==rec['sha256']
print(Counter(x[3] for x in data),Counter(x[5] for x in data))
print(Counter(x[4] for x in data if x[3]=='blade'))
save('sources','scan yale_label image_id author local original retrieval_date version sha256',[[sc,rec['yale_label'],rec['image_id'],'Yale University Library, Beinecke MS 408',rec['file'],rec['yale_original_url'],'2026-12-18','archive-01 ms408-035.tar.zst',rec['sha256']] for sc,rec in index.items()])
paths=['index.csv','analysis/alternation/sources.tsv']+['analysis/dictionary/10-review/visual/reader-guide/'+n for n in ('definitions.tsv','key.png','variants.png')]+['analysis/parallel/review/late-guide/'+n for n in ('definitions.tsv','key.png')]+['analysis/translation/part-e/'+n for n in ('targets.tsv','observations.tsv','protocol.txt')]
with (D/'inputs.sha256').open('w') as f:
    for p in paths:print(sha(R/p),' '+p,file=f)
