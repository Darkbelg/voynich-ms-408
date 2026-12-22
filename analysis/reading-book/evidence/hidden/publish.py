"""Preserve the previous proposals at each revised site."""
from ..model import book,rows,table,write,HERE
from .predict import OUT,SHA
from pathlib import Path
from collections import Counter
import hashlib

def packet(folder):
    result={}
    for t in table(OUT/'observations.tsv'):
        if not t['area'].startswith(folder.name):continue
        obs=[]
        for k in ('1','2'):
            matches=[r for r in table(folder/(k+'.tsv')) if (r['area'],r['x'])==(t['area'],t['x'+k])]
            if len(matches)==1:obs.append(matches[0])
        if len(obs)==2 and t['use1']==t['use2']=='1':
            result[int(t['ink'])]=({'file':str(Path(next(z['photo'] for z in table(folder/'areas.tsv') if z['area']==t['area'])).relative_to(HERE.parents[2])),'box':t['box']},*obs)
    return result

dots={101010001:('daisy','Trial division after the opening pocket. The shafts, barred pair, ring and loop after it recur as a block. Compare 101006010 where the gap is smaller. The pocket may also carry over from row 9.')}
withdraw={}
opened={
87008014:'Both readers see 20 px between the ring and tall stem. The pale upper arc reaches left and the same five sites elsewhere keep the ring with the stem. Test both divisions.',
101006003:'Both readers measure 13 px after the ring. The same loop, low arch, two slants and bowl follow a similar interval at 101006013. Compare the closer join at 101011003.',
101006010:'Both readers see 12 px after the pocket. The same shafts, barred pair and ring follow a more distinct separation at 101010001.',
101006013:'Both readers measure 11 px here and 10 px on the other side of this small ring. Compare 101006003 before assigning the ring to either neighbour.',
124022011:'The tall stem returns left above the next pair of cups. Both readers see about 20 px below it. Compare the upper return and the raised mark over the pair before dividing.'}
strong={
101009003:'Both readers see 23 px after the loop. The double loop and the following arch, two slants and bowl recur together twice on row 6.',
101011005:'The arch, two short slants and bowl close a compact group after the double loop. Both readers find 35–36 px before a dark shape they tentatively read as a ring. The book has G6 there.',
101010005:'Both readers measure 32 px after the final loop. The shafts, barred pair, ring and loop commonly stay together even where the opening pocket separates.',
183053034:'Each triangle and ring leads to tall shafts, two cups and a pocket. Both readers see 23 px between copies. The space before the first triangle is less clear.',
193006014:'Both readers see 27 px before the second triangle. The same six sites recur on either side of the interval. Compare 192044020.',
194040039:'The boxes leave only 9 px but both readers find 24–25 px between the pocket and the repeated triangle. Compare the same sequence on row 46.',
194046041:'Both readers measure 33 px before the second triangle. The same two cups follow the shafts on both sides. Compare row 40 and 192044020.',
195020006:'Both readers find 20 px between two groups beginning with a triangle and ring beside the star. The second pocket is followed by different writing on this line.'}
notes={
101003009:'A prediction shifted one place to the right recovered the extra cup, pocket and ring. Both readers see 32 px between that pocket and ring. A correct guess can cross a real gap.',
101004024:'Row 5 repeats the two tall loops of row 1. This row runs up to the flower and the writing continues at its usual height. An opening form alone gives little evidence of a sentence ending.',
101008027:'The next row starts with the same tall pair as rows 1 and 5 but another follows on row 11. The writing still follows the plant. Test a restart against an ordinary turn.',
101010028:'The two high loops return at the start of row 11 with no clear change in line spacing. Compare rows 1, 5 and 9 before placing a sentence end.',
136050040:'Both readers measure 18 px but only one calls it clear. Compare the stronger gap at 192044020. Both sides repeat the same six book locations.',
183046032:'Both readers see 30 px between copies. Compare 192044020. Even the two sites before the first triangle agree.',
183046038:'After two copies the writing continues with a ring and loop. Both readers see 33–35 px. Compare the early end of the line at 192044026.',
184001026:'The gap between copies is 61–62 px. Compare the much narrower interval after the same six sites at 136050040.',
192043019:'A single copy of the group doubled on the next line. Both readers find about 30 px before the barred pair.',
192044020:'Both readers see 28–29 px before the triangle and ring return. The shafts, two low cups and final pocket repeat. Compare 183046032.',
192044026:'The row ends well short and the next begins at a star. The same fourteen sites on f103r continue into another group. The layout supports an entry ending. Sentence structure remains unconfirmed.',
146033012:'Both readers find 46 px before the ring. One leaves the faint mark unidentified and the other suggests G63. A label match cannot supply the missing strokes.',
41008011:'Both readers tentatively see a hook above the barred pair against the dark stain. Compare 163105001 and the plainer bar at 61008011. Leave the raised mark undecided.',
145027014:'Both readers measure 46 px after the return. Compare the short inscription at 149103001, where the outline just before the return is less certain.',
145028045:'The pocket and ring flanking this group also flank the group on row 37. Here a low arch, one slant and a bowl precede a gap of 35 px. The two groups cannot be substituted without changing the ending.'}

