"""Reproduce the external results, then test recurrences without importing their readings."""
from pathlib import Path
from collections import defaultdict
from itertools import groupby
import csv, json, re, subprocess, sys
from shutil import copyfile
D = Path(__file__).resolve().parent
A = D.parent
P = A/'parallel'
CURRENT = A/'dictionary/10-review/visual/symbols/current'
REP = D/'replication'
EXT = D/'originals/experiments/pavia'
INPUT = A/'bioailogic/inputs'
def read(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')
def save(name, header, rows):
    with (D/name).open('w') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow(header.split())
        out.writerows(rows)

def published():
    REP.mkdir(exist_ok=True)
    copyfile(EXT/'check.py',REP/'check.py')
    (REP/'control.txt').write_bytes(subprocess.check_output(
        [sys.executable, REP/'check.py', INPUT]))
    for f in ['control.txt','counts.tsv','hits.tsv']:
        assert (REP/f).read_bytes() == (EXT/f).read_bytes(), f

def editorial(file):
    # Reconstruct the strict rows and retain their offsets for the comparison.
    b = {}
    key = None
    for line in (INPUT/(file+'-n.txt')).read_text().splitlines():
        if re.match(r'<f\w+>',line): key = None
        match = re.match(r'<(f\d+\w*)\.(\d+),.P.>\s*(.*)',line)
        if not match: continue
        page,num,raw = match.groups()
        if '<%>' in raw:
            key = page+'.'+num
            assert key not in b
            b[key] = ([],[])
        if key is None or key.split('.')[0] != page: continue
        words, starts = b[key]
        starts.append(len(words))
        clean = re.sub('<[^>]*>','',raw.replace('<->','.'))
        words.extend(x if re.fullmatch('[a-z]+',x) else None for x in clean.strip('. ').split('.'))
        if '<$>' in raw: key = None
    return b

def index(blocks):
    idx = [defaultdict(set) for _ in range(4)]
    for key,(words,_) in blocks.items():
        for j in range(len(words)):
            for n in (1,2,3):
                seq=tuple(words[j:j+n])
                if len(seq)!=n or None in seq: break
                idx[n][seq].add(key)
    return idx

def compare(name,blocks,records):
    idx = index(blocks)
    # Use the same eligible paragraph set throughout. Repeats may be anywhere
    # within a different block. A candidate can continue across a row end.
    scores=[]
    for key,(words,starts) in blocks.items():
        if len(words)<3 or None in words[:3]: continue
        def score(j):
            return sum(len(idx[n][tuple(words[j:j+n])])>1 for n in (1,2,3))
        controls=[j for j in range(1,len(words)-2) if None not in words[j:j+3]]
        byline=[j for j in controls if j in starts]
        vals=[score(j) for j in controls]
        rows=[score(j) for j in byline]
        scores.append((score(0), vals, rows))
        records.append([name,key,len(words),len(starts),score(0),len(vals),vals.count(3),len(rows),rows.count(3)])
    for i,how in enumerate(['opening','later position','later row start']):
        groups=[[s[0]] if not i else s[i] for s in scores if not i or s[i]]
        yield [name,len(blocks),how,len(groups),sum(map(len,groups)),
               *[round(sum(sum(x>=n for x in g)/len(g) for g in groups),4) for n in (1,2,3)],
               sum(g.count(3) for g in groups)]

def location(m):
    return str(m['id'])+(':'+str(m['part']) if m['part'] else '')
def code(m):
    if m['status']!='form' or m['feature'] or m['tentative']:return None
    return m['code']+('/'+str(m['slants']) if m['code']=='G13' else '')
def stream(mode):
    p = subprocess.Popen(['node',P/'inventory.cjs','--mode',mode],stdout=subprocess.PIPE,text=True)
    yield from map(json.loads,p.stdout)
    assert p.wait()==0

def local_labels(mode,byrun,rows,runs):
    """Test 16 spatial label positions on scan 163 against its twelve body rows."""
    data=[]
    seq={w:tuple(map(code,ms)) for w,ms in byrun.items()}
    for seg in range(101,117):
        labels=[w for w in byrun if int(runs[w]['segment'])==seg]
        assert labels
        pattern=tuple(x for w in labels for x in seq[w])
        hits,loose=[],[]
        if None not in pattern:
            for r,ws in rows.items():
                for j in range(len(ws)-len(labels)+1):
                    window=ws[j:j+len(labels)]
                    if [seq[w] for w in window]==[seq[w] for w in labels]:
                        hits.append('+'.join(map(str,window)))
                ms=[m for w in ws for m in byrun[w]]
                row=tuple(map(code,ms))
                for j in range(len(ms)-len(pattern)+1):
                    if row[j:j+len(pattern)]==pattern:
                        loose.append(location(ms[j]))
        data.append([seg,' '.join(map(str,labels)),int(None not in pattern),
                     ' '.join(map(location,[m for w in labels for m in byrun[w]])),
                     ' '.join(hits),' '.join(loose)])
    save('labels-'+mode+'.tsv','segment label_runs usable positions exact_runs ignoring_gaps_at',data)

def inventory(mode,scores,records):
    mapping=json.loads((P/'lines/map.js').read_text().split('=',1)[1].strip().rstrip(';'))
    runs={int(r['word']):r for r in read(CURRENT/'words.tsv')}
    star=defaultdict(set)
    for r in read(A/'blocks/tests/stars.tsv'):
        if int(r['row']):star[int(r['scan'])].add(int(r['row']))
    for s in (202,203):star[s].update(mapping[str(s)]['stars'])
    label='G5 G296 G87 G54'.split()
    tail=['G63','G13/2'] if mode=='forms' else 'G63 G57 G8 G8 G9'.split()
    matches=[]
    blocks={}
    candidates=[]
    for scan,marks in groupby(stream(mode),key=lambda m:m['scan']):
        byrun=defaultdict(list)
        for m in marks:byrun[m['word']].append(m)
        rows={int(r):[w for w in ws if w in byrun] for r,ws in mapping[str(scan)]['rows'].items()}
        if scan==163:local_labels(mode,byrun,rows,runs)
        def inspect(ms,row):
            codes=list(map(code,ms))
            for i in range(len(ms)-3):
                if codes[i:i+4]!=label:continue
                extended=codes[i+4:i+4+len(tail)]==tail
                cup=codes[i+4:i+4+len(tail)]==['G296']+tail[1:]
                parallel=codes[i+4:i+7]==['G5','G296','G75']
                window=ms[i:i+4+(len(tail) if extended or cup else 3 if parallel else 0)]
                w=ms[i]['word']
                single=byrun[w]==ms[i:i+4]
                matches.append([scan,runs[w]['folio'],row,int(single),int(extended),
                    ' '.join(map(location,window)),' '.join(str(x['word']) for x in window),
                    ' '.join(str(x.get('variant') or x.get('returnVariant') or '-') for x in window),
                    ' '.join(str(x['box'][0]-y['box'][2]) for x,y in zip(window[1:],window)),
                    ' '.join(str(x.get('aliases') or '-') for x in window),
                    ' '.join(str(x['box']) for x in window),int(cup),int(parallel)])
        # Count within a physical row, or a single segment for unmapped labels and rings.
        mapped={w for ws in rows.values() for w in ws}
        unmapped=defaultdict(list)
        for r,ws in rows.items():inspect([m for w in ws for m in byrun[w]],r)
        for w,ms in byrun.items():
            if w not in mapped:
                unmapped[runs[w]['segment']].extend(ms)
        for ms in unmapped.values():inspect(ms,'')
        if scan not in star:continue
        assert star[scan]<=set(rows)
        key=None
        for r,ws in sorted(rows.items()):
            if r in star[scan]:
                key=f'{scan}.{r}'
                blocks[key]=([],[])
            if key is None:continue
            things,starts=blocks[key]
            starts.append(len(things))
            for w in ws:
                ms=byrun[w]
                cs=tuple(map(code,ms))
                raw=tuple((code(m),m.get('variant'),m.get('returnVariant'),m.get('contact')) for m in ms)
                valid=None not in cs
                things.append((w,cs if valid else None,raw if valid else None))
    assert len({r[5] for r in matches})==len(matches)
    save('matches-'+mode+'.tsv','scan folio row whole_run longer positions runs variants box_gaps aliases boxes cup_instead ring_tail',matches)
    print(mode, '4, complete, extended',len(matches),sum(m[3] for m in matches),sum(m[4] for m in matches))
    for variant,kind in [(1,'groups'),(2,'variants')]:
        dataset={k:([x[variant] for x in items],starts) for k,(items,starts) in blocks.items()}
        scores.extend(compare(mode+'-'+kind,dataset,records))
        idx = index(dataset)
        for key,(items,starts) in blocks.items():
            seq=tuple(x[variant] for x in items[:3])
            if len(seq)<3 or None in seq:continue
            for other in sorted(idx[3][seq]-{key}):
                words = dataset[other][0]
                for i in range(len(words)-2):
                    if tuple(words[i:i+3])==seq:
                        candidates.append([kind,key,other,i+1,' '.join(str(x[0]) for x in items[:3]),
                                           ' '.join(str(x[0]) for x in blocks[other][0][i:i+3])])
    save('pairs-'+mode+'.tsv','detail source target position source_runs target_runs',candidates)

if __name__=='__main__':
    published()
    scores,records=[],[]
    for name in ['IT2a','ZL3b']:
        scores.extend(compare(name,editorial(name),records))
    for mode in ('forms','parts'):inventory(mode,scores,records)
    save('tests.tsv','data blocks sampling eligible windows repeat_1 repeat_2 repeat_3 matched_windows',scores)
    save('blocks.tsv','data address runs rows prefix_recurring internal internal_hits later_starts later_hits',records)

