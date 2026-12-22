import re
f=open('spans.tsv','w');m=open('notes.md','w')
print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
print('Handwritten shorthand traces increasing x. o oval c cup b low bridge s stacked loops a arch i short slant u returned bowl h raised curving bend t triangular deep staff p paired uprights high loops w bowed staff or extended crossbar d falling hook x pinched crossing ^ raised mark * heavy + possible interrow contact ? weak or unclear. Repeats count visible strokes. Red and pale refer to pointed radial drawings with coloured centres, ~ fine curling tail. Gaps to preceding low run visually estimated against 50px ticks, / in raw. Windows include whitespace and adjacent rows, common y bands around low traces. No boundaries assumed.\n',file=m)
for l in open('raw'):
 a=l.split()
 if not a:continue
 if a[0] in ('187','188'):
  n=a[0];print(l,file=m);continue
 L,y,x,*ss=a;y=int(y);x=int(x);r=50 if L=='U1' else 136 if L.startswith('M') else 25 if L.startswith('U') else 100
 for i,s in enumerate(ss,1):
  z,g,t=re.fullmatch(r'(\d+)(?:/(\d+))?(.+)',s).groups();z=int(z);assert z>x,(l,s)
  print(n,'105v' if n=='188' else '105r','02',L,i,x,max(85 if n=='188' else 165,y-r),z,min(3200 if n=='188' else 3260,y+r),t,'extent unclear' if '?' in t else 'adjacent contact possible' if '+' in t else '',g or '','visual',sep='\t',file=f);x=z
