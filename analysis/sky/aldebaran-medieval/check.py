from pathlib import Path
import csv,hashlib,re,urllib.parse
links=0
for doc in Path('.').rglob('*.md'):
 for loc in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
  if loc.startswith(('http:','https:','#')):continue
  url=urllib.parse.unquote(loc.split('#')[0])
  if not (doc.parent/url).exists():print('Missing link',doc,loc)
  links+=1
print('Local link references',links)
for reg in [Path(x) for x in ('sources.csv','arabic/sources.csv','calendar/sources.csv','instruments/register.csv','latin/register.csv')]:
 rows=list(csv.DictReader(reg.open()))
 for row in rows:
  p=reg.parent/next(iter(row.values()))
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=row['sha256']:print('Missing or incorrect',p)
 print(reg,len(rows))
