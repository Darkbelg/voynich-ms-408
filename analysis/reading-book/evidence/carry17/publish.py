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



dots={
97008012:('thorn','Try ending the triangle and ring here. Both see 19–21 px before the tall pair. The 17–18 px on its other side could reflect room left for the shafts. Compare 64009014 and 97002024.'),
191031022:('peak','Both see 28–32 px after this descending loop. Try separating the tall pair and loop from the arch and loop. That second ending returns three places later after a tall pair.'),
188019029:('hill','Both see 24 px after the double loop. The fine descending curve enters from above. Both see a possible extra slant by the following arch. Leave its count open.')}
withdraw={
195001005:('mist','Both see only 6 px after the descending loop, the same as before it. The length of the opening used to predict row four is in doubt.'),
185040022:('bank','Both see 9 px before the ring. The gap after it measures 9–10 px. The similar sequence on f23v is interrupted by a plant and cannot settle this division.')}
opened={
196006037:'Both see 19–20 px before the shafts, after 26 px between the loops. A second dot would isolate a descending loop. Compare just 5–8 px before the shafts at 191021032.',
205030034:'Both see 17 px between descending loops, then 21–22 px after them. Compare the reversed spacing at 196006036. The left tip by the fold is unclear.',
188019026:'Both see 13–15 px after the tall pair. This might allow space for the foot. The two cups after it touch and the larger gap follows the double loop.'}
strong={
142002026:'Both see 35 px before the tall pair. Compare the same ending after a ring on row three and a triangle and ring on row eighteen.',
142015026:'Both see 46–47 px before the tall pair with a left eye. The same ending after a ring on row eight has a left eye too.',
87006028:'Both see 20 px between the pocket and double loop. They see 33–34 px between the same two shapes on row four.',
64009014:'Both see 28–30 px before the tall pair. Compare only 13–14 px at 64007014.',
97002024:'Both see 40 px before the double loop. Compare the smaller gap before the tall pair on row eight.',
191026019:'Both see 35–36 px after this descending loop. Compare the series on row 31.',
191031024:'Both see 34–35 px after this arch and descending loop. The same two shapes end the next group.',
196006036:'Both see 26 px between the descending loops. Compare 38–39 px at 191021031. The gap after the second loop differs.',
191021031:'Both see 38–39 px between the descending loops. The second loop sits close to the next tall pair.',
195004002:'Both see 20 px before the ring. Compare 39 px at 195019002 where the following shape is harder to read.',
195020012:'Both see 30–31 px between a pocket and a descending loop. Compare the shape of the tall pair in the two groups.',
185037016:'Both see 40 px after the high curl. Compare the smaller opening after the descending loop later on this line.',
160014014:'Both see 62 px before the ring on the left of the root. The following interruption is a different question.',
160015013:'Both see 42 px before the ring. Compare the ring in the line above beside the same root.'}
notes={
119011028:'Both see a pale link from triangle to ring in the space between the boxes. Compare the doubtful 15–16 px interval five places earlier.',
142002027:'Both readers see a free left point here and after the ring on row three.',
142003019:'Both see a free left point. Compare row eight where the same ring is followed by a left eye.',
142018010:'Both see a free left point after the triangle and ring, like the bare head on row two.',
142015027:'Both see a left eye here and after the ring on row eight. Compare the free point on row thirteen.',
142008008:'Both see a left eye here. On row three they see a free left point after the same ring.',
142013013:'Both see a free point after the triangle and ring. The bare head on row fifteen has a left eye.',
154010008:'Both see a small left eye beside the ring. A triangle and ring can precede this head too.',
195019003:'One reader suggests a ring and the other an arch. Both see a free left point on the following head. Compare the left eye at 195004004.',
160014017:'The root spans 372 px here. The two sides together resemble 34003014–017. Exchanging the two resumptions also gives familiar groups.',
160015015:'The root occupies about 400 px. Reading through gives a sequence seen at 115022026–029. The adjacent line also offers a possible continuation.'}
def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/sixteenth.tsv'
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
        write(OUT/f'carry17{suffix}.tsv',data)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
