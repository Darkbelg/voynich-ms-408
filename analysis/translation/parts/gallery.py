"""Embed the evidence locally, including every one-edit match. The photographs remain linked."""
import csv, io, json, gzip, base64, re
from pathlib import Path
D=Path(__file__).resolve().parent
A=D.parents[1]
def read(p):
    op=gzip.open if p.suffix=='.gz' else open
    with op(p,'rt') as f: yield from csv.DictReader(f,delimiter='\t')
key={d['code']:d['symbol'] for d in read(A/'parallel/groups.tsv')}
book=json.loads((A/'parallel/book.js').read_text().split('=',1)[1].strip().rstrip(';'))
for k,v in book['variants'].items():
    key[k]=v.get('symbol',key[k[:-1]])
key['?']='?'
dims={int(r['order']):[int(r['width']),int(r['height'])] for r in csv.DictReader(open(A.parent/'index.csv'))}
data=[]; urls={}
for name in ['occurrences.tsv','one-edit.tsv.gz','whole.tsv']:
    for w in read(D/name):
        scan=int(w['scan'])
        urls[scan]=[w['folio'],w['local'],w['yale'],*dims[scan]]
        g=w['actual']
        face=''.join(key[s] for s in g.split())
        if 'slants' in w:
            face='◢⚀⚁⚂'[int(w['slants'])] if w['slants']!='0' else '?'
            g='G13 · '+w['slants']+' free slants · '+g
        data.append([w.get('query','whole'),w.get('edit','whole'),scan,w['section'],w['kind'],w['row'],w['ink'],w['box'],g,face,
            w['indexed'],int(w['trial']),w['indexed_cuts'],w['trial_cuts'],w['reading'].split('#')[1],w['object'],int(w['tentative']),w.get('strict','')])
text=json.dumps([data,urls],separators=(',',':'),ensure_ascii=False)
compressed=base64.b64encode(gzip.compress(text.encode(),compresslevel=7,mtime=0)).decode()
assert json.loads(gzip.decompress(base64.b64decode(compressed)))[0]==data
(D/'index.html').write_text((D/'viewer.in').read_text().replace('EVIDENCE_GZIP',compressed))
print(len(data),'records,',len(compressed),'encoded bytes')
