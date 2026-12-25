"""Reproduce the selection from the book's current location table and the earlier band inventory."""
from pathlib import Path
import csv, io, random, argparse, hashlib, subprocess
from collections import defaultdict
from itertools import groupby

here = Path(__file__).resolve().parent
a = here.parents[2]
book = a/'dictionary/10-review/visual/symbols/current'
band = a/'rescan/distinct/retry/band'
photos = a/'rescan/shared/sources.tsv'


def read(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')


def selection():
    rivals = {r['runs']: r for r in read(band/'rivals.tsv') if r['mode']=='whole'}
    assert len(rivals)==26 and len({r['panel'] for r in rivals.values()})==20
    requested = set(rivals) | {'17601605'}
    groups = {}
    controls = defaultdict(list)
    for k,g in groupby(read(book/'locations.tsv'),key=lambda r:r['word']):
        z = list(g)
        if k in requested:
            assert [r['code'] for r in z] == ['G1','G87','G3','G87','G63']
            if k in rivals:
                assert ' '.join(r['ink'] for r in z)==rivals[k]['ink']
            groups[k]=z
        elif (len(z)==5 and 3<=int(z[0]['scan'])<=113 and z[2]['variant'] in ('G3a','G3b')
              and z[2]['code']=='G3' and all(r['tentative']=='0' and r['status']=='form' for r in z)):
            score=sum(r['code']==c for r,c in zip(z,['G1','G87','G3','G87','G63']))
            controls[z[2]['variant']].append((-score,int(k),z))
    assert set(groups)==requested
    used=set()
    for tip in ['G3a','G3b']:
        n=0
        for score,k,z in sorted(controls[tip]):
            scan=z[0]['scan']
            if scan in used:continue
            groups[str(k)]=z
            used.add(scan)
            n+=1
            if n==3:break
        assert n==3
    keys=sorted(groups,key=int)
    random.Random(4082512).shuffle(keys)
    return [(f'{i+1:02}',k,groups[k],k not in requested) for i,k in enumerate(keys)]


def emit(name,cols,rows,check):
    buf=io.StringIO()
    w=csv.writer(buf,delimiter='\t',lineterminator='\n')
    w.writerow(cols.split())
    w.writerows(rows)
    p=here/name
    if check:
        assert buf.getvalue().encode()==p.read_bytes(),p
    else:
        p.write_text(buf.getvalue())


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--photos',action='store_true')
    args=parser.parse_args()
    sources={r['scan']:r for r in read(photos)}
    rows=[]
    answer=[]
    verified=set()
    for name,k,z,ctrl in selection():
        s=z[0]['scan']
        src=sources[s]
        path=(photos.parent/src['local']).resolve()
        left,top,right,bottom=zip(*(map(int,r['box'].split()) for r in z))
        x,y=max(0,min(left)-255),max(0,min(top)-160)
        w,h=max(right)+255-x,max(bottom)+160-y
        if args.photos:
            if s not in verified:
                with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==src['sha256']
                verified.add(s)
            out=here/'windows'/f'{name}.png'
            out.parent.mkdir(exist_ok=True)
            W,H=[int(subprocess.check_output(['vipsheader','-f',prop,str(path)])) for prop in ['width','height']]
            subprocess.run(['vips','crop',str(path),str(out),str(x),str(y),str(min(W-x,w)),str(min(H-y,h))],check=True)
        rows.append([name,s,z[0]['folio'],z[0]['segment'],' '.join(r['ink'] for r in z),
                     min(left),min(top),max(right),max(bottom),z[2]['box'],x,y,path.relative_to(a.parent),src['original']])
        answer.append([name,k,'control' if ctrl else 'source' if k=='17601605' else 'comparison' if k=='7801104' else 'other',z[2]['variant'] or 'unassigned'])
    emit('locations.tsv','id scan folio segment ink x1 y1 x2 y2 middle_box left_origin top_origin file url',rows,args.check)
    emit('selection.tsv','id run use book_tip',answer,args.check)
    print(len(rows),'windows,',len(verified),'source TIFFs verified this run')

if __name__=='__main__':main()
