"""Preserve the previous proposals at each revised site."""
from ..model import book,rows,table,write,HERE
from .base import OUT,SHA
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




dots={186014022:('willow','Try a space after the curl. Both readers see 22–25 px before the arch with two slants and bowl and 26 px beyond it. Compare 116007037. Most copies have less room here.')}
withdraw={
17016012:('plum','Three of four readers doubt the gap before the unclear loop. The 15–17 px here are close to the 13–14 px beyond. Leave both sides open.'),
145030005:('slope','Both readers hesitate over 8–9 px after the descending loop. A repeated neighbour can suggest this split but the ink gives little support.')}
opened={
162041033:'Both see 21–22 px after a faint curl before the arch and slants. Compare 186014022 and the narrower 13 px on f115r. The faint stroke makes the extent uncertain.',
58025008:'Both see 20–22 px before the tall pair. A cut would leave the ring alone between this and 47–48 px on the other side. Most rings in this sequence sit much closer to the shafts.',
76009010:'Both see 20 px between ring and shafts. A break would isolate the ring after the 60–61 px interval. Leave the right side open.',
97014013:'The double loop and arch often travel together. Both see 15–17 px between them here, less than the 45 px before the loop. Test a further division.',
76008002:'Both see 16–18 px beyond the tall pair before the pocket. Check how much room the top and the feet need separately.',
17016013:'Both see 13–14 px after this doubtful form, little different from the other side. Three readers suggest a descending loop and one a curl. Leave the division open.'}
strong={
29014010:'Both see 46 px before the double loop. The possible missing bar two places earlier weakens the parallel to 47018008 but leaves the gap clear.',
29018005:'Both pairs see 23 px after the descending loop and before the crossed pair. Compare the opposite order at 29014010.',
47018008:'Two pairs see 57 px before the double loop. The barred pair, ring and loop recur on its far side.',
47018013:'Both see 39–40 px here. The exact reading of the loop remains tentative.',
34008011:'Both see 56 px before the double loop. Compare just 6 px in the same row at 34008016.',
34008018:'Both see 36 px after the bowl.',
177005013:'Both see 56–59 px after the bowl. Compare the close spacing two places earlier.',
198011004:'Both see 31–34 px between the lower bodies, much wider than the 8 px between bounding boxes. The projection above narrows the box gap.',
198011005:'Both see 27 px beyond the bowl. With the gap before the arch this could be a group on its own.',
21011003:'Both see 35–39 px before the double loop. Compare the same neighbours at 47018008.',
196013006:'Both see 23 px here. Compare the similar sequence at 196035008.',
196035008:'Both see 33–34 px here. Compare 196013006.',
151035002:'Both see 24–25 px in this interval.',
186014023:'Both see 26 px after the bowl and just 2–6 px within the following four places.',
116007038:'Both see 21 px after the bowl. Compare 186014023.',
203034015:'Both see 32 px before the curl. Compare the narrower interval after it.',
97014012:'Both see 45 px before the double loop, well above the 15–17 px after it.',
103001034:'Both see 25–26 px before the double loop. The following arch remains uncertain.',
76009009:'Both see 60–61 px before the ring. The proposed descending loop still needs confirmation.',
17013013:'Both see 27–29 px before the uncertain curl, about twice the gap on its far side.',
140024003:'Both see 17 px after the ring. The proposed alternative one place later has less room.',
140024006:'Both see 45–48 px here.'}
notes={
29014008:'Both readers see cup strokes and question whether a bar joins them. Try two separate cups as well as a barred pair. The apparent reversal across the plant depends on this.',
177005011:'Both see just 8–10 px here. Compare 29–32 px in the other copy on this page. Do not force identical spaces.',
34008016:'Only 6 px here even though the same loop and double loop leave 56 px at 34008011. Keep both readings possible.',
58018002:'Both measure 18 px but disagree on whether that is enough to divide the groups.',
58020002:'The 77–78 px here include the drawing. The width alone cannot identify a word.',
38003007:'The sequence predicts a descending loop. Both readers allow it tentatively and differ on the 14–15 px gap.',
73008004:'Both tentatively see the predicted descending loop. The 15–16 px beyond it exceed the adjacent intervals.',
73013005:'The sequence predicts a barred pair. Both readers instead see a high eye and suggest a descending loop.',
73013007:'The largest gap wins by just 1–2 px. The readers disagree about a break here.',
97014010:'A barred pair would complete the parallel. Both readers suggest a single additional cup before the next strokes.',
103001036:'The predicted two slants and bowl are missing. Both readers tentatively identify only the arch.',
155024027:'Both readers suggest a raised bar over cups where the sequence predicts a double loop. Keep the question open.',
186010050:'The star lies beside the next row but close to the high strokes below. The preceding row is full. A sentence break remains unproved.',
157039021:'Check the change of panel before reading the next group as a sentence opening. The large displacement can explain a fresh start.',
17013014:'All four readers tentatively suggest a curl here. A guess from context and size instead gives a double loop.',
17024010:'Two readers allow a raised bar, two a plain bar. The fleck above the cups has uncertain attachment.'}
def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/seventeenth.tsv'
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
        write(OUT/f'restart18{suffix}.tsv',data)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