def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/twelfth.tsv'
    fresh=not saved.exists()
    if fresh:assert hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA
    old={} if fresh else {int(t['ink']):t for t in table(saved)}
    previous=list(table(HERE/'review.tsv'))
    archive,extra,tests=[],[],[]
    replies=[[],[]]
    assert len(set(strong)|set(dots)|set(withdraw)|set(opened)|set(notes))==sum(map(len,(strong,dots,withdraw,opened,notes)))
    for ink in sorted([*strong,*dots,*withdraw,*opened,*notes]):
        r,a=index[ink]
        p=ps[r.s-1]
        site=dict(scan=r.s,row=r.n,ink=ink,part=a.part)
        if fresh:
            assert str(a.idx) not in p.get('priorTrial',{}),ink
            d,g,t=p['evidence'][a.idx]
            archive.append(dict(site,idx=a.idx,decision=d,grade=g,details=t))
        else:
            rec=old.pop(ink)
            assert int(rec['idx'])==a.idx
            d,g=rec['decision'],rec['grade']
        if ink in dots or ink in withdraw:
            batch,basis=(dots|withdraw)[ink]
            right=r.sites[r.sites.index(a)+1]
            loc,u,v=packet(OUT/batch)[ink]
            assert loc['file']==p['source'] and a.box==tuple(map(int,loc['box'].split()))
            assert (ink in dots)==(d=='none')==(u['gap']==v['gap']=='clear')
            if ink in withdraw:assert 'clear' not in (u['gap'],v['gap']) and d=='space'
            after,strength=('space','tentative') if ink in dots else ('none','open')
            x,y=a.box,right.box
            ref=dict(scan=r.s,row=r.n,left=ink,right=right.ink)
            tests.append(dict(ref,x=(x[2]+y[0])//2,y=(x[1]+x[3]+y[1]+y[3])//4,left_center=(x[0]+x[2])//2,right_center=(y[0]+y[2])//2))
            for arr,obs in zip(replies,(u,v)):
                arr.append(dict(ref,gap={'clear':'wide','close':'close','doubtful':'unsure'}[obs['gap']],px=obs['px'],evidence=obs['observation']))
        elif ink in strong:
            assert (d,g)==('space','tentative')
            after,strength,basis=d,'strong',strong[ink]
        elif ink in opened:
            assert g=='joined'
            after,strength,basis='none','open',opened[ink]
        else:
            after,strength,basis=d,g,notes[ink]
        extra.append(dict(site,before=d,grade=g,after=after,strength=strength,basis=basis))
    assert len(extra)==len(strong|opened|notes|withdraw|dots)
    if fresh:
        assert not {int(t['ink']) for t in previous}&{t['ink'] for t in extra}
        write(saved,archive)
        write(HERE/'review.tsv',previous+extra)
    else:
        assert not old
        assert all({k:str(v) for k,v in z.items()} in previous for z in extra)
    for suffix,data in zip(('','a','b'),(tests,*replies)):
        write(OUT/f'hidden{suffix}.tsv',data)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
