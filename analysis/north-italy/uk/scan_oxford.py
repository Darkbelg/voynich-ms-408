"""Find leads in the archived catalogue. Matches still need manual date and locality checks."""
import re,zipfile
from pathlib import Path
z=zipfile.ZipFile(Path(__file__).parent/'originals'/'oxford.zip')
for name in z.namelist():
 if '/collections/' not in name or not name.endswith('.xml'):continue
 data=z.read(name).decode()
 if 'Ital' not in data:continue
 def markup(tag): return ' '.join(x.strip() for x in re.sub('<[^>]+>',' ',' '.join(re.findall(f'<{tag}[^>]*>(.*?)</{tag}>',data,re.S))).split())
 if 'Ital' not in markup('origPlace'):continue
 content=' '.join((markup('msContents'),markup('head'),markup('summary')))
 if not re.search(r'phleb|medic|health|sanitat|herb|pharm|recipe|remed|curis|cures|chirurg|bloodlett|botan|simplicib|macer|zodia|astrol|astrom|lunari|lunary|lunar',content,re.I):continue
 if not re.search(r'13|14|15',markup('origDate')):continue
 if not re.search(r'North|Bologn|Padua|Paduan|Lombard|Venice|Venet|Ferrara|Verona|Milan|Piedmont|Piacenza|Pavia|Ravenna|Turin|Romagna|Genoa',markup('origPlace')) and not re.search('zodia|planet|astrol|astron|lunari|lunar',content,re.I): continue
 print(name.split('/')[-1],markup('origPlace')[:60],markup('origDate')[:72],content[:170])
