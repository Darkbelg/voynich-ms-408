from pathlib import Path
import csv
root=Path.cwd().parents[4]
split=list(csv.DictReader(open('../../split.csv')))
index={int(r['order']):r for r in csv.DictReader(open(root/'index.csv'))}
seen=set()
with open('context/coverage.csv','x') as out,open('context/exclusions.csv','x') as reasons:
 w=csv.writer(out)
 w.writerow(['scan','group','file','sha256','boxes'])
 log=csv.writer(reasons)
 log.writerow(['scan','group','reason'])
 for r in split:
    if r['split']!='test' or r['group'] in seen:continue
    seen.add(r['group'])
    n=int(r['scan'])
    src=index[n]
    w.writerow([n,r['group'],root/src['file'],src['sha256'],'[]'])
    log.writerow([n,r['group'],'No independently established coarse continuous horizontal survey. Earlier narrow windows lack independent vertical passage limits.'])
assert len(seen)==14
