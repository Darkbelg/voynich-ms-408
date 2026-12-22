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
189038001:('beech','Under the wide arm the low strokes leave 32–35 px before the raised bar. Try a separate lead. The arm spans the next group, so attachment is possible.'),
}
withdraw={
183042001:('alder','The two shafts leave only 6–9 px to the next bar. Both readers also see a left eye. The identity of this start remains uncertain.'),
}
wrap={
120004040:'The last six places recur in the same order on the short line below, split after three both times. The next three begin together and end before a 37–39 px gap. Try a space here. Compare f76r where all six across this turn could run together.',
}
opened={}
strong={
188007005:'Both readers see 28–30 px before the first copy.',
188007013:'Four readers see a gap of 22–32 px after the high curl. Compare the next copy with just 11–12 px.',
188007015:'Two readers see 47 px after the loop beyond the ring.',
188010017:'Four readings put 21–22 px after this loop. In the first copy on row 7 this position is close.',
188010025:'Four readers place 32–53 px beyond this ring and just 10 before. On row 7 the clearest break comes before the ring.',
188010026:'All four readers see 20–21 px to the right of this loop.',
192011009:'Both readers find 26–27 px before the bar and cup.',
192011013:'Both readers leave 21 px after the descending pocket. The short group also recurs one line down.',
192012021:'The two readers find 29–30 px before the recurring bar and cup.',
194040007:'Both readers leave 23 px before the first of two very similar groups.',
194040021:'Both readers leave 28 px after the second pocket.',
194042044:'Four readers find 28–29 px before the repeated stem and ring.',
194042051:'Four readers see 28–31 px between copies. The next tall pair differs in its left eye.',
194043004:'Two readers leave 27–29 px after the fourth place in this opening beside a star.',
194043008:'The next group also has a distinct end, 26 px by both readings.',
205022016:'Two pairs of readers leave 21–22 px after a low bowl. The working book has a different curl here.',
120004032:'Both readers see 28–29 px after this loop. The short marks following it are less certain.',
120005009:'The raised and crossed strokes are hard to identify. Both readers see 42–43 px before the next stem.',
162026009:'Both readers leave 31 px before the bar. Here a cup and ring follow the bar.',
151104003:'Both readers leave 29–31 px before a bar followed by a cup and ring.',
62006016:'Both see 27–29 px after this loop and closer writing beyond the bar.',
202026007:'Both see 30–31 px before the bar. Compare the same neighbours on f31v.',
185039042:'Both readers see 44–46 px after the curl before the ring. The tall pair has a left eye.',
192008017:'Both readers see 35–36 px after the curl before the ring. The tall pair has a free point.',
200011031:'Both readers find 38–39 px before the ring, despite a smaller distance between boxes.',
188036024:'Both readers see 30–31 px to the next bar. The tall pair has a left eye.',
116006006:'Both readers see 42–43 px to the next ring. Compare the closer ring on row 25.',
169003041:'Both readers see 49–50 px before the ring. The tall pair has a free point.',
}
notes={
188007010:'All four readers see an enclosed left eye. The corresponding shaft in the next copy has a free point.',
188007021:'Four readers see a free point. Compare the left eye eleven places earlier and the similar point on row 10.',
188007024:'Four estimates of 11–12 px before the ring. Try a second reading with a space as in the earlier copy.',
188010021:'All four readers see a free point. The left tip did not consistently predict the following space in other copies.',
188010024:'The curl extends over the next ring. Four estimates of 10 px at the feet. The larger gap is after the ring.',
194042054:'Four readers see an enclosed left eye in the second copy. The other three copies on rows 40 and 42 have a free point.',
116025033:'Both readers hesitate at 17 px. This is the widest interval inside this stretch. Try also joining the ring to the curl.',
183043049:'The red star lies near the next opening, after a full line. A second short row follows. Keep the word division provisional.',
189006057:'The small star near the next line may be part of a larger ornament below it. A full preceding line gives little additional support for a stop.',
}
def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/twentieth.tsv'
    fresh=not saved.exists()
    if fresh:assert hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA
    old={} if fresh else {int(t['ink']):t for t in table(saved)}
    previous=list(table(HERE/'review.tsv'))
    archive,extra,tests=[],[],[]
    replies=[[],[]]
    assert len(set(strong)|set(wrap)|set(dots)|set(withdraw)|set(opened)|set(notes))==sum(map(len,(strong,wrap,dots,withdraw,opened,notes)))
    for ink in sorted([*strong,*wrap,*dots,*withdraw,*opened,*notes]):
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
        elif ink in wrap:
            assert (d,g)==('none','open')
            after,strength,basis='space','tentative',wrap[ink]
        elif ink in strong:
            assert (d,g)==('space','tentative')
            after,strength,basis=d,'strong',strong[ink]
        elif ink in opened:
            assert g=='joined'
            after,strength,basis='none','open',opened[ink]
        else:
            after,strength,basis=d,g,notes[ink]
        extra.append(dict(site,before=d,grade=g,after=after,strength=strength,basis=basis))
    assert len(extra)==len(strong|wrap|opened|notes|withdraw|dots)
    if fresh:
        assert not {int(t['ink']) for t in previous}&{t['ink'] for t in extra}
        write(saved,archive)
        write(HERE/'review.tsv',previous+extra)
    else:
        assert not old
        assert all({k:str(v) for k,v in z.items()} in previous for z in extra)
    for suffix,data in zip(('','a','b'),(tests,*replies)):
        write(OUT/f'turn21{suffix}.tsv',data)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
