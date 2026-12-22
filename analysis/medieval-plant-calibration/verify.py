from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote
import re,hashlib
checked=set()
def check(url):
 p=unquote(url.split('#')[0])
 if not p or '://' in p:return
 assert Path(p).is_file() or Path(p).is_dir(),p
 checked.add(p)
class Links(HTMLParser):
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k in ('href','src'):check(v)
Links().feed(Path('index.html').read_text())
for file in Path('.').glob('*.md'):
 for url in re.findall(r'\]\(([^)]+)\)',file.read_text()):check(url)
for file in Path('.').glob('*.sha256'):
 for row in file.read_text().splitlines():
  h,p=row.split('  ',1)
  assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,p
print(len(checked),'offline targets resolved. Hash lists match.')
