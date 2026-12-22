import sys
n=int(sys.argv[1]);p,w,h={196:('111v',2666,3697),195:('111r',2622,3783),194:('108v',2649,3706),193:('108r',2641,3787)}[n]
f=open('spans.tsv','a');m=open('notes.md','a')
if not f.tell():
 print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
 print('Both batches: gaps to preceding span moving toward larger x, estimated clear pixels between visible horizontal limits, excluding other rows. Blank where unclear or unmeasured. Envelopes include nearby ink. Context ../NNNc.png whole TIFF. NNNm.png full width y1410–1720, NNNl.png full width y2870–3400. NNNg.png reduced margin montage left and right strips y570–bottom plus full width y3400–bottom reduced separately. Margin survey for isolated writing only, repeated decorations outside samples not individually traced. Interior outside listed rows untraced, including full intervening intervals between first batch B and middle C, middle D and bottom E.',file=m)
print(f'\n## {n} {p} {w} × {h}\n'+input(),file=m)
for line in filter(str.strip,sys.stdin):
 l,y,b,*items=line.strip().split('|')
 print(l,items[0].split()[0],y,items[-1].split()[1],b,file=m)
 for j,item in enumerate(items,1):
  a,x,t=item.split(' ',2);o,r,*g=t.split('/')
  print(n,p,'06',l,j,a,y,x,b,o,r,g[0] if g else '','uncertain' if '?' in o else 'visible',sep='\t',file=f)
