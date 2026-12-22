"""Exploratory cross-check against the earlier margin-star assignments."""
from study import *
lines={(r['scan'],r['row']):r for r in get('../blocks/tests/lines.tsv')}
sites={}
for r in get('probabilities.tsv'):
    if r['family']==focus:sites[r['word']]=r
matches=[]
for r in get('occurrences.tsv'):
    if r['kind']!='whole' or (r['scan'],r['row']) not in lines:continue
    line=lines[r['scan'],r['row']]
    assert r['ink'].split()[2] in line['ink'].split()
    matches.append(dict(scan=r['scan'],row=r['row'],word=r['word'],tall=r['tall'],partition=r['partition'],eligible=line['eligible'],
                    star=line['star'],zone=sites[r['word']]['zone'],firm=r['firm']))
save('star-sites.tsv',matches)
for p in ['all']+parts:
    a=[r for r in matches if p=='all' or p==r['partition']]
    b=[r for r in a if r['eligible']=='1']
    print(p,len(a),len(b),Counter((r['tall'],r['star']) for r in b))
    print('by site', Counter((r['tall'],r['star'],r['zone']) for r in b))
    print('distinct rows',Counter((t,s) for n,i,t,s in set((r['scan'],r['row'],r['tall'],r['star']) for r in b)))
print('by folio')
for n in sorted(set(r['scan'] for r in matches)):
    print(n,[(r['row'],r['star'],r['tall']) for r in matches if r['scan']==n and r['eligible']=='1'])
