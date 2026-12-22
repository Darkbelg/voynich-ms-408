"""Recount an already published visual comparison. Never edit the source edition."""
from collections import defaultdict, Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
A = '◆●▲★✚'
B = '◇▲■●▲★✚'

def rows(path, sep='\t'):
    with (PROJECT/path).open(encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f, delimiter=sep)

def write(name, records):
    with (HERE/name).open('w', encoding='utf-8', newline='') as f:
        table = csv.DictWriter(f, fieldnames=records[0].keys(), delimiter='\t', lineterminator='\n')
        table.writeheader()
        table.writerows(records)

def main():
    panels = defaultdict(list)
    for p in rows('inventory/panels.csv', ','):
        panels[p['scan']].append(p)
    def panel(w):
        x,y,a,b = map(int,w['box'].split())
        def overlap(p):
            return max(0,min(a,int(p['right']))-max(x,int(p['left'])))*max(0,min(b,int(p['bottom']))-max(y,int(p['top'])))
        return max(panels[w['scan']],key=overlap)['panel']

    display = subprocess.check_output(['node',PROJECT/'analysis/grounding/display.cjs',*map(str,range(1,214))])
    print("Display SHA-256",sha256(display).hexdigest())
    marks = defaultdict(list)
    for m in csv.reader(display.decode().splitlines(),delimiter='\t'):
        marks[m[1]].append(m)
    # The same conservative masking convention as cup-audit/corpus.py.
    accepted = {r['site'] for r in rows('analysis/cup-audit/results/observations.tsv') if r['case']=='support'}
    accepted.update(r['site'] for r in rows('analysis/cup-audit/results/verdicts.tsv') if r['outcome']=='revised')
    exclude = {i for r in rows('analysis/cup-audit/design/sites.tsv') if r['site'] not in accepted for i in r['ids'].split()}
    exclude.update(i for r in rows('analysis/alternation/cups/recheck/results/verdicts.tsv') if r['action']=='open' for i in r['ids'].split())
    hits = []
    eligible = Counter()
    for w in rows('analysis/dictionary/10-review/visual/symbols/words.tsv'):
        ms = marks[w['word']]
        # Follow the star study's exclusions. Do not copy its precomputed readings.
        if (not ms or w['features'] or w['span'] or int(w['segment'])>=900
            or (w['scan'],w['segment'])==('130','79')
            or any(m[11]=='1' or m[6]=='1' or m[5]=='?' for m in ms)):
            continue
        signs = ''.join(m[5] for m in ms)
        firm = int('possible' not in (w['before']+w['after']))
        eligible['all'] += 1
        eligible['firm'] += firm
        if signs not in (A,B,'△'+A):
            continue
        hits.append(dict(signs=signs,scan=w['scan'],panel=panel(w),run=w['word'],first=ms[0][2],last=ms[-1][2],
                         before=w['before'],after=w['after'],firm=firm,run_box=w['box'],
                         strict_cups=int(all(m[2] not in exclude for m in ms))))
    print("Eligible",eligible)
    for part in A,B,'△'+A:
        h = [w for w in hits if w['signs']==part]
        print(part,len(h),'on',len({w['scan'] for w in h}),'scans, firm',sum(w['firm'] for w in h),
              'spread',Counter(w['panel'] for w in h if w['scan']=='162'),
              'strict cups',sum(w['strict_cups'] for w in h),'both',sum(w['firm']*w['strict_cups'] for w in h))
    write('runs.tsv',hits)

    # Ignore all internal editorial breaks, stay in the same mapped physical row.
    layout = json.loads((PROJECT/'analysis/parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
    pairs = []
    for scan,page in layout.items():
        for number,words in page['rows'].items():
            ms = [m for w in words for m in marks[str(w)]]
            text = ''.join('?' if m[6]=='1' or m[11]=='1' else m[5] for m in ms)
            start = text.find(A+B)
            while start>=0:
                stop = start+len(A+B)
                match = ms[start:stop]
                pairs.append(dict(scan=scan,row=number,first=match[0][2],last=match[-1][2],
                                  strict_cups=int(all(m[2] not in exclude for m in match)),
                                  left_edge=int(not start or ms[start-1][1]!=match[0][1]),
                                  gap_after_five=int(match[5][7])-int(match[4][9]),
                                  right_edge=int(stop==len(ms) or ms[stop][1]!=match[-1][1]),
                                  runs=' '.join(dict.fromkeys(m[1] for m in match))))
                start = text.find(A+B,start+1)
    print("Mapped matches",pairs)
    write('passages.tsv',pairs)

if __name__=='__main__':
    main()
