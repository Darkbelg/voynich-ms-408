"""Recover the full two indexed groups around the echo windows."""
import csv
import json
import subprocess
from collections import Counter, defaultdict
from hashlib import sha256
from graph import HERE, SOURCE, save

analysis = HERE.parents[1]
display = subprocess.check_output(['node', analysis/'grounding/display.cjs', *map(str, range(1,214))])
assert sha256(display).hexdigest() == '11f0d742c04e3d0b55e12265b40ad761f77885a0ce122c99e56d847a4544e0dc'
marks = defaultdict(list)
for m in csv.reader(display.decode().splitlines(), delimiter='\t'):
    marks[int(m[1])].append(m)

def text(ms):
    return ''.join('?' if '1' in (m[6], m[11]) else m[5] for m in ms)

def box(ms):
    return ' '.join(str(f(int(m[i]) for m in ms)) for i, f in enumerate([min,min,max,max], 7))

layout = json.loads((analysis/'parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
echoes = []
with SOURCE.open(encoding='utf8') as f:
    for d in csv.DictReader(f, delimiter='\t'):
        s = d['signs']
        row = [m for w in layout[d['scan']]['rows'][d['row']] for m in marks[w]]
        j = int(d['position'])-1
        assert text(row[j:j+12]) == s and row[j][2] == d['first']
        left, right = [marks[int(row[i][1])] for i in [j, j+5]]
        a, b = text(left), text(right)
        assert a.endswith(s[:5]) and b.startswith(s[5:])
        assert (len(a)==5) == (d['left_edge']=='1') and (len(b)==7) == (d['right_edge']=='1')
        assert [m[2] for m in row[j:j+12]] == d['ink'].split()
        assert box(row[j:j+12]) == d['box']
        assert [int(y[7])-int(x[9]) for x,y in zip(row[j:j+11],row[j+1:j+12])] == list(map(int,d['gaps'].split()))
        if s[:5] not in s[5:]:
            continue
        echoes.append(dict(panel=d['panel'], row=d['row'], first=d['first'], window=s,
                           full_left=a, full_right=b, identical=int(a==b),
                           first_full=left[0][2], last_full=right[-1][2], full_box=box(left+right)))
save('echoes.tsv',echoes)
print(Counter((len(d['full_left'])==5,len(d['full_right'])==7,d['identical']) for d in echoes))
print(Counter((d['full_left'],d['full_right']) for d in echoes))
