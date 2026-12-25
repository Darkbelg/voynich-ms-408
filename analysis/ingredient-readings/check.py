from pathlib import Path
import argparse,csv,re,hashlib,subprocess,sys
from urllib.parse import unquote
h=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description='Verify the ingredient study, including archived originals by default.')
parser.add_argument('--snapshot',action='store_true',help='Allow named offline archives and derivatives to be absent in a public checkout.')
args=parser.parse_args()
def read(n):
    with (h/n).open() as f:return list(csv.DictReader(f,delimiter='\t'))
sources=read('sources.tsv')
# Resolve the new study's complete source inventory even when the checkout
# omits the archived TIFFs. Included crops are always required.
digests={(h/r['path']).resolve():r['sha256'] for r in sources}
for r in read('next/ink/sources.tsv'):
    digests[(h.parents[1]/r['original_path']).resolve()]=r['original_sha256']
for r in read('../rescan/shared/sources.tsv'):
    if r['scan'] in {'47','109','162','163','176','181'}:
        digests[(h/'../rescan/shared'/r['local']).resolve()]=r['sha256']
for directory,name,key in [
        ('../rescan/distinct/retry/prior-work','connelly-pmc.pdf','local_path'),
        ('../recipe-parallels/targeted','G600005.html','path')]:
    source,=[r for r in read(directory+'/sources.tsv') if Path(r[key]).name==name]
    digests[(h/directory/source[key]).resolve()]=source['sha256']
offline=set(digests)
offline.update((h/p).resolve() for p in (
    '1/context.png', '../germanic/ref/data/ref_F120_diplomatic.txt',
    '../rescan/distinct/retry/prior-work/plan/castilian/reader.html'))
skipped=set()
def available(path):
    p=path.resolve()
    if args.snapshot and p in offline and not p.exists():
        skipped.add(p)
        return False
    return True
for f in h.rglob('*.tsv'):
    with f.open() as inp:
        widths={len(r) for r in csv.reader(inp,delimiter='\t')}
        assert len(widths)==1,(f,widths)
for f in [*h.rglob('*.md'),h/'index.html',h/'next/ink/index.html']:
    for url in re.findall(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"',f.read_text()):
        url=''.join(url)
        if url.startswith(('https:','http:','#')):continue
        p=f.parent/unquote(url.split('#')[0])
        if available(p):assert p.exists(),(f,url)
for path,digest in digests.items():
    if not available(path):continue
    with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==digest,path
for r in read('results.tsv'):assert (h/r['links']).exists()
for mode in ('index','trial'):
    d=[r for r in read('2/scores.tsv') if r['test']=='D113' and r['division']==mode]
    assert len(d)==3 and len({r['sheet_min_scan'] for r in d})==2 and all(r['rule']=='miss' for r in d)
    assert all(r['exact_win']=='0' for r in read('4/reconstruction.tsv') if r['division']==mode)
for i in ('1','2'):
    k=[r for r in read('3/scored.tsv') if r['set']=='primary']
    assert len(k)==16 and sum(r['role'+i]=='hit' for r in k)==14 and sum(r['words'+i]=='hit' for r in k)==3
v=read('5/scores.tsv')
assert len(v)==10 and len(set(r['sheet'] for r in v))==4
assert [sum(int(r[col]) for r in v) for col in ('rule','constant3','constant2')]==[6,9,1]
assert len(read('results.tsv'))==74
assert len(list((h/'details').glob('*.png')))==13
for script in ('roster.py','coverage/audit.py','companion/check.py','parts/census.py',
               'ink/prepare.py','ink/score.py','ink/viewer.py'):
    subprocess.run([sys.executable,'-B',str(h/'next'/script),'--check'],check=True)
print('Verified tables, included links, available source hashes and reported counts')
if skipped:print(f'Snapshot omits {len(skipped)} offline originals or derivatives. Their contents were not checked.')
