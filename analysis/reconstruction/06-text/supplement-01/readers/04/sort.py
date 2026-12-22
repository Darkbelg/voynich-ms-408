import csv
rows=list(csv.reader(open('raw1.tsv'),delimiter='\t'))
a=rows[1:]
def move(l,x,k,t,b):
 r=next(r for r in a if r[3]==str(l) and r[5]==str(x));r[3]=str(k);r[6]=str(t);r[8]=str(b);r[11]=''
for l,x0,t,b in [(15,909,885,1010),(16,771,930,1050),(17,730,981,1126),(18,763,1040,1203),(19,765,1105,1266),(20,901,1150,1320)]:
 for r in a:
  if r[3]==str(l) and int(r[5])>=x0:move(l,int(r[5]),l-1,t,b)
for r in a:
 if r[3]=="18":r[8]="1320"
a.append(["192","107v","04","17","2","693","1080","754","1140","oh","","","visible"])

with open('spans.tsv','w') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(rows[0])
 for l in dict.fromkeys(r[3] for r in a):
  for i,r in enumerate(sorted((r for r in a if r[3]==l),key=lambda r:int(r[5])),1):r[4]=str(i);w.writerow(r)
