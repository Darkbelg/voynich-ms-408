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
145041008:('oak','A curl on its own is possible. Both readers leave 57 px before the foot and 34–35 px beyond it. Compare 167015011. The following arch might still belong with it.'),
167010010:('oak','Both leave 32–33 px after the ring and 39–41 beyond the curl. A second curl stands well apart at 167015011. Try it alone and attached to the preceding ring.'),
70018010:('reed','A 20 px interval before the faint shafts contrasts with 4–5 to the left of the ring and 14 beyond the shafts. The tipped form and ending are both uncertain.'),
91008026:('cove','The high arc conceals a larger interval between the feet. Four readers see 20–23 px before and 23–24 after. Test the curl on its own, as at 167015011.'),
}
withdraw={
183016007:('elm','Only 8 px here for both readers. Compare 142027003, with 33–34 px before the shafts. The loop may belong with what follows here.'),
176019035:('bay','Both readers hesitate over this interval and see a possible cup. A fine raised curve complicates the division before the arch and three slants.'),
}
opened={
110021010:'Both readers leave 18 px after the pocket. The high stroke to its left is hard to assign. Test a new start at the shafts.',
142027001:'Both readers see 16 px between the loop and ring, against 9–10 beyond the ring. Try the ring with the second loop alone.',
84004004:'Four readers see a second eye and 13–20 px before the ring. Compare the tight label at 123022001. Several intervals are of similar size here.',
8005014:'Both readers leave 20 px beyond this ring. The closer fit in the parallel groups may not carry over here.',
111008009:'The second tall pair has 16–21 px to its right. Three readers separate it and one keeps it close. Compare the large interval at 178017031.',
92002046:'Three readers see a clear interval and one hesitates. Compare 91008026. The arch and slants may start a new group.',
}
strong={
12005021:'Two readers leave 31–34 px beyond the descending loop, then a double loop and arch with two slants. Compare 88002024 and 43002016.',
43002016:'Both see 32 px after the loop. The triangle before the first ring touches its neighbour. Compare 12005021.',
88002024:'The ring is close to the descending loop and the next double loop stands apart, as at 12005021. All four readers agree on the gap.',
5001010:'Both readers leave 27–29 px before the double loop and just 6–7 beyond it. The beginning differs from 12005017.',
43018017:'Both leave 31 px after this loop and 3–4 after the double loop. The same row already has a double loop well before the barred pair.',
60004020:'Four readings give 35–36 px between double loops. A fine line from the illustration below reaches the first. Compare the descending loop at 60003006.',
111008002:'The shafts begin 23 px after the ring. The next tall pair follows a much closer ring in the same row.',
111008007:'Both pairs of readers leave a clear interval after the descending loop. The second group ends in a curl.',
178017031:'Both readers leave over 40 px before the bare bar. A second barred pair, ring and loop follows the first. This breaks the usual longer span.',
89011008:'Both readers see 35–36 px before the loop but only 4–6 to the following arch. Here the loop may start a group.',
50003004:'Both leave 46–47 px before the shafts. The next ring follows a bar and lies close to a curl.',
50003011:'Both leave 50 px beyond the loop and 10–14 beyond the double loop. The preceding group ends in a curl.',
166001005:'Both leave 34–35 px after the faint possible curl. The gap holds even if the return belongs to a different form.',
73007003:'Four readings give 43–44 px after the angled foot with high return. The second marked pair and ring end in a descending loop. Compare 9003005.',
142023003:'Both leave 42 px after a possible descending loop, before the next barred pair.',
78015010:'Both pairs of readers see a possible curl and 31–33 px before the arch. The next high return is disputed.',
124001053:'Both readers leave 24 px before the connected head and ring. The preceding small loop is uncertain.',
84004006:'Four readings give 18–20 px before the double loop. The same ring and possible loop end a short label at 123022004.',
142027003:'The readers leave 33–34 px before the shafts and 7 beyond them. Compare the much smaller break at 183016007.',
124006008:'All four readers separate the next dark form from this loop, though their estimates range from 34 to 84 px.',
104004028:'The possible pocket after the cups has 42–45 px before the next curl. The bar at the beginning is uncertain.',
14019006:'Both see 42–43 px after the raised return, even if the return belongs with the preceding slants.',
17008005:'Both leave 49 px between the possible pocket and double loop, against 4–5 px before the pocket.',
70018014:'Both leave 27–28 px beyond the possible pocket, following two close cups.',
78015006:'All four see 27–42 px before the ring. A bowl and a separate curl remain competing accounts of the preceding return.',
201044032:'Both leave 32 px before the barred pair and no visible gap to the ring beyond. The preceding loop is tentative.',
162020006:'Both leave over 45 px after this descending loop. Compare 166001005 before transferring the proposed curl.',
75001005:'Both leave 43 px at this break. Compare the smaller interval after the possible curl at 166001005.',
145041007:'Both see 57 px before the curl. Its attachment on the right is less certain.',
145041010:'Both see 33–35 px beyond this loop and just 6 px before it. The preceding arch is less certain.',
167015010:'Both see 57–58 px between loop and curl. Compare the ring and curl at 167010010.',
167015011:'Both see 28–29 px before the following ring. The interval before this curl is even larger.',
104005008:'Both see 22–25 px beyond the curl against 5–6 before it. The crossed form earlier in the group is less certain.',
}
notes={
124006009:'Four readers suggest a double loop. The dark centres make that tentative. Compare the lower short line at 136026001.',
136026002:'The arch could be a cup and a separate slant. Compare the short group beginning at 124006009 before aligning all five places.',
149103003:'Both readers suggest a ring here. The arch in the current reading makes this look closer to 78015009 than it may be.',
143033036:'A high return crosses a tail from above. The readers attach the bowl to the previous site. No separate ending can be scored here.',
92002050:'Readers propose a long descending form. They disagree whether to include the preceding slant. Its tail reaches a shaft below.',
12005018:'Both readers see a second eye. A bar and two cups fit before the ring and descending loop. Compare 88002021.',
43002013:'Both readers see a free point here. Compare the closed left eye at 12005018. Both groups still end in a loop.',
88002021:'Four readers see a second eye, as at 12005018. The wider view also recovers the preceding pocket and a 44–46 px interval after it.',
111008003:'All four readers see a free point here. The next tall form on this row has two eyes and a different ending.',
89011009:'The following arch starts just 4–6 px away. A descending loop can stand on this side of a gap too.',
185004035:'The next row opens beside a star. Compare 185021025. The opening groups are different and neither test establishes the length of a sentence.',
185021025:'Another star faces the next opening. Exchanging this opening with 185005001 changes the prediction depending on how gaps are defined.',
185023054:'An ordinary turn into a double loop and arch group. Compare the two nearby turns facing stars. The sequence alone cannot tell which is a sentence.',
191051021:'Both readers hesitate over 16–17 px here. The ring and loop recur after a much clearer 33–34 px interval. Keep the weaker division provisional.',
}
def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/eighteenth.tsv'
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
        write(OUT/f'link19{suffix}.tsv',data)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
