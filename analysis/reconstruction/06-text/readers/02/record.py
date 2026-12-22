import sys
n=sys.argv[1]
p={'186':'104v','185':'104r','184':'103v','183':'103r'}[n]
w,h,d={'186':(2744,3704,420),'185':(2677,3811,500),'184':(2762,3697,500),'183':(2688,3805,500)}[n]
f=open('spans.tsv','a');m=open('notes.md','a')
if not f.tell():
 print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
 print('Reduced whole views and native top strips with overlapping temporary coordinate labels every 100 px. Boxes use common row heights including neighbouring ink. Short spatial windows, edges estimated by eye. Gap is estimated clear horizontal columns from prior right edge to next left edge within the row where distinct, blank elsewhere. Labels in auxiliary 0/1 PNGs only (x origins 0 and 1400). Lower margins and drawings below strip seen in context only. No confident isolated upper writing beyond entries.\n',file=m)
print(f'\n## {n} {p}\n\n{n}c.png full (0,0,{w},{h}), {n}d.png (0,0,{w},{d}). No close survey (0,{d},{w},{h}) or rows below B within strip.\n',file=m)
for s in open(n+'.txt'):
 if '|' not in s:
  print('- '+s.strip(),file=m);l,x,y,end,b=s.split();x=int(x);i=0;continue
 a,t=s.strip().split('|');r,a=a.split(' ',1);g=''
 if a.split()[0].isdigit():
  k,a=a.split(' ',1);g=int(k)-x;x=int(k)
 i+=1;print(n,p,'02',l,i,x,y,r,b,a,t,g,'visual',sep='\t',file=f);x=int(r)
 assert x<=int(end)
