"""Check the evidence with the installed visual book, including later UI revisions."""
import csv, hashlib, io, json, re, subprocess
import make
from make import HERE, A
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def check(p,it):
    rows=list(it)
    f=io.StringIO()
    w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    assert (HERE/p).read_bytes()==f.getvalue().encode(),p
    print(p,"identical")
make.save=check
make.gather()
source=HERE/'audit/matches.tsv'
original=digest(source)
out=subprocess.check_output(['node',HERE/'audit/audit.cjs'],text=True)
assert original==digest(source)
print(out)
links=0
for f in [*HERE.rglob('*.md'),HERE/'index.html']:
    for link in re.findall(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"',f.read_text()):
        s=''.join(link).split('#')[0]
        if not s or s.startswith('http'):continue
        links+=1
        assert (f.parent/s).exists(),(f,s)
print('local links checked',links)
sites=json.loads((HERE/'sites.js').read_text().split(', sites=')[1].strip()[:-1])
src={int(r['order']):r for r in make.rows(A/'grounding/sources.tsv')}
hits={int(r['word']):r for p in ['test','anchor','development'] for r in make.get('data/'+p+'.tsv')}
print('gallery records and scans',len(sites),len(set(s['scan'] for s in sites)))
for s in sites:
    n=s['scan']
    assert (A.parent/s['file']).exists() and (A/'parallel/plates'/('%03d.jpg'%n)).exists(),s
    assert s['yale']==src[n]['yale_original_url'] and '../../'+s['file']==src[n]['file']
    assert hits[s['id']]['ink'].split()==s['ink'] and hits[s['id']]['text']==s['text']
print('gallery photographs and records OK')
scans=set(s['scan'] for s in sites if s['group']=='exact')
for n in sorted(scans):
    r=src[n]
    assert digest(A/'grounding'/r['file'])==r['sha256']
print('source checksums verified on',len(scans),'scans containing exact matches')
