import csv
d={int(r['scan']):r['panel'] for r in csv.DictReader(open('../../sources.csv'))}
o=open('spans.tsv','w')
print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=o)
m=open('notes.md','w')
print("""Raw compact observations in raw, spatially left to right with no cuts asserted. Uppercase shorthand describes local contours only. P two tall joined uprights, T single tall crossed stem with loop above, X low crossed shaft descending, O low ring, A angled bowl, C open cup, B horizontal link over low cups, L stacked loop, D oval with falling tail, R high returning hook, U short upturn, I short slant, V small loop with left diagonal, H raised curl, W long overhead line, K thick dark, F faded, J possible contact above or below, M interrupted by damage. Digits count preceding form. Question marks signal uncertainty. Gaps visually estimated from clear interval against 50 px border ticks to preceding run, blank otherwise. Bounds approximate, tall tips or tails may project beyond band, neighbouring strokes included. Only supplied plate limits, 100–3400 and x as sources.csv. Overview and native strips used in sequence. Earlier first six and final two excluded unless noted. Margins only within visible plate. Each entry below gives line and bounding box. Overlap flagged by *. Last entry per scan is progress endpoint.""",file=m)
for l in open('raw'):
 if l.startswith('#'):
  n=int(l[1:4]);j=6;print('\n##',l[1:].strip(),file=m);continue
 a,b,x,*runs=l.split();a=int(a);b=int(b);x=start=int(x)
 if runs[0].startswith('@'):line=runs.pop(0)[1:]
 else:j+=1;line=str(j)
 ov=runs[0]=='*'
 if ov:runs.pop(0)
 for i,r in enumerate(runs,1):
  z,s,*g=r.split(':');z=int(z);assert z>x,(l,r)
  print(n,d[n],10,line,i,x,a,z,b,s.replace('_',' '),'possible overlap or loss' if '?' in s else 'joins open',g[0] if g else '','uncertain' if '?' in s else 'visible',sep='\t',file=o);x=z
 print(line,'*' if ov else '',(start,a,z,b),file=m)
