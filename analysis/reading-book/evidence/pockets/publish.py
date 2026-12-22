"""Reproduce the seven reviewed intervals and preserve the input to the sixth edition."""
from .check import paired,OUT
from ..model import book,HERE,table,rows,write
import hashlib

# A division with two independent reports is still a hypothesis.
changes={
10016010: ('first','space','Both sides of the descending pocket have room here. Compare line 13, where only the right interval is distinct. Try a short group on line 11.'),
31014002: ('first','none','Both readers hesitate at the narrow gap between the pocket and the barred pair. The two forms often separate elsewhere.'),
31014004: ('first','none','Both readers hesitate between the low ring and the paired shafts. The ring itself remains a tentative identification in both reports.'),
91006049: ('plant','none','The pocket lies close to the forms on both sides. Compare line 5, where there is room on the left.'),
153004007: ('bath','none','Both readers measure about 10 px here. The space before the pocket on line 1 is much clearer.'),
197024020: ('end','space','Follow the lower strokes under the high loop. The pocket stands closer to the paired shafts here and on the line below. Try separating before it.'),
197024021: ('end','none','The low strokes leave less room here than before the pocket. The same arrangement recurs on line 25.'),
}

def main():
    ps=book()
    targets={t.ink:(r,t) for rr in rows(ps).values() for r in rr for t in r.sites if t.ink in changes}
    original=HERE/'carry/before/sixth.tsv'
    archive=[]
    corrections=[]
    tests=[]
    converted=[[],[]]
    fresh=not original.exists()
    if fresh:
        assert hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()=='e95197dc9f02eeedcff107055139fce1c0f7476201f7430222c9109334be912e'
    for ink,(batch,after,basis) in changes.items():
        row,a=targets[ink]
        s=row.s
        p=ps[s-1]
        b=row.sites[row.sites.index(a)+1]
        loc,u,v=paired(batch)[ink]
        x,y=a.box,b.box
        assert list(x)==list(map(int,loc['box'].split())) and loc['file']==p['source']
        assert (after=='space')==(u['gap']==v['gap']=='clear')
        ref=dict(scan=s,row=row.n,left=ink,right=b.ink)
        tests.append(dict(ref,x=(x[2]+y[0])//2,y=(x[1]+x[3]+y[1]+y[3])//4,left_center=(x[0]+x[2])//2,right_center=(y[0]+y[2])//2))
        for arr,r in zip(converted,(u,v)):
            arr.append(dict(ref,gap={'clear':'wide','close':'close','doubtful':'unsure'}[r['gap']],px=r['px'],evidence=r['observation']))
        site=dict(scan=s,row=row.n,ink=ink,part=a.part)
        before,grade=('none','joined') if after=='space' else ('space','tentative')
        corrections.append(dict(site,before=before,grade=grade,after=after,strength='open' if after=='none' else 'tentative',basis=basis))
        if fresh:
            d,g,t=p['evidence'][a.idx]
            assert (d,g)==(before,grade) and str(a.idx) not in p.get('priorTrial',{})
            archive.append(dict(site,idx=a.idx,decision=d,grade=g,details=t))
    prior=list(table(HERE/'review.tsv'))
    if fresh:
        assert not {int(t['ink']) for t in prior}&changes.keys()
        write(original,archive)
        write(HERE/'review.tsv',prior+corrections)
    else:
        assert all({k:str(v) for k,v in t.items()} in prior for t in corrections)
    for suffix,data in zip(('','a','b'),(tests,*converted)):
        write(OUT/f'pockets{suffix}.tsv',data)

if __name__=='__main__':main()
