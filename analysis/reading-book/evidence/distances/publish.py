"""Publish changes reviewed against the ordinary colour scans."""
from .find import OUT,HERE,book,rows,table,write
from ..cupend.check import packet
from collections import Counter
import hashlib
dots={}
withdraw={
28007011:('elm','Only 11–12 px here. The next interval looks as large to one reader. A second pair also finds no clear separation. Compare the three more regularly spaced pairs on row 6.'),
37006015:('ivy','The earlier dot under the high loop falls in 10–12 px, comparable to the intervals on either side. Both readers give 29 px at 44001014. The first pair of shafts has a different left tip there.'),
44003020:('fir','Both readers find only 7 px before the double loop by the flower. The next part of this row lies across the drawing. Compare the much wider gaps after similar descents on rows 10 and 15.'),
65006014:('bud','Both readers find the 11 px interval close. One sees the same width inside the first pair and the other only 2 px. The following pair opens out into a clear space.'),
115026029:('fern','Only 5 px after this small descending pocket. The high branch belongs to the tall shaft before it. The double loop leads directly to an arch and slants. Compare the close openings on f33v and f66r.'),
184007044:('rush','Two pairs of readers see only 7–8 px before the loop. The low curl may be separate from the descent. The gaps on either side are comparable here at the right margin.'),
193001059:('birch','Four readers find about 9 px before the last loop. The space after it is 13–14 px. This is the clearest reversal in a repeated loop and pocket sequence. The row ends here with another pocket.')}
opened={
175017013:'A pale curve nearly meets a dark pointed foot. Both readers question the lower eye. One gives 20 px to the pocket and one 13. A separate stroke or different end to the loop is possible.'}
notes={
23001014:'Both readers see a possible upright eye and a slight spur, so try G54 as well as the pocket. The tiny interval before the next double loop does not settle this reading.',
26010007:'Both see 14 px after this possible pocket. A fine drop from above interferes. There is more room here than at either side, but the two forms may still belong together.',
28006018:'First of three pairs between wider spaces. Four readers find 17–18 px to the next double loop. The interval inside the first pair is only 6–11 px. Try a division here or read all three pairs together.',
28006020:'The interval to the third double loop is about 14–15 px. All four readers see less space within each pair. The clearer outer gaps enclose all three.',
28007016:'The foot of the pocket approaches the high loop below. Both readers see just 4 px before the next double loop and over 40 px after it. Try ending at the loop.',
34001015:'Both readers see a possible G54. The short eye and faint tail leave the pocket uncertain. The dark dot after the subsequent bowl may be damage.',
37006012:'The double loop, four short slants and bowl occur between two clear spaces, 34 and 30 px. At 45003017 the same apparent closing stroke may have a projecting foot.',
44001014:'Both readers see 29 px before the looped shafts. The tall pair on the left has a free tip. At 37006015 the left tip curves around a pale centre and the interval to the next shafts is much smaller.',
45003017:'A long return follows the slants but a projecting foot may make it G63. Both readers find room before the next tall form. Compare the six sites ending at 37006012.',
52009022:'Next to the drawing, both pairs find just 5–6 px before the loop. There is little contrast with the interval before the final descending pocket.',
66015001:'Both readers see only 3 px between this initial pocket and the double loop. The following arch, slants and return could belong to the same group. Compare 119025001.',
74002018:'The faint top link leaves either an arch and two free slants or a cup and three. The row approaches a leaf. Compare the extra room below row 7 and the better defined arch there.',
74007008:'Both readers see two slants after the arch and a broad blank before the leaf. The space below favours a new entry. The similar opening on row 3 also follows an ordinary turn.',
85010042:'The first pair is close to the preceding cup. Then 30–31 px precede three more loop and pocket pairs. The last three could form a single group.',
85010044:'Both readers give 14 px between pairs. The pocket itself is tentative. Compare the much larger space at 85010042.',
85010046:'About 14–15 px before the fourth loop. One reader finds clear room and the other hesitates. The last tail is uncertain. Both see a wider interval at the end of the chain.',
90006021:'A blue flower and green stems occupy the 272–273 px between the two stretches. Compare the pair to the right, but do not assume that it continues the same phrase.',

77006026:'Two pairs between clear spaces of 29 and 41 px. The middle gap is 9–10 px against 6–7 on both sides. Both readers call all three close. Keep the four together as a possibility.',
119025001:'Only 4–5 px before a possible double loop. The arch and two short slants lead to a bowl and a clear blank. Compare the shorter series at 66015001.',
137007039:'Both readers hesitate over this 10–11 px interval, larger than the nearby gaps of 0 and 3 px. Try both divisions.',
141014037:'The gap before the double loop is about 10–11 px. The neighbouring intervals are smaller, about 6 and 0 px. The contrast is slight.',
142008028:'Both readers see clear room before the double loop. Compare the similar sequence ending near the margin at 142023037.',
142023037:'About 9–10 px here and 6–7 inside the final pair. Compare the same cup, loop and pocket with much clearer room before the next loop on row 8.',
152007024:'Both readers see 54 px before this double loop and pocket, 7 px inside and 26 px after. Compare the four close sites at 77006025.',
154019048:'The gap here measures 12–13 px against only 0–1 px within the pairs. The relative difference allows a split.',
157019007:'The low tail bends back and only 7–8 px precede the loop. This is well inside the row, so crowding at the edge cannot explain every short interval.',
180001020:'An orange root separates the two groups by over 330 px. They may be separate labels. Do not rely on the order across the drawing.',
180002046:'The interval before the next double loop is about 14 px against 5 and 1 px nearby. Both readers hesitate over a space.',
183028052:'This row reaches the right margin. The same three final and five opening sites recur at 183044025. Here the next row is short and a star falls below it.',
183044025:'The line ends early near x1336. The star faces this line above the next opening. Compare the same sequence across the long line at 183028052. The blank is the stronger reason to try a stop.',
194012053:'The same four final sites lead to the same loop and arch group as on row 35. Here no star faces the next opening. Compare the right edges and try reading through.',
194013002:'Both readers see 32–33 px after this group. A bare form follows where row 36 has a raised hook. Each leads to G296.',
194035054:'The end falls within 7 px of the right edge on row 12. A fine stroke from the pale star falls short of the next opening. It may point to a new entry. Keep a continuation possible.',
194036002:'Both readers see 28–29 px before a form with a raised hook. Compare the corresponding bare form after 194013002. Both lead to G296.',
203029031:'Both readers see only 6 px to the loop but 42 px after it. Try ending at the loop.',
205008050:'Only 8–9 px to the loop near the margin. Compare the wider interval on row 16.',
205016039:'Both see 47–48 px before the double loop. Compare the similar preceding oval and shafts on row 47.',
205044025:'One reader sees a possible oval, the other a possible descending pocket. Both see just 6 px to the dark double loop.',
205047044:'About 8–9 px to the loop near the margin. A faint curl may be separate. Compare the much wider interval after the similar sequence on row 16.'}

def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/ninth.tsv'
    fresh=not saved.exists()
    if fresh:assert hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()=='91c6d7485c0a68b8996370273940dbf0b2f7e46238cacad51e55a3039ee28130'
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
    assert len(extra)==47
    if fresh:
        assert not {int(t['ink']) for t in previous}&{t['ink'] for t in extra}
        write(saved,archive)
        write(HERE/'review.tsv',previous+extra)
    else:
        assert not old
        assert all({k:str(v) for k,v in z.items()} in previous for z in extra)
    for suffix,data in zip(('','a','b'),(tests,*replies)):
        write(OUT/f'distances{suffix}.tsv',data)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
