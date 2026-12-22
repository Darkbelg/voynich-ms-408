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
119014004:('sea','Both see a thin shaft with a faint high eye. Their 31 px break after the shaft is much clearer than the 10 px before it. The crossing is uncertain.'),
167017013:('sea','Both see a possible descending loop and 26–27 px before the curl. Compare the tall shaft in the same position at 119014004.'),
200010047:('sand','Both readers leave 21 px between the angled foot and the arch. The next curl follows the arch by only 3 px.'),
200010054:('sand','Four readers leave 18–19 px after the pocket and only 5–6 px between the next curl and a low ring. Compare 128025005.'),
}
withdraw={
119014003:('sea','Both leave just 10 px between a faint ring and the shaft. Try the division on the other side of the shaft. The dark dash above the ring is uncertain.'),
}
opened={
111001010:'Four readers leave 23–24 px after the ring. A high sloping stroke crosses overhead. The extent of the following shafts is uncertain.',
150013044:'Both readers separate the possible curl from the arch, though by only 12–15 px. Compare the wider intervals at 95007031 and 189032037.',
190013018:'Both see a break after a curl but differ over the width, 12 or 18 px. Compare the much wider break at 190013023.',
}
strong={
196047014:'Both readers see 21 px before the tall pair. Compare the same neighbours at 145026010 with one extra curl in the middle group.',
196047016:'Both see 23–27 px after the sloping return and only 5 px after the tall pair. Compare 145026012.',
145026010:'Both readers leave 26 px before the tall pair. The extra curl at 145026007 lies 5 px from the bar. Compare 196047014.',
145026012:'Both readers see 21 px after the return. Compare 196047016. The short stroke count matches even if the tall tips differ.',
128025005:'On the sloping label both readers leave 35 px before the curl. Compare the shorter label at 131143001.',
157067016:'Both readers leave 36–37 px after the pocket on the turned line. The cup count on the adjacent line is less secure.',
137014041:'Both see 24 px after the pocket despite the overlapping boxes. A similar group starts again before the end of this line.',
137014046:'Both leave 23 px after the third pocket. Compare 137014041 where the next loop intervenes before the repeat.',
142016020:'Both readers leave 44–45 px after this pocket. Compare the similar sequence over the line turn at 146021032.',
146021028:'Both leave 21–25 px beyond the descending loop. The similar sequence on scan 142 lies within one line.',
171002013:'Both see 50 px beyond the pocket. The arch and loop stand apart, as at 198038010.',
198038010:'Four readers see 45–46 px after the pocket. The supposed ring four places earlier is doubtful. Compare 171002013.',
111001005:'Both see 30–31 px beyond this loop. They suggest an arch immediately before it. A tall shaft extends across the next group.',
205021029:'Four readers leave 36–37 px before the ring. Compare 169002019, where a similar group follows.',
205021038:'Four readers leave 29–31 px here. The preceding return may belong to a continuous ending with a closed foot. Compare 169002028.',
197005005:'Four readers leave 18–19 px before the next ring. Compare the similar sequence after a wide gap at 169002023.',
193015010:'Both leave 26 px after the pocket. Compare 183050019, where the bar at the beginning of the group is hard to find.',
95007031:'Both see 50–51 px beyond the possible curl. The next arch and descending loop stand apart, as at 189032037.',
95007033:'Both see 43–44 px beyond the loop. Test the arch and loop as a separate unit.',
189032037:'Both leave 34–35 px beyond the possible curl. Compare the similar break at 95007031.',
189032039:'Both leave 25–26 px after the loop. Compare 95007033, where the gap is wider.',
190013023:'Both see 56 px beyond the curl. The following arch and descending loop also stand apart at 189032037.',
190013025:'Both see 45 px after this loop, following the first break two places earlier.',
14002020:'Both readers leave 23–24 px beyond the high curl, against 9 px before it. Compare the short arch at 14002019.',
132001005:'Both readers leave 30–38 px beyond the possible curl along the ring. Compare the form at 132015011.',
130039005:'Both see 26–28 px beyond the descending loop along the ring.',
}
notes={
200010055:'A low ring at about 2410,695 follows the curl by 5–6 px. It has no separate site in this row. Test the two together before reading the line ending.',
183050017:'Four readers find cups but no certain bar here. Compare the clearer connection at 193015008. A three-cup reading would break the exact match.',
14002019:'Four readers find an arch with a short leg. The earlier comparison assumed a long pocket here. Try an arch before the curl.',
198038006:'The lower right side is open. Readers suggest an arch. Check this before counting a match to the ring at 171002009.',
132015011:'Three readers lean towards a curl and one towards two loops. All hesitate over the low rim. Compare 130210005 and 133001006.',
205021033:'A speck near 1380,1310 sits closer to a loop in the row below. Similar spots occur outside spaces. Keep the break without assuming punctuation.',
145026007:'Both see an angled foot and high hook, 24–29 px from the preceding pocket and 5 px from the bar. Compare 196047012 without this curl.',
27015004:'The readers disagree between a pocket and a cup. They leave 17 and 26 px here. Look for a faint descending diagonal before treating this as a split after a cup.',
133001003:'Both readers see 8 px here on the sloping line. A single longer group is plausible. Compare the 40 px gap five places later.',
30004012:'Both readers see close writing here, 11–15 px. Keep a second reading with the next pointed form attached.',
}
def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/nineteenth.tsv'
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
        write(OUT/f'link20{suffix}.tsv',data)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
