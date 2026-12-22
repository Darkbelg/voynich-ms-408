"""Preserve the previous proposals at each revised site."""
from ..model import book,rows,table,write,HERE
from .prepare import OUT,SHA
from pathlib import Path
from collections import Counter
import hashlib


observations={int(t['ink']):t for t in reversed(list(table(OUT/'observations.tsv')))}
def clear(ink):
    t=observations[ink]
    assert t['gap1']==t['gap2']=='clear' and t['use1']==t['use2']=='1',ink
    dist='–'.join(map(str,sorted({int(t['px1']),int(t['px2'])})))
    return f'Both readers find a clear gap of {dist} px. '

strong={k:clear(k)+v for k,v in {
119027018:'Compare the closer spacing inside the detached group on this leaf.',
137037021:'The third pocket ends the series. Only the middle pair of shafts has a left eye.',
141026017:'The next triangle starts a similar group with a double loop in place of the second cup.',
141026023:'Compare the gap before the triangle at 141026018.',
193027017:'The two slants before the returning bowl belong inside this site.',
185011036:'Compare the wider interval at 200036014 where the preceding arch is uncertain.',
185012005:'The low form just before the descending loop may be a ring.',
200036026:'The following triangle starts another group ending with cup, double loop and pocket.',
192046017:'Compare the other pocket endings before 192046038.',
193010019:'Both pairs of shafts appear to have the same left eye.',
195025023:'The pocket is faint. Count the free cups separately in the preceding group.',
203043031:'Compare the cups under the bars with the single free cup after each bar.',
144024022:'Compare the same sequence with a different shaft tip at 144029022.',
144024033:'Two free cups fit before this pocket. Compare 144029030.',
144029019:'Compare the same start after the pocket at 144024022.',
154029016:'Count the arch, two slants and bowl within this single site.',
154012030:'At 154029016 the corresponding group ends with a bowl.',
183027018:'Compare the preceding five places and the opposite order at 183027051.',
172011010:'Compare the turn at 192010031 where these groups are separated by a star.',
204003034:'The free cup count in the following group is disputed.',
204027030:'A double loop ends the group without a pocket. Compare 191002023.'}.items()}
opened={
192046038:'The descending pocket leaves 13 px. One reader calls it clear, the other uncertain. Check how far the tail of the next form reaches back.',
148012019:'Two pockets in succession. Both readers are unsure about the 12–15 px after the second. They find 44–45 px after the first. Try the second pocket alone.',
185011038:'The descending loop leaves 14–15 px before the tall shafts. Compare the clear interval before this ring and loop. Try separating the pair.',
204015027:'Both readers measure 13 px to the bar. They disagree on whether the interval is clear. Test the bar with its own group.',
172011011:'Both readers question the 12 px between the shafts and the marked bar. Compare 192011001 at the beginning of a starred line.',
183027053:'Both readers question the 14 px after the tall shafts. Compare the closer gaps after similar shafts earlier on this line.',
131067001:'On the sloping label both readers see 15 px after the ring and 13 px after the shafts. Keep both possible breaks open.',
131067002:'Both readers see 13 px between the shafts and the cups. Rotation and the figure beside the label make the spacing hard to interpret.'}
notes={
119045005:'Both readers see an upper curl above the low cup, from x241 to 266. They tentatively prefer a double loop. Do not rely on this label to choose the second cup.',
144029029:'Both readers start the pocket here after just one free cup. Compare two free cups at 144024031–032. Test a single pocket across this box and the next.',
144029030:'Both readers find 32 px after the pocket but begin it one box earlier. Keep the break provisional until the two boxes are reviewed together.',
144029022:'Both readers see a left eye near a tail from above. At 144024025 the corresponding tip is free. The earlier groups may already differ here.',
204003038:'Both readers see only one free cup at x1841 followed by a double loop at x1861. No separate second cup is secure here.',
141026022:'The first triangle group has two free cups before the pocket. Here both readers see one cup and a double loop. The tall forms have free left tips in both.',
137037013:'The three groups end alike. Both readers see a left eye only on the middle pair of shafts. Compare 137037008 and 137037018.',
185012004:'Both readers see a small ring before the descending loop. Check the right side before relying on the assigned arch.',
200036013:'Both readers suggest a cup and slant at x979 and x994–995. Faint ink could link them into an arch. Both see a separate projecting foot at x1015.',
183039028:'Both readers see a left eye before the star and a free left tip at 183040003 after it. Compare the uncertain first tip at 193027019.',
183040003:'Both readers see a free left tip here. The shorter group on the preceding line has a left eye. Compare the reversed lengths on this same leaf.',
183027012:'The pocket leaves 25–26 px before the triangle. Both tall pairs have free left tips here. The lengths reverse later on this line.',
183027045:'The gap before the triangle is only 7–8 px. Keep a possible space because the longer group also occurs after a clear gap at 183027012.',
183027051:'Here the longer group comes first. Both readers see 35 px after its pocket but disagree on the small form after the break.',
183027052:'One reader suggests an arch, the other a ring. A ring would give the reverse of the pair near 183027012. Keep the alternative visible.',
193027019:'Both readers leave the left tip unresolved. The second pair at 193027025 has a free tip. This is only a possible match for 183039028.',
195025016:'Both readers see another cup at x836 and a separate pocket at x855 inside the next box. The two groups may have equal lengths.',
192011001:'Both readers see a left eye on the first tall pair. On the other leaf at 172011011 the left tip is free.',
192010027:'Both readers see a returning bowl before the gap. Check the return against the book double loop before extending the comparison left.',
126129006:'Both readers tentatively see a double loop. Neither finds a long descent to support a pocket. They also question the preceding sequence.',
131067006:'Both readers tentatively see a double loop beside the figure. The preceding form divides them between a marked bar and a double loop. Leave the ending open.',
126069005:'Beside the green oval the readers disagree about the right edge. Check the loop and the possible extra arch against the neighbouring curves.',

133028004:'Both readers see a double loop before the pocket. Compare the much fainter cups at 133043004.',
133043004:'The short detached group permits a second cup here. Compare 133028004 before inferring that the two endings have different functions.',
191002023:'Both readers see a clear interval of 28–36 px after a double loop. No pocket is required here. Compare 204027030.',
193032027:'Check the small form before the middle pair of shafts. An arch would interrupt the apparent repetition of three rings.',
203043013:'Both readers see a left eye on the first tall pair and free tips on the next two. The three similar endings survive this change.'}

