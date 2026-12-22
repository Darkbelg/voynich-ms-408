"""Preserve the previous proposals at each revised site."""
from ..model import book,rows,table,write,HERE
from .prepare import OUT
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
        if len(obs)==2:
            result[int(t['ink'])]=({'file':next(z['photo'] for z in table(OUT/'areas.tsv') if z['area']==t['area']).split('voynich-ms-408/')[1],'box':t['box']},*obs)
    return result

dots={}
withdraw={
44017007:('yarrow','The gap is comparable to the gap before the shafts. The readers disagree about a possible descent. A ring, short arch or descending pocket could fit here. The green leaf limits the writing farther right.'),
118008011:('zinnia','Both readers suggest a faded triangle with a possible link to the ring. Compare the next 53–60 px gap after the double loop and the similar pale triangle at 119011023.')}
strong={
135078026:'Both readers see 28–29 px at body height. Each triangle here starts a group ending in a descending pocket. The fifth has two cups again.',
194008012:'The boxes leave only 11 px, but both readers see 23 at writing height. Four more groups with the same ending follow. The third of five starts with a triangle.'}
opened={
119011023:'An exceptional 16–17 px break after a pale triangle. The next triangle on this line links directly to the ring. A lost link could explain the gap. Try both divisions.',
183004057:'Both readers see 18–21 px to the loop across the stain. Neither finds a secure intervening sign at 183004058. Leave the interval open in case ink is missing.',
187002012:'Both readers see 14 px after this angular foot. The descent from the triangle above touches a faint curve here. Is the hook part of the arch group or a separate sign?'}
notes={
52005030:'The box ends level with the double loop. The other copies favour G75. Both readers keep that tentative. A short G57 remains possible. Both find about 40 px before the next triangle.',
78004018:'Both readers suggest G87 with a small break at the top. Compare the open outline on f104v at 186006056. A cup is possible.',
81017006:'Try G75 here. The right edge continues faintly below the left curl. Both readers allow a shorter arch if this is wear. Both see 42 px before the next triangle. Compare 52005030.',
81018015:'Both readers tentatively see a free cup. They disagree whether the next outline closes. The uncertain gap before this sign may fall inside a group.',
81021012:'The right edge appears to run below the low curl. Both readers suggest G75 with reservations. There is ample space beyond it even if the descent is lost.',
100005039:'Both readers suggest G296. The small angle meets the low loop on its right. A short slant or a turn in the connecting stroke remains possible.',
118008014:'A pale first foot and a second foot under a raised curve. The readers differ on the first, both suggesting G63 for the second. A single returning bowl is also possible.',
118008015:'Both readers see over 50 px beyond this double loop. The pocket lies close to the next shaft instead. This is a reason to test a shorter ending.',
118012015:'Both readers tentatively group the two cups and shafts beginning at 118012013 as G4. The crossing fades on the left. Keep the alternative of three separate forms.',
135078007:'The first two of five groups each appear to have two low open cups. Both readers find 41 px to the next triangle.',
135078014:'Both readers find 42 px beyond the second pocket. One of the two cups in this group may close on its right. Only one cup follows the shafts in the next group.',
135078020:'Both readers see 46–47 px to a triangle with an unusual top. The next group repeats the single cup. Compare the two cups after the fifth triangle.',
135078033:'The indexed boxes overlap by 10 px but both readers find about 18–19 px between the low strokes. The next group starts differently after five copies.',
137103001:'One triangle stands alone in a column of short labels. Compare the gap after the faint triangle at 119011023 in running text.',
142013030:'Try G87 here. A dark wedge at the tip of a link has very little light inside. Both readers question the closure. Compare the clear ring at 146039021.',
145006013:'Although the shafts and loop are close, there appear to be two small cups. The second is uncertain to one reader. Compare the single wide cup on f107v at 192008041.',
145006039:'A visible 10–13 px between the loop and pocket, then 52 px to the next group. Compare 146001027. Keep the smaller interval inside the ending for now.',
146001027:'Both readers see 10–13 px before the pocket and about 40 beyond it. Compare 145006039 before treating this gap as a space.',
146039021:'Try G87 in place of G75. Both readers see a low enclosure with a light centre on the link from the triangle. There is no visible descending right leg like those at 146039019 and 146039026.',
147009013:'A single open cup precedes this pair of loop and pocket. In the next group two separate cups share ink number 147009017.',
147009017:'Two distinct low turns before the double loop. Both readers count them separately. Compare the single cup in the preceding group on this line.',
147015016:'Both readers find about 37–38 px after this two-cup group. Its triangle follows a pocket. Compare 147018023 after the same preceding three sites without that triangle.',
147018023:'Both readers find 27 px before the ring. The group ending here has two cups and lacks the initial triangle seen on row 15.',
148018025:'A low hollow appears closed where it meets the double loop. Both readers tentatively suggest G87. The next loop could supply the entire right edge. Compare the clear opening at 148018031.',
149003034:'The next row repeats the triangle, ring, shafts, low arch, two free slants and bowl. A similar opening on both rows gives little reason to end a sentence.',
150101007:'The label starts at a ring and appears to contain three cups. Compare the shorter labels ending at 150102005 and 150112006. The large gap to another label does not establish a sentence.',
150102005:'The narrow outline after the shafts looks like one cup. Compare the triangle before the ring on row 3 at 150003011.',
150112006:'Two low cups after the shafts. The final pocket is faint. Compare the group beginning with a triangle at 150001013.',
154014030:'Both readers find 38–40 px after the third one-cup group and before the triangle in the fourth. On row 3 a triangle introduces the middle group.',
155005037:'Both readers suggest a small cup with reservations. Compare the much clearer cup after the next pair of shafts.',
183040001:'The previous row closes with a similar ring, shafts, two cups and pocket. Both readers see a triangle here and different left tips on the shafts on the two lines.',
184036021:'A light opening below a dark knob precedes the last pocket. The corresponding position on row 37 leads directly from the cup to the pocket.',
184036022:'A short line ends here. Both readers place the first ring on the following line opposite a star. That line repeats much of the ending but lacks the double loop. Keep the entry break tentative as a sentence end.',
187002011:'Both readers see G75 here. A short pocket rests against a long tapering descent. Compare the triangle at 187002019. The 44 px of room after this form is poor evidence that a triangle stands alone.',
192008041:'A single open cup, though the distance from the shafts to the loop suggests two. Both readers see one. Compare 145006008 and 199034038.',
194008018:'Both readers see 35 px before the only triangle among five groups here. All five have two open cups. On row 40 each of three groups starts with a triangle.',
197005009:'The two readers see only one low hollow across 197005008 and 197005009. They tentatively suggest G87. Compare the upright right rim at 197005014 and the shaft rising from the row below.',
198015007:'The returning bowl follows one free slant. Both readers give G9a here and at 205027038 where the book has G63. Both see a clear break before the ring.',
199034043:'The space between the shafts and the loop is short for two cups. Both readers count two, though the upper lobe of the loop is faint.',
200005036:'Keep the damaged curve on the left of the space. Both readers tentatively group the slant and curve as G63. They see 34 px from the foot to the next ring. At 198015007 and 205027038 they see returning bowls instead.',
204021001:'Both readers see 12–13 px between the shafts and the barred pair. The next two intervals are nearly as large. Compare the 43 px gap beyond the pocket before cutting.',
205002023:'Both readers tentatively give G799. A small high eye over a long downward stroke appears linked to the preceding ring. The ring on the next line gives little reason to carry a triangle across this turn.',
205027038:'A low scoop returns over the slant, followed by a clear gap. Both readers suggest G9a here and at 198015007. The broken curve at 200005036 is less secure.'}


def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/eleventh.tsv'
    fresh=not saved.exists()
    if fresh:assert hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()=='f41f2743d04dc2c2b477f62ec8b07b792cd79985b8d6c7b23ff98ef50e8e05cc'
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
    assert len(extra)==len(strong|opened|notes|withdraw)
    if fresh:
        assert not {int(t['ink']) for t in previous}&{t['ink'] for t in extra}
        write(saved,archive)
        write(HERE/'review.tsv',previous+extra)
    else:
        assert not old
        assert all({k:str(v) for k,v in z.items()} in previous for z in extra)
    for suffix,data in zip(('','a','b'),(tests,*replies)):
        write(OUT/f'cupnumber{suffix}.tsv',data)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
