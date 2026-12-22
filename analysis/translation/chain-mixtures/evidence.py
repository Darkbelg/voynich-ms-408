from pathlib import Path
import csv, subprocess, re, hashlib, collections
here=Path(__file__).resolve().parent
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
english='recipe-parallels/english'
irish='recipe-reverse/v38/controls/general'
med='recipe-parallels/targeted'
tests='reproductive-tests/05-recipes'
def arch(folder): return here.parents[1]/folder
def rel(f): return '../../'+f.relative_to(here.parents[1]).as_posix()
items=[('S',english,7),('M',english,6),('B',tests+'/second',2),('W',irish,2),('WT',irish,3),('Q',med,3),('T',tests,377)]
paths={}
with open(here/'sources.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('code local url author_or_institution version retrieved sha256 ledger ledger_line line_text line_text_sha256'.split())
 for label,folder,line in items:
  l=arch(folder)/('sources.csv' if label=='T' else 'sources.tsv')
  data=next(csv.reader([l.read_text().split('\n')[line-1]],delimiter=',' if label=='T' else '\t'))
  local,url,person,version,when,digest=data[:6]
  if folder==english: version,when=when,version
  src=(arch(folder)/local).resolve()
  assert sha(src)==digest
  paths[label]=src
  txt=src
  if label=='M':
   txt=here/'methods-lines.tsv'
   raw=subprocess.check_output(['pdftotext','-layout',src,'-']).decode().split('\n')
   txt.write_text('line\ttext\n'+''.join(str(n)+'\t'+t+'\n' for n,t in enumerate(raw,1) if 600<=n<=626 and t.strip()))
  if label=='S': txt=arch(folder)/'entries.tsv'
  if label in ['T','B']: txt=arch(tests)/('derived/green.txt' if label=='T' else 'derived/oe2.txt')
  w.writerow([label,rel(src),url,person,version,when,digest,rel(l),line,rel(txt),sha(txt)])
with open(arch(english)/'entries.tsv') as f:
 entries=list(enumerate(csv.DictReader(f,delimiter='\t'),2))
assert len(entries)==3548
groups=collections.defaultdict(list)
aliases={'25':r'plantago','35':r'persicc?ari|water pepper|lady.s thumb','41':r'edereterest|hedera ter|ground ivy','48':r'consolida major|comfrey','52':r'absinthi|wormwood|arthemisia|artemisia|mugwort'}
def tags(s):return [k for k,v in aliases.items() if re.search(v,s,re.I)]
for i,e in entries:groups[e['chapter_id']].append((i,e))
with open(here/'lylye.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('recipe source_line p row position ingredient candidate_numbers'.split())
 for k,v in groups.items():
  if any(tags(e['ingredient']) for i,e in v):
   for j,(i,e) in enumerate(v,1):
    w.writerow([k,i,e['pdf_page'],e['row_excluding_headings'],j,e['ingredient'],','.join(tags(e['ingredient']))])
with open(here/'joint.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('recipe length numbers positions lines'.split())
 for k,v in groups.items():
  vv=[(i,j,t) for j,(i,e) in enumerate(v,1) for t in tags(e['ingredient'])]
  t={a[2] for a in vv}
  if t & {'25','48'} and t & {'35','41','52'}:
   w.writerow([k,len(v),*(','.join(str(a[pos]) for a in vv) for pos in (2,1,0))])
# Check selected rows of the earlier historical ingredient extraction against both columns of the original PDF.
for n in [20,21,83,84,97]:
 raw=subprocess.check_output(['pdftotext','-layout','-f',str(n),'-l',str(n),paths['S'],'-']).decode().split('\n')
 rows=[' '.join(t.split()) for t in raw if t.strip()]
 for i,e in entries:
  if int(e['pdf_page'])==n:
   ref=rows[int(e['row_excluding_headings'])-1]
   assert ref==' '.join((e['ingredient']+' '+e['chapter_id']).split()),(i,e,ref)
print(len(entries),'ingredients',len(groups),'unique string IDs')
for k in aliases:
 print(k,sum(k in tags(e['ingredient']) for _,e in entries))
