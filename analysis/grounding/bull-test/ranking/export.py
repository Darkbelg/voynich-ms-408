"""Rebuild the colour-book index without modifying older projections or the book."""
from collections import defaultdict, Counter
import csv, subprocess, hashlib
from pathlib import Path
here = Path(__file__).resolve().parent
base = here.parents[1]
repo = here.parents[3]

def rows(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f, delimiter=',' if path.suffix=='.csv' else '\t')

def save(name, table):
    with open(here/name, 'w', encoding='utf-8', newline='') as f:
        w=csv.DictWriter(f, fieldnames=table[0], delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(table)

def export():
    stream = subprocess.check_output(['node', base/'display.cjs',*map(str,range(1,214))])
    (here/'projection.sha256').write_text(hashlib.sha256(stream).hexdigest()+'  standard-output-of-display.cjs-for-1-through-213\n')
    marks=defaultdict(list)
    for row in csv.reader(stream.decode().splitlines(), delimiter='\t'):
        marks[row[1]].append(row)
    wheels={r['run']:r for r in rows(base/'centres/rings.tsv')}
    labels={w:z for z in rows(base/'lunar-actions/label_test.tsv') for w in z['runs'].split()}
    panels=defaultdict(list)
    for p in rows(repo/'inventory/panels.csv'):panels[p['scan']].append(p)
    plants={(r['scan'],r['folio']) for r in rows(repo/'analysis/plant-label-index/herbal.csv')}
    data=[]
    for r in rows(repo/'analysis/dictionary/10-review/visual/symbols/words.tsv'):
        w=r['word']
        if w not in marks:continue
        ms=marks[w]
        n=int(r['scan'])
        s=int(r['segment'])
        flags=bool(r['span'] or r['features'] or s>=900 or any(m[11]=='1' for m in ms))
        signs=''.join('?' if m[6]=='1' else m[5] for m in ms)
        firm='possible' not in (r['before']+r['after'])
        x,y,a,b=map(int,r['box'].split())
        p='f'+max(panels[r['scan']],key=lambda j:max(0,min(a,int(j['right']))-max(x,int(j['left'])))*max(0,min(b,int(j['bottom']))-max(y,int(j['top']))))['panel']
        band=wheels.get(w,{})
        label=labels.get(w,{})
        if label:p='f'+label['wheel']
        if band: assert p=='f'+band['folio'],(w,p,band)
        if (str(n),p) in plants:sec='plant'
        elif 121<=n<=126:sec='sky'
        elif 127<=n<=134:sec='zodiac'
        elif 161<=n<=164 or 175<=n<=182:sec='jars'
        elif 135<=n<=154:sec='baths'
        elif 183<=n<=205:sec='final'
        elif 155<=n<=158 or n==114:sec='diagrams'
        else:sec='other'
        reason='duplicate through hole' if (n,s)==(130,79) else 'edge or extra' if s>=900 else 'span or feature' if flags else 'unresolved or tentative' if '?' in signs else ''
        data.append(dict(scan=n,panel=p,section=sec,segment=s,run=w,signs=signs,use=int(not reason),firm=int(firm),before=r['before'],after=r['after'],box=r['box'],ink=' '.join(m[2] for m in ms),angle=r['rotation'],subject=band.get('sign',label.get('subject','')),band=band.get('band',''),inner=band.get('innermost',''),reason=reason,variant=' '.join(m[4] or '-' for m in ms),original_display=''.join(m[5] for m in ms),features=r['features'],span=r['span']))
    assert len({r['run'] for r in data if r['band']})==len(wheels)
    save('runs.tsv',data)
    for key in ['▲■◆▲◈','▲■✦▼▼▷']:
        print(key,Counter(r['section'] for r in data if r['use'] and r['signs']==key))
    print(len(data),sum(r['use'] for r in data),Counter(r['section'] for r in data if r['use']))
if __name__=='__main__':export()
