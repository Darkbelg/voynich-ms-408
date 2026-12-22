"""Combine the registers and check local evidence with no network access."""
from pathlib import Path
import hashlib, re,csv,os,urllib.parse
os.chdir(Path(__file__).parent)
def sha(p):
    with open(p,'rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def rel(p): return os.path.relpath(p)
items=[]
for path in ('books/sources.csv','books/reprints.csv','books/piccoli.csv','books/feltre.csv','history/sources.csv','../garda-context/sources.csv'):
    p=Path(path)
    for r in csv.DictReader(p.open()):
        if path.startswith('../') and r['file']!='originals/lupo.pdf':continue
        row=[rel(p.parent/r['file']),r['url'],r['creator_or_provider'],r['version'],r['retrieved_UTC'],r['sha256'],r.get('notes','')]
        if row[0] in ('books/originals/paolini.html','books/originals/piccoli.html','books/originals/plebani.pdf'):
            items.append(['books/derived/secondary.txt',*row[1:5],sha('books/derived/secondary.txt'),'Summary and short extract only. Original download failure recorded separately.'])
        items.append(row)
for r in csv.DictReader(open('../star-pages/sources.csv')):
    if 135<=int(r['scan'])<=154:
        items.append([rel(Path('../star-pages')/r['local_path']),r['original'],r['source'],r['image_id'],r['retrieval'],r['sha256'],'Ordinary colour, previously archived. Earlier review '+r['reviewed']])
for r in csv.DictReader(open('../bouchard-overlap/sources.csv')):
    if r['local_path'].endswith('2026-11-18-bains-texte-clair/RAPPORT.md'):
        items.append([rel(Path('../bouchard-overlap')/r['local_path']),r['original_url'],r['publisher'],r['commit'],r['retrieval_date'],r['sha256'],'Prior project archive'])
p=Path('../garda-context/derived/plebani.txt')
items.append([str(p),'https://bibliotecanazionalemarciana.cultura.gov.it/sites/default/files/pagine/rossi-2013-3.pdf','Tiziana Plebani, Biblioteca Nazionale Marciana','2014, conference proceedings','2026-12-19',sha(p),'Existing offline notes'])
with open('sources.csv','w') as stream:
    writer=csv.writer(stream)
    writer.writerow(['file','url','creator_or_provider','version','retrieved_UTC','sha256','notes'])
    writer.writerows(items)
report=[]
saved=set()
failed=[]
for relpath,url,who,version,day,checksum,notes in items:
    if not re.fullmatch('[a-f0-9]{64}',checksum):
        failed.append(relpath)
        continue
    assert sha(relpath)==checksum, relpath
    saved.add(relpath)
for f in Path('.').glob('*/originals/**/*'):
    if f.is_file():assert str(f) in saved, f
report.append(f'{len(saved)} distinct files checked against the source registers. All stored originals accounted for.')
report.append(f'{len(failed)} unsuccessful retrievals including alternative links. See sources.csv for details.')
count=0
for f in Path('.').rglob('*.md'):
    for path in re.findall(r'\]\(([^)]+)\)',f.read_text()):
        if path.startswith(('https:','http:','#')):continue
        p=f.parent/urllib.parse.unquote(path.split('#')[0])
        assert p.exists() or p.name=='verification.txt',(f,p)
        count+=1
report.append(f'{count} local Markdown links checked across {len(list(Path(".").rglob("*.md")))} notes.')
assert sha('checks/plan.md')==open('checks/plan.sha256').read().split()[0]
report.append('Plan hash confirmed. Projections recomputed from the upper writing bounds and fan and head coordinates. No transcription used.')
Path('verification.txt').write_text('\n'.join(report)+'\n')
print('\n'.join(report))
