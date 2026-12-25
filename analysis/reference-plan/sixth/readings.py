"""Combine independent readings once, using the preselected pairs in sample/sites."""
from pathlib import Path
import csv,collections
d=Path(__file__).resolve().parent/'sample'
def read(p):
 with open(d/(p+'.tsv')) as f:return list(csv.DictReader(f,delimiter='\t'))
rows=collections.defaultdict(list);counts=collections.Counter()
for r,a,b in zip(read('indexed'),read('alpha'),read('beta'),strict=True):
 for k in ['shaft','sample']:assert r[k]==a[k]==b[k]
 i=r['cups'];j=r['sample']
 q='G3u' if a['tip']!=b['tip'] else a['tip']
 n='?' if a['cups']!=b['cups'] else a['cups']
 rows[r['scan']].append((i,j,r['shaft'],q,n,r['overhang']))
 counts[q,n]+=1
print(counts)
totals=collections.Counter()
out=[]
for scan,rr in rows.items():
 x,y=sorted(rr)
 assert [x[0],y[0]]==['1','2']
 if x[4]!=x[0] or y[4]!=y[0]:result='check count'
 elif 'G3u' in (x[3],y[3]):result='open tip'
 elif x[3]==y[3]:result='same tip'
 elif x[3]=='G3b':result='loop before one'
 else:result='loop before two'
 totals[result]+=1
 out.append([scan,result,*x[1:],*y[1:]])
with (d/'results.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('scan comparison one_sample one_shaft one_tip one_count one_overlap two_sample two_shaft two_tip two_count two_overlap'.split());w.writerows(sorted(out,key=lambda r:int(r[0])))
print(totals)
def link(num):
 return f'[{num}]({num}.png)'
lines=['# Independent comparison of the left tips',
'24 December 2026 UTC · [Selection before viewing](../plan.md#check-the-shape-of-the-tall-pair-separately) · [First readings](alpha.tsv) · [Second readings](beta.tsv) · [Addresses and boxes](sites.tsv) · [Original photographs and Yale links](../sources.tsv) · [Results](results.tsv)',
'One pair per scan. Each pair was chosen to differ in the number of immediately separate cups in the working book, without consulting the tip. Within a scan we chose the closest physical lines where both forms were available, resolving ties by ink number. Both readers received the photographs in the same mixed order. Image numbers in the table open the excerpts. Each target pair of shafts is near x165 y125 of its excerpt. A loop encloses light at the top left. An open reading leaves that tip unresolved.',
'Each image set has four rows of two excerpts in number order. '+' · '.join(f'[{8*i+1:02d}–{8*i+8:02d}](set{i+1}.png)' for i in range(7)),
'The two readers agree on 54 tip assignments and leave two indeterminate in the combined result. They confirm 54 cup counts. Both leave 18 and 53 open. Of the 24 complete pairs, 16 have the same kind of left tip in both examples. Of eight that differ, five put the loop before one cup and three before two. A necessary link fails. A smaller preference remains possible.',
'| Scan | One in book | Left tip | Two in book | Left tip | Comparison |\n|---|---|---|---|---|---|']
title={'G3u':'open','G3a':'free','G3b':'loop'}
for s,res,i,k,t,u,_,j,l,v,w,_ in sorted(out,key=lambda r:int(r[0])):
 lines[-1]+=f'\n| {s} | {link(i)} · {k} | {title[t]} | {link(j)} · {l} | {title[v]} | {res} |'
lines.append('These are ordinary Yale photographs. The 28 scans available for this comparison are not a random sample of the book. Most were selected for work in earlier studies. No inventory assignments were changed.')
(d/'README.md').write_text('\n\n'.join(lines)+'\n')
