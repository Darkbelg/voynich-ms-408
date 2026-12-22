from pathlib import Path
import csv
D=Path(__file__).resolve().parent
def read(k):return {(int(r['scan']),int(r['row'])):r for r in csv.DictReader(open(D/f'{k}.tsv'),delimiter='\t')}
l,r=read('l'),read('r')
assert len(l)==112 and l.keys()==r.keys()
table=[]
for n in range(183,190):
    maximum=max(int(r[n,i]['x']) for i in range(1,17))
    for i in range(4,17):
        q=l[n,i]
        table.append(dict(scan=n,row=i,x=q['x'],y=q['y'],tall=q['tall'],short=int(maximum-int(r[n,i-1]['x'])>=320),same=int(maximum-int(r[n,i]['x'])>=320),star=int(abs(int(q['star'])-int(q['y']))<=32),priorX=725+int(r[n,i-1]['x']),priorY=r[n,i-1]['y'],visible=q['note']))
with open(D/'results.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=table[0]);w.writeheader();w.writerows(table)
with open(D/'counts.tsv','w') as f:
    out=csv.writer(f,delimiter='\t')
    out.writerow('scan N tall_after_short short tall_after_long long right always_no always_yes same_row star'.split())
    for n in list(range(183,190))+['all']:
        rows=[t for t in table if (t['scan']==n or n=='all') and t['tall']!='U']
        def hits(k):return sum(t[k]==(t['tall']=='Y') for t in rows)
        a,b=[[t['tall']=='Y' for t in rows if t['short']==j] for j in [1,0]]
        v=[n,len(rows),sum(a),len(a),sum(b),len(b),hits('short'),(a+b).count(False),sum(a+b),hits('same'),hits('star')]
        print(*v);out.writerow(v)
