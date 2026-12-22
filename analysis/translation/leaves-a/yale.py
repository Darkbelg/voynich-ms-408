"""Look up drawing boxes only. Use vips on Yale originals for close examination."""
from pathlib import Path
import sys,csv,subprocess,hashlib
D=Path(__file__).resolve().parent
A=D.parents[1]
def read(p):
    with p.open('r',encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter=',' if p.suffix=='.csv' else '\t')
def save(p,rows):
    rows=list(rows)
    with (D/p).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
original={r['order']:r for r in read(A.parent/'index.csv')}
drawings={int(r['id'][1:]):{k:r[k] for k in ('id','folio','scan','box')} for r in read(A/'herbal-index/voynich.tsv') if r['id'].startswith('F')}
def full(n):
    r=drawings[n]
    img=original[r['scan']]
    i,j,k,l=map(int,r['box'].split(','))
    return A.parent/img['file'],i,j,k-i,l-j
def inspect(n):
    p,i,j,w,h=full(n)
    out=D/'tmp'/f'y{n}.png'
    out.parent.mkdir(exist_ok=True)
    subprocess.run(['vips','crop',str(p),str(out),*map(str,(i,j,w,h))],check=True)
    print(n,i,j,w,h,flush=True)
if __name__=='__main__':
    for n in sys.argv[1:]:inspect(int(n))
