"""Reproduce the six-position comparison and the V06 / V23 spacing check."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import json

HERE = Path(__file__).resolve().parent
A = HERE.parents[1]
CURRENT = A/'dictionary/10-review/visual/symbols/current'


def rows(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')


def outside(scan):
    return not (161 <= scan <= 164 or 175 <= scan <= 182)


def records():
    pages = json.loads((A/'reading-book/readings.js').read_text().split('=',1)[1].strip().rstrip(';'))['pages']
    runs = defaultdict(list)
    for r in rows(CURRENT/'locations.tsv'):
        code = r['code'] if r['code'] and r['tentative']=='0' else None
        if code=='G13':
            code += '(' + r['slants'] + ')'
        runs[int(r['word'])].append((code,r['ink'],r['word'],r['variant'],tuple(map(int,r['box'].split()))))
    for page in pages:
        for n,kind,words in page['lines']:
            line = []
            for run in words:
                ink = dict.fromkeys(str(m[0]) for m in run[5])
                seq = [m for m in runs[run[0]] if m[1] in ink]
                assert list(dict.fromkeys(m[1] for m in seq)) == list(ink), run[0]
                line.extend(seq)
            yield page['scan'],n,kind,line


def main():
    blocks = Counter()
    control = Counter()
    edges = Counter()
    classified = Counter()
    patterns = [('G57','G63','G57','G799'),('G799',),('G87','G64','G75'),('G54','G64','G75')]
    with (HERE/'positions.tsv').open('w') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow('test scan row kind first_ink last_ink runs groups variants cuts_after line_end outside_scans gap_3_4 gap_4_5'.split())
        for scan,n,kind,line in records():
            codes = tuple(v[0] for v in line)
            if outside(scan):
                by_run = defaultdict(list)
                for pos,mark in enumerate(line):
                    by_run[mark[2]].append(pos)
                for indices in by_run.values():
                    if any(codes[j] is None for j in indices):
                        continue
                    for j in indices[:-3]:
                        if codes[j:j+4] == patterns[0]:
                            classified[j+3==indices[-1]] += 1
            def save(test,i,k):
                subset = line[i:i+k]
                ids = [r[2] for r in subset]
                cuts = [str(j) for j in range(1,k) if ids[j]!=ids[j-1]]
                out.writerow([test,scan,n,kind,subset[0][1],subset[-1][1],' '.join(dict.fromkeys(ids)),
                              ' '.join(codes[i:i+k]),' '.join(r[3] or '-' for r in subset),
                              ' '.join(cuts),int(i+k==len(line)),int(outside(scan)),
                              *([subset[j][4][0]-subset[j-1][4][2] for j in (3,4)] if k==6 else ['',''])])
            for i in range(len(line)):
                s = codes[i:i+6]
                if len(s)==6 and None not in s and s[:2]==('G87','G3') and s[5]=='G75':
                    whole = (not i or line[i-1][2]!=line[i][2]) and line[i][2]==line[i+5][2] and (
                        i+6==len(line) or line[i+5][2]!=line[i+6][2])
                    if whole and s[3]=='G54':
                        blocks[s[2],s[4]] += 1
                        save('whole',i,6)
                    if outside(scan) and kind=='line':
                        control[s[3]=='G54',s[2] in ('G57','G87')] += 1
                        save('body',i,6)
                if kind not in ('line','label'):
                    continue
                for pat in patterns:
                    k = len(pat)
                    if codes[i:i+k]!=pat:
                        continue
                    save('position',i,k)
                    if outside(scan):
                        edges[pat,kind,i+k==len(line)] += 1
    print('Last in fully assigned runs',classified)
    print('Whole runs by positions 3 and 5',blocks)
    print('Body windows by fourth G54 and third G57/G87',control)
    print('Outside scans, before line end or at end',edges)


if __name__=='__main__':
    main()
