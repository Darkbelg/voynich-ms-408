from pathlib import Path
import math,csv,statistics
D=Path(__file__).resolve().parent
def read(t):
    return {(int(r['scan']),int(r['row'])):r for i in [1,2] for r in csv.DictReader(open(D/f'{t}{i}.tsv'),delimiter='\t')}
left,right=read('l'),read('r')
assert left.keys()==right.keys() and len(left)==192
scans=sorted(set(n for n,i in left))
import sys
aligned='--aligned' in sys.argv
prefix='aligned-' if aligned else ''
table=[]
src=list(csv.DictReader(open(D/'../../../../index.csv')))
if aligned:
    # Hidden rows in the left half, verified on complete photographs.
    for n,missing in {190:[8],191:[12],192:[7],193:[13,16],199:[3]}.items():
        j=0
        original=right.copy()
        for i in range(1,17):
            if i in missing:right[n,i]=dict(x=0,y=left[n,i]['y'])
            else:
                j+=1
                right[n,i]=original[n,j]
    for i in range(4,16):right[201,i]=right[201,i+1]
    right[201,16]=dict(x=982,y=1131)
for n in scans:
    edge=max(int(right[n,j]['x']) for j in range(1,17))
    gaps={j:edge-int(right[n,j]['x']) for j in range(1,17)}
    offset=int(src[n-1]['width'])//2
    print(n,'delta y',' '.join(str(int(right[n,i]['y'])-int(left[n,i]['y'])) for i in range(1,17)),'short',[j for j in gaps if gaps[j]>=320])
    for i in range(4,17):
        r=left[n,i]
        star=int(r['star'])
        table.append(dict(scan=n,row=i,x=int(r['x']),y=int(r['y']),star=star,close=abs(star-int(r['y']))<=32,prior=gaps[i-1],same=gaps[i],following=gaps.get(i+1),prev_x=offset+int(right[n,i-1]['x']),prev_y=int(right[n,i-1]['y']),tall=r['tall'],elaborate=r['elaborate'],note=r['note']))
with open(D/(prefix+'rows.csv'),'w') as f:
    w=csv.DictWriter(f,fieldnames=table[0]);w.writeheader();w.writerows(table)
with open(D/(prefix+'summary.tsv'),'w') as f:
    w=csv.writer(f,delimiter='\t')
    w.writerow('form cue yes samples control_yes controls mean_within_scan_difference wins losses ties'.split())
    for col in ('tall','elaborate'):
        for name,fn in [('prior'+str(b),lambda r,b=b:r['prior']>=b) for b in [320,240,400]]+[
                ('same',lambda r:r['same']>=320),('following',lambda r:r['following']>=320 if r['row']<16 else None),
                ('prior4-15',lambda r:r['prior']>=320 if r['row']<16 else None),
                ('star',lambda r:r['close']),('stop-alone_vs_star-alone',lambda r:None if (r['prior']>=320)==r['close'] else r['prior']>=320)]:
            pair=[[],[]];diff=[]
            for n in scans:
                cases=[r for r in table if r['scan']==n and r[col] in ['Y','N']]
                a,b=[[r[col]=='Y' for r in cases if fn(r)==flag] for flag in [True,False]]
                pair[0]+=a;pair[1]+=b
                if a and b:diff.append(statistics.mean(a)-statistics.mean(b))
            row=[col,name,*[v for items in pair for v in (sum(items),len(items))],round(statistics.mean(diff),4) if diff else None,sum(x>0 for x in diff),sum(x<0 for x in diff),diff.count(0)]
            w.writerow(row);print(*row)
