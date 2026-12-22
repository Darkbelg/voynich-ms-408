import csv
rows=list(csv.reader(open('spans.tsv'),delimiter='\t'))
a=rows[1:]
for r in a:
 if r[0]=='191' and r[3]=='20' and int(r[5])>=775:r[3]='21'
with open('spans.tsv','w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(rows[0])
 for n in ('192','191'):
  for l in dict.fromkeys(r[3] for r in a if r[0]==n):
   for i,r in enumerate(sorted((r for r in a if r[3]==l and r[0]==n),key=lambda r:int(r[5])),1):r[4]=str(i);w.writerow(r)
