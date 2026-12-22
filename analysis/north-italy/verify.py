"""Run offline from any directory. Check registered sources, reading links and PDF pages."""
import csv, hashlib, os, re, subprocess
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
from functools import lru_cache

os.chdir(Path(__file__).parent)
def read(table):
    with open(table,newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
failures=[]
registered=set()
hashed=0
for table in [*sorted(Path().glob('*/sources.tsv')),Path('uk/originals/remote/register.tsv'),Path('uk/remote-alt/sources.tsv'),Path('origins/images.tsv'),Path('uk/MS19-images.tsv')]:
    rows=read(table)
    good=0
    for row in rows:
        digest=row['sha256']
        if not digest:continue
        rel,url=list(row.values())[:2]
        path=(table.parent/rel).resolve()
        if not path.is_file() or not url:
            failures.append((table,rel,'missing'));continue
        with path.open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=digest:
                failures.append((table,rel,'digest'));continue
        registered.add((path,url))
        good+=1
    print(table,good,'checksummed rows of',len(rows))
    hashed+=good
records=read('catalogue.tsv')
assert len(records)==len({r['id'] for r in records})==27
assert Counter(r['scope'] for r in records)==dict(Period=18,Revisited=2,Uncertain=4,Later=3)
class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
    def handle_starttag(self,tag,attrs):
        self.links.extend(value for key,value in attrs if key in ['href','src'] and value)

@lru_cache(None)
def pages(path):
    info=subprocess.check_output(['pdfinfo',str(path)],text=True)
    return int(re.search('Pages:\\s+(\\d+)',info).group(1))
tested=0
def check(doc,link):
    global tested
    u=urlsplit(link)
    if u.scheme or u.netloc or not u.path:return
    file=(doc.parent/unquote(u.path)).resolve()
    tested+=1
    if not file.exists():
        failures.append((doc,link,'missing local reference'))
    elif file.suffix=='.pdf' and u.fragment.startswith('page='):
        if not 1<=int(u.fragment[5:])<=pages(file):failures.append((doc,link,'PDF page'))
for path in [Path('index.html'),*sorted(Path().glob('*/index.html')),Path('uk/remote-alt/index.html')]:
    parser=Reader()
    parser.feed(path.read_text())
    for item in parser.links:check(path,item)
for path in [Path('README.md'),*sorted(Path().glob('*/*.md')),*sorted(Path().glob('*/derived/*.md'))]:
    for link in re.findall(r'\]\(([^\n]*?)\)(?=[.,\s|)]|$)',path.read_text()):
        check(path,link)
for row in read('passages.tsv'):
    f=row['offline']
    check(Path('passages.tsv'),f)
    assert (Path(f.split('#')[0]).resolve(),row['original'].split('#')[0]) in registered
print('Catalogued manuscripts',len(records),'paired passage links',len(read('passages.tsv')))
print('SHA-256 checks',hashed,'local link checks',tested)
for problem in failures:print(*problem)
assert not failures
