"""Align independent readings with the coordinator's proposed expansions. See notes.md."""
from pathlib import Path
import re
def blocks(s):
    return [x.strip().splitlines() for x in Path('../../readers/'+s+'.md').read_text().split('```')[1::2]]
def nobullet(x):
    return x.split(' ',1)[1]
data={'birth':sum(blocks('fo'),[]),'conception':list(map(nobullet,blocks('ob')[0]))}
z,p=blocks('zo')
data['signs']=[x.split('  ',1)[1] for x in z]
data['planets']=[x.split('  ',1)[1] for x in p]
data['wheel']=[nobullet(x) for x in blocks('ob')[1] if x]
for k,v in data.items(): print(k,len(v),v[0],v[-1])
data['conception'][1]=data['conception'][1].replace('fluida','f[l]uida')
data['conception'][3]=data['conception'][3].replace(' Tēꝑe',' [T]ēꝑe')
data['signs'][7]=data['signs'][7].split(' //')[0].strip()
spec=Path('expansions.txt').read_text().strip().split('\n\n')
assert len(spec)==len(data)
with open('lines.tsv','w') as f:
 print('passage','line','diplomatic','expanded','note',sep='\t',file=f)
 for (key,lines),block in zip(data.items(),spec):
  rows=block.strip().splitlines()
  assert len(lines)==len(rows),(key,lines,rows)
  for n,(line,row) in enumerate(zip(lines,rows),1):
   exp,comment=row.split('|')
   print(key,n,line,exp,comment,sep='\t',file=f)
