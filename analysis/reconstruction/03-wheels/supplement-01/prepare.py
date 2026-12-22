"""One-time filtered register. No writes in parent directories."""
from pathlib import Path
import csv,hashlib
work=Path(__file__).resolve().parent
def read(name,sep=','):
    with (work/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter=sep))
def table(name,head,rows):
    with (work/name).open('w',newline='') as f:
        out=csv.writer(f,delimiter='\t' if name.endswith('.tsv') else ',',lineterminator='\n')
        out.writerow(head.split() if isinstance(head,str) else head)
        out.writerows(rows)
coverage=read('../coverage.csv')
eligible={int(x['scan']) for x in coverage if x['status']=='partial'}
assert eligible==set(range(105,135))-set(range(109,113))
navigation=read('../navigation.csv')
assert {int(p['scan']) for p in navigation}==eligible
reg={int(r['scan']):r for r in read('../sources.csv') if int(r['scan']) in eligible}
roles={int(r['pair']):r for r in read('plan.csv')}
def assignments():
    for i in range(1,11):
        for batch,scans in roles[(i+1)//2].items():
            if batch=='pair' or not scans: continue
            order=list(map(int,scans.split()))[::1 if i%2 else -1]
            assert set(order)<=eligible
            yield f'{i:02}',batch,order
if __name__=='__main__':
    rows=[]
    with (work/'sources.md').open('w') as f:
        print('# Original images · supplement 01\n\nYale University Library, Beinecke MS 408. [Yale](https://collections.library.yale.edu/catalog/2002046) · [Local index](../../../../index.csv) · [Filtered panel coordinates](../navigation.csv) · [Original metadata and checksums](sources.csv). Reused local files, verified against the frozen register. The original retrieval date is not in the index. The creation date is filesystem metadata only. Context links use frozen overviews.\n\nScan | Panels | Local TIFF | Yale TIFF | Context\n---|---|---|---|---',file=f)
        for s,r in reg.items():
            src='../'+r['local']
            assert hashlib.sha256((work/src).read_bytes()).hexdigest()==r['sha256']
            rows.append([src if k=='local' else r[k] for k in r])
            print(f"{s} | {r['panels']} | [{r['image_id']}]({src}) | [Yale]({r['url']}) | [Overview](../lead/context/{s}.jpg)",file=f)
    table('sources.csv',list(reg[105]),rows)
    print(len(rows),'verified')

def repeated(r):
    # Confirmed on the TIFF. Keep the second description, exclude from new coverage.
    return (r['scan'],r['reader'],r['line'])==('115','04','s1B03')
