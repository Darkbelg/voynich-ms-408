from pathlib import Path
import re,hashlib,csv
links=[]
for p in Path('.').rglob('*.md'):
 for t in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if t.startswith('https://'):continue
  links.append(t)
  assert (p.parent/t).exists(),(p,t)
print(len(links),'offline local references resolved')
for p in Path('.').glob('*.sha256'):
 lines=p.read_text().splitlines()
 for l in lines:
  sig,name=l.split(maxsplit=1)
  assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==sig,name
 print(p,len(lines),'matched')
for k in ('forms','joins','marks','spacing'):
 p=Path('..')/k
 assert (p/'predictions.sha256').read_text().split()[0]==hashlib.sha256((p/'predictions.md').read_bytes()).hexdigest()
print('4 team freezes matched')
for path in ('forms.tsv','marks.tsv','joins.tsv','single.tsv','tracks.tsv','spacing/audit.csv'):
 rows=list(csv.reader(open(path),delimiter='\t' if path.endswith('tsv') else ','))
 assert all(len(r)==len(rows[0]) for r in rows),path
 print(path,len(rows)-1,'records')
