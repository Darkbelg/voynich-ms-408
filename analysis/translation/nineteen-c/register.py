from pathlib import Path
import csv, hashlib
root=Path(__file__).resolve().parent
plant_file=root.parents[2]/'PLANTS.md'
assert hashlib.sha256(plant_file.read_bytes()).hexdigest()=='3f6d84e5377a5ffa21dd0d254c98628114b54bf15ebeab7ac80e217c976c4482'
working={s.split('.')[0]:(i,s.split('·')[0].strip()) for i,s in enumerate(plant_file.read_text().splitlines(),1) if s and s[0].isdigit()}
matches={
'Z2': (2,'direct name','Berbena and the pistereon gloss.'),
'Z3': (2,'word only','Qualified berbena, distinct chapter. No secure species equation.'),
'Z4': (48,'probable','Sinpitum alongside consolida supports Symphytum.'),
'Z5': (69,'direct name','Ciclamen with panis porcinus.'),
'Z8': (52,'group only','Artemisia, no specific evidence for wormwood.'),
'Z9': (48,'word only','Consolida maior is here glossed anagalis. Do not silently substitute comfrey.'),
'Z10': (55,'weak group','Lapacium may be a dock. No reason to pick sheep’s sorrel specifically.'),
'Z11': (32,'direct name','Dragontea is the historical label itself.'),
'P2': (50,'direct name','Pionia, repeated in conclusion.'),
'P3': (30,'direct name','Semperviva.'),
'P4': (64,'weak alias only','Pentadatil... resembles the name beside pentaphilon in the following tract. The local headword is eupatorium. No secure equation.')
}
with open(root/'sources.tsv') as s: 
 src={r['detail'][:-4]:r for r in csv.DictReader(s,delimiter='\t')}
with open(root/'observed.tsv') as s, open(root/'entries.tsv','w') as t:
 rows=csv.DictReader(s,delimiter='\t')
 w=csv.writer(t,delimiter='\t',lineterminator='\n')
 w.writerow(rows.fieldnames+['detail','folio','x0','y0','x1','y1','working_name','register_line','match','reason'])
 for row in rows:
  slot=row['slot']
  im=src[slot]
  reg=['','','','']
  if slot in matches:
   n,tier,why=matches[slot]
   line,name=working[str(n)]
   reg=[name,line,tier,why]
  w.writerow([*row.values(),*[im[k] for k in ['detail','folio','x0','y0','x1','y1']],*reg])
