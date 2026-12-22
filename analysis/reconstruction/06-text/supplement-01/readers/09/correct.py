import csv
rows=list(csv.reader(open('preliminary.tsv'),delimiter='\t'))
out=csv.writer(open('spans.tsv','w'),delimiter='\t',lineterminator='\n')
for r in rows:
 if r[0]=='203':
  l,j=r[3],int(r[4])
  if l=='32' and j==10:continue
  if l=='tail32':r[3:5]=['32',str(j+9)]
  if l=='38' and j>=8:
   if j==9:continue
   for i,(a,b,s) in enumerate([(1730,1890,'ksaiiu'),(1890,2050,'rcccsd'),(2050,2190,'qopd')]):
    out.writerow(r[:4]+[8+i,a,2652,b,2771,s,'','','visible'])
   continue
  if l in ['9','10','11','12'] and j==1:
   r[9:]=dict(zip(['9','10','11','12'],[['sccsaiiu','hole obscures cups x320–350','','uncertain'],['pcccsd','hole reaches first cup x312–350','','uncertain'],['saiiu','loss x280–344 interrupts oval','','uncertain'],['srcco','raised eye below hole may be separate','','uncertain']]))[l]
 out.writerow(r)
