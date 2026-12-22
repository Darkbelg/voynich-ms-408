from pathlib import Path
import csv
D=Path(__file__).resolve().parent
def read(p):return list(csv.DictReader(open(D/(p+'.tsv')),delimiter='\t'))
j=[{int(r['id']):r['score']for r in read(p)} for p in ['a','b']]
left={(int(r['scan']),int(r['row'])):r for p in ['../l1','../l2','../check/l'] for r in read(p)}
data=[]
for k,n,i in csv.reader(open(D/'key.csv')):
    k,n,i=map(int,(k,n,i))
    a,b=[r[k]for r in j]
    prev=left[n,i-1]
    data.append(dict(scan=n,row=i,item=k,a=a,b=b,hook=a if a==b else 'U',prior=prev['elaborate'],tall=prev['tall'],same=left[n,i]['elaborate'],following=left[n,i+1]['elaborate'] if i<16 else 'U'))
with open(D/'results.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=data[0]);w.writeheader();w.writerows(sorted(data,key=lambda d:(d['scan'],d['row'])))
with open(D/'summary.tsv','w')as f:
    w=csv.writer(f,delimiter='\t');w.writerow('part predictor yes given_yes no_group_hits given_no omitted'.split())
    for name,pool in [('183-188',[d for d in data if d['scan']<=188]),('190-202',[d for d in data if d['scan']>=190]),('combined',data)]:
        for field in ('prior','tall','same','following'):
            a,b=[[r['hook']=='Y'for r in pool if r[field]==v and r['hook']!='U']for v in ('Y','N')]
            row=[name,field,sum(a),len(a),sum(b),len(b),len(pool)-len(a)-len(b)]
            print(*row);w.writerow(row)
