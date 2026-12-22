"""Audit spacing, alternative raised mark, and create the offline occurrence browser."""
import csv,json
from pathlib import Path
from collections import Counter,defaultdict
D=Path(__file__).resolve().parent
A=D.parents[1]
def data(path):
    with path.open() as f:
        yield from csv.DictReader(f,delimiter='\t')
doc=json.loads((A/'reading-book/readings.js').read_text().partition('=')[2].strip().rstrip(';'))
matches=list(data(D/'matches.tsv'))
index=defaultdict(list)
for r in matches:index[int(r['scan'])].append(r)
keys={r['code']:r['symbol'] for r in data(A/'parallel/groups.tsv')}
keys['G13(1)']='⚀'
keys.update({k:v['symbol'] for k,v in doc['variants'].items() if 'symbol' in v})
bands={int(r['scan']):r['class'] for r in data(D/'scans.tsv')}
aud=[]
for page in doc['pages']:
    sc=page['scan']
    if sc not in index:continue
    marks=[a for line in page['lines'] for run in line[2] for a in run[5]]
    ev=page['evidence']
    assert len(marks)==len(ev)
    ix={(str(m[0]),str(m[3] or '-')):j for j,m in enumerate(marks)}
    plate=A/'parallel/plates'/f'{sc:03}.jpg'
    assert plate.exists()
    for r in index[sc]:
        parts=r['parts'].split('|')
        inks=r['ink'].split('|')
        g=r['groups'].split()
        glyph=''.join(keys[v if v!='-' else k] for k,v in zip(g,r['variants'].split('|')))
        j=ix.get((inks[0],parts[0]))
        width=len(g)+2*g.count('G13(1)')
        book='missing'
        flags=[]
        if j is not None and [m[1] for m in marks[j:j+width]]==r['groups'].replace('G13(1)','G57 G8 G9').split():
            before=ev[j-1][:2] if j else ['edge','edge']
            after=ev[j+width-1][:2]
            middle=ev[j:j+width-1]
            flags=['/'.join(e[:2]) for e in [before,*middle,after]]
            book=('cut' if any(e[0]!='none' for e in middle) else
                   'bounded' if before[0]!='none' and after[0]!='none' else 'unbounded')
        aud.append([r['hypothesis'],sc,r['folio'],r['ink'],r['match'],book,' '.join(flags),r['rectangle'],r['groups'],r['variants'],glyph,page['width'],page['height'],r['reading_book'],r['local'],r['original'],bands[sc]])
with (D/'trial.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('hypothesis scan folio ink match trial edges_before_internal_after'.split())
    w.writerows(x[:7] for x in aud)
print('trial',Counter(r[5] for r in aud))
print('test',[(r[1],r[3],r[5],r[6]) for r in aud if r[0]=='woman water' and r[1] in (6,7,72,113,172)])
template=(D/'viewer.in').read_text()
(D/'index.html').write_text(template.replace('/*DATA*/',json.dumps(aud,separators=(',',':'),ensure_ascii=False)))
byword=defaultdict(list)
for m in data(A/'dictionary/10-review/visual/symbols/current/locations.tsv'):
    byword[m['word']].append(m)
wset=[w for w in data(A/'dictionary/10-review/visual/symbols/current/words.tsv') if w['status']=='comparable']
with (D/'raised.tsv').open('w') as f:
    out=csv.writer(f,delimiter='\t',lineterminator='\n')
    out.writerow('scan folio word mark match sequence ink boxes'.split())
    for w in wset:
        ms=byword[w['word']]
        seq=[m['code'] for m in ms]
        for j,g in enumerate(seq):
            if g in ('G2','G5') and seq[j+1:j+3]==['G296','G75']:
                cat='whole' if len(seq)==3 else 'end' if len(seq)==j+3 else 'start' if j==0 else 'inside'
                out.writerow([w['scan'],w['folio'],w['word'],g,cat,' '.join(seq),' '.join(m['ink'] for m in ms),'|'.join(m['box'] for m in ms)])
for n in ('water_plants','water_controls','single_plants','pools_reserved','individual_reserved','vessel_pages','figures_reserved','diagrams'):
    print(n,Counter((m['mark'],m['match']) for m in data(D/'raised.tsv') if n in bands[int(m['scan'])].split()))
# Sensitivity only. No competing assignment replaces a failed primary prediction.
from itertools import product
from statistics import mean
pairs={int(r['target']):int(r['control']) for r in data(D/'matched.tsv')}
runs={int(r['scan']):int(r['runs']) for r in data(D/'all_counts.tsv')}
with (D/'sensitivity.tsv').open('w') as f:
    out=csv.writer(f,delimiter='\t',lineterminator='\n')
    out.writerow('criterion targets controls gap_per_thousand tail all'.split())
    for name,pred in [
        ('whole',lambda r:r[4]=='whole'),
        ('whole_without_faint_f57r',lambda r:r[4]=='whole' and r[1]!=113),
        ('trial_bounded',lambda r:r[5]=='bounded'),
        ('trial_bounded_strong',lambda r:r[5]=='bounded' and 'tentative' not in r[6]),
        ('any',lambda r:True),
        ('any_except_wormwood_pair',lambda r:True)
    ]:
        n=Counter(r[1] for r in aud if r[0]=='woman water' and pred(r))
        ps=[(a,b) for a,b in pairs.items() if not (a==172 and name.endswith('_pair'))]
        dif=[n[a]/runs[a]-n[b]/runs[b] for a,b in ps]
        tail=sum(sum(d*x for d,x in zip(dif,bits))>=sum(dif)-1e-12 for bits in product([-1,1],repeat=len(ps)))
        out.writerow([name,sum(n[a] for a,b in ps),sum(n[b] for a,b in ps),round(1000*mean(dif),3),tail,2**len(ps)])
