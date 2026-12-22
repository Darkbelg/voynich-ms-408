"""Union of dictionary and displayed outlines. Geometry is used only for locating the ink."""
from pathlib import Path
import sys,json,subprocess,csv,math
from collections import Counter
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[4]
PAR=ROOT/'analysis/parallel'
def raw():
    sys.path.insert(0,str(PAR))
    import build
    a,_=build.index()
    return {r[0]: [int(s),*r] for s,rows in a.items() for r in rows}
def rows():
    rawindex=raw()
    pages=json.loads((PAR/'book.js').read_text().split('=',1)[1].rstrip(';\n'))['pages']
    locs={int(r['order']):r for r in csv.DictReader(open(ROOT/'index.csv'))}
    data=subprocess.check_output(['node',ROOT/'analysis/grounding/display.cjs',*map(str,range(1,214))],text=True)
    view=[r for r in csv.reader(data.splitlines(),delimiter='\t') if r[3]=='G7']
    live={int(r[2]):r for r in view}
    assert len(live)==len(view)
    chosen=sorted({n for n,r in rawindex.items() if r[4]=='Group 7'}|live.keys(),key=lambda i:(rawindex[i][0],rawindex[i][3],i))
    for j,n in enumerate(chosen):
        s,_,w,line,label,token,angle,*rest=rawindex[n]
        r=live.get(n)
        l,t,e,b=map(int,r[7:11] if r else rest[:4])
        src=locs[s]
        pg=pages[s-1]
        angle=pg.get('stripAngles',{}).get(str(w),angle)
        packet=j*10//len(chosen)+1
        seq=j-math.ceil((packet-1)*len(chosen)/10)+1
        yield dict(packet=f'{packet:02}',sheet=f'{(seq-1)//12+1:02}',tile=(seq-1)%12+1,serial=seq,ink=n,scan=s,folio=src['yale_label'],segment=line,word=w,left=l,top=t,right=e,bottom=b,turn=angle,source=src['file'],dictionary=int(label=='Group 7'),book=int(bool(r)),prior=label,tentative=r[6] if r else '')
def write(path,items):
    items=list(items)
    with path.open('w') as f:
        out=csv.DictWriter(f,fieldnames=items[0].keys(),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(items)
if __name__=='__main__':
    items=list(rows())
    write(HERE/'inventory.tsv',items)
    print(Counter((r['dictionary'],r['book']) for r in items))
    for packet in sorted(set(r['packet'] for r in items)):
        part=[{k:v for k,v in r.items() if k not in ('dictionary','book','prior','tentative')} for r in items if r['packet']==packet]
        write(HERE/'packets'/f'{packet}.tsv',part)
        print(packet,len(part),part[0]['scan'],part[-1]['scan'])
