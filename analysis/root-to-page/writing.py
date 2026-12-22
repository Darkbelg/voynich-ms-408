from merge import *
import re
ink={r['id']:r for r in read(base/'index.csv')}
lines=collections.defaultdict(list)
for r in read(base/'passages.csv'):
 lines[r['edition'],r['page']].append(r)
faces=sorted({r['folio'] for r in nodes.values() if r['code'][0]=='Y'})
def hits(ed,q,n):
 found={}
 for face in faces:
  for row in lines[ed,face][:n]:
   body=row['raw'].replace('<%>','').replace('<$>','').replace('<->','.|.')
   body=re.sub(r'<[^>]*>|\[[^]]*\]|\{[^}]*\}|@\d+;', '|',body).replace(',','.')
   if '.'+q.replace(',','.')+'.' in '.'+body+'.':
    found[row['loc']]=row['line']
 return found
checks=[]
for x,y in sorted({p for p,e in edges.items() if grade(e)=='short'}|{(str(p['fragment']),data[codes[p['plante']]]['id']) for p in prior if p['classe']=='meme_plante'},key=lambda k:int(k[0])):
 r=ink[x];page=nodes[y]['folio']
 valid=r['confidence']=='clear' and r['ZL_status']==r['IT_status']=='clean'
 a=dict(id=x,folio=page,search=grade(edges[x,y]) if (x,y) in edges else 'unlisted',catalogue=any(str(t['fragment'])==x and t['plante']==page for t in prior),attachment=r['confidence'],box=r['box'],note=r['note'],ZL=r['ZL_raw'],IT=r['IT_raw'],ZL_line=r['ZL_line'],IT_line=r['IT_line'],eligible=valid)
 for lab,n in [('opening',2),('all',None)]:
  z,t=[hits(ed,r[k+'_printed'],n) if valid else {} for ed,k in [('ZL3b','ZL'),('IT2a','IT')]]
  common=sorted(z.keys()&t.keys())
  a[lab]=' '.join(l for l in common if l.split('.')[0]==page) if valid else 'excluded'
  a[lab+'_other_faces']=len({l.split('.')[0] for l in common}-{page}) if valid else ''
  a[lab+'_loci_ZL_IT']=' '.join(f'{l}({z[l]}/{t[l]})' for l in common)
 checks.append(a)
 print(x,page,r['confidence'],a['opening'],a['all'],a['opening_other_faces'],a['all_other_faces'])
save('predictions.csv',checks)
