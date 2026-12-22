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
if not (root/'projection.tmp').exists() or '--refresh' in sys.argv:
    with open(root/'projection.tmp','wb') as out:
        subprocess.run(['node',root/'../display.cjs',*map(str,range(1,214))],stdout=out,check=True)
with open(root/'projection.tmp') as f:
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
if __name__=='__main__':
    print('runs',len(marks),len(words),'scans',len(set(r['scan'] for r in words)),Counter((r['flag'],r['ok']) for r in words), Counter(r['before'] for r in words))
    for mode in 'ok firm all raw'.split():
        arr=[r for r in words if {'ok':r['ok'],'firm':r['ok'] and r['firm'],'all':'?' not in r['signs'],'raw':not r['flag']}[mode]]
        print(mode,len(arr),Counter(r['signs'] for r in arr).most_common(10))
        if mode in ['ok','raw']:
            for n in range(1,7):
                print(n,Counter(r['signs'][i:i+n] for r in arr for i in range(len(r['signs'])-n+1) if '?' not in r['signs'][i:i+n]).most_common(5))
    for s,k in Counter(r['signs'] for r in words if r['ok']).most_common(4):
        print(s)
        a=[r for r in words if r['signs']==s and r['ok'] and r['firm']]
        print(len(a), [(r['w'],r['folio'],r['box'],r['ink']) for r in a[:5]])
