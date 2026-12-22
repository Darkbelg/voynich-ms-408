"""Trial divisions after matched reading of the ordinary colour photographs."""
from .test import OUT,HERE,book,table,write
from ..model import rows
from ..cupend.check import packet
from collections import Counter
import hashlib
dots={
39008008:('cloud','The barred pair, extra cup and ring close between spaces of 35 and 25 px. On row 12 the ring leads to a loop and pocket across a smaller, doubtful interval. Compare 167031008.'),
70012004:('hill','This loop has 26–27 px after it. Both readers also see over 30 before it. This is the strongest exception to keeping the loop with an arch, slants and bowl. Check the stain on the later copy separately.'),
148004016:('wind','The ring and upright eye lie between two wider spaces. The fine diagonal under the ring belongs to the eye. Both readers find 23–25 px to the tall shafts.'),
200021031:('ice','The upper branches nearly touch while both readers measure 39 px between the shafts at writing height. A high return could still link the groups. Compare the other single shaft and paired shafts at 542.')}
withdraw={
19019019:('beach','Both readers find little room between this returning bowl and the double loop. The neighbouring gaps are comparable. Dark flecks above the loop run toward the row above.'),
37001034:('brook','The descent beyond the dark patch comes within 9–10 px of the loop near the right edge. The last three intervals are close. Keep a division possible before the final loop and pocket.'),
74018010:('hill','Both readers see only 2–3 px after the second bowl before a ring and another double loop. The first bowl in this series has 21 px after it.'),
150001045:('hail','Only 10 px to the raised curl near the line end. The same twelve sites on f76r have 40 px here. Try reading through to the line turn or splitting after the upright eye.'),
196004017:('ice','Both readers call the 9–10 px interval close. The next ring and upright eye are further apart. A star beside the row does not locate a cut within it.'),
196004019:('ice','Only 4–8 px before the raised curl. The repeated passage on f75v has 28 px here. Both readers find a clearer interval four sites later at 196004023.')}
opened={542:'One long stem ends in a low line and oval. Both readers consider a crossing or an extended foot. They question the 17 px to the tall shafts. Compare the larger gap at 200021031.',
66022004:'A low cup and pale return have a short raised hook. Both readers hesitate over G799 or a pocket with a flourish. The 11–12 px interval to the next double loop also remains doubtful.'}
notes={
12003011:'Both readers see 44–46 px before the next loop. One questions whether the pale slants are truly separate. Compare the next two rows, where a similar group occurs once.',
12004024:'The ring and upright eye come before a double loop, low arch, two free slants and bowl. Compare row 5 where another loop follows the bowl instead of crossed shafts.',
17019008:'There is little room between the ring and the first double loop. The 44 px space before the second copy is clearer than the boundary of the first.',
37001033:'Both readers see an open cup and a possible bar ending in a dark patch. A second foot needed for G2 is hidden. There is no secure sequence of slants here despite the preceding loop and bowl.',
37002021:'Both readers measure 16 px from the low foot to the loop. The high curl masks the gap in the boxes. Compare the wider intervals on rows 9 and 12.',
37009006:'Both see 36–38 px before the loop and just 4–5 px to the pocket after it. On row 12 a similar start leads to an arch, slants and bowl instead.',
37012010:'The first bowl has 30–32 px to the next loop. Compare the pocket at 37009008 between the same two loops.',
37012012:'Only 1–2 px from the second bowl to the ring. Try a longer group here despite the apparent repeat.',
39012008:'The ring sits 14–15 px from a double loop and pocket. Both readers hesitate over this interval. On row 8 the same three sites have 25 px after the ring.',
42004015:'Both readers see an arch, two free slants and a bowl after each double loop. Clear spaces flank the two groups. There are 53–54 px between them.',
64005013:'The gap to the second loop is 43–48 px. Check the first arch under the blue wash. One reader counts only one free slant here.',
64014007:'Two copies between clear spaces. Both readers measure 52 px in the middle. They disagree whether the 17 px after the first loop also allows a split.',
74015013:'A bowl with two intervening slants stands 18 px before the double loop. Only one free slant follows the next arch in the book. Compare row 18.',
74018008:'Both readers see 21 px before the next loop. The interval after that loop is 16 px and the bowl beyond it almost meets the ring.',
76005022:'A painted stem crosses the space between two similar groups. The two further groups on the right can be compared without reading across the plant.',
76013014:'The red stem divides the row. One reader measures across it and the other treats it as an edge. Compare the repeats on row 3.',
85012011:'Both readers hesitate over the 12 px after this eye. The next interval at the midpoint of the repeated passage is clearer at 20 px.',
93011009:'The following pocket is only 12–13 px away. A longer ending is possible. The interval between the two loops and their bowls was much clearer.',
98023023:'Both readers hesitate over the faint bowl and estimate 21–24 px before the next loop. The plant stem closes the fragment.',
136052018:'The 28 px before the raised curl and 35–36 px after the next pocket support trying three groups. Compare the much smaller first gap on f78v.',
137005031:'Both readers measure 40 px before the raised curl. This division competes with the one after the next pocket for the largest space in the repeated passage.',
141039018:'The 31 px space falls between two close groups. Each begins with a double loop and continues through an arch, two slants and a return.',
142002002:'Only 3 px from the eye to the next low cups under a curl. This is the closest instance of this interval in thirteen copies. Compare 136052018.',
142002013:'Both readers find 15–16 px beyond the hooked foot, which could stand alone or begin the group on the right. The preceding space is larger.',
142023027:'Both readers see 12 px before the raised curl. Compare the 3 px at the same position in row 2. Each passage opens out after its sixth site.',
146016014:'Both readers place a double loop and pocket between clear spaces. The pair appears again before the longer group ending at 146016026.',
146016021:'Both readers see 30 px to the tall shafts. One questions whether the pale right side of the pocket joins below. Compare the preceding pair at 146016013.',
146016026:'A double loop and pocket sit close to the two cups after the shafts. Compare the two pairs with more space on their left in this same line.',
146020012:'Both readers see an upright eye with a fine lower diagonal. Compare 146040025, where both readers favour the same reading despite a different assignment in the book.',
146040025:'The book has G799 here. Both readers see a heavy crossing, short spur and broken line below left, favouring G54 as at 146020012. The gap to the following cups is clear on either reading.',
147001012:'A 33 px interval follows the descent and precedes a raised curl. Compare the similar turn inside row 17. Neither gap alone locates a new sentence.',
147017011:'Both readers find 38 px before the raised curl. Compare the same transition on row 1 and the different group that follows the descent on row 21.',
148018021:'Six sites end here. The next six begin with a triangle linked to a ring. On f82v the same sequence crosses the line at exactly this point.',
150001049:'Try a word space across the turn beside the drawing. Twelve other passages place a clear gap at this point inside one line. The next line begins with the triangle and ring at 150002001.',
153104005:'A 20 px interval separates the descent from an upright eye. The six-site match in the book can span a space. The left tip of the earlier shafts is uncertain.',
153106005:'Both readers see 31 px before the eye. Compare 153104005 under the other arch. The first pair of shafts here shows a light centre in the left loop.',
157055036:'The gap before this bowl group is 22–23 px. Both readers find only 9–10 px after it, with a final loop and pocket before the edge.',
162034005:'First of three similar groups. There are 53–60 px before the next loop. Its lower closure is uncertain to one reader.',
162034007:'Both readers see another clear gap, though estimates differ at 31 and 57 px. The last arch has a weak top connection.',
162034009:'A small ring follows the third return after only 8–9 px. It could extend the last group or begin a different one. Compare the clear gaps after the first two bowls.',
162310003:'Both readers see 11 px to the double loop and question different parts of the sequence. Compare the longer group in 199013007 and the shorter one at 167031006.',
178112002:'Only 10 px from this pocket to the tall shafts. The detached inscription starts with a loop and pocket and continues. Compare the f84r groups ending with the same pair.',
183026035:'The book has G296 here. Both readers see an upright hollow open at the top. Compare the unassigned forms at 186006056, 186024003 and 186031015.',
186006056:'The two tips rise on either side of a heavy base with a gap at the top. Both readers consider G87 but cannot see a closure. Five parallel passages suggest G296 and one G2. Keep the outline open.',
186024003:'The sides meet below, with the right one thickened. The following two slants lead to a bowl. Compare the similar open top before a double loop at 186006056.',
186031015:'A low round base touches the preceding cup. The upright tips stay apart. Compare the open top between tall shafts and a loop at 186006056.',
192003013:'Both readers see 38–40 px before the shafts. The thin vertical nearby comes from above. Compare row 21, where the following shafts lead to cups. Neither interval alone warrants a stop.',
196004023:'The 20 px gap is clear to both readers. Compare the same six sites ending a line at 150001049. Here no similar gap separates the earlier eye and raised curl.',
199013011:'Both readers see 37 px beyond the pocket. The same five sites occur under the green form on the foldout at 162310001. The first three also stand between spaces at 167031006.',
200002027:'Both readers question this faded pocket but find 36 px before the upright eye. Compare row 17 with the same two edge signs and a different continuation.',
200017011:'Both see a clear gap, with estimates from 23 to 39 px. A line from above approaches the descent. A restart is possible. Compare 200002027 before placing a stop.',
200045040:'Both readers see two feet under a continuous bar. Compare the single small hollow in the otherwise similar sequence on f104v at 186006056.',
203017014:'Both readers see an arch, two free slants and a bowl after each double loop, with clear spaces before, between and after the two groups. Compare 42004015.'}

