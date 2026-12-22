import sys
n=int(sys.argv[1]);p,w,h={196:('111v',2666,3697),195:('111r',2622,3783),194:('108v',2649,3706),193:('108r',2641,3787)}[n]
f=open('spans.tsv','a');m=open('notes.md','a')
if not f.tell():
 print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
 print('Rows 3–6. Positive differences between estimated span edges recorded as approximate gaps, possibly interrupted by other rows. gaps to preceding span moving toward larger x, estimated clear pixels between visible horizontal limits, excluding other rows. Blank where unclear or unmeasured. Envelopes include nearby ink. Context ../NNNc.png whole TIFF. NNNt.png full width y220–745. Margin survey for isolated writing only, repeated decorations outside samples not individually traced. Interior below row 6 untraced here except b samples. See b for middle and bottom boxes. Outer x bounded by TIFF width throughout.',file=m)
print(f'\n## {n} {p} {w} × {h}\n'+input(),file=m)
for line in filter(str.strip,sys.stdin):
 l,y,b,*items=line.strip().split('|')
 print(l,items[0].split()[0],y,items[-1].split()[1],b,file=m)
 for j,item in enumerate(items,1):
  a,x,t=item.split(' ',2);o,r=t.split('/');g=[int(a)-prev] if j>1 and int(a)>prev else [];prev=int(x)
  print(n,p,'06',l,j,a,y,x,b,o,r,g[0] if g else '','uncertain' if '?' in o else 'visible',sep='\t',file=f)
