import sys
n=int(sys.argv[1]);p,w,h={196:('111v',2666,3697),195:('111r',2622,3783),194:('108v',2649,3706),193:('108r',2641,3787)}[n]
f=open('spans.tsv','a');m=open('notes.md','a')
if not f.tell():
 print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
 print('Original TIFF pixels, exclusive ends. NNNc.png reduced full panel, NNNd.png native upper strip. Visual envelopes, shared vertical allowance within each row includes neighbours where rows slope or overlap. Gaps only where specified, counted by horizontal subtraction between visible edge estimates on that row, approximate. Spaces in descriptions imply no cuts. Below y570 across full width context only, no close survey. Upper strip checked for isolated marks, only A and B traced across. Specks may be surface damage.',file=m)
print(f'\n## {n} {p}\n{n}c.png (0,0,{w},{h}), {n}d.png (0,0,{w},570). '+input(),file=m)
for line in filter(str.strip,sys.stdin):
 l,y,b,*items=line.strip().split('|')
 print(l,items[0].split()[0],y,items[-1].split()[1],b,file=m)
 for j,item in enumerate(items,1):
  a,x,t=item.split(' ',2);o,r,*g=t.split('/')
  print(n,p,'06',l,j,a,y,x,b,o,r,g[0] if g else '','uncertain' if '?' in o else 'visible',sep='\t',file=f)
