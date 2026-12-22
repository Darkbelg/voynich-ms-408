"""Read the preserved proposal tables as data, without executing scripts or opening links."""
import csv, html, re
from pathlib import Path
from collections import defaultdict, Counter

HERE=Path(__file__).resolve().parent
SITE=HERE.parent
ROOT=SITE.parents[1]
GARDEN=HERE/'originals/proposals.html'
EARLY=ROOT/'analysis/plant-label-index/first-leaf/originals/extra.html'
CAT=ROOT/'Historical plant matches.csv'

def cells(page):
    text=page.read_text()
    for row in re.finditer(r'<tr\b[^>]*>(.*?)</tr>',text,re.I|re.S):
        parts=re.findall(r'<td\b[^>]*>(.*?)</td>',row[1],re.I|re.S)
        yield text.count('\n',0,row.start())+1, [' '.join(html.unescape(re.sub(r'<[^>]*>',' ',c)).split()) for c in parts]

def read():
    atlas=defaultdict(list)
    for line,r in enumerate(csv.DictReader(CAT.open(encoding='utf-8-sig')),2):
        if r['Section']=='Herbal':
            atlas[r['Folio'],r['Position']].append((line,r))
    early={}
    for n,r in cells(EARLY):
        if len(r)==4 and r[0].startswith('f'):
            early[r[0]]=(n,r[1:])
    garden=defaultdict(list)
    for n,r in cells(GARDEN):
        if len(r)==10:
            garden[r[1]].append((n,*r[2:5]))
    return atlas,early,garden

if __name__=='__main__':
    a,e,g=read()
    print(len(a),len(e),len(g),sum(map(len,g.values())))
    print(Counter(x[3] for v in g.values() for x in v))
    print(set(f.split('-')[0] for f in g)-set(e),set(e)-set(f.split('-')[0] for f in g))
    for f in g:
        if f.endswith('-b') or f.split('-')[0] in ('f18v','f41v','f29r','f9v','f1v','f6v','f96v'):
            page=f.split('-')[0]
            print(page,e.get(page))
            for k,v in g.items():
                if k.split('-')[0]==page:print(k,' / '.join(b+' '+d for n,b,c,d in v))
