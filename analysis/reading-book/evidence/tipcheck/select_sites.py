from ..model import HERE,table,write
from collections import defaultdict
import csv
folder = HERE/'tipcheck'
groups=defaultdict(lambda:{'G13':[], 'G75':[]})
for t in table(HERE/'tips/sites.tsv'):
    s=int(t['scan'])
    if t['continuous']=='0' and s not in (135,145) and t['left']=='G1' and t['outcome'] in ('G75','G13'):
        groups[s][t['outcome']].append(t)
photos={int(t['order']):t for t in csv.DictReader(open(HERE.parents[2]/'index.csv'))}
answers=[]
for late in (False,True):
    scans=[s for s,g in groups.items() if (s>=159)==late and min(map(len,g.values()))>=3]
    print(scans)
    for n in range(0,len(scans),3):
        name=('late' if late else 'early')+str(n//3)
        (folder/name).mkdir(exist_ok=True)
        packet=[]
        for s in scans[n:n+3]:
            g=groups[s]
            for t in sorted(g['G13'][:3]+g['G75'][:3],key=lambda t:(int(t['row']),int(t['ink']))):
                packet.append(dict(file=photos[s]['file'],ink=t['ink'],box=t['box']))
                answers.append(dict(batch=name,**t))
        write(folder/name/'locations.tsv',packet)
write(folder/'sample.tsv',answers)