def main():
    ps=book()
    index={a.ink:(r,a) for rr in rows(ps).values() for r in rr for a in r.sites}
    saved=HERE/'carry/before/fourteenth.tsv'
    fresh=not saved.exists()
    if fresh:assert hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA
    old={} if fresh else {int(t['ink']):t for t in table(saved)}
    previous=list(table(HERE/'review.tsv'))
    archive,extra=[],[]
    assert len(set(strong)|set(opened)|set(notes))==sum(map(len,(strong,opened,notes)))
    for ink in sorted([*strong,*opened,*notes]):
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
        if ink in strong:
            assert (d,g)==('space','tentative'),ink
            after,strength,basis=d,'strong',strong[ink]
        elif ink in opened:
            assert g=='joined',ink
            after,strength,basis='none','open',opened[ink]
        else:
            after,strength,basis=d,g,notes[ink]
        extra.append(dict(site,before=d,grade=g,after=after,strength=strength,basis=basis))
    assert len(extra)==len(strong|opened|notes)
    if fresh:
        assert not {int(t['ink']) for t in previous}&{t['ink'] for t in extra}
        write(saved,archive)
        write(HERE/'review.tsv',previous+extra)
    else:
        assert not old
        assert all({k:str(v) for k,v in z.items()} in previous for z in extra)
    print(len(extra),Counter((t['grade'],t['strength']) for t in extra))
if __name__=='__main__':main()
