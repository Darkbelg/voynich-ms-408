import re
f=open('spans.tsv','w');m=open('notes.md','w')
print('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.replace(' ','\t'),file=f)
print('Spatial ascending x. Indicative windows, shared height around central low trace (neighbours may intrude), split by eye, NOT boundaries. Explicit / gaps only visually estimated clear band in pixels to preceding low trace against 50px ticks, window may include blank. Manual notes in raw. Shape shorthand in order, not sign values. o oval O emphatic oval c cup b low bridge s stacked loops a arch i short slant u upturned bowl h high curved return t triangular long stem (often linked to following oval) p paired uprights with high loop(s) d falling hook x pinched crossing w bowed tall staff . overhead fleck ^ raised curl or short stroke * heavy or filled + possible interrow contact ? weak or uncertain ~ curled tail. Points are radial drawings. Repeated letters count visible repeats. Contacts within strings uncertain, especially at bars. Margin entries use deeper envelopes. Each line in TSV includes y bounds.\n',file=m)
for l in open('raw'):
 a=l.split()
 if not a:continue
 if a[0] in ('183','184','185','186'):
  n=a[0];print(l,file=m);continue
 L,y,x,*ss=a;y=int(y);x=int(x);r=150 if L.startswith('M') else 85
 for i,s in enumerate(ss,1):
  z,g,t=re.fullmatch(r'(\d+)(?:/(\d+))?(.+)',s).groups();z=int(z);assert z>x,(l,s)
  print(n,{'186':'104v','185':'104r','184':'103v','183':'103r'}[n],'02',L,i,x,max(100,y-r),z,y+r,t,'extent unclear' if '?' in t else 'adjacent contact possible' if '+' in t else '',g or '','visual',sep='\t',file=f);x=z
