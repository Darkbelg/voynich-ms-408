"""Adapted from frequency/common.py and frequency/inventory.py for an independent export."""
from pathlib import Path
from collections import Counter,defaultdict
import csv
root=Path(__file__).resolve().parent
def read(n):
    with open(root/n) as f: yield from csv.DictReader(f,delimiter='\t')
def save(n,items):
    with open(root/n,'w') as f:
        out=csv.DictWriter(f,fieldnames=items[0],delimiter='\t',lineterminator='\n');out.writeheader();out.writerows(items)
marks=defaultdict(list)
import subprocess,sys
if not (root/'book.tsv.tmp').exists() or '--refresh' in sys.argv:
    with open(root/'book.tsv.tmp','wb') as out:
        subprocess.run(['node',root/'../display.cjs',*map(str,range(1,214))],stdout=out,check=True)
with open(root/'book.tsv.tmp') as f:
    for m in csv.reader(f,delimiter='\t'):
        marks[int(m[1])].append(m)
words=[]
for r in read('../../dictionary/10-review/visual/symbols/words.tsv'):
    w=int(r['word'])
    if w not in marks:continue
    ms=marks[w]
    flags=bool(r['span'] or r['features'] or int(r['segment'])>=900 or any(m[11]=='1' for m in ms))
    signs=''.join('?' if m[6]=='1' else m[5] for m in ms)
    words.append({**r,'signs':signs,'w':w,'flag':flags,'ok':not flags and '?' not in signs,'firm':'possible' not in (r['before']+r['after'])})
"""Section and location of each run, including excluded ones."""

panels=defaultdict(list)
for row in csv.DictReader(open(root/'../../../inventory/panels.csv')):
    panels[int(row['scan'])].append(row)
plants={(int(r['scan']),r['folio']) for r in csv.DictReader(open(root/'../../plant-label-index/herbal.csv'))}
def panel(r):
    x,y,a,b=map(int,r['box'].split())
    p=panels[int(r['scan'])]
    return 'f'+max(p,key=lambda j:max(0,min(a,int(j['right']))-max(x,int(j['left'])))*max(0,min(b,int(j['bottom']))-max(y,int(j['top']))))['panel']
def section(n,p):
    if (n,p) in plants:return 'plant'
    if 121<=n<=126:return 'sky'
    if 127<=n<=134:return 'zodiac'
    if 161<=n<=164 or 175<=n<=182:return 'jars'
    if 135<=n<=154:return 'baths'
    if 183<=n<=205:return 'final'
    if 155<=n<=158 or n==114:return 'diagrams'
    return 'other'
sections=['sky','zodiac','plant','jars','baths','final','diagrams','other']
label={}
wheel={}
for z in read('../lunar-actions/label_test.tsv'):
    for w in z['runs'].split():
        label[int(w)]=z['kind']
        wheel[int(w)]='f'+z['wheel']
stars=[6,*range(10,38),*range(55,79)]
for r in words:
    n=int(r['scan']);s=int(r['segment']);p=wheel.get(r["w"]) or panel(r)
    r.update(n=n,s=s,p=p,sec=section(n,p),site=label.get(r['w'],'star' if n==123 and s in stars else ''))
    r['reason']='duplicate through hole' if (n,s)==(130,79) else 'edge or extra' if s>=900 else 'span or feature' if r['flag'] else 'unresolved or tentative' if not r['ok'] else ''
    r['use']=not r['reason']
index={r['w']:r for r in words}
by=defaultdict(list)
for r in words:
    if r['use']: by[r['signs']].append(r)
def group(s,sec):
    return [r for r in by.get(s,[]) if r['sec'] in sec.split()]
def candidates():
    for s in stars:
        yield 'star',str(s),[r for r in words if r['n']==123 and r['s']==s]
    for i,z in enumerate([z for z in read('../lunar-actions/label_test.tsv') if z['kind']=='figure']):
        yield 'figure',z['wheel']+'-'+str(i+1),[index[int(w)] for w in z['runs'].split()]
import json,re,hashlib
def sequence(ms):return ''.join('?' if m[6]=='1' else m[5] for m in ms)
symbols={m[5]:m[3] for ms in marks.values() for m in ms if m[6]=='0'}
def codes(k):return ' '.join(symbols[c] for c in k if c!=' ')
segments=defaultdict(list)
for r in words:
    r.update(k=r['signs'],skip=r['reason'] not in ('','unresolved or tentative'))
    segments[r['n'],r['s']].append(r['w'])
sites={'S'+str(s):segments[123,s] for s in stars}
for s in (107,108,111,112,113,116,117,118,119,122,123,124):sites['R'+str(s)]=segments[123,s]
for s in (32,36,40,44):sites['V'+str(s)]=segments[124,s]+segments[124,s+1]
sites['F31']=segments[127,31]
wheels=[z for z in read('../lunar-actions/label_test.tsv') if z['kind']=='figure']
for i,r in enumerate(wheels):sites['Z'+str(i+1)]=[int(w) for w in r['runs'].split()]
def sig(ws):return ' '.join(index[w]['k'] for w in ws)
def ink(w):return ' '.join(dict.fromkeys(m[2] for m in marks[w]))
def loc(w):
    r=index[w];return dict(scan=r['n'],panel=r['p'],section=r['sec'],segment=r['s'],run=w,signs=r['k'],before=r['before'],after=r['after'],ink=ink(w),box=r['box'],ccw=r['rotation'])
if __name__=='__main__':
    print(Counter(r['sec'] for r in words if r['use']))
    print(Counter((a[0],len(ws),'?' in sig(ws))for a,ws in sites.items()))
    print('held',[(a,sig(ws)) for a,ws in sites.items() if any(index[w]['skip'] for w in ws)])
    print([(a,sig(ws))for a,ws in sites.items() if a[0] in 'RVF'])
