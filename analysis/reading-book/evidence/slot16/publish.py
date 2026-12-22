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
18011010:('bay','Try a space between the descending loop and the double loop. The opening is wider than the one after the ring on the left.'),
18021011:('oak','Try a space before the tall stem. The head extends left across the pocket, but the feet are much further apart than at 18001022. Leave the other side open.'),
204042016:('elm','Test the end of the six places seen twice on f105r at 187016027–038. The gap here is smaller and the left tips vary. Seven other copies before these shafts have less space.')}
withdraw={193029024:('pinecone','The 9–10 px interval after the descending loop matches the two readings on f79v. Compare 30–32 px in the same position at 146016004.')}
opened={
15016004:'Both readers see 17 px after this ring. A second break would leave the next high curl on its own. Compare the larger gap after the curl.',
18001004:'Both readers see 32–33 px between low bodies. The next foot is uncertain and a high double loop spans the low bars on both sides. Test the oversized opening separately.',
18021012:'Both readers see 25 px before the low bar. A second break would isolate the tall stem. Compare the same arrangement at 18001023 with only 8 px here and the crossing at 18021015.',
18013007:'Both readers measure 21 px before the paired shafts. One doubts the separation. Compare the 13–14 px on the other side of the pocket.',
61015011:'Both readers are uncertain at 11 px. The four places on the left occur as a label at 163105001. The four on the right also occur between wide gaps. The gap alone barely distinguishes this cut.',
201042001:'One reader calls 16 px clear and one doubts 17 px. The high arm reaches above the following ring. Compare the opening on row 19.'}
strong={
15007003:'Both readers see 20 px between the pocket and triangle. Compare the pocket before tall shafts on the next line.',
15008004:'Both readers see 27–29 px before tall shafts. Compare the ending on row four.',
15010004:'Both readers see 39 px before the tall shafts. Compare the break after the pocket at 15008004.',
18021007:'Both readers find a wide interval of 67–76 px before the paired shafts. The group model misses it and splits two close cups earlier on this line.',
18021014:'Both readers see 29–32 px from the low pocket to the crossed upright. Compare the taller head over the gap three places earlier.',
18029003:'Both readers see 35–36 px after the descending loop. A different opening leads to the same ring and loop on the right.',
18029006:'Both readers see 36 px after the second ring and descending loop. Compare 18029003.',
55003010:'Both readers see 30–32 px after a high curl. Five places just before this group follow the same pattern.',
55003013:'Both readers see 30 px after the descending loop. Compare the preceding five places ending with a high curl.',
55009004:'Both readers see 32 px between two rings. The first ring lies only 12–13 px from the marked bar on its left.',
146016004:'Both readers see 30–32 px between the descending loop and the tall pair. The corresponding gaps on f79v are only 9–10 px.',
193029027:'Both readers see 26–27 px after the pocket, well above the 9–10 px after the descending loop three places earlier.'}
notes={
182101001:'Both readers find a downward-left extension on the first ring. One hesitates. The other label at 182102001 has a plain ring. Keep both readings for comparison.',
187016032:'Two groups of six meet here. Both readers see an open left tip on the first pair of shafts and a return on the second. The book leaves those tips unspecified.',
144023003:'Both readers see 9–10 px before the tall shafts with a free left point. The same gap occurs at 144027020 near the end of this passage.',
144027020:'Both readers see 9–10 px before the tall shafts with a free left point. Compare the opening at 144023003 and the larger break on f80v.'}

def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/fifteenth.tsv'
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
        write(OUT/f'slot16{suffix}.tsv',data)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
