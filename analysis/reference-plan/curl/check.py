"""Verify the offline research record without making network requests."""
import csv, hashlib, re
from pathlib import Path
from urllib.parse import urlsplit,unquote
D=Path(__file__).resolve().parent
def check(path):
    digest=hashlib.sha256()
    with path.open('rb') as src:
        for buf in iter(lambda:src.read(1024*1024),b''):
            digest.update(buf)
    return digest.hexdigest()
def rows(name):
    with open(D/name) as f:return list(csv.DictReader(f,delimiter='\t'))
for name in ['sources.tsv','figures.tsv']:
    records=rows(name)
    for r in records:
        assert r['path'] and check(D/r['path'])==r['sha256'],r['path']
    print(name,len(records),'verified')
for f in ['README.md','prior.md']:
    links=re.findall(r'\]\(([^)]+)\)',(D/f).read_text())
    for url in links:
        p=urlsplit(url)
        if p.scheme:continue
        target=D/unquote(p.path)
        assert target.exists(),(f,url)
        if p.fragment.startswith('L') and p.fragment[1:].isdigit():
            assert int(p.fragment[1:])<=len(target.read_text().splitlines()),url
    print(f,len(links),'links, all local targets present')
assert len(rows('coverage.tsv'))==2
