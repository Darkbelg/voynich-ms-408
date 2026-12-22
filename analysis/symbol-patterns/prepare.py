"""Make a symbols-only packet from the current visual edition, plus a disjoint test set."""
from pathlib import Path
import csv, re, subprocess, collections, hashlib
here=Path(__file__).resolve().parent
analysis=here.parent
words=analysis/'dictionary/10-review/visual/symbols/words.tsv'
def rows(source,delim='\t'):
    with source.open() as f:
        yield from csv.DictReader(f, delimiter=delim)
def split():
    blocks=[]
    for r in rows(analysis.parent/'index.csv',','):
        n=int(r['order'])
        if not 3<=n<=205: continue
        physical=set(map(int,re.findall('[0-9]+',r['yale_label'])))
        if blocks and blocks[-1][1]&physical:
            blocks[-1][0].append(n)
            blocks[-1][1].update(physical)
        else:
            blocks.append(([n],physical))
    return {n:('test' if k%3==2 else 'reader',k+1) for k,(ns,_) in enumerate(blocks) for n in ns}
def project(scans):
    items=collections.defaultdict(list)
    data=subprocess.check_output(['node',analysis/'grounding/display.cjs',*map(str,scans)],text=True)
    for line in data.splitlines():
        m=line.split('\t')
        items[int(m[0]),int(m[1])].append(m)
    return items
def segments(scans):
    items=project(scans)
    groups=collections.defaultdict(list)
    for w in rows(words):
        n,j,r=map(int,[w['scan'],w['segment'],w['word']])
        if n in scans and j<900:
            groups[n,j].append((w,items[n,r]))
    for (n,j),runs in groups.items():
        if any(not ms or w['span'] or w['features'] or any(m[11]=='1' for m in ms) for w,ms in runs):continue
        yield n,j,runs
def make():
    blocks=split()
    with (here/'blocks.tsv').open('w') as f:
        print('scan','packet','block',sep='\t',file=f)
        for n,(name,k) in blocks.items(): print(n,name,k,sep='\t',file=f)
    for name in ['reader','test']:
        docs=[n for n,(view,k) in blocks.items() if view==name]
        counts=collections.Counter()
        with (here/(name+'.txt')).open('w') as f:
            for n,j,runs in segments(docs):
                line=''
                for w,ms in runs:
                    if line: line+=('·' if 'possible' in w['before'] else ' ')+('^' if '^' in w['before'] else '')
                    for m in ms:
                        token='?' if m[6]=='1' else m[5]
                        assert len(token)==1 and token not in '·^ '
                        line+=token
                        counts[token]+=1
                print(f'{n:03}.{j:03}',line,sep='\t',file=f)
        print(name,len(docs),sum(counts.values()),'symbols',counts['?'],'masked',len(counts),'types')
if __name__=='__main__':make()
