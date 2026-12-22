from pairing import *
layout=read(A/'mapping/coverage.csv',',')
rs=read(T/'return/scores.csv',',')
with open(T/'sites.tsv','w')as f:
 w=csv.writer(f,delimiter='\t')
 w.writerow('entry scan x0 y0 x1 y1 turn role visible neighbours position illustration caution'.split())
 for j,r in enumerate(rs,1):
  assert int(r['site'])==j
  n,x,y=[int(r[k])for k in ('scan','x','y')]
  role='counter'if r['result']=='miss'else 'uncertain'if r['result']=='abstain'else 'example'if r['arm']=='Y'else 'variant'
  name={'Y':'Projection at cut','N':'No qualifying projection','?':'Projection unclear'}[r['arm']]
  ending={'Y':'Short return','N':'Full upright','?':'Right side unclear'}[r['return']]
  obs=name+' · '+ending+'.'
  if r['note']!='-':obs+=' Locator — '+r['note']+'.'
  def notes(side):
   return ' / '.join(dict.fromkeys(r[side+i+'_note']for i in '12'if r[side+i+'_note']!='-'))
  other='Left · '+(notes('left')or name)+'. Right · '+(notes('right')or ending)+'.'
  place=f"Row {r['row']}, pair {r['rank']} from left, high link near ({x}, {y}). Split view {j}."
  w.writerow(['return',n,x-85,y-24,x+86,y+67,0,role,obs,other,place,layout[n-1]['layout'],'One comparison across two concealed views. This rectangle can cut off the feet, the end of a broad link or a neighbour. Inspect the continuous row.'])
 for r in read(T/'bars.tsv'):
  n=int(r['scan'])
  w.writerow(['bars',n,*rect(r),0,r['role'],r['visible'],r['neighbours'],r['position'],layout[n-1]['layout'],r['caution']])