def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/tenth.tsv'
    fresh=not saved.exists()
    if fresh:assert hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()=='cd89615ca876232126852a7dd942ff530d397f4c81a7c4b7e1187119c3b5a210'
    old={} if fresh else {int(t['ink']):t for t in table(saved)}
    previous=list(table(HERE/'review.tsv'))
    archive,extra,tests=[],[],[]
    replies=[[],[]]
    assert len(set(dots)|set(withdraw)|set(opened)|set(notes))==sum(map(len,(dots,withdraw,opened,notes)))
    for ink in sorted([*dots,*withdraw,*opened,*notes]):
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
        elif ink in opened:
            assert g=='joined'
            after,strength,basis='none','open',opened[ink]
        else:
            after,strength,basis=d,g,notes[ink]
        extra.append(dict(site,before=d,grade=g,after=after,strength=strength,basis=basis))
    assert len(extra)==65
    if fresh:
        assert not {int(t['ink']) for t in previous}&{t['ink'] for t in extra}
        write(saved,archive)
        write(HERE/'review.tsv',previous+extra)
    else:
        assert not old
        assert all({k:str(v) for k,v in z.items()} in previous for z in extra)
    for suffix,data in zip(('','a','b'),(tests,*replies)):
        write(OUT/f'flanks{suffix}.tsv',data)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
