"""Publish paired observations as cuts spanning the opening. Leave the existing boxes available."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from build_maps import *
T=Path(__file__).resolve().parent
layout=read(A/'mapping/coverage.csv',',')
desc={'F':'Rounded head with a fall','R':'Rising return','A':'Angle on a descent','O':'Other visible shape','?':'Unresolved'}
with open(T/'sites.tsv','w')as f:
 w=csv.writer(f,delimiter='\t')
 w.writerow('entry scan x0 y0 x1 y1 turn role visible neighbours position illustration caution'.split())
 for j,r in enumerate(read(T/'map.csv',','),1):
  assert int(r['site'])==j
  n,x,u,y=[int(r[k])for k in ('scan','x','u','y')]
  l,v=r['left_shared'],r['right_shared']
  role='uncertain'if '?'in (l,v) else 'example'if l+v=='FA'else 'counter'if l+v in ('FO','RA','OA')else 'variant'
  b=[x-96,y-50,u+96,y+50];check(pages[n-1],b)
  ink=f'{desc[l]} on the left. About {u-x} px clear at the low bodies. {desc[v]} on the right.'
  nearby='Left votes — '+', '.join(desc[r['left'+i]]for i in '12')+'. Right votes — '+', '.join(desc[r['right'+i]]for i in '12')+'.'
  position=f"Physical row {r['row']}, x{x}–{u} near y{y}. Opening {j}."
  caution='Narrow views can clip a tail or include another row. '+(r['note']if r['note']!='-'else 'Clearance at one level leaves overhangs possible.')
  w.writerow(['facing',n,*b,0,role,ink,nearby,position,layout[n-1]['layout'],caution])
