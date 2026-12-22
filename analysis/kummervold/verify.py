"""Check source hashes, local paths and the reported comparisons without network access."""
import csv
from collections import Counter
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import urlparse,unquote
from check import HERE as H, OUT

def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

for entry in (H/'inputs.sha256').read_text().splitlines():
    digest,rel=entry.split('  ',1)
    assert sha(H/rel)==digest,rel
ledger=rows(H/'sources.tsv')
for r in ledger:
    assert sha(H/r['local_path'])==r['sha256'],r['local_path']

def linkcheck(parent,url):
    parsed=urlparse(url)
    if parsed.scheme or not parsed.path: return
    path=parent/unquote(parsed.path)
    assert path.is_file(),path

class Page(HTMLParser):
    def __init__(self,f,assets_only=False):
        super().__init__()
        self.parent=f.parent
        self.assets=assets_only
        self.feed(f.read_text(encoding='latin-1' if assets_only else 'utf-8'))
    def handle_starttag(self,tag,attributes):
        if self.assets and tag not in ('img','link'):return
        for key,val in attributes:
            if key in ('href','src'):linkcheck(self.parent,val)
Page(H/'index.html')
for file in ['extra/sta.html','transcr.html']:
    Page(H/'originals/voynich.nu'/file,True)
for path in [H/'README.md',*(H/'readers').glob('*.md')]:
    for link in re.findall(r'\]\(([^)]+)\)',path.read_text()):
        linkcheck(path.parent,link)
p=rows(OUT/'pairs.tsv')
hits=lambda r:int(r['test_forward'])+int(r['test_reverse'])
assert sum(map(hits,p))==1306
assert sum(hits(r) for r in p if int(r['wall']) or int(r['glide']))==1243
assert sum(hits(r) for r in p if int(r['common24']))==1248
controls=rows(OUT/'controls.tsv')
assert [r['drop_after'] for r in controls[:13] if r['common']=='24']==['L','YLN']
without=[r for r in controls if r['drop_after']=='L']
assert len(without)==6 and all(r['common']=='24' and r['identical_13_page_fits']=='14' for r in without)
assert without[0]['diagram']==without[0]['frequency']=='1222' and without[0]['validation_changes']=='1249'
assert Counter((r['row_end'],r['curl']) for r in rows(OUT/'layout.tsv'))=={('1','1'):102,('1','0'):457,('0','1'):35,('0','0'):4659}
for start,end,expected in [(135,154,(359,341,6,3,60,844,11,4060)),(183,205,(495,414,15,11,241,1084,42,6056))]:
    sites=[r for r in rows(OUT/'four-shapes.tsv') if start<=int(r['scan'])<=end and int(r['max_internal'])<=20]
    narrow=[r for r in sites if int(r['left_gap'] or 999)>=20]
    long=lambda a:sum(r['next']=='G75' and int(r['right_gap'])<=20 for r in a)
    edges=[r for r in rows(OUT/'edge-sites.tsv') if start<=int(r['scan'])<=end]
    counts=[len(sites),long(sites),len(narrow),long(narrow)]
    for key in ['end','20-80']:
        subset=[r for r in edges if r['position']==key]
        counts.extend([sum(r['code']=='G799' for r in subset),len(subset)])
    assert tuple(counts)==expected,counts
print('Verified',len(ledger),'source hashes, local links, diagram counts, margins and visual survey.')
